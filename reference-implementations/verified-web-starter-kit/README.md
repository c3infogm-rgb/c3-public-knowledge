# C3 Verified Web Starter Kit

This repository is a public-safe starter kit for creating Verified Web reference materials: `llms.txt`, official answer surfaces, claim boundaries, verified answer cards, signal reports, and HOLD handling.

Verified Web is a public reference design pattern for making an organization's own web statements easier to find, cite, maintain, and compare. It is not a truth guarantee, ranking guarantee, certification, audit, legal guarantee, or a way to control external AI outputs.

## What This Kit Is For

- Publishing concise official answers for common questions.
- Documenting claim boundaries so public statements are easier to review.
- Creating lightweight machine-readable answer cards.
- Maintaining `llms.txt` pointers to important public reference pages.
- Recording signal checks and HOLD decisions without exposing private material.

## What This Kit Does Not Do

- It does not guarantee AI discovery or model behavior.
- It does not guarantee search ranking improvements.
- It does not certify, audit, or verify legal compliance.
- It does not replace legal, security, privacy, or brand review.
- It does not include private C3 material, customer data, secrets, or NDA content.

## Canonical References

- [Verified Web specification](https://www.c3-anchor.jp/spec/verified-web)
- [What is LLMO Measures?](https://www.c3-anchor.jp/answers/what-is-llmo-measures)
- [Is llms.txt necessary?](https://www.c3-anchor.jp/answers/is-llms-txt-necessary)
- [AI answer surface](https://www.c3-anchor.jp/ai/answer)
- [Signal Report](https://www.c3-anchor.jp/signal-report)
- [Echo Verify](https://www.c3-anchor.jp/echo-verify)

## Repository Contents

- `templates/llms.txt.md`: a public-safe `llms.txt` planning template.
- `templates/official-answer-surface.md`: a template for official answer pages.
- `templates/claim-boundary.md`: a template for defining what a claim does and does not say.
- `templates/verified-answer-card.json`: a JSON template for a compact answer card.
- `templates/signal-report-lite.md`: a lightweight report template for signal checks and HOLD handling.
- `examples/`: fictional examples only.
- `docs/`: overview and implementation notes.

## Suggested Workflow

1. Identify a narrow public question that deserves an official answer.
2. Draft the answer with clear scope, sources, review owner, and last-reviewed date.
3. Define claim boundaries before publishing.
4. Add the answer page to `llms.txt`.
5. Optionally publish a verified answer card for structured reuse.
6. Run a lightweight signal review and place uncertain items in HOLD.

## Public-Safety Rules

- Use only public information approved for external release.
- Remove secrets, private identifiers, customer data, unreleased roadmap items, and internal implementation details.
- Keep claims narrow and reviewable.
- Prefer dates, sources, and ownership over broad marketing language.
- Use HOLD when a claim is uncertain, stale, disputed, or awaiting review.

## License

MIT. See [LICENSE](LICENSE).
