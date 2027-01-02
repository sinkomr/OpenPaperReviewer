# Checklist and reference triage

## Part A: Checklist

All seven core cards apply; none dropped. Ad hoc items were written for µSR, thermodynamics/magnetometry, CDW identification and DFT topology (transport is covered by the core cards).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis code or enough detail given? | C-AVAILABILITY | fits |
| P-3 | Same values of each quantity everywhere? | C-CONSISTENCY | Figs. 1, 4, Table S1 |
| P-4 | Do derived numbers recompute? | C-CONSISTENCY | pp. 11–13 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | all |
| P-6 | Are separate measurements separate data? | C-CONSISTENCY | Figs. 1, 4, S2 |
| P-7 | Is there a control where the effect is absent (normal state, ZF above Tc)? | C-CONTROLS | Figs. 4, S2 |
| P-8 | Steps against expectation bias? | C-CONTROLS | fits |
| P-9 | Are alternatives for headline interpretations tested? | C-CONTROLS | CDW, gap, topology |
| P-10 | Evidence strength matches claim size? | C-EVIDENCE | tier-2 claims |
| P-11 | More than one independent line per headline claim? | C-EVIDENCE | headlines |
| P-12 | Conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-13 | Values beyond established limits? | C-EVIDENCE | le vs interatomic spacing |
| P-14 | Processing steps described? | C-PROCESSING | Figs. 1, 4 |
| P-15 | Raw data shown for key results? | C-PROCESSING | Figs. 1, 4 |
| P-16 | Robust to processing choices? | C-PROCESSING | gap fits, HC2 extrapolation |
| P-17 | Number of independent samples stated? | C-STATISTICS | synthesis |
| P-18 | Effect sizes with uncertainties? | C-STATISTICS | Table S1 |
| P-19 | Analysis choices disclosed? | C-STATISTICS | fits, criteria |
| P-20 | Scatter consistent with error bars? | C-STATISTICS | Fig. 4c |
| P-21 | Are the TF-µSR field-dependence fits consistent with the stated HC2 and the vortex-lattice formula used? | ad hoc (C-002, Brandt 2003) | Fig. 4b,c |
| P-22 | Does the α-model gap agree with the measured jump? | ad hoc (C-006, Johnston 2013) | Fig. 1f |
| P-23 | Is the demagnetization correction consistent with shape or slope? | ad hoc (C-009, Prozorov and Kogan 2018) | Fig. 1c,d |
| P-24 | Is a CDW shown by a probe of the order (diffraction, superlattice, thermodynamics), not transport alone? | ad hoc (unverified judgement) | Fig. 1b |
| P-25 | Is the Z2 computation shown to be well defined (gap over the whole plane, WCC crossing traceable, all relevant planes)? | ad hoc (C-010, Soluyanov and Vanderbilt 2011) | Fig. 2e,f |

## Part B: Reference triage

Record checks by `verify_citations.py` on DOIs and arXiv ids: all resolve except [38] (no registry record for the ISIS data DOI). Flagged "year" mismatches ([3, 7, 15, 16, 21, 56, 63]) come from my truncated reference strings, not from the paper. No correction or retraction notice was reported. [25] is the supplement; [52] and [62] carry no DOI (not checked).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 57 (Brandt) | basis of µSR fit | p. 12 | matches | high |
| 46, 45 | prior structure of PtPb3Bi | p. 10 | matches | high |
| 20 (PtPb4) | HC2 comparison | pp. 1, 11 | matches | medium |
| 34 (Brahlek) | support for "strong electronic correlations" | p. 5 | matches | high |
| 35 (Abrikosov) | same claim; disorder in quasi-1D | p. 5 | matches | medium |
| 44 (Pb–Bi) | impurity in crystals | p. 10 | matches | low |
| 26 (Carrington–Manzano) | gap function | p. 4 | matches | low |
| 53 (McMillan) | λe-ph formula | p. 11 | matches | low |
| 63 (Uemura) | conventional/unconventional band | p. 13 | matches | low |

Background, low priority, records match: 1–19, 21–24, 27–33, 36, 37, 39–43, 47–51, 54–56, 58–61, 64. [38]: not found.

Incomplete citations: the SM note [25] reads "Refs. [39? –64]" (broken range). [38] names "PtPb4" in its title although the data are on PtPb3Bi.

Relevant work not cited: Lesser et al., arXiv:2510.07373 (v2, 2 April 2026), reports synthesis and superconductivity of PtPb3Bi (C-001). It appeared four days before this paper's v1.
