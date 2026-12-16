#!/usr/bin/env python3
"""Validate simulation registry integrity; optional public URL checks."""
import argparse, json, re
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import Request, urlopen
ROOT = Path(__file__).resolve().parents[1]
DOMAINS = set("hr cx finance procurement supplychain bizx leadership".split())
ARCHITECTURE = set("enterprise business data application technology ai security uiux infrastructure integration domain industry".split())
FORMATS = {"bpmn", "process-optimization", "process-control", "scenario", "product-simulation", "roleplay", "other"}
def validate(check_links=False):
    data=json.loads((ROOT/"registry/simulations.json").read_text())
    lab_ids={x["id"] for x in json.loads((ROOT/"registry/labs.json").read_text())["labs"]}
    assert data["schema_version"]=="1.0.0"
    assert data["registry_id"]=="successlabs-simulation-library"
    ids=set(); urls=set()
    required=set("id lab_id title description format domains architecture sector capability level platform case_study url source qa_status reviewed_on social_image".split())
    for r in data["simulations"]:
        assert required <= r.keys(), (r.get("id"), required-r.keys())
        assert r["lab_id"] in lab_ids and r["id"].startswith(r["lab_id"]+"-")
        assert re.fullmatch(r"SL\d{2}-[A-Z0-9-]+",r["id"]) and r["id"] not in ids
        ids.add(r["id"])
        assert all(isinstance(r[k],str) and r[k].strip() for k in ["title","description","sector","platform"])
        assert r["format"] in FORMATS
        assert r["domains"] and set(r["domains"]) <= DOMAINS
        assert r["architecture"] and set(r["architecture"]) <= ARCHITECTURE
        assert r["qa_status"] in {"link-checked","qa-validated"}
        assert re.fullmatch(r"\d{4}-\d{2}-\d{2}",r["reviewed_on"])
        for k in ["capability","level","case_study","social_image"]:
            assert r[k] is None or isinstance(r[k],str)
        for u in [r["url"],r["social_image"]]:
            if u is None: continue
            parsed=urlparse(u)
            assert parsed.scheme=="https" and parsed.netloc and not parsed.username and not parsed.password
            if check_links:
                with urlopen(Request(u,headers={"User-Agent":"SuccessLabs registry validator"}),timeout=20) as response:
                    assert response.status==200,(r["id"],u,response.status)
        assert r["url"] not in urls; urls.add(r["url"])
        assert re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+",r["source"]["repository"])
        assert re.fullmatch(r"[0-9a-f]{40}",r["source"]["blob_sha"])
        assert r["source"]["path"] and not r["source"]["path"].startswith("/")
    print(f"PASS simulation registry: {len(ids)} unique assets, {len(urls)} unique launch URLs")
if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--check-links",action="store_true",help="Check published destinations and available social images")
    validate(parser.parse_args().check_links)
