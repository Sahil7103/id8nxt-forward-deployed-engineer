# Suggested submission form answers

## What did you build?
Built a runnable support-review prototype that processes all 24 sample emails, matches exact ticket IDs against the supplied service export, classifies requests, drafts evidence-based replies, and routes safety, complaint, privacy, refund, cancellation, and uncertain cases to human review. It includes a searchable dashboard, JSON output, and automated tests. It does not send emails or modify tickets.

## How did you use the coding agent?
Describe the actual Codex prompts and changes you made. Do not claim Codex was used unless you ran it. Suggested workflow: ask Codex to inspect the brief and dataset, challenge blanket auto-replies, implement the smallest end-to-end slice, add safety/PII/ticket-matching tests, run tests, inspect all 24 outputs, and revise unsupported claims.

## What would you change with more time?
Connect read-only live ticket and approved knowledge sources, add secure attachment handling and a reviewer feedback/audit loop, then evaluate on a larger labeled dataset before enabling narrowly scoped auto-send.