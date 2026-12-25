import assert from 'node:assert/strict';
import fs from 'node:fs';
import {stripTypeScriptTypes} from 'node:module';
const all=JSON.parse(fs.readFileSync(0,'utf8'));
const src=process.env.REPLAY_ORIGINAL_SOURCE_B64
  ?Buffer.from(process.env.REPLAY_ORIGINAL_SOURCE_B64,'base64').toString()
  :fs.readFileSync(new URL('../src/app/research/ReplayEngine.ts',import.meta.url),'utf8');
const adapter=process.env.REPLAY_ADAPTER_SOURCE_B64
  ?Buffer.from(process.env.REPLAY_ADAPTER_SOURCE_B64,'base64').toString()
  :fs.readFileSync(new URL('../src/app/research/VerifiedHistoricalReplay.ts',import.meta.url),'utf8');
const url=s=>'data:text/javascript;base64,'+Buffer.from(s).toString('base64');
const {openVerifiedHistoricalReplay}=await import(url(stripTypeScriptTypes(adapter,{mode:'strip'})
  .replace("'./ReplayEngine'",JSON.stringify(url(stripTypeScriptTypes(src,{mode:'strip'}))))));
const result=[];
for(const item of all.assets){
 if(item.status!=='VERIFIED_DAY'){result.push(item);continue;}
 const r=item.receipt,b=Buffer.from(item.csvBase64,'base64');
 const rows=b.toString().trim().split(/\r?\n/);
 const rp=await openVerifiedHistoricalReplay(b,r,r);
 const actual=k=>{
  const f=rows[k].split(',');const [o,h,l,c,v]=f.slice(1,6).map(Number);
  return {timestamp:Number(f[0])/1000,open:o,high:h,low:l,close:c,volume:v,isConfirmed:true};
 };
 let state=rp.getState();
 assert.equal(state.scope,'HISTORICAL_REPLAY_ONLY');assert.equal(state.connection,'NOT_CONNECTED');
 assert.equal(state.symbol,r.symbol);assert.equal(state.revealedCandles.length,1);
 assert.equal(state.hiddenRemainingCount,1439);assert.deepEqual(state.currentCandle,actual(0));
 for(let i=1;i<1440;i++){
   state=rp.nextCandle();assert.equal(state.frontierIndex,i);
   assert.equal(state.revealedCandles.length,i+1);assert.equal(state.hiddenRemainingCount,1439-i);
   assert.deepEqual(state.currentCandle,actual(i));
 }
 assert.equal(state.historicalEnd,true);assert.equal(rp.nextCandle().revealedCandles.length,1440);
 assert.equal('getAllCandles' in rp,false);assert.equal('jumpToLive' in rp,false);
 const first=actual(0),last=actual(1439);
 rp.close();assert.equal(rp.getState().revealedCandles.length,0);
 result.push({symbol:r.symbol,scope:'HISTORICAL_REPLAY_ONLY',status:'PASS',
   independentEvidence:item.evidence,sourceReceipt:r,realCandles:1440,
   sequentialSteps:1439,first,last,strategyEntries:0,actualOrders:0,profit:null});
}
const passed=result.filter(x=>x.status==='PASS');
console.log(JSON.stringify({manifestSha256:all.manifestSha256,assets:result,
  passedAssets:passed.length,realCandles:passed.reduce((n,x)=>n+x.realCandles,0),
  sequentialSteps:passed.reduce((n,x)=>n+x.sequentialSteps,0),
  status:passed.length===9?'PASS_NINE_OFFLINE_REPLAYS':'PARTIAL_OR_BLOCKED',actualOrders:0,profit:null},null,2));
