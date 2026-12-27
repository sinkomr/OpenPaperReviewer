# 01 Checklist and reference triage

## Part A: Checklist

Techniques: suspended microbridge thermal transport (items written), MD with a machine-learned potential (items written), Raman/SEM/TEM/EELS (core cards only).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Data and location stated? | C-AVAILABILITY 1 | whole paper |
| P-2 | Code/analysis described well enough? | C-AVAILABILITY 2 | MD, fits |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY 1 | text, figs, SI |
| P-4 | Derived numbers recompute? | C-CONSISTENCY 2 | κ, R_c, MD |
| P-5 | Figures show what text says? | C-CONSISTENCY 3 | Figs. 3, 4 |
| P-6 | Separate panels, separate data? | C-CONSISTENCY 4 | Figs. 2, S2 |
| P-7 | Control where effect absent (residue-free, bare bridge)? | C-CONTROLS 1 | Figs. 3, S4 |
| P-8 | Blinding/randomization/fixed analysis? | C-CONTROLS 2 | measurements |
| P-9 | Ordinary alternatives tested by measurement? | C-CONTROLS 3 | residue attribution |
| P-10 | Processing described? | C-PROCESSING 1 | fits, correction |
| P-11 | Unprocessed data shown? | C-PROCESSING 2 | R_total, supported device |
| P-12 | Robust to processing choices? | C-PROCESSING 3 | correction factor, R_c |
| P-13 | Evidence in proportion to tier-3 claims? | C-EVIDENCE 1 | lower bound, substrate view |
| P-14 | Independent lines of evidence? | C-EVIDENCE 2 | headline claims |
| P-15 | Conclusions matched to results? | C-EVIDENCE 3 | abstract, conclusions |
| P-16 | Values beyond established limits? | C-EVIDENCE 4 | κ values |
| P-17 | Sample size and unit of replication? | C-STATISTICS 1 | Fig. 3 |
| P-18 | Effect sizes with uncertainties? | C-STATISTICS 2 | comparisons |
| P-19 | Exclusions and choices disclosed? | C-STATISTICS 3 | sample yield |
| P-20 | Scatter consistent with errors? | C-STATISTICS 4 | Fig. 2 |
| P-21 | Uncertainty stated? | C-UNCERTAINTY 1 | all quantities |
| P-22 | Uncertainty propagated? | C-UNCERTAINTY 2 | κ, supported κ |
| P-23 | Calibration (TCR, Q, G_beam) described? | C-UNCERTAINTY 3 | p10 |
| P-24 | Contact resistance separated from intrinsic resistance, with its assumptions (same R_c for all devices)? | ad hoc; Jo et al. 2015 [C-002] | Fig. 2 |
| P-25 | Heat balance, sensitivity and parasitic channels quantified? | ad hoc; Shi et al. 2003 [C-015] | SI 3 |
| P-26 | MLP force-error correction applied by per-system extrapolation? | ad hoc; Wu et al. 2024 [C-005] | p12 |

No core item dropped.

## Part B: Reference triage

Record check by `verify_citations.py` on DOIs found through Crossref (51 references; DOIs are not printed in the paper).

| Ref | Role | Cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 11 Pettes 2011 | comparison for the headline value | p9 | matches | none found | high |
| 7 Jang 2010 | part of literature range | p2 | matches | none found | high |
| 21 Wang 2013 | contamination suppresses κ | p2, p4 | matches | none found | high |
| 50 Wu 2024 | basis of MD correction | p12 | matches | none found | high |
| 40 Chen 2013 | support for MD agreement | p7 | matches | none found | high |
| 14 Xu 2014 | width choice; size effect | p2, p4 | matches | none found | medium |
| 31 Bae 2013 | width choice | p4 | matches | none found | medium |
| 6, 32, 42, 43 | "prevailing view" on substrates | p9 | 6, 32, 42, 43 match | none found | medium |
| 16 Mercado 2021 | contamination | p2 | matches | none found | medium |
| 48 Rowe 2020 | training data | p11 | matches | erratum doi:10.1063/5.0091698 exists (content not read) | medium |

Other references (1–5, 8–10, 12, 13, 15, 17–20, 22–30, 33–39, 44–47, 49, 51): background or method, low priority. Ref 41 (Acta Physica Sinica) returned a title mismatch, probably because the registered title differs in form; refs 34 and 49 were not looked up successfully on the first pass (rate limit). No retraction notice was reported for any record looked up.

- Incomplete or placeholder citations: none found.
- Relevant work not cited: Jo et al., AIP Advances 5, 053206 (2015) [C-002], which re-analyses one suspended bilayer sample of ref 11 for contact resistance (730±60 W/(m·K)), adds a new air-annealed sample (880±60) and compares them with SiO2-supported bilayer graphene. A reader would expect it because the paper compares with ref 11 and discusses substrate versus residue.
