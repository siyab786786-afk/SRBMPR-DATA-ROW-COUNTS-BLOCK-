"""Reconcile annual SEC XBRL balance-sheet facts by filer and filing context."""
import argparse
import collections
import csv
import gzip
import hashlib
import json
import re
from concurrent.futures import ProcessPoolExecutor
from decimal import Decimal
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
ANNUAL_FORMS = {'10-K', '10-K/A', '20-F', '20-F/A', '40-F', '40-F/A'}
TAGS = {
    'us-gaap': ['Assets', 'Liabilities',
                'StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest',
                'StockholdersEquity', 'MinorityInterest'],
    'ifrs-full': ['Assets', 'Liabilities', 'Equity',
                  'EquityAttributableToOwnersOfParent', 'NoncontrollingInterests'],
}
FIELDS = [
    'row', 'cik', 'entity_name', 'tickers', 'exchanges', 'status', 'reason',
    'taxonomy', 'fiscal_end', 'filed', 'form', 'accession', 'currency',
    'assets', 'liabilities', 'equity_tag', 'reported_equity', 'nci_tag',
    'noncontrolling_interest', 'calculated_equity', 'residual',
    'source_member_sha256', 'source_member', 'source_api', 'filing_index',
]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def numeric_values(records):
    result = set()
    for record in records:
        value = record.get('val')
        if isinstance(value, bool) or not isinstance(value, (int, float, str)):
            raise ValueError('Non-numeric value')
        result.add(Decimal(str(value)))
    return result


def value_of(records):
    if not records:
        return None
    values = numeric_values(records)
    if len(values) != 1:
        raise ValueError('Conflicting values within the same context')
    return next(iter(values))


def decimal_text(value):
    return '' if value is None else format(value, 'f')


def evaluate(raw):
    """Calculate from the preserved fact objects, with no currency conversions."""
    tax = raw.get('taxonomy', '')
    facts = raw.get('facts', {})
    output = {k: '' for k in [
        'assets', 'liabilities', 'equity_tag', 'reported_equity', 'nci_tag',
        'noncontrolling_interest', 'calculated_equity', 'residual',
    ]}
    if not raw.get('context'):
        return {**output, 'status': 'ACCESS_REQUIRED',
                'reason': raw.get('selection_error', 'No annual assets context')}
    if raw.get('selection_error'):
        return {**output, 'status': 'ACCESS_REQUIRED', 'reason': raw['selection_error']}
    try:
        assets = value_of(facts.get('Assets', []))
        liabilities = value_of(facts.get('Liabilities', []))
        if tax == 'us-gaap':
            inclusive = 'StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest'
            parent, nci = 'StockholdersEquity', 'MinorityInterest'
        elif tax == 'ifrs-full':
            inclusive = 'Equity'
            parent, nci = 'EquityAttributableToOwnersOfParent', 'NoncontrollingInterests'
        else:
            raise ValueError('Unsupported taxonomy')
        equity_tag = inclusive if facts.get(inclusive) else parent
        equity = value_of(facts.get(equity_tag, []))
        nci_tag = nci if equity_tag == parent and facts.get(nci) else ''
        minority = value_of(facts.get(nci_tag, [])) if nci_tag else None
        calc = assets - liabilities if assets is not None and liabilities is not None else None
        residual = None
        if calc is not None and equity is not None:
            residual = calc - equity - (minority if minority is not None else Decimal(0))
        output.update(
            assets=decimal_text(assets), liabilities=decimal_text(liabilities),
            equity_tag=equity_tag if equity is not None else '',
            reported_equity=decimal_text(equity), nci_tag=nci_tag,
            noncontrolling_interest=decimal_text(minority),
            calculated_equity=decimal_text(calc), residual=decimal_text(residual),
        )
        if residual is None:
            return {**output, 'status': 'ACCESS_REQUIRED',
                    'reason': 'Required same-context balance sheet facts unavailable'}
        if residual == 0:
            return {**output, 'status': 'MATCH',
                    'reason': 'Exact arithmetic match in the selected filing context'}
        return {**output, 'status': 'REVIEW',
                'reason': 'Residual requires filing review for scope or other equity items'}
    except (ValueError, ArithmeticError) as exc:
        return {**output, 'status': 'ACCESS_REQUIRED', 'reason': str(exc)}


def select_facts(document, cutoff):
    all_facts = document.get('facts', {})
    anchors = []
    for tax in TAGS:
        tag = all_facts.get(tax, {}).get('Assets', {})
        for unit, records in tag.get('units', {}).items():
            if not (len(unit) == 3 and unit.isalpha() and unit.isupper()):
                continue
            for record in records:
                if (record.get('form') in ANNUAL_FORMS and not record.get('start')
                    and record.get('end', '9999') <= cutoff
                    and record.get('filed', '9999') <= cutoff
                    and record.get('accn') and record.get('end')):
                    anchors.append((tax, unit, record))
    if not anchors:
        return {'taxonomy': '', 'context': {}, 'facts': {},
                'selection_error': 'No annual Assets fact in supported standard taxonomies'}
    latest = max((r['end'], r['filed']) for _, _, r in anchors)
    candidates = [(tax, unit, r) for tax, unit, r in anchors if (r['end'], r['filed']) == latest]
    # Preserve ambiguity when multiple latest contexts are present.
    candidate_keys = {(tax, unit, r['accn'], r['end']) for tax, unit, r in candidates}
    if len(candidate_keys) > 1:
        return {'taxonomy': '', 'context': {}, 'facts': {},
                'selection_error': 'Ambiguous latest annual Assets context',
                'anchor_candidates': [{'taxonomy': t, 'unit': u, 'fact': r}
                                      for t, u, r in candidates]}
    tax, unit, anchor = candidates[0]
    context = {key: anchor.get(key, '') for key in ['end', 'filed', 'form', 'accn']}
    context['unit'] = unit
    extracted = {}
    for name in TAGS[tax]:
        records = all_facts.get(tax, {}).get(name, {}).get('units', {}).get(unit, [])
        selected = [r for r in records
                    if not r.get('start') and r.get('end') == context['end']
                    and r.get('accn') == context['accn']
                    and r.get('form') == context['form']]
        if selected:
            extracted[name] = selected
    return {'taxonomy': tax, 'context': context, 'facts': extracted}


_BULK = None
_TICKERS = None
_CUTOFF = None


def init_worker(bulk_path, tickers, cutoff):
    global _BULK, _TICKERS, _CUTOFF
    _BULK = ZipFile(bulk_path)
    _TICKERS = tickers
    _CUTOFF = cutoff


def process_member(filename):
    member = _BULK.getinfo(filename)
    raw_bytes = _BULK.read(member)
    doc = json.loads(raw_bytes)
    cik = int(re.search(r'CIK(\d{10})\.json$', filename).group(1))
    if isinstance(doc, dict) and doc.get('cik') is not None and int(doc['cik']) != cik:
        raise ValueError(f'CIK mismatch for {filename}')
    usable = isinstance(doc, dict) and doc.get('cik') is not None
    selection = (select_facts(doc, _CUTOFF) if usable else
                 {'taxonomy': '', 'context': {}, 'facts': {},
                  'selection_error': 'SEC source member lacks a CIK record'})
    if not isinstance(doc, dict):
        doc = {}
    selected = selection['context']
    result = evaluate(selection)
    accn = selected.get('accn', '')
    pairs = sorted(set(_TICKERS.get(cik, [])))
    api = f'https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json'
    index = (f'https://www.sec.gov/Archives/edgar/data/{cik}/{accn.replace("-", "")}/{accn}-index.htm'
             if accn else '')
    row = {
        'cik': f'{cik:010d}', 'entity_name': doc.get('entityName', ''),
        'tickers': '|'.join(x[0] for x in pairs if x[0]),
        'exchanges': '|'.join(sorted(set(x[1] for x in pairs if x[1]))),
        **result, 'taxonomy': selection['taxonomy'], 'fiscal_end': selected.get('end', ''),
        'filed': selected.get('filed', ''), 'form': selected.get('form', ''),
        'accession': accn, 'currency': selected.get('unit', ''),
        'source_member_sha256': sha(raw_bytes), 'source_member': filename,
        'source_api': api, 'filing_index': index,
    }
    evidence = {'cik': f'{cik:010d}', 'entity_name': row['entity_name'],
                'source_member': filename, 'source_member_sha256': row['source_member_sha256'],
                'source_api': api, 'filing_index': index, **selection}
    return row, evidence


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--bulk', type=Path, default=ROOT / 'companyfacts.zip')
    parser.add_argument('--tickers', type=Path, default=ROOT / 'company_tickers_exchange.json')
    parser.add_argument('--out', type=Path, default=ROOT / 'results')
    parser.add_argument('--cutoff', default='2026-12-28')
    parser.add_argument('--limit', type=int, default=0, help='Test only, zero processes all members')
    parser.add_argument('--workers', type=int, default=4)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    tickers_raw = args.tickers.read_bytes()
    tickers = collections.defaultdict(list)
    for cik, name, ticker, exchange in json.loads(tickers_raw)['data']:
        tickers[int(cik)].append((ticker or '', exchange or ''))
    statuses = collections.Counter()
    forms = collections.Counter()
    taxonomies = collections.Counter()
    count = 0
    seen = set()
    with ZipFile(args.bulk) as bulk:
        members = sorted(x.filename for x in bulk.infolist()
                         if re.search(r'(?:^|/)CIK\d{10}\.json$', x.filename))
    if args.limit:
        members = members[:args.limit]
    if len(members) != len(set(members)):
        raise ValueError('Duplicate source member names')
    with ProcessPoolExecutor(max_workers=max(1, args.workers), initializer=init_worker,
                             initargs=(str(args.bulk), dict(tickers), args.cutoff)) as pool, \
         (args.out / 'sec-filer-validation.csv').open('w', encoding='utf-8', newline='') as csvfile, \
         gzip.open(args.out / 'source-facts.jsonl.gz', 'wt', encoding='utf-8') as evidence:
        writer = csv.DictWriter(csvfile, fieldnames=FIELDS)
        writer.writeheader()
        for row, raw_evidence in pool.map(process_member, members, chunksize=16):
            if row['cik'] in seen:
                raise ValueError(f"Duplicate CIK {row['cik']}")
            seen.add(row['cik'])
            count += 1
            row['row'] = count
            writer.writerow(row)
            evidence.write(json.dumps(raw_evidence, ensure_ascii=False, separators=(',', ':')) + '\n')
            statuses[row['status']] += 1
            forms[row['form'] or 'NONE'] += 1
            taxonomies[row['taxonomy'] or 'NONE'] += 1
            if count % 1000 == 0:
                print('processed', count, 'status', dict(statuses), flush=True)
    summary = {
        'scope': 'SEC filing entities by unique CIK, not globally deduplicated companies',
        'cutoff_filed_and_period': args.cutoff, 'processed_ciks': count,
        'status_counts': dict(statuses), 'forms': dict(forms), 'taxonomies': dict(taxonomies),
        'ticker_source_sha256': sha(tickers_raw),
        'metric': 'Assets minus Liabilities compared with reported equity and explicit noncontrolling interest when needed',
        'limits': [
            'Arithmetic reconciliation of SEC aggregated standard XBRL facts only.',
            'A match does not establish market value, an independent financial audit, or an SRBMPR trading result.',
            'Missing or conflicting facts require access to the underlying filing.',
            'The SEC ticker file is a separate snapshot and may include multiple securities per CIK.',
            'The evidence file preserves selected original fact objects, not the complete SEC source JSON.',
        ],
    }
    (args.out / 'summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('COMPLETE', json.dumps(summary['status_counts']), 'total', count, flush=True)


if __name__ == '__main__':
    main()
