---
hide:
  - navigation
  - toc
---

# Worked example: Löyly's pi harness

[`examples/loyly-pi-harness`](https://github.com/scope-impact/rdm/tree/main/examples/loyly-pi-harness)
keeps the design history file of a real product with RDM, from outside it:
the regeneration harness of [Löyly](https://github.com/scope-impact/loyly),
an agentic software factory. Its spec (spec v2) holds 201 requirements as
stamped Gherkin scenarios in six contexts, with user needs in an event
model, Allium rules and an event storm; six clojure.test suites verify it.
Löyly knows nothing of RDM or Allure:

- RDM reads the spec from its `loyly` submodule (`spec:` in the example's
  `dhf/config.yml`), its needs through the Löyly adapter.
- `run-acceptance.sh` runs the harness's suites unchanged, with a small
  bridge (`bridge/user.clj`) on the JVM's boot class path that writes each
  test as an Allure result, tagged with the requirement it claims and
  labelled with the Löyly commit it tested.
- The harness is a tool, so it is validated as one, with computer software
  validation (after FDA's Computer Software Assurance guidance and ISO 13485
  4.1.6), not as a medical device. The whole validation is one document
  (`dhf/documents/tool_validation.md`): intended use, the process risk with
  ten risks (four of them about its AI agents, the builder and the grading
  agent) that the release gate evaluates, the assurance, the record, Part 11
  for the system that keeps it, and change; it is checked against the
  built-in `csv_tool_validation` and `part11_document_control` checklists.
- RDM's gates then hold the harness to its own spec: all 201 requirements
  verified, every need addressed, every risk evaluated, every CSV and Part 11
  clause referenced; the evidence bundle carries the verification report. CI runs it
  all on every change to RDM.

Its README says how to run it. For the companion validation of Löyly's
`loyly-clj` + Pi durable harness (`53` stamped Gherkin requirements, Malli
formal examiner, independent evidence auditor, Code Health gate, and OCI 1.1
provenance/study referrers), see
[`examples/loyly-clj-harness`](https://github.com/scope-impact/rdm/tree/main/examples/loyly-clj-harness)
(`CSV-CLJ-001`).

Its traceability, from its knowledge graph,
the same way as [RDM's own](../traceability-map.md) (from the spec alone
when the build has no results of its suites):

<div class="rdm-map" data-src="../../assets/example-traceability-map.json">
--8<-- "docs/_hooks/traceability_map.html"
</div>
