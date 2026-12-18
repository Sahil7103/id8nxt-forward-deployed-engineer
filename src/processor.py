import json
import re
from pathlib import Path

TICKET_RE = re.compile(r"\bSR[- ]?\d{5}\b", re.I)

def redact_sensitive(text: str) -> str:
    text = re.sub(r"\+91\s*\d{5}\s*\d{5}", "[PHONE REDACTED]", text)
    return re.sub(r"\b\d{4}\s\d{4}\s\d{4}\b", "[AADHAAR REDACTED]", text)

def classify(message: dict) -> str:
    text = f"{message.get('subject','')} {message.get('body','')}".lower()
    if any(x in text for x in ("burning smell", "burning plastic", "smoke", "electric shock", "sparking")): return "safety"
    if any(x in text for x in ("consumer forum", "third visit", "third mail", "very disappointed", "rude", "extra in cash")): return "complaint_escalation"
    if "aadhaar" in text or "documents" in text: return "sensitive_documents"
    if "refund" in text or "returned" in text: return "refund"
    if "cancel" in text: return "cancellation"
    if "invoice" in text or "payment reminder" in text: return "vendor_invoice"
    if "partnership" in text or "platform used" in text: return "sales_or_partnership"
    if "installation" in text or "geyser" in text: return "installation_enquiry"
    if any(x in text for x in ("status", "when", "kab", "technician", "visit", "service")): return "service_status"
    return "general"

def extract_ticket(text: str):
    match = TICKET_RE.search(text)
    if not match: return None
    token = match.group(0).upper().replace(" ", "-")
    return token if token.startswith("SR-") else "SR-" + token[2:]

def build_reply(category: str, ticket: dict | None):
    if category == "safety":
        return ("urgent_human_review", "Please keep the appliance unplugged and do not use it until it has been inspected. We are escalating this safety concern for urgent follow-up. If there is active smoke, fire, or immediate danger, move away and contact local emergency services.", "Safety concern: do not diagnose remotely or promise a technician time.")
    if category == "complaint_escalation":
        return ("human_review", "We are sorry for the repeated inconvenience. Your message has been flagged for priority review by a customer operations supervisor. A team member will contact you after checking the service history.", "Complaint or conduct allegation requires investigation.")
    if category == "sensitive_documents":
        return ("human_review", "For your security, please do not send Aadhaar or other identity documents over ordinary email. Our team will confirm the approved secure submission method and review the documents already shared.", "Identity-document context; verify secure handling and delete unnecessary copies.")
    if category == "service_status":
        if not ticket:
            return ("human_review", "We could not confidently identify the service request. Please reply with the complete ticket number so our team can check the latest status.", "Ticket missing, ambiguous, or not present in export; do not guess.")
        state = ticket.get("status")
        if state == "scheduled":
            return ("draft_ready", f"Our service record shows your visit for {ticket.get('visit_date') or 'the scheduled date'} during {ticket.get('slot') or 'the available time slot'}. This is the current schedule in the export and may change if the team updates it.", "Uses exported schedule; verify freshness before sending.")
        if state == "awaiting_part":
            return ("human_review", "Your service request is waiting for a required part. We do not yet have a confirmed visit date. Our team will share an update when the part and schedule are confirmed.", "No visit date in source data.")
        if state == "awaiting_documents":
            return ("human_review", "Your service request is awaiting documents. Our team will confirm the required documents and approved secure submission method.", "Documents pending; use approved secure channel.")
        if state == "unassigned":
            return ("human_review", "Your service request is recorded but does not yet have an assigned technician or confirmed visit slot. Our team needs to assign it before confirming a date.", "Unassigned ticket; no date available.")
        return ("human_review", "The service record appears closed. We have flagged your message for a team member to verify the outcome and help if the issue remains unresolved.", "Closed ticket conflicts with customer follow-up; investigate.")
    if category == "refund":
        return ("human_review", "The supplied service-ticket export does not contain refund processing details, so we cannot confirm a refund date. Our team will check the order and return record and update you.", "Refund system data is absent; do not invent status or timing.")
    if category == "cancellation":
        return ("human_review", "We have received your cancellation request. A team member must verify it and confirm whether the service visit has been cancelled.", "Cancellation changes operational state; human confirmation required.")
    if category == "vendor_invoice":
        return ("route_to_accounts", "This appears to concern a supplier invoice rather than customer support. Route it to accounts payable.", "Do not send a customer-service auto-reply.")
    if category == "sales_or_partnership":
        return ("no_reply", "No customer-support reply generated. Route to a business contact only if the company wants to review this enquiry.", "Unsolicited sales outreach.")
    if category == "installation_enquiry":
        return ("human_review", "The supplied data does not include installation pricing, eligibility, or booking instructions. Our team will confirm the correct process.", "Knowledge base and booking integration are missing.")
    return ("human_review", "Thanks for contacting Kelvin Home Appliances. Our team will review your message and get back to you.", "Insufficient context for a safe specific answer.")

def process_dataset(path: str | Path) -> list[dict]:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    tickets = {t["ticket"]: t for t in data.get("open_tickets_export", {}).get("tickets", [])}
    results = []
    for msg in data.get("inbox", []):
        body = redact_sensitive(msg.get("body", ""))
        ticket_id = extract_ticket(body) or extract_ticket(msg.get("subject", ""))
        category = classify(msg)
        ticket = tickets.get(ticket_id) if ticket_id else None
        status, reply, rationale = build_reply(category, ticket)
        results.append({"id": msg["id"], "received": msg.get("received"), "subject": msg.get("subject"),
            "category": category, "ticket_id": ticket_id, "ticket_status": ticket.get("status") if ticket else None,
            "review_status": status, "suggested_reply": reply, "reason": rationale,
            "redacted_customer_message": body})
    return results

def run(input_path: str | Path, output_path: str | Path):
    results = process_dataset(input_path)
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    Path(output_path).write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    return results

if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    result = run(root / "data/sample_inbox.json", root / "output/processed_emails.json")
    print(f"Processed {len(result)} messages -> output/processed_emails.json")
