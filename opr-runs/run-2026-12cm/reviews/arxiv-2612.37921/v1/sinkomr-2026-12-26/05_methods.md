# Phase 5: Methods deep-dive

## Topic 1: MTPS along the freezing direction

**What the paper does.** C-Therm Trident, 1-2 N, EPS verification mentioned (p. 5); 1 and 2 N compared (Fig. S13).

**What standard practice requires.** A reported check against a certified reference near the measured range, since the values are compared with the gas value to a few mW m⁻¹ K⁻¹ (unverified judgement).

**Assessment.** Gap. The contact-force test is good. The EPS result, repeat count per sample and absolute uncertainty are not given.

**Claims affected.** B-01, B-04, D-01.

**What would close it.** Reference value and reading; guarded-hot-plate cross-check.

## Topic 2: LFA perpendicular, three atmospheres

**What the paper does.** Au/Cr plus C on both faces, 2-3 mm slices, penetration model, N2, vacuum, He (p. 5-6).

**What standard practice requires.** Additivity of gas, solid and radiative terms as a check [C-001]; a Knudsen estimate.

**Assessment.** Running three atmospheres is a strong design. The results do not close: k(N2) − k(vac) is 2-5 where about 23 mW m⁻¹ K⁻¹ is expected, while k(He) − k(N2) is 82-108, about as expected. Radiation is not mentioned. Gold reaches roughly 100 µm into each face (Fig. S14, rough reading), which matters for α ∝ L²: if the effective thickness is shorter than measured by 5-10 %, α is overestimated by about 10-20 % (sign: biases high, not low). Heat capacity omits the gas (about 5 %, which biases k low).

**Claims affected.** B-01, B-06, B-10, C-01, C-03.

**What would close it.** Pressure sweep; two thicknesses; a coated low-density standard; detector traces with fits.

## Topic 3: Density, porosity, heat capacity

**What the paper does.** Mass over mould volume; wall densities and cp from [25], [26].

**What standard practice requires.** Measured dried dimensions.

**Assessment.** Gap. k⊥ scales with ρ, so a shrinkage error passes straight into it. Porosity arithmetic in Table S1 is correct.

**Claims affected.** A-01, B-01, B-06.

**What would close it.** Dimensions of every specimen; TGA for water and polymer content.

## Topic 4: Imaging (SEM, TEM, CT)

**What the paper does.** Cryo-fracture SEM with OrientationJ; TEM; µCT and nano-CT with stated resolution and thresholds.

**What standard practice requires.** Stated resolution and threshold dependence.

**Assessment.** Sound for morphology, and the CT limits are stated clearly. Wall-thickness sampling and Pt correction are not stated.

**Claims affected.** A-04, A-05, A-06.

**What would close it.** Sample counts; Pt correction.

## Topic 5: SAXS and XRD

**What the paper does.** Intact monoliths for SAXS; pressed pieces for XRD.

**What standard practice requires.** A quantified order parameter.

**Assessment.** Sound for stacking; orientation is quantified for 60/40 only.

**Claims affected.** A-08.

**What would close it.** Fitted widths for all four compositions.

## Topic 6: Consistency, statistics, availability

**What the paper does.** Error bars are standard deviations over two samples (Fig. 4). Data on request.

**What standard practice requires.** Repeat counts, consistent panels, deposited data.

**Assessment.** Gap: Fig. 4b and 4d disagree for two samples; two samples per point; no repository or code.

**Claims affected.** B-07, B-08.

**What would close it.** Corrected panel, per-sample values, deposited raw data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis detail and code | departs | Topics 2, 6 |
| P-3 | Reference samples shown | departs | B-05, D-04; Topic 1 |
| P-4 | Blinding, fixed analysis | not enough detail to tell | D-04 |
| P-5 | Alternatives tested | departs | C-03, C-04, C-10 |
| P-6 | Evidence for below-gas values | departs | D-01; Topic 1 |
| P-7 | Independent methods | complies (structure); departs (anisotropy) | A-02, A-07, B-09 |
| P-8 | Conclusions match results | departs | B-01, C-07, D-01 |
| P-9 | Limits acknowledged | departs | C-02, C-06, C-09 |
| P-10 | Internal consistency | departs | A-05, B-08 |
| P-11 | Sample numbers stated | departs | A-04; Topic 6 |
| P-12 | Effect sizes and uncertainties | complies | B-02, B-07 |
| P-13 | Uncertainty budget | departs | B-06; Topics 1-3 |
| P-14 | Processing described, raw shown | not enough detail to tell | Topic 2 |
| P-15 | Wall sampling and coating | departs | A-04 |
| P-16 | CT resolution and threshold | complies | A-06 |
| P-17 | Orientation quantified | departs | A-08 |
| P-18 | MTPS reference result | departs | Topic 1 |
| P-19 | Gas, solid, radiation consistency | departs | B-10, C-01, C-02 |

## Effect on verdicts

No verdict changed.
