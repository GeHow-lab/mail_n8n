#!/usr/bin/env python3
"""Generate the two constructed emails for acceptance run F (brief section 5) as pin data for
the node "Read Pending Emails". They are not in demo_inbox. Standard library only.

usage: python3 evidence/S3/pins/make_f_emails.py > evidence/S3/pins/F_read_pending_emails.json
"""
import json

FILLER = "This is filler text for the length check. "


def email(email_id, subject, body, received_at):
    return {"json": {
        "email_id": email_id,
        "from_email": "casey.rowan@example.com",
        "from_name": "Casey Rowan",
        "subject": subject,
        "body": body,
        "received_at": received_at,
        "status": "pending",
        "run_id": "",
    }}


long_body = (FILLER * (4001 // len(FILLER) + 1))[:4001]
assert len(long_body) == 4001
blank_body = "   \n\n  \n"
assert blank_body.strip() == ""

print(json.dumps([
    email("E-901", "Question about my order", blank_body, "2026-12-10T09:00:00Z"),
    email("E-902", "Long message", long_body, "2026-12-10T09:05:00Z"),
], indent=2))
