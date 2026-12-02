"""Offline analysis of synthetic RFC 5322 email messages."""
import hashlib
import json
import re
from email import policy
from email.parser import BytesParser
from email.utils import parseaddr
from pathlib import Path
from urllib.parse import urlsplit

BASE = Path(__file__).resolve().parent

def domain(value):
    address = parseaddr(str(value or ""))[1]
    return address.rsplit("@", 1)[1].lower().rstrip(".") if "@" in address else ""

def analyze(raw):
    if len(raw) > 2_000_000:
        raise ValueError("Synthetic email input limit exceeded")
    msg = BytesParser(policy=policy.default).parsebytes(raw)
    sender = domain(msg.get("From"))
    reply = domain(msg.get("Reply-To"))
    findings = []
    if sender and reply and sender != reply:
        findings.append("TL-E001: Reply-To domain differs from From")
    if len(msg.get_all("From", [])) != 1:
        findings.append("TL-E002: Missing or multiple From headers")
    links = set()
    attachments = []
    for part in msg.walk():
        if part.is_multipart():
            continue
        if part.get_filename() or part.get_content_disposition() == "attachment":
            attachments.append(str(part.get_filename() or "(unnamed)"))
            continue
        if part.get_content_type() in ("text/plain", "text/html"):
            payload = part.get_payload(decode=True) or b""
            for url in re.findall(r'https?://[^\s<>"\']+', payload.decode("utf-8", errors="replace"), re.I):
                try:
                    host = urlsplit(url).hostname
                except ValueError:
                    continue
                if host:
                    links.add(host.lower())
    if sender and any(h != sender for h in links):
        findings.append("TL-E003: URL host differs from From domain")
    if attachments:
        findings.append("TL-E004: Attachment present; content not executed")
    return {"sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw),
            "from_domain": sender, "reply_to_domain": reply,
            "url_hosts": sorted(links), "attachments": attachments,
            "authentication_results_untrusted": [str(v) for v in msg.get_all("Authentication-Results", [])],
            "findings": findings}

def main():
    reports = {}
    for p in sorted((BASE / "data").glob("*.eml")):
        with p.open('rb') as stream:
            reports[p.name] = analyze(stream.read(2_000_001))
    target = BASE / "reports" / "findings.json"
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps(reports, indent=2), encoding="utf-8")
    print(json.dumps(reports, indent=2))

if __name__ == "__main__":
    main()
