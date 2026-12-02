from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path
import re
import json
import hashlib
from ipaddress import ip_address

BASE = Path(__file__).resolve().parent
LOG_FILE = BASE / "data" / "auth.log"
REPORT_FILE = BASE / "reports" / "findings.json"

WINDOW = timedelta(minutes=5)

PATTERN = re.compile(
    r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
    r"(SUCCESS|FAILED) user=(\S+) ip=(\S+)"
)


def analyze_logs(lines):
    events = []
    alerts = []
    failures = defaultdict(list)
    ip_failures = defaultdict(list)
    emitted = set()
    skipped = 0

    for index, line in enumerate(lines):
        if index >= 10000 or len(line) > 8192:
            raise ValueError("Synthetic log input limit exceeded")
        match = PATTERN.fullmatch(line.strip())

        if not match:
            skipped += 1
            continue

        timestamp, status, user, ip = match.groups()

        try:
            time = datetime.fromisoformat(timestamp)
            ip = str(ip_address(ip))
        except ValueError:
            skipped += 1
            continue

        events.append((time, status, user, ip))

    events.sort()

    def alert(rule, severity, time, user, ip, detail):
        alerts.append({
            "rule": rule,
            "severity": severity,
            "timestamp": time.isoformat(),
            "user": user,
            "ip": ip,
            "detail": detail
        })

    for time, status, user, ip in events:
        key = (user, ip)

        failures[key] = [
            t for t in failures[key]
            if time - t <= WINDOW
        ]

        ip_failures[ip] = [
            (t, u) for t, u in ip_failures[ip]
            if time - t <= WINDOW
        ]

        if len(failures[key]) < 5:
            emitted.discard(("TL-001", key))
        if len({u for _, u in ip_failures[ip]}) < 4:
            emitted.discard(("TL-003", ip))

        if status == "FAILED":
            failures[key].append(time)
            ip_failures[ip].append((time, user))

            if len(failures[key]) >= 5:
                marker = ("TL-001", key)

                if marker not in emitted:
                    alert(
                        "TL-001", "HIGH", time, user, ip,
                        "Repeated authentication failures"
                    )
                    emitted.add(marker)

            users = {
                u for _, u in ip_failures[ip]
            }

            if len(users) >= 4:
                marker = ("TL-003", ip)

                if marker not in emitted:
                    alert(
                        "TL-003", "MEDIUM", time, user, ip,
                        "Multiple accounts targeted: "
                        + ", ".join(sorted(users))
                    )
                    emitted.add(marker)

        elif status == "SUCCESS":
            if len(failures[key]) >= 5:
                alert(
                    "TL-002", "HIGH", time, user, ip,
                    "Successful login after repeated failures"
                )

            failures[key].clear()
            emitted.discard(("TL-001", key))

            if time.hour < 7 or time.hour >= 19:
                alert(
                    "TL-004", "MEDIUM", time, user, ip,
                    "Successful login outside business hours"
                )

    return {
        "events_processed": len(events),
        "lines_skipped": skipped,
        "total_alerts": len(alerts),
        "alerts": alerts
    }


def main():
    with LOG_FILE.open('rb') as stream:
        raw = stream.read(2_000_001)
    if len(raw) > 2_000_000:
        raise ValueError("Synthetic log input limit exceeded")
    report = analyze_logs(raw.decode("utf-8").splitlines())
    report["evidence"] = {"source": "data/auth.log", "sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw), "timestamp_basis": "synthetic local wall time; timezone unspecified"}

    REPORT_FILE.parent.mkdir(
        parents=True, exist_ok=True
    )

    REPORT_FILE.write_text(
        json.dumps(report, indent=2),
        encoding="utf-8"
    )

    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()

