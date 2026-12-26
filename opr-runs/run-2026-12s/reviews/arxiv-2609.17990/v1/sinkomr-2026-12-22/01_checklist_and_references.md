# 01 Checklist and reference triage

## Part A: Checklist

No core card was dropped. C-CONTROLS "protection against expectation" (randomization, blinding) does not apply to these instrumental measurements and was dropped. Ad hoc items were written for SPS/thermoreflectance, van der Pauw resistivity and Wiedemann-Franz analysis.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and supplement available? | C-AVAILABILITY | whole paper |
| P-2 | Is the fit/analysis described enough to repeat? | C-AVAILABILITY | II.A, WF model |
| P-3 | Does each quantity carry an uncertainty with its origin? | C-UNCERTAINTY | Figs. 4-6, Table 2 |
| P-4 | Are input uncertainties (thickness, spot size) carried through? | C-UNCERTAINTY | Table 2, L_app |
| P-5 | Are calibrations described (r0, h, thermometry)? | C-UNCERTAINTY | II.A, II.C |
| P-6 | Is there a reference sample or bulk control? | C-CONTROLS | SPS, van der Pauw |
| P-7 | Are ordinary alternatives tested by measurement (phase, grain size, phonons)? | C-CONTROLS | III |
| P-8 | Is each processing step stated (normalization, fit window)? | C-PROCESSING | II.A |
| P-9 | Do results survive other choices (rho0, G, isotropy)? | C-PROCESSING | III |
| P-10 | Is the evidence proportionate to the claims? | C-EVIDENCE | III, IV |
| P-11 | Do two independent methods support headline results? | C-EVIDENCE | k_m |
| P-12 | Do conclusions match results? | C-EVIDENCE | abstract, IV |
| P-13 | Do values exceed established limits? | C-EVIDENCE | Ta rho(T), L_app |
| P-14 | Same samples and values everywhere? | C-CONSISTENCY | text vs figures |
| P-15 | Can quoted percentages be recomputed? | C-CONSISTENCY | III.B, III.E |
| P-16 | Do figures show what the text says? | C-CONSISTENCY | Figs. 4-6 |
| P-17 | Are separate panels separate data? | C-CONSISTENCY | Figs. 2-6 |
| P-18 | Number of independent films per condition stated? | C-STATISTICS | II.B |
| P-19 | Are effect sizes compared with uncertainties? | C-STATISTICS | III.E |
| P-20 | Is the scatter in keeping with the error bars? | C-STATISTICS | C_m panels |
| P-21 | Are sensitivities shown for every fitted and influential fixed parameter? | ad hoc (SPS); benchmark C-005 | Figs. 2-3 |
| P-22 | Is the volumetric heat capacity or thickness independently fixed, given their correlation? | ad hoc (SPS); benchmark C-005 | II.A |
| P-23 | Is the sheet-resistance measurement validated (contacts, uniformity, reciprocity)? | ad hoc (van der Pauw); unverified judgement | II.C |
| P-24 | Is the measured Lorenz number compared with the bulk metal's own value and with the elastic/inelastic expectation? | ad hoc (WF); benchmarks C-001, C-002 | III.D |
| P-25 | Is a negative or small dρ/dT expected at the measured resistivity addressed? | ad hoc (WF/transport); benchmarks C-003, C-004 | III.C |

## Part B: Reference triage

Record checks: `verify_citations.py` on the 48 references with a Crossref DOI found by bibliographic search: all 48 first-author/year matches; no notices reported. Refs. 26, 33, 42, 44 have no usable DOI for the cited item (26: not found in Crossref; 33, 42, 44: books) and are not checked.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 22 | basis: when WF holds | Intro | matches | high |
| 51 | theoretical basis for L_app above L0 (Ti) | III.D | matches | high |
| 52 | same | III.D | matches | high |
| 29, 35 | Al films approach bulk k | II.B; 29 also method | matches | high |
| 36 | sputtered Al has reduced k | II.B | matches | high |
| 45 | grain-boundary and defect scattering in sputtered Al | III.B | matches | high |
| 37, 38, 39 | beta-Ta formation and resistivity | II.B | matches | high (37, 38) |
| 40, 41 | alpha-Ti formation | II.B | matches | medium |
| 30, 31, 32, 34 | SPS method basis | II.A | matches | medium |
| 5 | Mayadas-Shatzkes model | III.C | matches | medium |
| 7, 49, 50 | film-specific scattering changes L | III.D | matches | medium |
| 43, 46, 47 | bulk resistivity | Figs. 4-6 | matches | medium |
| 28 | phonons in Ru, W | Intro | matches | medium |
| 23, 25, 26, 27 | Lorenz numbers in films | Intro | 26 not checked; others match | low |

Background (low): 1-4, 6, 8-21, 24, 33, 42, 44, 48.

Incomplete citations: none seen. Ref. 48 is listed but no citation of it was found in the main text.

Relevant work not cited: none claimed.
