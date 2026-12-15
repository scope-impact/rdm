---
id: CSV-CLJ-001
title: Computer software validation — Löyly's loyly-clj and Pi durable harness
status: proposed
kind: risk
risk_policy:
  severities:
  - Critical
  - Serious
  - Minor
  - Negligible
  probabilities:
  - Rare
  - Unlikely
  - Possible
  - Likely
  levels:
    Critical:
    - Medium
    - High
    - High
    - Block
    Serious:
    - Low
    - Medium
    - High
    - High
    Minor:
    - Low
    - Low
    - Medium
    - Medium
    Negligible:
    - Low
    - Low
    - Low
    - Low
  acceptability:
    Low: acceptable
    Medium: justify
    High: justify
    Block: unacceptable
risks:
- id: RISK-CLJ-001
  category: safety
  status: proposed
  hazard: A live cycle runs on a dirty checkout or conflates source, controller and scratch trees.
  situation: Uncommitted edits or overlapping paths allow the builder or controller to leak unapproved state into a scored cycle.
  harm: The scoreboard reports a spec regenerated from an approved commit when unreviewed changes influenced the build.
  severity: Serious
  probability: Possible
  controls:
  - cycle-001
  - cycle-002
  - cycle-003
  - cycle-009
  residual:
    probability: Rare
- id: RISK-CLJ-002
  category: safety
  status: proposed
  hazard: Builder and grader share one model or skip required blind refusal review.
  situation: A cycle contract assigns the same model to builder and black-box grader, or omits a required blind reviewer pin before scoring.
  harm: Self-grading or unchecked refusal copy passes into the filed score.
  severity: Serious
  probability: Possible
  controls:
  - cycle-004
  - cycle-005
  - cycle-006
  - loyly-cycle-001
  - loyly-cycle-002
  residual:
    probability: Rare
- id: RISK-CLJ-003
  category: security
  stride: Tampering
  status: proposed
  hazard: Certification artifacts, panel reassessments or evidence audits rewrite filed verdicts or drift from pinned digests.
  situation: A panel reassessment, Allure render or evidence audit mutates filed agent verdicts, or scores against a drifted checklist or candidate tree.
  harm: Historical verification evidence is silently altered or attached to the wrong candidate.
  severity: Serious
  probability: Unlikely
  controls:
  - cycle-007
  - cycle-008
  - cycle-010
  - cycle-011
  - cycle-017
  - cycle-028
  residual:
    probability: Rare
- id: RISK-CLJ-004
  category: safety
  status: proposed
  hazard: Formal contract verification drifts from published schemas or is minted by the builder.
  situation: Published JSON Schemas or panel plans diverge from the formal theory, or the builder working tree supplies schema digests.
  harm: Formal proof certifies a contract the live driver no longer executes.
  severity: Serious
  probability: Unlikely
  controls:
  - formal-004
  - formal-007
  - formal-009
  - formal-010
  - formal-012
  - loyly-formal-001
  - loyly-formal-002
  residual:
    probability: Rare
- id: RISK-CLJ-005
  category: security
  stride: Elevation of privilege
  status: proposed
  hazard: An isolated builder or host tool escapes its mounted workspace or runs with unsafe container privileges.
  situation: Prompt-injected instructions request parent-traversal mounts, privileged Compose stacks, host networking or Code Health reviews outside the candidate room.
  harm: The builder accesses or modifies host files or services outside the reviewed room.
  severity: Serious
  probability: Possible
  controls:
  - cycle-013
  - cycle-018
  - cycle-019
  - cycle-029
  residual:
    probability: Rare
- id: RISK-CLJ-006
  category: safety
  status: proposed
  hazard: Non-finite or null bash timeouts crash the builder tool bridge or retries run unbounded.
  situation: ClojureScript nil crosses into JavaScript as null on a bash tool call, or builder continuations, grader shards and panel attempts exceed safe bounds.
  harm: Valid builds abort on tool-bridge defects or consume unbounded runtime without converging.
  severity: Minor
  probability: Possible
  controls:
  - cycle-012
  - cycle-027
  - formal-013
  residual:
    probability: Rare
- id: RISK-CLJ-007
  category: safety
  status: proposed
  hazard: Packaged cycle OCI images or qualitative study referrers run as root, fail on read-only tmpfs, or carry tampered digests.
  situation: A cycle image uses an unpinned base tag or root user, omits mode=1777 on read-only tmpfs mounts, or a referrer blob is altered after signing.
  harm: An unverified or misconfigured release image is deployed or audited with corrupted provenance.
  severity: Serious
  probability: Possible
  controls:
  - cycle-020
  - cycle-021
  - cycle-031
  - loyly-cycle-005
  residual:
    probability: Rare
- id: RISK-CLJ-008
  category: safety
  status: proposed
  hazard: A headline passing score hides stubbed evidence, unresolved surprises, blind failures or degraded code health.
  situation: Every checklist item is marked pass while surprises record leaked processes, evidence strings are placeholders, blind review fails or authored files fall below the Code Health floor.
  harm: Defective or unmaintainable code is promoted on the strength of a numeric score alone.
  severity: Serious
  probability: Possible
  controls:
  - cycle-028
  - cycle-029
  residual:
    probability: Rare
- id: RISK-CLJ-009
  category: safety
  status: proposed
  hazard: Incremental-slice generation runs from an unpinned or self-referencing seed, or leaks prior state into a clean-room cycle.
  situation: A clean-room contract carries a baseline_seed, an incremental-slice contract omits its pinned prior seed or references its own score_cycle, or a forked session loses its parent lineage.
  harm: Clean-room regeneration claims are invalidated or incremental slices build on unaccepted candidates.
  severity: Serious
  probability: Unlikely
  controls:
  - cycle-014
  - cycle-030
  residual:
    probability: Rare
- id: RISK-CLJ-010
  category: safety
  status: proposed
  hazard: Persistent spec gaps are misclassified as noise or single-operator qualitative synthesis is overstated as multi-user consensus.
  situation: Bayesian posterior ranking fails to separate persistent unreached items from flaky runs, or a qualitative study uses one coder model, sub-threshold kappa codes or counts the author as independent support.
  harm: Teams act on miscalibrated diagnostic rankings or overstated discovery claims.
  severity: Minor
  probability: Possible
  controls:
  - cycle-024
  - cycle-025
  - cycle-026
  - cycle-032
  - loyly-cycle-004
  residual:
    probability: Rare
- id: RISK-CLJ-011
  category: safety
  status: proposed
  hazard: The model behind the builder or grading agent changes under the same provider identifier.
  situation: A provider updates the weights behind a pinned model name without changing Löyly's git commit.
  harm: Candidates are generated or judged by a model revision not previously assessed.
  severity: Serious
  probability: Possible
  controls:
  - cycle-001
  - cycle-004
  - cycle-008
  residual:
    probability: Unlikely
  acceptance:
    by: The harness's validation owner, by approving the pull request that records this register
    rationale: Every candidate is independently gated, graded by a distinct model family, audited for evidence substance (cycle-028), and recorded with model identifiers and digest-pinned contracts; residual provider drift is monitored across cycles via the hierarchical Bayesian posterior (cycle-024..026) and human acceptance review before promotion.
- id: RISK-CLJ-012
  category: safety
  status: proposed
  hazard: A scenario claim is lost between Löyly's spec runner and RDM's external Allure bridge.
  situation: Löyly renames a scenario tag or alters its runner output format and the external bridge fails to emit a matching Allure tag.
  harm: The requirement appears untested and blocks release until the bridge is updated.
  severity: Minor
  probability: Possible
  controls: []
  acceptance:
    by: The harness's validation owner, by approving the pull request that records this register
    rationale: 'It fails safe: RDM''s release gate blocks any requirement lacking a passing Allure run, and Löyly''s own bidirectional spec runner fails on missing or orphan tags, so a lost claim halts release rather than passing silently.'
- id: RISK-CLJ-013
  category: security
  stride: Information disclosure
  status: proposed
  hazard: Packaged cycle OCI images or OCI 1.1 referrers leak raw credentials, unredacted state keys or host user paths.
  situation: Build configs, rootfs tar layers, Pulumi JSON state, SQLite provenance databases or REFI-QDA ZIP study archives carry unmasked secrets or host paths when pushed to a registry.
  harm: Sensitive tokens, private keys or operator environment details are exposed in published artifacts or scan reports.
  severity: Serious
  probability: Possible
  controls:
  - cycle-033
  residual:
    probability: Rare
---

# Computer software validation — Löyly's `loyly-clj` and Pi durable harness

**Proposed, not yet approved.** This document validates Löyly's production
Clojure/ClojureScript + Pi durable harness (`harness/loyly-clj/` and
`harness/pi-durable/`) as a tool used in software production and quality
management, following FDA's Computer Software Assurance risk-based framework
([[13485:4.1.6-procedure]]). It is a template rendered by `rdm render`: the
risk policy and 13-risk register live in this file's frontmatter (evaluated by
RDM's release gate and SHACL graph checks), while the full Gherkin
specification and executed verification matrix are merged from
`dhf/data/verification.yml`. Electronic record controls under 21 CFR Part 11
are mapped in RDM's `DC-001`.

## Intended use

The `loyly-clj` and Pi durable harness verifies pinned source and controller
commits, fences clean-room (or explicitly seeded incremental-slice) workspaces,
orchestrates isolated Docker/Gondolin builder and independent black-box grader
sessions, executes fresh blind refusal reviews, independent evidence audits,
Code Health checks, parallel specialist panels, formal Malli contract proofs,
hierarchical Bayesian posterior diagnostics, and OCI 1.1 provenance packaging
and deep secret scanning (`bin/loyly-oci-scan`).
Its outputs — filed scores, evidence audits, Allure reports, and OCI 1.1
referrers — govern whether regenerated product code may be promoted: it is used
directly in software production and its artifacts are quality records
([[CSA:intended-use]], [[13485:7.5.6-software]]).

## Architecture

The harness keeps pure policy, validation, scoring, evidence auditing,
Code Health evaluation, OCI 1.1 packaging/scanning, and Bayesian posterior
inference in portable `.cljc`/`.clj` modules under `harness/loyly-clj/`,
isolates thin `@earendil-works/*` TypeScript shims and host-fenced CodeScene
MCP tooling in `harness/pi-durable/`, separates optional extensions physically
under `plugins/` (`oci-supply-chain`, `agent-hooks`, `bayesian-posterior`,
`c4-diagrams`, `codescene-health`, `senses-allure`, `qualitative-qda`), and
retains the legacy shell oracle (`harness/check.sh`) as the three-repository
adoption check:

| Layer | Responsibility | Location |
|---|---|---|
| Contract & lifecycle | Pinned live-run contracts (`clean-room` vs `incremental-slice`), bounded retries, session lineage, timeout bridge | `harness/loyly-clj/src/loyly/{live_contract,cycle_core,builder_host}.cljc`, `harness/pi-durable/pi-builder-extension.ts` |
| Sandboxes & probes | Isolated Docker/Compose/Gondolin room specs, read-only `mode=1777` `tmpfs`, container probes | `harness/loyly-clj/src/loyly/{sandbox,measure/exec,probes/*}` |
| Evidence & quality gates | Verdict validation, independent evidence audit (`audit-evidence`), Code Health receipt (`code-health`), qualitative ICR gate | `harness/loyly-clj/src/loyly/{evidence/*,code_health.cljc,audit_evidence.clj}`, `harness/pi-durable/codescene-tool.ts` |
| Formal examiner | Closed many-sorted Malli theory (28 sorts, 38 properties, invariants `I1`–`I13`, cycle spine `C1`–`C5`) | `harness/loyly-clj/formal/` |
| Provenance, scanning & posterior | OCI 1.1 cycle images, referrers, deep OCI secret scanner (`bin/loyly-oci-scan`, SARIF 2.1.0), Allure 3 rendering, hierarchical Bayesian posterior | `harness/loyly-clj/src/loyly/{cycle_oci,oci/*,posterior*,render_allure}.*`, `plugins/` |
| Executable spec runner | Strict 1-to-1 bidirectional Gherkin tag verifier (`54` stamped scenarios) | `harness/specs/cycle.spec.feature`, `harness/project/loyly/cycle.spec.feature`, `harness/loyly-clj/src/loyly/spec_check*` |

```mermaid
flowchart LR
    SPEC["Pinned Gherkin Specs<br/>cycle.spec.feature (54 items)"] --> CONTRACT["Live Contract & Fence<br/>loyly.live-contract"]
    CONTRACT --> BUILD["Sandboxed Builder + CodeScene<br/>pi-builder-extension.ts"]
    BUILD --> GRADE["Independent Grader & Blind Review<br/>distinct model families"]
    GRADE --> AUDIT["Evidence Audit & Code Health Gate<br/>loyly.evidence.audit + loyly.code-health"]
    AUDIT --> SCORE["Legacy Score, Allure 3 & Bayesian Posterior<br/>loyly.score + loyly.posterior"]
    SCORE --> OCI["OCI 1.1 Image, Referrers & Deep Secret Scan<br/>provenance · infra-state · study · loyly-oci-scan"]
    SPEC --> FORMAL["Formal Malli Examiner<br/>I1..I13 · C1..C5"]
```

This validation record is kept outside Löyly in RDM: Löyly stays unaware of
RDM, `run-acceptance.sh` runs `bin/loyly-clj spec` and auxiliary verification
suites unchanged in an isolated copy, and `bridge/spec_to_allure.py` emits
Allure results bound to Löyly's exact commit SHA.

## Process risk

A failure of the harness to perform as intended could allow unreviewed edits,
self-graded code, tampered verdicts, workspace escapes, or unverified OCI
artifacts to reach promotion without detection. Where generated software enters
a regulated workflow, that is a quality problem that could foreseeably
compromise safety: **high process risk** ([[CSA:risk]]). Every risk below is
evaluated against the frontmatter risk policy (Low acceptable; Medium or High
only with documented acceptance; Block unacceptable) and mapped to concrete
Gherkin requirement controls covering all five factors named in FDA CSA
§V.A(2):

| Factor | Risks |
|---|---|
| Configuration and management | RISK-CLJ-001 (dirty/overlapping trees), RISK-CLJ-004 (formal pin drift), RISK-CLJ-009 (seed/lineage leakage), RISK-CLJ-012 (lost bridge claim) |
| Security | RISK-CLJ-003 (verdict/digest tampering), RISK-CLJ-005 (sandbox/path escape), RISK-CLJ-013 (OCI secret/credential disclosure) |
| Data integrity | RISK-CLJ-002 (same model / skipped blind review), RISK-CLJ-008 (stub evidence / hidden surprises), RISK-CLJ-010 (miscalibrated posterior / qualitative Rule 3) |
| Data storage, data transfer | RISK-CLJ-007 (OCI image / referrer tamper), plus RDM's RISK-TOOL-009 and RISK-TOOL-010 |
| Operation error | RISK-CLJ-006 (null/non-finite timeout bridge crash), RISK-CLJ-011 (provider model drift) |

## Risk policy

## Risks

## Specification

The harness's specification consists of 54 stamped Gherkin scenarios across
product-agnostic harness rules (`harness/specs/cycle.spec.feature`:
`@cycle-001`..`@cycle-033`, `@formal-001`..`@formal-013`) and Löyly project
specializations (`harness/project/loyly/cycle.spec.feature`:
`@loyly-cycle-001`..`@loyly-cycle-005`, `@loyly-formal-001`..`@loyly-formal-003`).
The table below summarizes executed verification status from `verification.yml`,
followed by the full Gherkin specification rendered directly from the checkout.

{% if verification is defined %}
{{ verification.summary.verified }} of {{ verification.summary.total }} requirements verified ({{ verification.summary.failed }} failed, {{ verification.summary.untested }} untested), from {{ verification.summary.results_found }} executed test results.

| Requirement | Scenario | User need | Status |
|---|---|---|---|
{% for group in verification.groups %}{% for req in group.requirements %}| {{ req.requirement }} | {{ req.text }} | {{ group.user_need }} | {{ req.status }} |
{% endfor %}{% endfor %}
{% else %}
The verification data is not part of this copy: run `./run-acceptance.sh` and
`rdm story verify` (`dhf/data/verification.yml`), then render this document again.
{% endif %}

{% for feature in "../../loyly-clj/harness/specs/cycle.spec.feature" | glob %}
### Harness core (`harness/specs/cycle.spec.feature`)

{{ feature | gherkin(verification | default(none)) }}

{% endfor %}

{% for feature in "../../loyly-clj/harness/project/loyly/cycle.spec.feature" | glob %}
### Löyly project specialization (`harness/project/loyly/cycle.spec.feature`)

{{ feature | gherkin(verification | default(none)) }}

{% endfor %}

## AI in the harness

The harness coordinates non-deterministic AI agents (builder, distinct-model
black-box grader, fresh blind refusal reviewer, and optional dual-coder
qualitative coders). This validation does not claim determinism of any LLM; it
validates the deterministic controls surrounding those agents — clean-room
fencing, model-distinctness enforcement, sandboxed execution, timeout
sanitization, independent evidence auditing, Code Health floors, formal Malli
schema verification, and digest-bound OCI 1.1 provenance — as required by FDA
CSA §V.A for AI-assisted tooling (`RISK-CLJ-002`, `RISK-CLJ-005`,
`RISK-CLJ-008`, `RISK-CLJ-010`, `RISK-CLJ-011`).

## Assurance activities

Proportionate to high process risk ([[CSA:assurance]], [[13485:4.1.6-proportionate]]):

- **Scripted, automated Gherkin verification.** All 54 stamped scenarios are
  executed by `bin/loyly-clj spec` (enforcing strict 1-to-1 bidirectional tag
  coverage) and reconciled by RDM's release gate from the emitted Allure
  results.
- **Formal contract & static verification.** Every validation run additionally
  executes `bin/loyly-clj formal` (38 generative properties over 28 Malli
  sorts, invariants `I1`–`I13` and `C1`–`C5`), `bin/loyly-clj analyze`
  (`clj-kondo` zero errors/warnings, acyclic namespace graph, zero dead
  namespaces, zero duplicate groups), `npm --prefix harness/pi-durable run check`
  (TypeScript strict typecheck), `bin/loyly-clj node smoke` (ClojureScript
  `.cljc`/`.cljs` Node parity), and `bash harness/check.sh` (legacy oracle).
- **Risk-based focus.** Every high/medium risk control traces directly to one
  or more verified scenario IDs; RDM blocks release if any control is untested
  or failing.
- **Ongoing monitoring.** Multi-cycle hierarchical Bayesian posterior analysis
  (`loyly.posterior`) and per-file CodeScene Code Health (`10.00` across the
  harness) monitor regressions across cycles and commits.

Assurance also relies on ([[CSA:assurance-considerations]]): locked Node/Clojure
dependencies, digest-pinned OCI base images, host-side fenced CodeScene MCP
execution, and immutable Allure/OCI 1.1 digital evidence rather than manual
screenshots.

## Record

Each validation produces a self-contained RDM evidence bundle ([[CSA:record]],
[[13485:4.1.6-records]]): the verification report (commit SHA under test,
execution context, per-requirement run status, anomalies, and release-grade
determination), the generated traceability matrix (`TM-CLJ-001`),
`verification.yml`, this rendered `CSV-CLJ-001` document, and the raw Allure
JSON results with a SHA-256 manifest. Acceptability is concluded by RDM's
release gate and approved through peer pull-request review.

## The record system and Part 11

Because this validation record is maintained electronically as evidence of a
validated state, the record system (git, GitHub branch protection, and RDM's
gates) is held to 21 CFR Part 11 ([[CSA:part11]]). Those controls are mapped
clause-by-clause in RDM's `DC-001` (`dhf/documents/document_control.md`) and
validated by RDM's own `CSV-001` (`dhf/documents/tool_validation.md`).

## Change

The harness is validated before initial use and revalidated on every change
([[13485:4.1.6-before-use]], [[CSA:change]], [[13485:7.5.6-software]]): any
commit modifying Löyly's specs, Clojure/ClojureScript harness, TypeScript
extensions, or schemas reruns the acceptance bridge and all RDM gates, binding
fresh Allure results to the new commit SHA; evidence from any prior commit is
flagged as stale by RDM's provenance graph shapes.
