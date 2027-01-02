# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-014 (14 sources). `verify_citations.py`: 14 records match (for C-014 the reference text's title was compared by hand and agrees in substance with the record, which adds a subtitle).

Opened again in this phase: C-001, C-002, C-003, C-006, C-007 (text copies read in Phase 4) and C-004, C-005, C-009, C-014 (abstracts at OpenAlex). For the other five (C-008, C-010, C-011, C-012, C-013) the recorded quotation and URL from Phase 4 were kept. C-013 (reference 35) supports no finding; its quotation does not settle the paper's use of it, and the synthesis says so. One unlisted mention of reference 32, which was not opened, was removed from the E-03 block.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, I-1: layer phase steps (Fig. 2a) | +0.27, +0.10, +0.28, +0.18, −0.44 (±0.05) | magnitudes 0.28, 0.10, 0.28, 0.16, 0.45 (opposite sign convention) | embedded image, six layer rows, Fourier phase at period 0.212 nm, half-heights of 5, 7, 9 px | yes |
| B-01: residuals | ABC-like about 0.16; alternation at least 0.28 | 0.164; 0.28 (better of the two phases), 0.32 (other) | r.m.s. of deviations from ±1/3, modulo 1 | yes |
| B-02: circled FFT spots against ±0.98/∓1.96 nm⁻¹ | within about 0.2 nm⁻¹, tilt 2.4° | 0.16 to 0.28 nm⁻¹, tilt 2.6° | spot centres in a 300 dpi rendering, 23 px per nm⁻¹ | no: now "about 0.3" |
| B-02: other FFT maxima | similar height (58–74 against 62–74) | circled about 255 and 165; others up to about 130 and 105 | grey levels along \|qx\| ≈ 4.9 nm⁻¹, ring pixels excluded | no: corrected |
| D-02: STS maxima (Fig. 4b) | −31.6, −16.7, −3.3, +12.1, +41 mV; 13.4 mV | −31.2, −16.7, −3.4, +12.0, +40.6; 13.3 mV | 5.71 px per mV from the tick marks | yes |
| D-02: suppression | near −10 mV | −9.9 mV | same | yes |
| D-04: lattice constant | 0.28–0.29 nm, off by about 15% | 0.283–0.291 nm, 15–18% | FFT of the embedded images, 5 Å bar gives a field of 4.03 nm; a = 2/(√3 q), q = 0.397–0.408 Å⁻¹ | yes, range widened |
| D-04: √3 amplitudes | topograph 0.03, 0.05, 0.008; map 0.16, 0.50, 0.24 | map 0.16, 0.50, 0.24; topograph peaks about 0.03–0.05, Bragg peaks themselves 1, 0.51, 0.13 | same | yes |
| D-05: inner/Bragg | 0.58 = 1/√3 | 0.58 | 0.232/0.399 | yes |
| Topic 1: SiC consumed | 17 layers 13 nm; 22 layers about 17 nm | 53.2 bilayers, 13.4 nm; 68.9, 17.4 nm | n × 3.82/1.22 × 0.252 nm | yes |
| B-05, I-2: UHV benchmark | single layer at 1250–1300 °C; about 6 layers above 1450 °C | as quoted in C-001 | on-axis 6H-SiC(0001), 2 min steps | yes; "on-axis" added to the synthesis |
| C-05: Dirac cone at 0.025 Å⁻¹ | about −0.16 eV | −0.165 eV | 6.6 × 0.025 | yes |

## 3. Quotations

All 33 claim texts were matched against the paper's text: 27 exactly; A-05, A-06, C-03, D-02, D-04 and D-07 failed only on line-break hyphens and symbols and match letter for letter once these are removed. Short quotations used in the defence pass ("representative local thickness", "comparable graphitization conditions", "correlated low-energy electronic structure", the p. 3 and p. 4 caveats) are in the text. Claim locations agree with the PDF pages, except A-01, which is on p. 1, not p. 2; corrected in the registry and block.

## 4. Consistency

Before the changes below, `build_claims.py` reported no differences between blocks, registry and `claims.json`. `claims.json` was rebuilt afterwards and the synthesis table edited to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | The control was treated under "comparable graphitization conditions"; details are in the Supporting Information | yes (block) | none (Major) | — |
| A-06 | Step-edge Si escape is established work; uniform final thickness can come from lateral growth; the conclusions need only simultaneity | partly | verdict Unsupported → Partially Supported; severity Major → Minor | p. 2, "Si preferentially escapes … [35–38]", supports the escape pathway; Conclusion (p. 4) states only that one anneal gives steps and graphene, so no conclusion rests on local accumulation |
| B-01 | The paper assigns only local signatures | no (added to I-1) | answered with evidence: the concern is the one region itself, with uneven steps (none) | — |
| B-02 | Registry (Fig. 2a) and FFT together favour ABC; assignment is local | no | verdict Unsupported → Partially Supported (Major) | Fig. 2a registry, a same-sense shift that Bernal alternation fits worse; p. 3, "local rhombohedral-stacking signatures". Discrimination by diffraction still lacks a Bernal simulation |
| B-05 | The paper says "representative local thickness"; ARPES shows a monotonic series; calibration is in the Supporting Information | partly (added to block) | none (Major): the Abstract drops the qualifier | — |
| B-06 | The caption calls them means; supplement may hold growth parameters | yes | none (Major): no n or spread is shown or described | — |
| C-06 | The wording is only "supporting assignment"; a flat, non-Dirac band is the ABC signature; stacking inhomogeneity is acknowledged | no | verdict Partially Supported → Supported; severity Major → none | p. 3, Fig. 3e,h,i and "stacking inhomogeneity may additionally affect the detailed line shape". The claim does not assert a unique or phase-pure assignment; the absent Bernal calculation is a missing optional comparison |
| D-02 | The two maxima are the tallest; p. 4 asks for spatial gap statistics as future work | partly | none (Major): the p. 4 limits concern the origin of an ordered state, not whether this pair is distinct from the other maxima | — |
| D-04 | √3 peaks at 30° are present whatever the length calibration; origin is already left open | no | verdict Partially Supported → Supported; severity Major → none (scale and single field kept as points in section 4) | Fig. 4e,f and p. 4, "STM/STS alone cannot uniquely distinguish …" |
| E-05 | "Platform" is forward-looking and p. 4 states the limits | yes | none (Major): the Conclusion still says "correlated" | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Other FFT maxima of similar height" overstated | Circled spots exceed the others modestly; values replaced | group_B, 05_methods, 06_synthesis | B-02 | yes (defence pass) |
| 2 | Defence pass changes | Verdicts and severities as in section 5; findings renumbered I-1 to I-5; group counts, tables and headline assessment updated | group_A–D, 06_synthesis, claims.json | A-06, B-02, C-06, D-04 | yes |
| 3 | Reference 29 substrate given only as "off-axis SiC" | 3C-SiC(111) on 2° off-axis 6H-SiC | group_B, group_E, 06_synthesis | B-01, E-05 | no |
| 4 | Benchmark's on-axis substrate not said in the synthesis | Added, with the reply that off-axis may grow thicker | 06_synthesis | B-05 | no |
| 5 | Uncited mention of reference 32 | Removed | group_E | E-03 | no |
| 6 | Verification line "partial" although every relied-on source is confirmed | "all"; note added to C-013 | 06_synthesis, run.json, citations.json | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all (several sources at abstract level only).
Sources still unverified and the statements that rest on them: none. Not verified by this phase: the Supporting Information (not available), raw images and spectra (measurements use published rasters), and the paper's references that the review does not rely on (for example reference 36).
