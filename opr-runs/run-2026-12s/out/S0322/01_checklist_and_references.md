# Phase 1: Checklist and reference triage

## Checklist

Core items:

- P-1 (C-AVAILABILITY) Are the data behind the main results available? Coil voltages, TapeStar, torque traces.
- P-2 (C-UNCERTAINTY) Do stress and Ic values carry uncertainties and a stated calculation?
- P-3 (C-CONTROLS) Is there a comparison where the effect should be absent (untested conductor, undegraded module, blank torque run)?
- P-4 (C-CONTROLS) Are ordinary alternatives tested by measurement (thermal stress, handling/unwinding, desoldering heat, trapped cryogen, flux jumps)?
- P-5 (C-PROCESSING) Is the route from load-cell force to stress described?
- P-6 (C-EVIDENCE) Does more than one independent line support each headline claim?
- P-7 (C-EVIDENCE) Are conclusions no stronger than the results?
- P-8 (C-CONSISTENCY) Are values and sample lists the same everywhere?
- P-9 (C-CONSISTENCY) Do figures show what the text says, with scales?
- P-10 (C-STATISTICS) Is the number of independent samples per result stated?

Dropped: the blinding/randomization item of C-CONTROLS and the image-duplication item (no panels presented as independent measurements of one quantity beyond distinct samples).

Ad hoc items (techniques: torque-magnetometry delamination test; post-mortem of coil conductor; screening-current stress in coil windings):

- P-11 (ad hoc) Is the stress in a torque test computed from stated current density, field and angle, and are flux jumps separated from delamination events? Benchmark: arXiv:2507.21301 (stress formula σ = Jc B cos θ; flux jumps noted).
- P-12 (ad hoc) Is delamination identified by cross-section or etching at a location matched to a measured Ic loss, with an undegraded reference piece? Benchmark: arXiv:2512.16647.
- P-13 (ad hoc) Is the screening-current stress in the winding estimated and compared with the delamination strength? Benchmark: arXiv:1909.07553 (screening currents change the strain distribution in coil windings).
- P-14 (ad hoc) Is the spread of delamination strength between samples addressed before comparing sample types? Benchmark: arXiv:2507.21301.

## References

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [8] | key number (3.6 MPa), method basis, background | p. 1, 2, 3 | matches DOI record (published 2026; paper gives no year) | none found | high |
| [9] | previous observation | p. 1 | matches | none found | high |
| [13] | comparison (edge copper) | p. 4 | matches | none found | medium |
| [2] | number (> 10 MPa anvil) | p. 1 | matches | none found | medium |
| [1] | degradation in epoxy coils | p. 1 | matches | none found | medium |
| [11] | instrument basis | p. 2 | matches | none found | medium |
| [12] | negative-current mechanism | p. 4 | not checked (presentation) | not checked | medium |
| [6], [7] | transport-current delamination | p. 1 | not checked (presentations) | not checked | medium |

Background, low priority: [3] (matches), [4] (matches), [5] (DOI record gives 2025; the list says August 2024), [10] (presentation, not checked). No notices found on the records looked up.

Incomplete citations: [8] has no year. [6], [7], [10], [12] are conference presentations that a reader cannot obtain.

Uncited work a reader would expect: a published analysis of screening-current stress in REBCO windings (for example arXiv:1909.07553), since the paper's mechanism depends on it.
