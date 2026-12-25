#!/usr/bin/env python3
"""Independent read-only nine-asset Binance Spot replay fixture verifier.
Receipts must be separately approved; this script does not fetch sources.
"""
import base64,csv,hashlib,io,json,sys,zipfile
from datetime import datetime,timezone,timedelta
from decimal import Decimal
from pathlib import Path

ASSETS=["BTCUSDT","ETHUSDT","SOLUSDT","XRPUSDT","BNBUSDT","ADAUSDT","DOGEUSDT","AVAXUSDT","LINKUSDT"]
def require(cond,why):
    if not cond: raise ValueError(why)
def sha(b):return hashlib.sha256(b).hexdigest()
def file_sha(path):
    with open(path,"rb") as stream:return hashlib.file_digest(stream,"sha256").hexdigest()
root=Path(sys.argv[1]).resolve()
manifest_bytes=sys.stdin.buffer.read() if sys.argv[2]=='-' else Path(sys.argv[2]).resolve().read_bytes()
expected_manifest=sys.argv[3]
require(sha(manifest_bytes)==expected_manifest,"manifest differs from separately reviewed pin")
manifest=json.loads(manifest_bytes)
require(manifest["schema"]=="srbmpr-binance-replay-batch-v1","manifest schema")
require(sorted(a["symbol"] for a in manifest["assets"])==sorted(ASSETS),"exact nine-asset scope")
def path_inside(p):
    path=(root/p).resolve()
    require(path.is_relative_to(root),"path escape")
    return path
def source(asset,entry,typ):
    sym,date=asset["symbol"],asset["utcDay"]
    filename=f"{sym}-{typ}-{date}.zip"
    expected=f"https://data.binance.vision/data/spot/daily/{'klines/'+sym+'/'+typ if typ in ('1m','1s') else 'aggTrades/'+sym}/{filename}"
    require(entry["sourceUrl"]==expected,"source path mismatch")
    # Both source archive bytes and matching official .CHECKSUM are required.
    raw_path=path_inside(entry["path"])
    checksum=path_inside(entry["checksumPath"]).read_text().strip().split()
    require(len(checksum)==2 and Path(checksum[1].lstrip("*")).name==filename,"checksum file scope")
    require(file_sha(raw_path)==entry["sha256"]==checksum[0],"source hash mismatch")
    z=zipfile.ZipFile(raw_path)
    require(z.namelist()==[filename.replace(".zip",".csv")],"source archive member")
    return z,entry["sha256"]
def add(g,t,p,q,n):
    if t not in g:g[t]=[p,p,p,p,q,n]
    else:
        a=g[t];a[1]=max(a[1],p);a[2]=min(a[2],p);a[3]=p;a[4]+=q;a[5]+=n
results=[]
for asset in manifest["assets"]:
    try:
        sym=asset["symbol"]; day=asset["utcDay"]
        require(day=="2026-12-24","approved UTC day scope")
        if asset.get("status")=="MISSING":
            results.append({"symbol":sym,"status":"MISSING_SOURCE","reason":asset["reason"]});continue
        outer=path_inside(asset["outerZip"]["path"])
        outersha=file_sha(outer)
        require(outersha==asset["outerZip"]["sha256"],"outer archive checksum")
        with zipfile.ZipFile(outer) as package:
            require(package.testzip() is None,"outer archive CRC")
            for kind in ["minuteZip","aggregateZip"]+(["secondZip"] if asset.get("secondZip") else []):
                item=asset[kind]
                for field in ["path","checksumPath"]:
                    filename=Path(item[field]).name
                    with package.open(filename) as embedded:
                        require(hashlib.file_digest(embedded,"sha256").hexdigest()==file_sha(path_inside(item[field])),"outer member mismatch")
        require(asset["category"]=="spot" and asset["venue"]=="Binance Spot" and asset["timestampUnit"]=="us","market scope")
        startdt=datetime.strptime(day,"%Y-%m-%d").replace(tzinfo=timezone.utc)
        enddt=startdt+timedelta(days=1)
        require(enddt<=datetime.now(timezone.utc),"closed day required")
        start=int(startdt.timestamp())*1000000; end=start+86400000000
        zg,aggsha=source(asset,asset["aggregateZip"],"aggTrades")
        group={};seconds={};count=0;previous=None;first=None;last=None
        with zg,io.TextIOWrapper(zg.open(zg.namelist()[0])) as f:
            for r in csv.reader(f):
                require(len(r)>=7,"aggTrades row schema")
                aid,t=int(r[0]),int(r[5]);p,q=Decimal(r[1]),Decimal(r[2]);n=int(r[4])-int(r[3])+1
                require(start<=t<end and p>0 and q>0 and n>0,"trade bounds")
                require(previous is None or (aid==previous[0]+1 and t>=previous[1]),"aggregate ID gap or chronology")
                previous=(aid,t); count+=1;first=first or previous;last=previous
                add(group,t//60000000*60000000,p,q,n)
                if asset.get("secondZip"):add(seconds,t//1000000*1000000,p,q,n)
        z,minutesha=source(asset,asset["minuteZip"],"1m")
        with z:
            raw=z.read(z.namelist()[0])
        rows=list(csv.reader(io.StringIO(raw.decode())))
        require(len(rows)==1440,"minute row count")
        active=0;empty=[]
        for i,r in enumerate(rows):
            require(len(r)==12,"minute schema")
            t=int(r[0]);require(t==start+i*60000000 and int(r[6])==t+59999999,"minute grid/close")
            o,h,l,c,v=map(Decimal,r[1:6]);n=int(r[8])
            require(0<l<=min(o,c)<=max(o,c)<=h and v>=0 and n>=0,"OHLCV")
            if n:
                require(group.get(t)==[o,h,l,c,v,n],"minute trades reconciliation")
                active+=1
            else:
                require(t not in group and v==0,"zero-trade inconsistency")
                empty.append(t)
        require(active==len(group),"unmatched active minute")
        second_evidence={"status":"NOT_AVAILABLE"}
        if asset.get("secondZip"):
            zs,secsha=source(asset,asset["secondZip"],"1s")
            active_s=empty_s=0;i=-1
            with zs,io.TextIOWrapper(zs.open(zs.namelist()[0])) as f:
                for i,r in enumerate(csv.reader(f)):
                    require(len(r)==12,"second schema")
                    t=int(r[0]);require(t==start+i*1000000 and int(r[6])==t+999999,"second grid/close")
                    o,h,l,c,v=map(Decimal,r[1:6]);n=int(r[8])
                    require(0<l<=min(o,c)<=max(o,c)<=h and v>=0 and n>=0,"second OHLCV")
                    if n:
                        require(seconds.get(t)==[o,h,l,c,v,n],"second OHLCV/count reconciliation")
                        active_s+=1
                    else:
                        require(t not in seconds and v==0,"empty second mismatch")
                        empty_s+=1
            require(i+1==86400 and active_s==len(seconds),"second coverage")
            second_evidence={"status":"VERIFIED_ACTIVE_SECONDS_ONLY","sourceRows":i+1,
                "activeOHLCVTradeCountMatches":active_s,"emptyNoTradeSeconds":empty_s,"secondZipSha256":secsha,
                "note":"Provider no-trade rows retained as source witnesses, not generated prices or executed trades."}
        # Do not create/forward-fill no-trade prices. A complete 1m replay with
        # no-trade bars is withheld, even if the provider publishes such candles.
        r={"symbol":sym,"utcDay":day,"aggregateTrades":count,"verifiedActiveMinutes":active,
           "sourceMinuteRows":len(rows),"emptyMinuteCount":len(empty),"noTradeMinuteOpenUs":empty,"secondEvidence":second_evidence,"aggregateZipSha256":aggsha,
           "minuteZipSha256":minutesha,"firstAggregate":first,"lastAggregate":last}
        if empty:
            results.append({"status":"BLOCKED_NO_TRADE_MINUTES","evidence":r});continue
        receipt={"symbol":sym,"venue":"Binance Spot","category":"spot","timeframe":"1m","timestampUnit":"us",
           "startUtc":startdt.isoformat(timespec="milliseconds").replace("+00:00","Z"),
           "endUtcExclusive":enddt.isoformat(timespec="milliseconds").replace("+00:00","Z"),
           "csvSha256":sha(raw),"sourceZipSha256":minutesha,
           "sourceArchiveSha256":outersha,"records":1440}
        results.append({"status":"VERIFIED_DAY","receipt":receipt,"csvBase64":base64.b64encode(raw).decode(),"evidence":r})
    except (ValueError,OSError,KeyError,ArithmeticError,zipfile.BadZipFile) as exc:
        results.append({"symbol":asset.get("symbol"),"status":"BLOCKED_INVALID_SOURCE","reason":str(exc)})
print(json.dumps({"manifestSha256":expected_manifest,"assets":results}))
