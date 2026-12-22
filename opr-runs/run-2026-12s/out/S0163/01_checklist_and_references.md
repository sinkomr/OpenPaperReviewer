# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (none dropped as a whole; protection against expectation by blinding/randomisation is dropped as not applicable to this design).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data or an analysis description sufficient to redo the results? | C-AVAILABILITY | p9, Figs 2-9 |
| P-2 | Are headline quantities given with uncertainties, carried into derived values? | C-UNCERTAINTY | p8 energies |
| P-3 | Are instrument calibration and response stated? | C-UNCERTAINTY | p2-3 |
| P-4 | Is there a comparison in which the claimed effect should be absent? | C-CONTROLS | Table 1 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | p8 |
| P-6 | Are processing steps (fits, shifts, normalisation) described and robust? | C-PROCESSING | Figs 6-9 |
| P-7 | Is evidence in proportion, with independent lines, and conclusions matched to results? | C-EVIDENCE | abstract, p8-9 |
| P-8 | Do text, figures and conclusions agree; do numbers recompute? | C-CONSISTENCY | whole paper |
| P-9 | Is the number of wafers, spots and runs stated? | C-STATISTICS | p2 |

Techniques: PL power series, PR with line-shape fitting, PLE, MBE growth. Ad hoc items are written for PR fitting, PLE and the thermal-escape inference.

| Item | Question | Source | Benchmark |
|---|---|---|---|
| P-10 | Is the PR line-shape exponent justified, and are the energies stable against exponent, oscillator number and fit range? | ad hoc (PR) | Misiewicz et al. 2003 [C-005], not reached: unverified judgement |
| P-11 | Are wetting-layer and barrier transitions excluded before a feature is called a dot excited state? | ad hoc (PR) | Kudrawiec et al. 2007 [C-002] (wetting-layer transitions seen by modulation spectroscopy in InAs/InGaAlAs/InP) |
| P-12 | Is thermal escape shown by temperature-dependent PL or lifetime, with an activation energy? | ad hoc (escape) | Holewa et al. 2020 [C-003] |
| P-13 | Is the PLE normalised to excitation power and are its resonances resolved? | ad hoc (PLE) | unverified judgement |

## Part B: Reference triage

Record check by `verify_citations.py` (Crossref) on the references with a DOI. Ref [1] was reported as a first-author mismatch only because the record spells out the given name ("Gyoungwon Park" for "G. Park"); by hand it matches. No notices were reported by the lookup.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [10] | sole support for higher modal gain on InP; one support for O-band spectral matching | p1-2 | matches | high |
| [14] | basis of PR method and of exponent n=3 | p3, p8 | not checked (no DOI) | high |
| [17], [18] | continuum-of-states attribution of PLE slope | p6 | matches | medium |

Background, low priority (record matches; [1] by hand): [1]-[9], [11]-[13], [15], [16].

Incomplete or placeholder citations: none found. Ref [14] has no page range or DOI. Ref [18] concerns GaN dots and is used for a continuum effect in InAs dots.

Relevant work not cited: PR studies of ground and excited states, and of wetting-layer transitions, in InAs/InGaAlAs/InP nanostructures [C-001, C-002]; a reader would expect them beside the assignment of the features in sample C.
