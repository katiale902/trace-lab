"""Offline exact-match correlation of synthetic indicators."""
import hashlib
import ipaddress
import json
import re
from datetime import date
from pathlib import Path

BASE = Path(__file__).resolve().parent

def normalize(kind, value):
    if not isinstance(value, str):
        raise ValueError("Expected string indicator")
    if kind == "ip":
        return str(ipaddress.ip_address(value))
    if kind == "sha256" and re.fullmatch(r"[0-9a-fA-F]{64}", value):
        return value.lower()
    if kind == "domain":
        value = value.lower().removesuffix(".")
        if len(value) <= 253 and all(re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", p) for p in value.split(".")):
            return value
    raise ValueError("Invalid indicator")

def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON key")
        result[key] = value
    return result

def validate_record(item, fields):
    if not isinstance(item, dict) or set(item) != set(fields):
        raise ValueError("Invalid record schema")
    for field in set(fields) - {'confidence'}:
        if not isinstance(item[field], str) or not item[field].strip():
            raise ValueError("Invalid record field")

def correlate(indicator_raw, observation_raw, as_of):
    if max(len(indicator_raw), len(observation_raw)) > 1_000_000:
        raise ValueError("Synthetic intelligence input limit exceeded")
    indicators, observations = json.loads(indicator_raw, object_pairs_hook=unique_object), json.loads(observation_raw, object_pairs_hook=unique_object)
    if not isinstance(indicators,list) or not isinstance(observations,list):
        raise ValueError("Expected arrays")
    if max(len(indicators), len(observations)) > 1000:
        raise ValueError("Synthetic record limit exceeded")
    index = {}
    ids = set()
    for item in indicators:
        validate_record(item, ('id','type','value','source','confidence','expires'))
        key = (item["type"], normalize(item["type"], item["value"]))
        confidence = item["confidence"]
        if type(confidence) is not int or not 0 <= confidence <= 100 or not item["source"] or item["id"] in ids:
            raise ValueError("Invalid indicator metadata")
        ids.add(item["id"])
        expiry = date.fromisoformat(item["expires"])
        index.setdefault(key, []).append((item,expiry))
    results = []
    ids = set()
    for obs in observations:
        validate_record(obs, ('id','type','value'))
        if obs["id"] in ids:
            raise ValueError("Duplicate observation ID")
        ids.add(obs["id"])
        key = (obs["type"], normalize(obs["type"],obs["value"]))
        matches = [{"indicator_id":i["id"],"source":i["source"],"confidence":i["confidence"],"expires":i["expires"],"status":"expired" if expiry < as_of else "current"} for i,expiry in index.get(key,[])]
        status = "current" if any(m["status"]=="current" for m in matches) else "expired" if matches else "unmatched"
        results.append({"observation_id":obs["id"],"status":status,"matches":matches})
    return {"as_of":as_of.isoformat(),"indicator_sha256":hashlib.sha256(indicator_raw).hexdigest(),"observation_sha256":hashlib.sha256(observation_raw).hexdigest(),"results":results}

def main():
    with (BASE/"data/indicators.json").open('rb') as indicators, (BASE/"data/observations.json").open('rb') as observations:
        report = correlate(indicators.read(1_000_001), observations.read(1_000_001), date(2026,12,2))
    target = BASE/"reports/findings.json"
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps(report,indent=2),encoding="utf-8")
    print(json.dumps(report,indent=2))

if __name__ == "__main__":
    main()
