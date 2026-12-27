export type Finding = {id:string; title:string; category:string; severity:"critical"|"high"|"medium"|"low"; file:string; evidence:string; fixMinutes:number; tokenEstimate:number};
export type Audit = {score:number; grade:string; fixDollars:number; fixTokens:number; blockers:number; findings:Finding[]};
export type ScanInput = {auth:boolean; publicData:boolean; secrets:boolean; dependencies:boolean; lines:number};

export function priceAudit(input: ScanInput): Audit {
  if (!Number.isFinite(input.lines) || input.lines < 100 || input.lines > 1000000) throw new Error("LINES_OUT_OF_RANGE");
  const findings: Finding[] = [];
  if (!input.auth) findings.push({id:"FQ-101",title:"Authorization policy not verified",category:"Access control",severity:"critical",file:"app/api/projects/[id]/route.ts",evidence:"Demo rule: a data route has no owner check.",fixMinutes:90,tokenEstimate:18000});
  if (input.publicData) findings.push({id:"FQ-116",title:"Public data policy is overly broad",category:"Row-level security",severity:"high",file:"supabase/policies.sql",evidence:"Demo rule: public read applies to every project row.",fixMinutes:55,tokenEstimate:9500});
  if (input.secrets) findings.push({id:"FQ-204",title:"Client bundle may expose a secret",category:"Secrets",severity:"critical",file:"lib/payments.ts",evidence:"Demo rule: a server credential is referenced by client code.",fixMinutes:35,tokenEstimate:6000});
  if (!input.dependencies) findings.push({id:"FQ-308",title:"Dependency review is missing",category:"Supply chain",severity:"medium",file:"package-lock.json",evidence:"Demo rule: no locked audit receipt is available.",fixMinutes:25,tokenEstimate:4000});
  const weights={critical:28,high:17,medium:9,low:3};
  const score=Math.max(0,100-findings.reduce((sum,f)=>sum+weights[f.severity],0));
  const minutes=findings.reduce((sum,f)=>sum+f.fixMinutes,0);
  const complexity=Math.max(1,Math.log10(input.lines/100));
  return {score,grade:score>=90?"A":score>=75?"B":score>=55?"C":"D",fixDollars:Math.round((minutes/60*145*complexity)/25)*25,fixTokens:findings.reduce((sum,f)=>sum+f.tokenEstimate,0),blockers:findings.filter(f=>f.severity==="critical").length,findings};
}
