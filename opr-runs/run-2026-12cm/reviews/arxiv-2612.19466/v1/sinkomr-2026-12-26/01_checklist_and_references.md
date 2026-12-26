# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS. None dropped. Techniques: PV/PUND capacitor measurements, 4D-STEM phase/orientation mapping, synchrotron GIXRD texture, FeFET pulsed switching. Ad hoc items written for the last three (4D-STEM, GIXRD, FeFET).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available or described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Does each quantity carry an uncertainty? | C-UNCERTAINTY | Pr, FWHM, phase fractions, orientation |
| P-3 | Are controls (RTA comparison, zero-field) like-for-like? | C-CONTROLS | Figs. 1–4 |
| P-4 | Are ordinary alternatives to texture as the cause tested? | C-CONTROLS | pp. 4–7 |
| P-5 | Is every processing step described? | C-PROCESSING | Figs. 2, 3 |
| P-6 | Is each conclusion no stronger than its result? | C-EVIDENCE | abstract, p. 8 |
| P-7 | Do independent methods agree quantitatively? | C-EVIDENCE | Figs. 2, 3 |
| P-8 | Same values and samples everywhere; figures show what text says? | C-CONSISTENCY | whole paper |
| P-9 | Do separate panels show separate data? | C-CONSISTENCY | Fig. 1c, ED 2e, Fig. 4, ED 4 |
| P-10 | Number of devices, regions and grains stated, with selection rule? | C-STATISTICS | Figs. 1–4, ED 4 |
| P-11 | Are phase assignments in ~10 nm multiphase HZO validated (overlap, confidence)? | ad hoc; benchmark Baucom et al. 2024 (doi:10.1002/smtd.202400395), abstract: phases are structurally similar and hard to measure | Fig. 2 |
| P-12 | Is orientation statistics compared with the random-orientation expectation (\|cos θ\| uniform, mean 0.5)? | ad hoc; unverified judgement (solid-angle geometry, derived in the review) | Fig. 2f |
| P-13 | Do χ profiles peak where the claimed fiber axis predicts ((002) at normal, (111) at ~54°)? | ad hoc; unverified judgement (interplanar-angle geometry) | Fig. 3 |
| P-14 | Is the diffracting volume the same film state in both samples? | ad hoc; unverified judgement | Fig. 3 |
| P-15 | Are compared FeFETs read at equivalent operating points and made by stated processes? | ad hoc; unverified judgement | Fig. 4 |
| P-16 | Is device-to-device variability quantified on a population for both processes? | ad hoc; benchmark Ni et al. 2019 (doi:10.23919/VLSIT.2019.8776497), abstract: variation is a statistical, domain-number effect | Fig. 4, ED 4 |

## Part B: Reference triage

Record check by `verify_citations.py` (identifiers found by Crossref bibliographic search where not printed): all 40 records match.

| Ref | Role | Where | Record / notice | Priority |
|---|---|---|---|---|
| 17 | support for "field as supplement to thermal annealing" (prior work, novelty framing) | p. 3 | matches | high |
| 18 | same | p. 3 | matches | high |
| 19 | same | p. 3 | matches | medium |
| 20 | same | p. 3 | matches | high |
| 22 | sole support for discrete switching in narrow RTA FeFETs; pulse scheme | p. 7, Fig. 4f | matches | high |
| 2, 3 | variability of conventionally processed FeFETs | pp. 6–7 | matches | medium |
| 26 | basis of the as-deposited film | p. 3 | matches | medium |
| 31 | orientation metric | p. 5 | matches | medium |
| 12 | c-axis as polar direction of Pca21 | p. 2 | matches | medium |
| 15, 16 | prior field annealing in other materials | p. 3 | matches | medium |
| 27, 28 | origin of wake-up | p. 4 | matches | medium |

Background, low priority (records match): 1, 4–11, 13, 14, 21, 23–25, 29, 30, 32–40. Ref 23 carries a correction (doi:10.1038/s41928-018-0132-y); it is background only.

**Incomplete citations:** none found.

**Relevant work not cited:** H. Mulaosmanovic et al., "Switching kinetics in nanoscale hafnium oxide based ferroelectric field-effect transistors", ACS Appl. Mater. Interfaces (2017), doi:10.1021/acsami.6b13866: abrupt single-domain switching in ultrascaled FeFETs, which a reader would expect beside the claim of "previously unachievable dimensional scales".
