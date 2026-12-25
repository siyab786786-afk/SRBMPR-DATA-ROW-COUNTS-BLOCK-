import { ReplayEngine, type ReplayCandle } from './ReplayEngine';

export interface HistoricalReceipt {
  symbol: string;
  venue: 'Binance Spot';
  category: 'spot';
  timeframe: '1m';
  timestampUnit: 'us';
  startUtc: string;
  endUtcExclusive: string;
  csvSha256: string;
  sourceZipSha256: string;
  sourceArchiveSha256: string;
  records: number;
}

// These values must be supplied from an independently reviewed receipt, not
// accepted from the file being imported. Source archive ZIP witness is checked
// offline by verify_binance_replay_fixture.py. This boundary checks the CSV bytes.
export async function openVerifiedHistoricalReplay(
  bytes: Uint8Array,
  receipt: HistoricalReceipt,
  approvedReceipt: HistoricalReceipt,
) {
  for (const k of ['symbol','venue','category','timeframe','timestampUnit','startUtc','endUtcExclusive','csvSha256','sourceZipSha256','sourceArchiveSha256','records'] as const) {
    if (receipt[k] !== approvedReceipt[k]) throw Error('INDEPENDENT_RECEIPT_MISMATCH');
  }
  if (receipt.venue !== 'Binance Spot' || receipt.category !== 'spot' ||
      receipt.timeframe !== '1m' || receipt.timestampUnit !== 'us' ||
      !/^[A-Z0-9]{3,30}$/.test(receipt.symbol)) throw Error('UNSUPPORTED_SCOPE');
  const shaPattern = /^[0-9a-f]{64}$/;
  if (![receipt.csvSha256, receipt.sourceZipSha256, receipt.sourceArchiveSha256, approvedReceipt.csvSha256]
      .every(x => shaPattern.test(x))) throw Error('INVALID_SHA256_PIN');
  const digest = Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', Uint8Array.from(bytes))),
      x => x.toString(16).padStart(2,'0')).join('');
  if (digest !== receipt.csvSha256 || digest !== approvedReceipt.csvSha256) throw Error('CSV_HASH_MISMATCH');
  function parseUtc(s: string) {
    if (!/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.000Z$/.test(s)) throw Error('UTC_REQUIRED');
    const n=Date.parse(s);
    if (!Number.isSafeInteger(n) || new Date(n).toISOString()!==s || n%60_000!==0) throw Error('UTC_GRID');
    return n;
  }
  const start=parseUtc(receipt.startUtc), end=parseUtc(receipt.endUtcExclusive);
  if (end<=start || !Number.isSafeInteger((end-start)/60_000) ||
      receipt.records!==(end-start)/60_000 || end>Date.now()) throw Error('CLOSED_WINDOW_REQUIRED');
  const lines=new TextDecoder('utf-8',{fatal:true}).decode(bytes).split(/\r?\n/);
  if (lines.at(-1)==='') lines.pop();
  if (lines.length!==receipt.records) throw Error('ROW_COUNT_MISMATCH');
  function decimal(s: string) {
    if (!/^\d+(?:\.\d+)?$/.test(s)) throw Error('INVALID_DECIMAL');
    const x=Number(s);
    if (!Number.isFinite(x)) throw Error('INVALID_DECIMAL');
    return x;
  }
  function int(s: string) {
    if (!/^\d+$/.test(s)) throw Error('INVALID_INTEGER');
    const x=Number(s);
    if (!Number.isSafeInteger(x)) throw Error('UNSAFE_INTEGER');
    return x;
  }
  const candles: ReplayCandle[]=[];
  for (let i=0;i<lines.length;i++){
    const r=lines[i].split(',');
    if(r.length!==12) throw Error('BINANCE_12_FIELD_SCHEMA');
    const t=int(r[0]), closeUs=int(r[6]), expected=(start+i*60_000)*1000;
    // Source microseconds are exact safe integers for the supported date range.
    if(t!==expected || closeUs!==t+60_000_000-1) throw Error('DUPLICATE_GAP_OR_WRONG_TIMESTAMP_UNIT');
    const [o,h,l,c,v]=r.slice(1,6).map(decimal);
    const quote=decimal(r[7]), count=int(r[8]), buy=decimal(r[9]), buyQuote=decimal(r[10]);
    int(r[11]);
    if(Math.min(o,h,l,c)<=0 || h<Math.max(o,c,l) || l>Math.min(o,c,h) ||
        buy>v || buyQuote>quote || (count===0 && (v!==0 || quote!==0))) throw Error('INVALID_OHLCV');
    // Original renderer uses number; raw decimals remain in the verified CSV.
    candles.push({timestamp:t/1000,open:o,high:h,low:l,close:c,volume:v,isConfirmed:true});
  }
  const engine=new ReplayEngine({symbol:receipt.symbol,timeframe:receipt.timeframe,defaultWarmup:1});
  engine.loadData(candles,receipt.symbol,receipt.timeframe,true);
  function state() {
    const s=engine.getState();
    // Original state labels the right endpoint LIVE_FRONTIER even for offline
    // files. Never expose that misleading label or getAllCandles/jumpToLive here.
    return {scope:'HISTORICAL_REPLAY_ONLY' as const, connection:'NOT_CONNECTED' as const,
      symbol:s.symbol,timeframe:s.timeframe,totalCandles:s.totalCandles,
      frontierIndex:s.frontierIndex,hiddenRemainingCount:s.hiddenRemainingCount,
      historicalEnd:s.hiddenRemainingCount===0,
      currentCandle:s.currentCandle?{...s.currentCandle}:null,
      revealedCandles:s.revealedCandles.map(x=>({...x}))};
  }
  return Object.freeze({
    evidence:Object.freeze({...receipt,verifiedCsvSha256:digest,sourceArchiveStatus:'EXTERNAL_RECEIPT_REQUIRED'}),
    getState:state,
    nextCandle:()=>{engine.nextCandle(); return state();},
    close:()=>engine.destroy(),
  });
}
