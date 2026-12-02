"""Offline triage of synthetic network flows."""
import csv
import hashlib
import io
import ipaddress
import json
from collections import defaultdict
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parent
FIELDS = ["timestamp","src_ip","dst_ip","dst_port","protocol","bytes_out","action"]

def analyze(raw):
    if len(raw) > 1_000_000:
        raise ValueError("Synthetic flow input limit exceeded")
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8")), strict=True)
    if reader.fieldnames != FIELDS:
        raise ValueError("Unexpected CSV schema")
    groups = defaultdict(list)
    alerts = []
    count = 0
    for row in reader:
        if None in row or any(v is None for v in row.values()):
            raise ValueError("Malformed row")
        t = datetime.fromisoformat(row["timestamp"].replace("Z","+00:00"))
        if t.tzinfo is None:
            raise ValueError("Timezone required")
        src = str(ipaddress.ip_address(row["src_ip"]))
        dst = str(ipaddress.ip_address(row["dst_ip"]))
        port, size = int(row["dst_port"]), int(row["bytes_out"])
        if not 1 <= port <= 65535 or size < 0 or row["action"] not in ("allow","deny") or row["protocol"] not in ("TCP","UDP"):
            raise ValueError("Invalid flow values")
        count += 1
        if count > 2000:
            raise ValueError("Synthetic flow count limit exceeded")
        groups[src,dst].append((t,port,row["action"]))
        if size >= 10_000_000 and row["action"] == "allow":
            alerts.append({"rule":"TL-N002","src":src,"dst":dst,"row":count,"bytes":size})
    for (src,dst), events in sorted(groups.items()):
        events.sort()
        for rule in ("TL-N001","TL-N003"):
            for i,(start,_,_) in enumerate(events):
                window = [e for e in events[i:] if (e[0]-start).total_seconds() <= 60]
                metric = len({e[1] for e in window}) if rule == "TL-N001" else sum(e[2]=="deny" for e in window)
                if metric >= 5:
                    alerts.append({"rule":rule,"src":src,"dst":dst,"window_start":start.isoformat(),"count":metric})
                    break
    return {"sha256":hashlib.sha256(raw).hexdigest(),"bytes":len(raw),"flows":count,"alerts":alerts}

def main():
    with (BASE/"data/flows.csv").open('rb') as stream:
        report = analyze(stream.read(1_000_001))
    target = BASE/"reports/findings.json"
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps(report,indent=2),encoding="utf-8")
    print(json.dumps(report,indent=2))

if __name__ == "__main__":
    main()
