# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: temperature-controlled Raman spectroscopy of the O-H stretch; band-area integration; thermodynamic analysis (entropy, enthalpy, latent heat) from band areas; aqueous CaCl2 sample preparation. Ad hoc items are written for all of them.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY 1-2 | Figs. 5-9 |
| P-2 | Does each derived quantity carry an uncertainty, carried through? | C-UNCERTAINTY 1-2 | Figs. 7-9 |
| P-3 | Are spectrometer, thermocouple and intensity response calibrated? | C-UNCERTAINTY 3 | p. 5 |
| P-4 | Is there a control in which the claimed intensity effect should be absent? | C-CONTROLS 1 | Fig. 7 |
| P-5 | Are ordinary alternatives for the 0 C intensity maximum tested? | C-CONTROLS 3 | pp. 8-9 |
| P-6 | Is every processing step (baseline, smoothing, derivative, integration) described and robust? | C-PROCESSING 1, 3 | Figs. 5-9 |
| P-7 | Do conclusions match results, with independent support? | C-EVIDENCE 2-3 | Abstract, p. 9 |
| P-8 | Do values lie beyond established limits? | C-EVIDENCE 4 | Fig. 9 |
| P-9 | Do text, captions, equations and figures agree, and can derived numbers be recomputed? | C-CONSISTENCY 1-3 | all |
| P-10 | Number of independent samples and repeats? | C-STATISTICS 1, 3 | Figs. 5-9 |
| P-11 | Are intensities at different temperatures comparable (power, focus, exposure, internal reference)? | ad hoc; unverified judgement | Figs. 5-7 |
| P-12 | Is the S_D marker defined as in the literature (asymmetric over symmetric)? | ad hoc; benchmark Pamula et al. 2025 [C-002] | Eq. (6), Fig. 7d |
| P-13 | Is the sample's assigned phase at each temperature consistent with the salt-water phase diagram? | ad hoc; benchmark Wang and Steiger 2025 [C-008] | Figs. 4, 6 |
| P-14 | Is a latent heat compared with the established value for ice (6.01 kJ/mol), in the same units? | ad hoc; benchmark Bokor and Tantos 2024, which quotes it [C-009] | Fig. 9 |
| P-15 | Are bands that do not belong to water identified? | ad hoc; unverified judgement | Fig. 6 |

Core-card items dropped: C-CONTROLS 2 (randomisation and blinding), C-EVIDENCE 1 as a separate item (covered by P-7), C-PROCESSING 2 (covered by P-1), C-STATISTICS 2 and 4 (no tests or scatter are reported), C-CONSISTENCY 4 (the spectra differ in fine detail as far as can be seen).

## Part B: Reference triage

Record check by `verify_citations.py` (run on the DOIs found through Crossref). No notices were reported for any record.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [2] Đuričković 2011 | basis of the S_D method; comparison | pp. 1, 6, 7 | matches | high |
| [3] Pamula 2025 | support for intensity change at melting | p. 1 | matches | high |
| [4] Smith 2004 | latent heat and hydrogen-bond rearrangement | p. 1 | matches | medium |
| [7] Smith 2005 | thermal population of vibrational states | p. 3 | matches | medium |
| [8] Long 2002 | source of Eq. (1) (textbook) | p. 3 | matches | low |
| [9] Sun and Zheng 2009 | source of four ice mode frequencies | p. 3 | matches | medium |
| [11] Erko 2011 | cited for calorimetry (DSC) | p. 9 | not looked up by the script (HTTP 429); the Crossref search record matches | medium |
| [12] Kumano 2007 | cited for calorimetry (DSC) | p. 9 | matches | medium |

Background, low priority, records match: [1], [5], [6]. [10] (textbook, Schroeder) has no identifier: not checked.

Incomplete citations: [10] gives no publisher; no "[ref]" placeholders. The Badger-Bauer type relation in the second use of Eq. (7) is stated with no citation.

Relevant work not cited: none named.
