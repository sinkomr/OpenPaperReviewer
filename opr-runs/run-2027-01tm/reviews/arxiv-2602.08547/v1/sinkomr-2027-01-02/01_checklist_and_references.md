# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: resistivity under pressure (superconductivity), magnetoresistance and Hall analysis with a two-carrier model, and DFT. Ad hoc items are written for all three.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available, and the analysis repeatable? | C-AVAILABILITY | whole paper |
| P-2 | Do text, figures and values agree with each other? | C-CONSISTENCY | whole paper |
| P-3 | Can derived numbers be recomputed from the inputs? | C-CONSISTENCY | Figs. 2, 9, 12 |
| P-4 | Do figures show what the text says, with correct units? | C-CONSISTENCY | Figs. 2–9 |
| P-5 | Are panels presented as separate data distinct? | C-CONSISTENCY | Figs. 3, 4 |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS | Fig. 3h, Tc |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | §III–IV |
| P-8 | Is more than one kind of measurement behind each headline claim? | C-EVIDENCE | SC, compensation, structure |
| P-9 | Do conclusions match results in scope and strength? | C-EVIDENCE | abstract, §V |
| P-10 | Are any values beyond established limits? | C-EVIDENCE | Fig. 9 |
| P-11 | Are processing steps described and results robust to them? | C-PROCESSING | symmetrisation, fit window |
| P-12 | Is raw data shown for headline results? | C-PROCESSING | Fig. 11 |
| P-13 | Is the number of samples and loadings stated? | C-STATISTICS | §II |
| P-14 | Are fit uncertainties and parameter correlations given? | C-STATISTICS, C-UNCERTAINTY | Figs. 5, 6, 9 |
| P-15 | Are pressure and Tc uncertainties and criteria stated? | C-UNCERTAINTY | §II, §III.A |
| P-16 | Is superconductivity shown by zero resistance, field suppression of Tc, or diamagnetism? Benchmark: Zhou et al., doi:10.1073/pnas.1601262113, which reports zero resistance, field dependence and ac susceptibility for ZrTe5. | ad hoc | Fig. 2 inset |
| P-17 | Does the multi-carrier fit describe σxx (or zero-field ρ and MR) as well as σxy? Benchmark: Eguchi and Paschen, doi:10.1103/PhysRevB.99.165128. | ad hoc | Eq. 2, Figs. 9, 12 |
| P-18 | Is the fit tested for non-uniqueness of its four parameters? Same benchmark. | ad hoc | Eq. 2 |
| P-19 | Are relativistic pseudopotentials used for SOC? Benchmark: Giannozzi et al., doi:10.1088/1361-648X/aa8f79. | ad hoc | §II |
| P-20 | Is the DFT structure validated against measured lattice constants, and does it cover the phase present at each pressure? Benchmarks: Shahi et al., doi:10.1103/PhysRevX.8.021055; Zhou et al. | ad hoc | §III.C |

Dropped core items: protection against expectation (no allocation or scoring step); significance thresholds (no tests are used).

## Part B: Reference triage

Records were checked with `verify_citations.py` on 2027-01-02, using the DOIs linked in the PDF. All DOI records exist and first author and year agree. One field mismatch: [31] is cited as "High Pressure Research 18, 230" with the title "Development of an ultracompact cubic-anvil pressure apparatus for ultralow temperatures"; the record for the linked DOI 10.4131/jshpreview.18.230 is The Review of High Pressure Science and Technology 18, 230, "Development of Palm Cubic Anvil Apparatus for Low Temperature Physics". The script reported no correction or retraction on any record.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [25] Zhou 2016 | comparison; SC, structural transition, pressure calibration | §I, III.A, IV | matches | high |
| [32] Shahi 2018 | sample characterisation; experimental lattice constants; ambient MR | §II, III.B, III.C, IV | matches | high |
| [26] Mishra 2025 | reused data and bands; low-pressure results | §I–IV, App. D | matches | high |
| [41] Eguchi, Paschen | justification of two-band model | §IV | matches | high |
| [33] Osakabe | basis for pressure medium choice | §II | matches | medium |
| [37] Zhang ARPES | interpretation of Tp | §III.A | matches | medium |
| [11] Nayak, [12] Lv, [29] Santos-Cottin | literature statements on superconductivity | §I | matches | medium |
| [39] Gao | band-gap closure; lattice trend | §III.A, III.C | matches | medium |

Background, low priority (all records match apart from [31]): [1]–[10], [13]–[24], [27], [28], [30], [31], [34]–[36], [38], [40], [42].

Placeholder citations: none found.

Relevant work not cited: none named.
