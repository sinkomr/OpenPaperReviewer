# Methods deep-dive

## Topic 1: KPFM imaging and potential steps

**What the paper does.** FM-KPFM with Pt/Ir tips, 2.5 V AC at 7 kHz (SI S6); mosaics, histograms, line profiles and point bias parabolas (Figs. 1, 2, S2-S6).

**What standard practice requires.** Stated environment and tip reference for absolute values; step heights with spread over areas and samples; per-interface steps compared with known values [C-006].

**Assessment.** Sound for relative contrast: two independent read-outs agree (line profiles and bias parabolas). Gaps: no environment or tip work function (absolute levels range from about -2.8 V in Fig. S5c to near zero in Fig. S3, unexplained); no uncertainty; the Fig. S3 annotation (80 mV) differs from its own maxima (89 mV).

**Claims affected.** B-04, B-06.

**What would close it.** State environment and tip calibration; tabulate steps over several areas.

## Topic 2: Raman mapping and the doping and strain reading

**What the paper does.** 532 nm maps fitted with four Lorentzians (Figs. 3, S7); monolayer intensity ratios (Fig. 4); peak positions before and after transfer (Fig. 5d).

**What standard practice requires.** Separation of strain and doping using correlated A1 and E positions [C-010]; A1 is doping sensitive [C-002]; strain rates [C-005].

**Assessment.** The A1 map correlation is real (this review's cross-correlation, r = 0.50) and the monolayer ratio separates the groups. Gaps: no A1-E correlation analysis; map step and integration time unstated; ratio definition and error bars unstated; the doping argument uses a noise-limited null.

**Claims affected.** C-01, C-03, E-04.

**What would close it.** Pixel-wise A1-E analysis with fit uncertainties.

## Topic 3: Controls for the origin of the domains

**What the paper does.** Compares patterned and pattern-free Au samples; removes Au and redeposits (Figs. 4, 5, S12, S13).

**What standard practice requires.** A condition where the claimed cause is absent: the same crystal exfoliated without Au [C-001]; a sham treatment for the removal process.

**Assessment.** The within-Au comparison is a good natural comparison. Gaps: no non-Au exfoliation; no sham etch or thermal control; deposition method varied and not assigned.

**Claims affected.** E-05, F-01, F-02, F-03.

**What would close it.** Parallel exfoliation on SiO2 or PDMS; wet and thermal steps on intact Au; structural or lateral-force probe after removal.

## Topic 4: Sample numbers and selection

**What the paper does.** Says patterns vary between samples; shows 5 patterned and 4 pattern-free monolayer spectra.

**What standard practice requires.** Number of preparations, fraction patterned, classification rule.

**Assessment.** Gap: none of these is stated. The ratio comparison itself has complete separation (p = 0.016, two-sided exact rank test).

**Claims affected.** A-01, A-03, D-03.

**What would close it.** A sample table.

## Topic 5: Length scales of the proposed moiré

**What the paper does.** Attributes triangles to possible moiré reconstruction from strain or twist.

**What standard practice requires.** Period and mismatch consistent with each other: period about a/sqrt(θ² + ε²).

**Assessment.** Gap. For 1 µm, θ and ε must be below about 3e-4; a 1% interlayer strain difference gives about 32 nm (0.316 nm / 0.01). See F-04.

**Claims affected.** F-04, G-02.

**What would close it.** Layer-resolved strain or diffraction measurement in a triangular region.

## Topic 6: Availability and processing

**What the paper does.** No data or code statement; mosaics assembled from multiple scans.

**What standard practice requires.** Data availability statement; flattening and stitching steps described.

**Assessment.** Gap: both absent. No feature judged here depends on the processing as far as the images show.

**Claims affected.** none.

**What would close it.** Deposit raw scans and spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis repeatable | not enough detail to tell | Topic 2, 6 |
| P-3 | uncertainties on values | departs | B-04; Topic 1 |
| P-4 | calibration described | departs | Topic 1 |
| P-5 | propagation to derived values | departs | E-04; Topic 2 |
| P-6 | control without effect | departs | F-01, F-02; Topic 3 |
| P-7 | blinding of grouping | not enough detail to tell | D-03 |
| P-8 | alternatives measured | departs | F-02, F-04 |
| P-9 | processing described | departs | Topic 6 |
| P-10 | raw data shown | not enough detail to tell | C-01 |
| P-11 | proportionate evidence | departs | F-04, G-02 |
| P-12 | independent evidence lines | complies | C-01, B-08 |
| P-13 | conclusions match results | departs | F-02, F-04 |
| P-14 | values beyond limits | complies | B-03, B-04 |
| P-15 | consistent samples | not enough detail to tell | A-01; Topic 4 |
| P-16 | numbers recomputed | departs | B-04 |
| P-17 | figures show what text says | departs | A-03 |
| P-18 | panels show different data | complies | no duplication noticed in viewed panels; Figs. S1 and S2 share a flake and its optical image |
| P-19 | numbers of samples | departs | Topic 4 |
| P-20 | effect sizes | complies | D-02 |
| P-21 | selection rules | departs | Topic 4 |
| P-22 | scatter consistent | complies | D-02 |
| P-23 | non-Au comparison | departs | F-01; Topic 3 |
| P-24 | per-interface steps | complies | B-03, B-05 |
| P-25 | strain-doping separation | departs | C-03, E-04; Topic 2 |
| P-26 | doping excluded | departs | C-03 |
| P-27 | Au surface condition controlled | departs | D-04; Topic 4 |

## Effect on verdicts

No verdict changed.
