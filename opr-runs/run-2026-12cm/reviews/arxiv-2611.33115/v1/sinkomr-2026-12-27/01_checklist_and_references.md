# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: SQUID (MPMS) magnetometry, scanning NV magnetometry, structural phase identification (XRD, electron diffraction, EDS), XPS. Ad hoc items were written for all four. DFT is covered by the core cards and by claims.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and Source Data available? | C-AVAILABILITY | p. 21 |
| P-2 | Is the analysis (normalization, NV reconstruction, XPS fits) described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | Methods |
| P-3 | Do headline quantities carry uncertainties with their components? | C-UNCERTAINTY | pp. 13-14 |
| P-4 | Are calibrations described (XPS charge reference, NV bias, MPMS)? | C-UNCERTAINTY | Methods |
| P-5 | Are there controls in which the signal should be absent (bare substrate, holder, non-magnetic reference)? | C-CONTROLS | pp. 11-13 |
| P-6 | Is each ordinary alternative to the magnetic interpretation tested by a measurement? | C-CONTROLS | pp. 11-16 |
| P-7 | Are background subtraction, normalization and guide lines described? | C-PROCESSING | Fig. 4, 5 |
| P-8 | Is the evidence proportionate to the tier-3 ranking claim on TC? | C-EVIDENCE | p. 11 |
| P-9 | Do independent methods support each headline claim? | C-EVIDENCE | pp. 11-13 |
| P-10 | Do the abstract and conclusion go beyond the results? | C-EVIDENCE | abstract, pp. 18 |
| P-11 | Are sample names, compositions and values the same everywhere? | C-CONSISTENCY | whole paper |
| P-12 | Do derived numbers and figures agree with each other and with the text? | C-CONSISTENCY | Figs. 4, 5 |
| P-13 | Is the number of independent batches, flakes and regions stated? | C-STATISTICS | whole paper |
| P-14 | Was the SQUID signal protected against substrate, holder and ferromagnetic contamination at the 1e-5 emu level? | ad hoc (SQUID); benchmark C-001 | p. 13, p. 20 |
| P-15 | Is a Curie temperature obtained from M(T) measured beyond the transition? | ad hoc (SQUID); unverified judgement | pp. 11-13 |
| P-16 | Is a magnetization vector map from one NV field component shown with its assumptions? | ad hoc (NV); benchmark C-003 | p. 11 |
| P-17 | Are NV pixel size, scan size, stand-off and bias stated consistently? | ad hoc (NV); unverified judgement | pp. 11, 13, 20 |
| P-18 | Is the phase identified by indexing or refinement, with layer spacing and stacking? | ad hoc (structure); unverified judgement | p. 9-10 |
| P-19 | Does the measured stoichiometry agree with the structure type claimed? | ad hoc (structure); logic | pp. 5-8 |
| P-20 | Are XPS energies charge-referenced and compared with values for sulfides and oxides? | ad hoc (XPS); benchmark C-004 (one value) | p. 9 |

Dropped from the core cards: protection against expectation (blinding, randomization), effect-size thresholds and stopping rules, image-duplication across samples beyond the check in P-12. They do not apply in that form to this materials study.

## Part B: Reference triage

All 60 references were looked up by DOI in this run (Crossref, `verify_citations.py`): 60 of 60 records match. Two carry notices: ref. 30 (erratum, doi:10.1016/j.revmat.2026.100323) and ref. 31 (correction). Both are background references for the statement that exchange paths tune TC; neither notice was opened, and no finding rests on either reference.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 22 | Prior HE-TMD synthesis; sole support for the molten-salt route | p. 2-3 | matches | high |
| 26 | Prior SSR synthesis; compositions | p. 2 | matches | high |
| 32 | Sole support for "high entropy raises TC stability" | p. 3 | matches | high |
| 46 | Sole support for charge-compensating S2-x | p. 10 | matches | high |
| 50 | Magnetism of VS2 parent | p. 14 | matches | medium |
| 58, 59, 60 | Basis of the DFT+U parameters | p. 20 | matches | medium |
| 23 | Support for CVT growth of HE-TMDs | p. 2 | matches | low |
| 51, 52, 53 | Magnetic order of parent sulfides | p. 14 | matches | low |
| 41, 42 | Lattice distortion | p. 7 | matches | low |

Background, low priority (all records match): 1-21, 24, 25, 27-29, 30 (notice), 31 (notice), 33-40, 43-45, 47-49, 54-57.

Incomplete or placeholder citations: none in the text. Ref. 36 is cited with "n/a" volume and ref. 54 ends in a doubled full stop.

Relevant work not cited:
- Qu et al. 2023, a high-entropy layered disulfide containing Mn and Cr from a single-source precursor route (C-005). A reader would expect it beside the statements that only SSR and CVT have been used and that only group 4-6 metals have been incorporated.
- Chen et al., arXiv:2102.10306, FeCoCrNiMn intercalated between TiS2 and TiSe2 slabs, with spin-glass behaviour (C-007). It bears on both the novelty statement and the spin-glass question.
