# Kelvin AI Support Review Desk

A runnable prototype for the fictional Kelvin Home Appliances take-home. It processes all 24 supplied sample emails against the service-ticket export, drafts evidence-based responses, and routes risky or uncertain messages to human review.

## Run locally
Requires Python 3.10+; standard library only.

```bash
python run.py
```

Open http://127.0.0.1:8000. Run tests with:

```bash
python -m unittest discover -s tests -v
```

## What it does
- Processes all 24 messages.
- Extracts and matches exact service-ticket IDs only; no fuzzy matching.
- Classifies service status, refund, cancellation, safety, complaint, identity-document, vendor, sales, and installation messages.
- Produces suggested replies grounded in the supplied ticket fields.
- Escalates safety, complaints, identity-document messages, refunds, cancellations, missing/unknown tickets, and unsupported requests.
- Redacts phone and Aadhaar-like identifiers in the public sample.

## Safety boundary
This is a demo, not a live email integration. It does not send email, alter tickets, cancel visits, or process refunds. Ticket exports can be stale; a human must verify live state before sending. The supplied data lacks refund records, payment status, service policies, installation booking rules, and secure document-upload workflow.

## Tests
Three tests cover all 24 messages, safety/PII routing, and rejection of ambiguous ticket IDs.

## Architecture
- `src/processor.py`: parsing, classification, exact matching, redaction, reply policy.
- `app.py`: lightweight local dashboard and JSON endpoint.
- `docs/`: static GitHub Pages dashboard and sanitized result data.
- `CLIENT_NOTE.md`: client-facing note and rollout recommendation.

## With more time
Connect read-only live ticket and approved knowledge sources, add reviewer feedback/audit, and evaluate on a larger labeled sample before enabling narrowly scoped auto-send.

## Links
- Repository: https://github.com/Sahil7103/id8nxt-forward-deployed-engineer
- Dashboard: https://sahil7103.github.io/id8nxt-forward-deployed-engineer/

To publish: open **Settings → Pages**, choose **GitHub Actions** as the build and deployment source, then rerun the workflow from **Actions → Deploy dashboard to GitHub Pages**. The dashboard URL is live only after that workflow succeeds. Check the Actions tab for the result.