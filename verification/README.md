# Evidence and rechecking / 証拠と再検証

1. Read the canonical source and its target version, declared conditions, expected outcomes, validity and non-claims.
2. Run the offline integrity verifier on this snapshot. It checks local files, reference bindings, MIT bytes and aggregate consistency; it does not reexecute absent source data or validate authenticity.
3. Consult the original public kit instructions before any independent reexecution. Some kits are simulations or contain placeholder signatures. Do not treat these as formal PASS.
4. Record original reproduction, independent implementation and certification as different evidence classes. Preserve failures and unknowns.

Public GitHub sources (fixed commits; no private repository references):

- [c3infogm-rgb/stoppable-ai-control](https://github.com/c3infogm-rgb/stoppable-ai-control/tree/8606f315c7a931df35ee18aca8af8fa9d274b1b2): reference only; no broader redistribution license inferred
- [c3infogm-rgb/echo-verify-transparency-anchor-kit](https://github.com/c3infogm-rgb/echo-verify-transparency-anchor-kit/tree/e17f61f658b483623115cbbf65a3fdd448cc95b0): reference only; no broader redistribution license inferred
- [c3infogm-rgb/c3-verified-web-starter-kit](https://github.com/c3infogm-rgb/c3-verified-web-starter-kit/tree/96a64f830d0ce7eaac6bc38baf2315d80347203f): MIT exact text copies (license retained)
- [c3infogm-rgb/verification-rate-gap](https://github.com/c3infogm-rgb/verification-rate-gap/tree/67a105541cd7ecaec779a17ba2acc2882353086c): reference only; no broader redistribution license inferred

## Original public verification routes

- [Two-Rail self-replay](https://www.c3-anchor.jp/verify/two-rail)
- [Logos Trial 003–005](https://www.c3-anchor.jp/kit/logos-gate-core-v0-1-trial-003-005)
- [AMS layered simulation](https://www.c3-anchor.jp/kit/ams-layered-eval-300)
- [External reproduction](https://www.c3-anchor.jp/verify/external-reproduction/C3-EXR-2026-0001)
- [Control verification sample](https://www.c3-anchor.jp/verify/control-assurance/C3-CAV-2026-0001)
- [Browser Use observation](https://www.c3-anchor.jp/examples/verify/browser-use-0-13-2)

Official registry: https://registry.c3-anchor.jp/ (live reference; not mirrored).

Offline check: `python tools/verify_snapshot.py` from the repository root. The source systems are not executed.

Website originals are reference-only; [source catalogue](../registry/source-index.md) and [evidence index](../evidence/README.md) identify them. No original trial ledger is bundled. To recheck original bytes, use the canonical source and compare with its captured digest under the stated source conditions.
