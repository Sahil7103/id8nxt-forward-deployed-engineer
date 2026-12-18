# Codex review prompt

Open this repository and review it against the ID8NXT Forward Deployed Engineer take-home brief and the fictional Kelvin Home Appliances sample inbox.

1. Read README.md, CLIENT_NOTE.md, data/sample_inbox.json, src/processor.py, docs/results.json, and tests/test_processor.py.
2. Verify that all 24 messages are represented and that every draft is supported by the ticket export. Do not invent dates, refunds, policy, or customer facts.
3. Pay particular attention to safety incidents, repeated complaints, identity-document handling, ambiguous ticket IDs, cancellations, refunds, vendor invoices, and sales outreach.
4. Run `python -m unittest discover -s tests -v` and `python -m src.processor`.
5. Identify bugs, incorrect classifications, PII leaks, unsupported claims, and mismatch between the local processor output and docs/results.json. Fix issues and add tests for any high-risk bug.
6. Keep the system draft-only. Do not add automatic email sending, ticket mutations, or model/API secrets.
7. Summarize exactly what you changed and the test results. Do not claim any tests or checks passed unless you ran them.
