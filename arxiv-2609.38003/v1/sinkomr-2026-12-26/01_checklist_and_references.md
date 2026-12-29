# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: switching-current measurement of the diode effect after in-plane field preparation (ad hoc items written); even-in-current nonlinear transport as a Néel-state readout (items written); SQUID magnetometry (item written); XMLD-PEEM and a tight-binding instability model (no ad hoc items; covered by core items). STEM and XRD are characterization that no headline turns on.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do η and R_even carry uncertainties with a stated meaning? | C-UNCERTAINTY | Figs. 3, 4; Ext. 4 |
| P-3 | Are field axes and alignment relative to the film calibrated? | C-UNCERTAINTY | p. 8 |
| P-4 | Is there a control where the effect should be absent (no CuMnAs, or a symmetry-forbidden geometry)? | C-CONTROLS | Fig. 3, Ext. 4 |
| P-5 | Is each ordinary alternative for the polarity reversal tested by measurement? | C-CONTROLS | p. 6 |
| P-6 | Are processing steps (threshold, averaging) described? | C-PROCESSING | p. 8 |
| P-7 | Is the evidence for the tier-3 claims strong enough, and from independent methods? | C-EVIDENCE | abstract, p. 6 |
| P-8 | Do conclusions match the results? | C-EVIDENCE | abstract, p. 6 |
| P-9 | Do samples, values and field ranges agree between figures and text? | C-CONSISTENCY | Figs. 3, 4; Ext. 4 |
| P-10 | How many devices, cooldowns and repeats of each protocol? | C-STATISTICS | p. 8 |
| P-11 | Is the out-of-plane component of the preparation field nulled or bounded, against the vortex-field scale of the strip? | ad hoc; Hou et al. [C-001] | Fig. 3 |
| P-12 | Is remanent trapped flux tested (thermal cycle above Tc after preparation, at zero field)? | ad hoc; Jiang et al. [C-002] | Fig. 3 |
| P-13 | Are the preparation fields large enough, relative to the spin-flop field, to move the Néel vector? | ad hoc; Wang et al. [C-003] | Figs. 3d, 4c |
| P-14 | Does the geometry of the nonlinear and diode readouts allow a signal from the claimed Néel axis? | ad hoc; Godinho et al. [C-004] | Fig. 4, Ext. 4 |
| P-15 | Does the magnetometry bound exclude stray fields at the scale that matters for the superconductor? | ad hoc; Hou et al. [C-001] | Fig. 2b |

No core item was dropped. No user concerns (standard review).

## Part B: Reference triage

Record check: the identifiers used were matched with `verify_citations.py`.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [27] Wang et al. 2020 | basis for easy axis; spin-flop behaviour of CuMnAs | p. 5 | matches | none | high |
| [22] Godinho et al. 2018 | basis of the Néel readout | pp. 2, 5 | matches | none | high |
| [28] Hou et al. 2023 | flux/vortex origin of SDE | p. 6 | matches | none | high |
| [29] Jiang et al. 2025 | flux origin of zero-field SDE | p. 6 | DOI not confirmed (no DOI printed; the DOI tried has no record); arXiv copy found | none found | high |
| [10] Sachin et al. 2026 | comparison; novelty | pp. 1, 6 | matches | none | medium |
| [30] Li et al. 2026 | stray-field mechanism | p. 6 | matches | none | medium |
| [25] Wadley et al. 2017 | interfacial-plane estimate | pp. 3, 7 | matches | none | medium |
| [15] Tang 2016, [16] Šmejkal 2017 | theory: broken T with spin degeneracy | p. 2 | matches | none | medium |
| [18] Wadley 2016, [19] Olejník 2018 | electrical writing | pp. 2, 6 | matches | none | low |

Background, low priority: [1]–[9], [11]–[14], [17], [20], [21], [23], [24], [26], [31]–[41]. Records checked for [1], [6], [8], [9], [23], [24], [26], [37] (all match); [9] carries a published correction (doi:10.1038/s41563-022-01340-z), and the paper uses it only as background [C-013, record only]. The others were not checked.

No placeholder citations. Relevant work not cited: none that the review relies on.
