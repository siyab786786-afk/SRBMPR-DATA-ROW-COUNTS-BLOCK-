import argparse
import itertools
import json
import sys
from datetime import datetime, timezone
from decimal import Decimal

MODEL = "adjacent-closed-bar-reference-v0.1"

def run(lines):
    prior = None
    for number, line in enumerate(lines, 1):
        row = json.loads(line, parse_float=Decimal)
        if not isinstance(row["timestamp"], str):
            raise ValueError("timestamp must be text")
        stamp = datetime.fromisoformat(row["timestamp"].replace("Z", "+00:00"))
        if stamp.utcoffset() is None or int(stamp.utcoffset().total_seconds()) != 0:
            raise ValueError("expected UTC timestamp")
        o,h,l,c = (Decimal(str(row[k])) for k in ("open","high","low","close"))
        if not all(x.is_finite() for x in (o,h,l,c)) or not l <= min(o,c) <= max(o,c) <= h:
            raise ValueError("invalid OHLC")
        key = row["id"]
        if not isinstance(key,str) or not key:
            raise ValueError("missing ID")
        state = None
        if prior:
            pstamp, ph, pl, previous_id = prior
            if stamp <= pstamp:
                raise ValueError("out-of-order or duplicate timestamp")
            hs = "HH" if h>ph else "LH" if h<ph else "EH"
            ls = "HL" if l>pl else "LL" if l<pl else "EL"
            state = hs + "/" + ls
        yield {"engine":MODEL,"source_id":key,"row":number,
               "timestamp":stamp.astimezone(timezone.utc).isoformat(),
               "structural_state":state,"status":"TAGGED" if state else "WARMUP",
               "witness_ids":[previous_id,key] if prior else [key]}
        prior = (stamp,h,l,key)

def main():
    p=argparse.ArgumentParser(description="SRBMPR reference replay; not the native engine")
    p.add_argument("file",nargs="?",default="-")
    p.add_argument("--limit",type=int)
    args=p.parse_args()
    if args.limit is not None and args.limit < 1:
        p.error("--limit must be positive")
    stream = sys.stdin if args.file=="-" else open(args.file,encoding="utf-8")
    try:
        for obj in run(itertools.islice(stream,args.limit)):
            print(json.dumps(obj,separators=(",",":"),sort_keys=True),flush=True)
    except (ValueError,KeyError,TypeError,ArithmeticError) as exc:
        print(f"REJECTED: {exc}",file=sys.stderr)
        return 2
    finally:
        if stream is not sys.stdin:
            stream.close()
    return 0

if __name__=="__main__":
    raise SystemExit(main())

