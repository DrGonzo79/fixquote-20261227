from __future__ import annotations
import json, math
from pathlib import Path
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
app=FastAPI(title="FixQuote repair pricing API",version="0.1.0")
DATA_PATH=Path(__file__).resolve().parents[1]/"data"/"demo.json"
class QuoteRequest(BaseModel):
    lines:int=Field(ge=100,le=1_000_000)
    auth:bool
    public_data:bool
    secrets:bool
    dependencies:bool
class Quote(BaseModel):
    score:int; grade:str; fix_dollars:int; fix_tokens:int; blockers:int; findings:list[str]; simulated:bool=True
def price_audit(req:QuoteRequest)->Quote:
    findings=[]; penalties=[]; minutes=0; tokens=0; blockers=0
    rules=[(not req.auth,"Authorization policy not verified",28,90,18000,True),(req.public_data,"Public data policy is overly broad",17,55,9500,False),(req.secrets,"Client bundle may expose a secret",28,35,6000,True),(not req.dependencies,"Dependency review is missing",9,25,4000,False)]
    for matched,label,points,mins,toks,blocker in rules:
        if matched: findings.append(label);penalties.append(points);minutes+=mins;tokens+=toks;blockers+=int(blocker)
    score=max(0,100-sum(penalties)); grade="A" if score>=90 else "B" if score>=75 else "C" if score>=55 else "D"
    complexity=max(1,math.log10(req.lines/100)); dollars=round((minutes/60*145*complexity)/25)*25
    return Quote(score=score,grade=grade,fix_dollars=dollars,fix_tokens=tokens,blockers=blockers,findings=findings)
@app.get("/health")
def health()->dict[str,str]: return {"status":"ok"}
@app.get("/demo")
def demo_fixture()->dict:
    if not DATA_PATH.exists(): raise HTTPException(status_code=503,detail="DEMO_FIXTURE_UNAVAILABLE")
    return json.loads(DATA_PATH.read_text())
@app.post("/quote",response_model=Quote)
def quote(req:QuoteRequest)->Quote: return price_audit(req)
