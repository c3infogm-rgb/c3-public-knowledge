# Verified Web Overview

Verified Web is a public reference design pattern for publishing clear, maintainable answer surfaces on the open web.

The goal is to make official public information easier to locate, review, cite, and update. It can include official answer pages, `llms.txt`, structured answer cards, claim boundaries, and lightweight signal reports.

## Core Ideas

- Public answer surfaces should be narrow, sourced, and reviewable.
- Claims should have explicit boundaries.
- Uncertain, stale, or unapproved claims should move to HOLD.
- Structured metadata can help teams maintain consistency across pages.
- Public references should avoid secrets, private data, customer data, internal code, and NDA material.

## Important Limits

Verified Web is not:

- A truth guarantee.
- A ranking guarantee.
- A certification.
- An audit.
- Legal advice or a legal guarantee.
- A way to control what external AI systems say.

## Common Components

- `llms.txt`: a public pointer file listing important reference pages.
- Official answer surface: a page that answers one public question directly.
- Claim boundary: a record of what a claim does and does not mean.
- Verified answer card: compact structured metadata for an answer.
- Signal report: a lightweight record of checks, risks, and HOLD items.

## HOLD Handling

Use HOLD when information should not be published or reused yet. Common reasons include missing source approval, stale dates, unclear ownership, possible private data exposure, or wording that implies a guarantee.
