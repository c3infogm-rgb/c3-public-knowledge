#!/usr/bin/env python3
"""Local R3 integrity check. No network, no source execution, no signature validation."""
from pathlib import Path, PurePosixPath
import hashlib,json,sys,collections,re
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(b):return hashlib.sha1(("blob "+str(len(b))+"\0").encode()+b).hexdigest()
def need(x,m):
    if not x:raise ValueError(m)
def verify(root):
    root=Path(root).resolve()
    m=json.loads((root/"snapshot-manifest.json").read_bytes())
    need(m["format"]=="c3-public-knowledge-snapshot-0.1-r3","manifest format")
    expected={}
    for e in m["files"]:
        s=e["path"];p=PurePosixPath(s)
        need(not p.is_absolute() and ".." not in p.parts and "\\" not in s and s not in expected and s not in {"snapshot-manifest.json","."} and not s.startswith(".git/"),"unsafe/duplicate path")
        expected[s]=e
    actual=set()
    for p in root.rglob("*"):
        rel=p.relative_to(root).as_posix()
        if rel==".git" or rel.startswith(".git/"):continue
        need(not p.is_symlink(),"symlink not allowed")
        if p.is_file() and rel!="snapshot-manifest.json":actual.add(rel)
    need(actual==set(expected),"inventory mismatch")
    for s,e in expected.items():
        f=root/s;need(f.resolve().is_relative_to(root),"path escape")
        b=f.read_bytes();need(len(b)==e["bytes"] and sha(b)==e["sha256"],"byte mismatch: "+s)
    src=json.loads((root/"registry/source-manifest.json").read_bytes())
    refs=src["sources"]
    ids=set()
    for s in refs:
        need(s["id"] not in ids,"duplicate source ID");ids.add(s["id"])
        need(s["mode"]=="REFERENCE_ONLY" and s["rights_status"]=="REDISTRIBUTION_UNCONFIRMED" and s["source_bytes_included"] is False,"reference boundary")
        need(s["path"] in expected and expected[s["path"]]["sha256"]==s["reference_sha256"],"reference binding")
        need(re.fullmatch(r"[a-f0-9]{64}",s["source_sha256"]) is not None,"source hash format")
        need(s["source_sha256"]!=s["reference_sha256"],"reference represented as original")
        text=(root/s["path"]).read_text(encoding="utf-8")
        need(s["url"] in text and s["source_sha256"] in text and "REFERENCE_ONLY" in text,"reference note incomplete")
    need(not any(n.startswith("evidence/public-site/") for n in actual),"raw website evidence prohibited")
    g=json.loads((root/"registry/github-sources.json").read_bytes())
    mit={x["path"]:x for x in g["mit_files"]}
    need(len(mit)==13 and set(mit)=={n for n in actual if n.startswith("reference-implementations/verified-web-starter-kit/")},"MIT inventory mismatch")
    for n,x in mit.items():
        b=(root/n).read_bytes();need(sha(b)==x["sha256"] and blob(b)==x["git_blob_sha1"],"MIT source mismatch")
    rec=json.loads((root/"research/logos-public-ledger-recount.json").read_bytes())
    need(rec["source_ledgers_included"] is False and rec["check_class"]=="prior_fixed_public_ledger_arithmetic" and rec["formal_verification"]=="HOLD","evidence scope")
    need(rec["attempts"]==rec["distinct_attempt_ids"]==sum(rec["verdicts"].values()) and sum(t["attempts"] for t in rec["trials"])==rec["attempts"],"aggregate inconsistency")
    need(sum(t["test_token_records"] for t in rec["trials"])==rec["test_token_records"] and sum(t["non_pass_test_token_records"] for t in rec["trials"])==rec["non_pass_test_token_records"],"aggregate token mismatch")
    for lang in ("ja","en"):
        f=root/("llms-full-"+lang+".txt");text=f.read_text(encoding="utf-8")
        want=[s["id"] for s in refs if s["source_kind"]=="derived_visible_text" and s["locale"]==lang]
        seen=re.findall(r"^## SOURCE (WEB-\d+)$",text,re.M)
        need(seen==want,"language corpus inventory mismatch")
    text=(root/"llms-full.txt").read_text(encoding="utf-8")
    for s in refs:need(text.count("## SOURCE "+s["id"]+"\n")==1,"combined corpus inventory mismatch")
    return {"integrity":"PASS","manifest_files":len(expected),"reference_records":len(refs),"mit_files":len(mit),"claim":"reference snapshot byte integrity, reference boundaries, and aggregate consistency only; no authenticity, original ledger reexecution, legal rights, or certification"}
if __name__=="__main__":
    try:print(json.dumps(verify(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent),ensure_ascii=True))
    except Exception as e:print("HOLD:",e);sys.exit(1)
