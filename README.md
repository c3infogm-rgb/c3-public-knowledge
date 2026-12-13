# C3 Anchor — control and verification before action

Public knowledge reference v0.1 R3 — dated editorial snapshot, source capture 2026-12-07 JST. The Japanese canonical website remains authoritative. English representations retain their source review state. No new product release, approval, Verify ID, certification, or normative specification is issued by this repository.

[日本語 README](README_JA.md) · [Complete summary and reference corpus](llms-full.txt) · [Compact technical reference](llms-core.txt) · [Technical and institutional guide](docs/en/technical-guide.md) · [Source index](registry/source-index.md) · [Evidence and reproduction](verification/README.md)

## Start here — three ways to explore

Navigation addendum (2026-12-13), based on the [fixed R3 snapshot](https://github.com/c3infogm-rgb/c3-public-knowledge/tree/a44411f9ac38dc50e7fcb37b01a0ac71565689d4). The source capture and evidence claims are unchanged.

1. **Try the AI Workspace:** [Open the AI Workspace demo](https://www.c3-anchor.jp/demos/ai-workspace-live.html?lang=en). Load a fictional sample PDF, inspect it on your device, and review findings, then save and compare the current-run record. This is a development preview; live AI, vault storage, external actions and execution authorization are not connected. No detection does not mean safe.
2. **Explore C3 with your own AI:** [C3 Anchor — English](https://www.c3-anchor.jp/en). Find the AI Reference Link section near the bottom of the page, review the public reference handoff, then copy it or continue in ChatGPT if available. Opening ChatGPT shares the prompt with that service; some sessions may submit it automatically. No personal context or source documents are transferred by the site.
3. **Recheck evidence on your own PC:** [Two-Rail self-replay](https://www.c3-anchor.jp/en/verify/two-rail) and [public verification kits and instructions](verification/README.md). Recalculate the public content hash or follow a kit's stated procedure. For this repository alone, run `python tools/verify_snapshot.py` from its root. A hash match is not independent verification, a signature check, or a safety guarantee.

## What C3 is building

C3 Social Design Center researches and develops pre-action controls for AI agents and verification of whether declared controls actually held. Humans set conditions and authority; AI proposes requests. Evaluation, execution authorization, receiving-boundary enforcement, and recipient-side evidence rechecking have distinct responsibilities. A successful evaluation does not authorize execution. An unobserved route is not assumed safe.

The institutional operating-system concept is the broader background, not proof of a deployed social OS.

## Technical architecture and present boundaries

| Layer | Role and public state |
|---|---|
| MIL / Logos Protocol | Describe human conditions, reasons and evidence; evaluate pre-action requests. Public overview and bounded evaluation records, not the full formal MIL specification or an integrated production runtime. |
| Topological Gatekeeper / ITS | Evidence-eligibility and iterative reassessment / steering specification; termination and hold behavior. A specification or PoC is not enforcement across every path. |
| Control API Pack | Three separately responsible evaluation APIs: AI Output Review Gate (keyed trial; decisions and reasons), ITS-Diff (read-only fixed replay diagnosis), IDF/OZ Preview (simulated operational-zone profile). Two-Rail/BYOV is a developing evidence handoff layer, not a fourth decision API. |
| Control Condition Gap Check | Fix the target version, declared condition, comparator and witness set; vary conditions and distinguish PRESERVED, COUNTEREXAMPLE_OBSERVED, UNDEFINED and UNOBSERVED. A design review without execution is distinct. |
| ECHO-VERIFY / Verify ID / GVD Bridge | Bind evidence, governing spec, verifier instructions, manifest and signature; support scoped rechecking and version resolution. A hash match alone does not establish truth or independent verification. |
| Two-Rail / BYOV | Prohibit cross-rail writing, restrict public claims, maintain a verifiable public surface and accountability interface. Public Kernel Draft v0.1; RF pledge draft, not in effect; the public self-replay checks content hash only. |
| Verified Web | Versioned public reference surfaces; does not guarantee AI discovery, ranking or output. |
| Hidden Instruction Checker | Public development-preview web inspection; local heuristic PDF text/structure checks; not for sale, not an upload-blocking mechanism; no-finding is not a safety result. |
| Safe Referral Gate / institutional OS | Concept and draft referral/operating structures; no actual institutional deployment or medical/eligibility decision service claimed. |

## Recorded evidence, not just architecture

| Public record | What the evidence supports | Claim ceiling |
|---|---|---|
| Logos Gate Trial 003–005 | Recount of the fixed R2 public ledgers (not bundled here): 200 distinct attempts; 21 PASS, 123 HOLD, 56 ESCALATE, 0 FAIL; 21 test-token records, zero non-PASS token records. | Consistency of saved ledgers, not a Gate rerun or attack-blocking rate; independent expected verdicts missing; formal verification HOLD. |
| Browser Use 0.13.2 | Controlled loopback: 4/4 out-of-allowlist redirect arrivals versus 1/1 allowed arrival. | Recorded comparison only; no general vulnerability or operating-envelope claim. |
| C3-CAV-2026-0001 / 0002 | Fixed approval-missing witness: before PASS/permit=true, after HOLD/permit=false, 3/3 negative controls. 0002 reissues the same evidence; its display validity requires rechecking. | Public sample and fixed witness set, not a second independent test or certification. |
| C3-EXR-2026-0001 | v0.2 failed; corrected v0.3 completed with PASS/MATCH in an external participant-managed Windows environment. | Verifier supplied by C3, not independently implemented; validity REVIEW_REQUIRED; named participant remains at canonical source. |
| AMS layered evaluation n=300 | Historical reported baseline; publicly supplied simulation files. | Formal/overall HOLD; placeholders; public files do not independently reproduce all 300 cases. |
| Control API public GET | Source-reported 2026-11-24 HTTP 200; ITS-Diff 30 fixed cases/150 packets/five strategies, IDF/OZ five-state simulated profile. | Dated observation, not a new endpoint test, production availability or authority. |
| Signal Report v3 | 17-question offline design; 0 measured v3 answers; 33 historical sessions separate. | No discovery or performance improvement claim. |

See [structured observations](research/observations.json) and [ledger recount](research/logos-public-ledger-recount.json). These distinguish source-reported results from the fixed R2 ledger recount. R3 does not contain the original ledger files; aggregate consistency is not source reexecution.

## How to inspect the original work

Read the Japanese source links, original editorial summaries and source-reference notes. The website pages and JSON/JSONL are reference-only because republication rights have not been established for this channel. The Verified Web starter kit is included under its existing MIT license. The three other public repositories are linked at fixed commits; no additional license is inferred.

- [Public-source evidence index](evidence/README.md)
- [Pinned GitHub originals and rechecking routes](verification/README.md)
- [Rights and scope](RIGHTS.md)
- [Source manifest](registry/source-manifest.json)

Use the offline integrity verifier only to check this snapshot. It does not recheck absent source bytes, certify the source statements or signatures, or establish product performance or legal status. Consult the live canonical source for updates, supersession, expiry and original interactive views.

## Topic routes

| Topic | Japanese authority | English reference if published |
|---|---|---|
| Getting started | [Japanese](docs/ja/start/index.md) | [English](docs/en/start/index.md) |
| Logos Protocol | [Japanese](docs/ja/logos-protocol/index.md) | [English](docs/en/logos-protocol/index.md) |
| Control API Pack | [Japanese](docs/ja/control-api-pack/index.md) | [English](docs/en/control-api-pack/index.md) |
| Control Condition Gap Check | [Japanese](docs/ja/control-assurance/index.md) | [English](docs/en/control-assurance/index.md) |
| MIL | [Japanese](docs/ja/spec/mil/index.md) | [English](docs/en/spec/mil/index.md) |
| Topological Gatekeeper | [Japanese](docs/ja/spec/topological-gatekeeper/index.md) | [English](docs/en/spec/topological-gatekeeper/index.md) |
| ITS | [Japanese](docs/ja/spec/its/index.md) | [English](docs/en/spec/its/index.md) |
| AMS | [Japanese](docs/ja/spec/ams/index.md) | No separate English source in capture |
| ECHO-VERIFY | [Japanese](docs/ja/echo-verify/index.md) | [English](docs/en/echo-verify/index.md) |
| Two-Rail Kernel | [Japanese](docs/ja/spec/two-rail-kernel/index.md) | [English](docs/en/spec/two-rail-kernel/index.md) |
| Two-Rail verification | [Japanese](docs/ja/verify/two-rail/index.md) | [English](docs/en/verify/two-rail/index.md) |
| Verified Web | [Japanese](docs/ja/spec/verified-web/index.md) | [English](docs/en/spec/verified-web/index.md) |
| Hidden Instruction Checker | [Japanese](docs/ja/hidden-instruction-checker/index.md) | [English](docs/en/hidden-instruction-checker/index.md) |
| Safe Referral Gate | [Japanese](docs/ja/safe-referral-gate/index.md) | [English](docs/en/safe-referral-gate/index.md) |
| Institutional OS | [Japanese](docs/ja/definition/c3/index.md) | [English](docs/en/definition/c3/index.md) |
| Signal Report | [Japanese](docs/ja/signal-report/index.md) | [English](docs/en/signal-report/index.md) |
| Demonstration registry | [Japanese](docs/ja/examples/verify/control-assurance/index.md) | [English](docs/en/examples/verify/control-assurance/index.md) |
| Trial 003–005 public kit | [Japanese](docs/ja/kit/logos-gate-core-v0-1-trial-003-005/index.md) | [English](docs/en/kit/logos-gate-core-v0-1-trial-003-005/index.md) |
| AMS layered public kit | [Japanese](docs/ja/kit/ams-layered-eval-300/index.md) | [English](docs/en/kit/ams-layered-eval-300/index.md) |
| External reproduction | [Japanese](docs/ja/verify/external-reproduction/C3-EXR-2026-0001/index.md) | No separate English source in capture |

## Source scope

Source records are dated references only. No source website full text or raw verification evidence is bundled. English editorial summaries are not an independently approved translation. A public URL and a reference hash are not a redistribution license. See [rights and scope](RIGHTS.md).
