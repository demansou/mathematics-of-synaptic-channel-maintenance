# Research charter and review board

Scope: an independent first pass following the public mathematics-of-hearing-recovery workflow, focusing on the 2024 Sert first-author publication. Deliver an auditable model and conditional proofs, a source-figure check using the prior NoFake method where possible, and clearly segregated synthetic calibration. No unpublished data, accusation of fraud, author endorsement, clinical validation, or redistribution of article figures.

| Ticket | Acceptance |
|---|---|
| S01 Source and scope | Exact DOI, version, relevant figure/caption references, later published dispute, explicit limitations. |
| S02 Conditional mathematics | State assumptions, prove substantive implication, show counterexample/identification boundary, record the verification status of Lean. |
| S03 Figure audit | Identify edition, checksum and extraction method where available, preserve calibration limitations and sampling unit. Separate exact reproducibility from uncertain approximations. |
| S04 Synthetic checks | Deterministic code with truth known; repeatable tests; explicit synthetic provenance; no claim of observed data. |
| S05 Packaging | Clean source tree, runnable commands, no private inputs, no embedded article or raw unpublished data, no remote write until review. |

Review gates: tests must actually run before claiming they passed; tool/access failures must appear in the result. A source-math implication is not a clinical inference. A statistical consistency check cannot certify authenticity.
