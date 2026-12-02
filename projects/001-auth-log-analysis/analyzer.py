from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path
import re
import json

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

    for line in lines:
        match = PATTERN.fullmatch(line.strip())

        if not match:
            skipped += 1
            continue

        timestamp, status, user, ip = match.groups()

        try:
            time = datetime.fromisoformat(timestamp)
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
    lines = LOG_FILE.read_text(
        encoding="utf-8"
    ).splitlines()

    report = analyze_logs(lines)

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

