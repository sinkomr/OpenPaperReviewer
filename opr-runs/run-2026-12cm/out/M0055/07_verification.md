# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review files, not the reasoning behind them)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-020 | Irifune et al. (2004) | metadata | could not open | | stays unverified; no verdict or severity rests on it |

Valid: C-001 to C-019 and C-021 to C-025 (24 sources).

Record lookup (verify_citations.py): 25 of 25 match. For C-010 and C-025 the script did not find the full title in the reference text; the reference gives a shortened form of the recorded title. All 17 quotations recorded at abstract level were found again in the abstract served by OpenAlex or Europe PMC. All 7 full-text quotations (C-004, C-007, C-010, C-013, C-016, C-017, C-021) were found in the downloaded copies.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-2, C-02: 50 GPa component centres | 1.967, 2.049, 2.083, 2.120 Å | 1.972, 2.052, 2.084, 2.124 Å | vector paths; d = 1.9 + (x − 338.94)/247.33 from the panel's ticks | no, by up to 0.005 Å; corrected |
| I-2, C-02: positions required by Table 1 | 1.930, 2.074, 2.078, 2.179 Å | same | hexagonal and cubic d-spacing formulas | yes |
| I-2, C-02: HD share of areas, 50 GPa | 85 % (86 % with structure factors) | 85 % (86 %) | HD (258 + 625 + 675) / total 1825; per-mass HD line strength 0.98 of CD (111) | yes |
| I-2, C-02, D-02: HD share of areas, 25 GPa | 37 % (38 %) | 39 % (40 %) | HD (67.7 + 24.0 + 49.8) / (141.5 + 222.3); HD line strength 0.96 | within 2 points; restated |
| C-06: CD share at 25 GPa | 63 % | 61 % | 222.3 / 363.8 | restated |
| C-06: (100):(002):(101) | 1.14:1:0.44 (ordered 1.8:1:1) | 1.08:1:0.41; 1.14:1:0.44 if the (002) tail offset is removed | areas in d-space | restated as about 1.1:1:0.4 |
| I-1, D-03: Fig. 5a line | about 2230–2300 K "through" the 25–42 GPa samples | flat at 2230 K, 2300 K at 47 GPa, about 2420 K at 52 GPa; pie centres 2255 K and 2285 K | teal pixels of the embedded raster, calibrated on the axis ticks | reading incomplete; see section 6 |
| D-02: 50 % crossover | 46 GPa | 46.3 GPa | 42 + 8 × 20.9/39.3 | yes |
| C-07: steps | 39.3 and 10.2 points | same | Table 1 | yes |
| C-11: c against Yagi | 2.7 combined uncertainties | 2.7 | 0.016 / √(0.005² + 0.003²) | yes |
| C-12: CD cell | 0.7 %, 2.9 combined uncertainties | 0.70 %, 2.9 | 0.025 / √(0.007² + 0.005²) | yes |

The conversion from component areas treats area in d-spacing as intensity. Allowing for the factor d² between area in d and in scattering angle changes the HD shares by less than one point.

## 3. Quotations

All 40 claim texts were matched mechanically against the paper's text: 37 exactly. C-10 and E-07 (broken by a page number) and D-03 (broken by a hyphenated line end in the Fig. 5 caption) were checked by hand and are verbatim.

## 4. Consistency

claims.json was built from the registry and the scrutiny blocks; the validator compares it with the synthesis table. No difference remains after the corrections below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The Conclusions claim only a boundary between formation regimes along one isotherm, and Table 1 brackets a change of majority between 42 and 50 GPa | yes: that narrower statement is D-02. It is a formation outcome of a metastable phase at one temperature, not a phase boundary | none; stays Critical | — |
| D-03 | The line lies just below the CD-dominated samples and above the HD-dominated one, and crosses 2300 K between 42 and 50 GPa, as Table 1 requires | no | verdict changed from Contradicted to Unsupported; severity stays Critical because one crossing does not fix a line in P–T | Fig. 5a and Table 1: the data do not contradict the line; its level, slope and shape remain without support |
| C-02 | R factors are low and Fig. 4(b) is only illustrative | yes, Topic on XRD and I-2 | none; stays Major | — |
| C-03 | All five values rise in order | yes: no uncertainties or repeats | none; stays Major | — |
| C-05 | Shoulders at HD positions grow | yes: narrower form given | none; stays Major | — |
| C-06 | The sentence describes the drawn curves correctly | yes: the curves do not match the refined cells, so the fraction claim lacks its second line of support | none; stays Major | — |
| C-09 | The paper says only that the spectra are consistent with HD modes, and uses them as further support | partly | severity lowered from Major to Minor | Sec. 3.2 (Raman offered as further support); the Abstract and Conclusions rest on XRD refinement alone, and the trend in the Raman spectra (C-08) stands, so every conclusion survives without the mode assignment |
| D-02 | Table 1 puts the change of majority between 42 and 50 GPa | yes: the pressure depends on one sample and one model | none; stays Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 said the line runs along points on one side of 50 % and is contradicted. It crosses 2300 K at about 47 GPa, and marker-to-line offsets are inside ±100 K | Rewritten: the line is consistent with Table 1 at 2300 K and unconstrained elsewhere; headline assessment "not established"; summary, I-1 and Methods updated | group_D, 06, 05 | D-03 | yes: Contradicted to Unsupported |
| 2 | C-09 severity too high | Major to Minor; issue I-4 moved to the Minor list | group_C, 06 | C-09 | severity only |
| 3 | Fig. 4(b) centres off by up to 0.005 Å; 25 GPa shares and area ratios restated | Values replaced everywhere | 00, group_C, group_D, 06 | C-02, C-06, D-02 | no |
| 4 | Ref. [29] preprint A1g range given as 1300–1310 cm⁻¹ omitted a quoted 1280 cm⁻¹ | 1280–1310; E2g 1207–1221; difference "65 cm⁻¹ or more" | group_C, 06 | C-09 | no |
| 5 | Synthesis attributed "similar broad spectra" from disordered sp³ carbon and stacking disorder to C-017, which reports weak features near 1250 cm⁻¹ from stacking disorder | Restated as what the source says | 06 | C-09 | no |
| 6 | An HD-only feature given as 1.90 Å | 1.93 Å | group_C | C-05 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-020 (Irifune et al.), reached only as a record. The review says that the grey curve in Fig. 5(a) is attributed to it and that the curve's origin was not checked.

Not checked in this phase: values read from raster plots that no Critical or Major finding rests on (for example the B-02 and B-06 readings).
