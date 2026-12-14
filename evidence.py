from datetime import datetime, timezone
from email import policy
from email.parser import Parser
from pathlib import Path
import hashlib
import re

def analyze_file(uploaded_file):
    data = uploaded_file.getvalue()
    name = Path(uploaded_file.name).name
    return {
        "filename": name,
        "file_extension": Path(name).suffix.lower() or "none",
        "size_bytes": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "analysis_timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "note": "Basic metadata and integrity hash only; not proof of source or authenticity."
    }

def analyze_email_header(raw):
    if not raw.strip():
        return {"error": "No header text provided."}
    try:
        msg = Parser(policy=policy.default).parsestr(raw, headersonly=True)
        fields = {}
        for key in ["From", "To", "Date", "Subject", "Message-ID", "Reply-To"]:
            value = msg.get(key)
            if value:
                fields[key.lower().replace("-", "_")] = str(value)
        received = msg.get_all("Received", [])
        auth = msg.get("Authentication-Results")
        return {
            "parsed_fields": fields,
            "received_header_count": len(received or []),
            "authentication_results_present": bool(auth),
            "caution": "Header fields can be forged or incomplete. Verify with trusted mail-system logs."
        }
    except Exception as exc:
        return {"error": f"Could not parse header: {type(exc).__name__}"}

def analyze_logs(raw):
    lines = [line.strip() for line in raw.splitlines() if line.strip()]
    levels = {"ERROR": 0, "WARN": 0, "WARNING": 0, "INFO": 0, "DEBUG": 0}
    for line in lines:
        upper = line.upper()
        for level in levels:
            if re.search(rf"\b{level}\b", upper):
                levels[level] += 1
                break
    return {
        "total_nonempty_lines": len(lines),
        "level_counts": levels,
        "sample_lines": lines[:5],
        "caution": "Keyword counts are a simple summary, not a security verdict."
    }

def make_report(title, result):
    return f"""CYBER-SHIELD INDIA — {title}
Generated (UTC): {datetime.now(timezone.utc).isoformat()}

{result}

LIMITATION: Educational summary only. Preserve originals and follow authorized evidence-handling procedures.
"""
