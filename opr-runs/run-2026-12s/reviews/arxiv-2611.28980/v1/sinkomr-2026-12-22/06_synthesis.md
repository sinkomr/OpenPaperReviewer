# Review of "Observation of nonadiabatic quantum tunneling in a driven correlated insulator"

| | |
|---|---|
| Paper | arXiv:2611.28980, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper pumps NiPS3 below its gap from 0.29 to 1.03 eV and reads the carrier yield from transient reflectivity and a coherent phonon. It claims tunneling-dominated excitation with multiphoton-like resonances blue-shifted by the ponderomotive energy, and calls this direct evidence of nonadiabatic tunneling. The multiphoton results (E^4 at 0.97 eV, E^6 at 0.71 eV), the step-like features at lower photon energy and the departure from lowest-order multiphoton field laws stand. The data are consistent with tunneling but do not identify it: at 0.38 and 0.42 eV the yields grow roughly as E^2 to E^2.5, which power laws describe about as well as the tunneling form. The headline claims survive only in this weaker form.

**In plain language.** The authors shine intense infrared pulses on a crystal and count the charges that appear. At higher photon energies the counts behave as expected when several photons team up. At lower energies the authors say electrons are tunneling through a barrier. The measurements fit that idea, but other explanations fit them too.

## 2. What the paper establishes

- Linear-absorption calibration at 2 eV and a 27 GHz acoustic mode (A-01, A-02).
- Two- and three-photon scaling with strong polarization anisotropy, and a crossover at Delta/2 (B-01 to B-04).
- At 0.56 eV the field dependence departs from four-photon scaling and fits the tunneling form, with a threshold of the expected size (C-02).
- Step-like rises near Delta/5 and Delta/6, blue-shifted from Delta/N (D-01, D-02).
- The signal persists above the Néel temperature (D-06).
- Model results: resonance-like peaks persist at gamma_K below 1 in the Hubbard simulation, with flattening at high order, and the Keldysh toy model shows dressed steps (E-01, E-03, E-05).

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The field dependence is consistent with tunneling but does not identify it (C-03, C-04, F-01, F-03)

The curves plotted in Fig. 3f,i have thresholds of about 4.6 and 9.3 MV/cm. On digitized points a free power law fits about as well (E^1.75 at 0.42 eV, E^2.2 to E^2.5 at 0.38 eV), and exponents near 2 also arise from one-photon absorption. Expected tunneling scales are about 50 MV/cm (many-body) to 185 MV/cm (two-band), vacuum [C-006, C-001]; the 0.56 eV curve (45.7) is near the first, the MIR curves are far below. Fifth- and sixth-order multiphoton laws are excluded, but sub-gap-state absorption, impulsive Raman drive, heating and saturation are not. The "tunneling-dominated" and "direct evidence" claims, and the stated reach to gamma_K about 0.3, should be narrowed to consistency. Would resolve it: MIR field scans over a wider range with a resolved exponential, and a sub-threshold control.

#### I-2: The Keldysh parameter depends on the length scale chosen (C-01)

With the paper's own m* and Delta (its Eq. 23), gamma_K is about 1.2-2.9 rather than 0.3-0.8. The xi = 1.96a used differs from the xi about a of the cited theory [C-003], and the plotted axes imply different xi in different panels (9.6 and 11.4 angstrom between Figs. 2e and 3a). The SI calls gamma_K an estimate, but the text still concludes tunneling from gamma_K < 1. "Crossover regime" survives; "gamma_K < 1" does not follow. Would resolve it: an independent estimate of xi.

#### I-3: MIR isotropy does not corroborate tunneling (C-08)

Isotropy holds only within 11-15%, comparable to the 16-17% modulation seen at 0.56 eV, and it also suits backgrounds. Would resolve it: polarization scans with about 3% noise.

#### I-4: The ponderomotive origin of the shift is untested (D-03)

No scan varies the field, so the E^2 dependence of the shift is not shown. The size is compatible with E_p if each threshold is read at the start of its rise; read at half height the shifts (about 75, 50, 58 meV) exceed the predicted 18, 41, 52 meV. Would resolve it: each step at two or more fields.

#### I-5: Simulations do not show the claimed blueshift with field (E-04)

The paper reports redshifted edges at high field. Some high-order peaks sit above Delta/N, but this is not analysed. Would resolve it: simulated threshold position versus field.

## 4. Minor and cosmetic points

- Pump duration: methods 100 fs; SI 75 fs (NIR), 125 fs (MIR) (A-04).
- The two proxies are not independent and are cross-checked only outside the MIR (A-03).
- Quoted threshold fields 6.57 and 7.53 MV/cm do not correspond to the plotted curves, which give about 45.7 and 4.6; the third (9.02) is close (C-05).
- Frequency-dependent threshold "aligns" with theory without a comparison (C-06).
- At 0.56 eV the anisotropy is reduced, with 17% and 16% harmonics remaining (C-07).
- Avalanche bound borrows another material's threshold (C-09).
- No threshold criterion or uncertainties behind the "quantitative agreement" (D-04).
- Temperature series cannot support a resonance position (D-05).
- Simulated exponents in Fig. 4c are about 3.6 and 4.6, not 4 and 6 (E-02).
- Agreement with Keldysh theory is qualitative only (F-02).
- No tunneling timescale is measured (F-04).
- Prior work described as covering separate regions only (F-05).
- No data or code deposited (F-06).
- No four-photon scan; no sample or repeat count; error bars undefined.

## 6. References

Refs. [12] and [22] support their use. [13] supports in part (it covers the crossover continuously). [36] supports the simulation method but takes xi about a. [35] supports the masses in part; its record lists a correction that was not read. SI [17] supports the definition for a 1D model. SI [33] could not be judged from its abstract. Other references were not checked.

## 7. Methods

Calibration at an above-gap energy, polarization scans, a temperature series and an open Gaussian-averaging study are sound practice. Gaps: MIR field calibration and durations, one-sided fit comparison, no threshold criterion, no background control, no replication statement, no data.

## 8. What would settle the open questions

1. (Smallest set for I-1) MIR field scans over about a decade with free-exponent fits, plus a control for non-carrier and defect signals.
2. Each step measured at two or more fields, including Delta/4 if the source allows.
3. Corrected threshold table with uncertainties and deposited data.
4. An independent estimate of xi.
5. Simulated threshold position versus field.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: gamma_K below 1, crossover regime | established in part |
| C-04: tunneling-dominated mechanism | established in part |
| D-01: step-like features at low photon energy | established |
| D-02: blueshift from Delta/N | established |
| D-03: ponderomotive origin | established in part |
| E-04: simulations capture the trends | established in part |
| F-01: direct evidence of nonadiabatic tunneling | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Linear scaling at 2 eV | 1 | Supported | none | High |
| A-02 | Phonon assignment | 1 | Supported | none | Medium |
| A-03 | Two proxies used interchangeably | 2 | Partially Supported | Minor | Medium |
| A-04 | Pump pulse duration | 1 | Contradicted | Minor | High |
| B-01 | Two-photon scaling | 1 | Supported | none | High |
| B-02 | Three-photon scaling | 1 | Supported | none | High |
| B-03 | Crossover at Delta/2 | 2 | Supported | none | Medium |
| B-04 | Multiphoton anisotropy | 1 | Supported | none | High |
| C-01 | Keldysh parameter below one | 2 | Partially Supported | Major | Medium |
| C-02 | 0.56 eV tunneling form | 2 | Supported | none | Medium |
| C-03 | MIR data follow tunneling form | 2 | Partially Supported | Major | Medium |
| C-04 | Tunneling-dominated mechanism | 3 | Partially Supported | Major | Medium |
| C-05 | Quoted threshold fields | 2 | Contradicted | Minor | High |
| C-06 | Frequency-dependent threshold | 2 | Unsupported | Minor | Medium |
| C-07 | Anisotropy suppressed at 0.56 eV | 2 | Partially Supported | Minor | High |
| C-08 | MIR isotropy | 2 | Partially Supported | Major | Medium |
| C-09 | Avalanche is minor | 2 | Partially Supported | Minor | Medium |
| D-01 | Steps near Delta/5 and Delta/6 | 2 | Supported | none | Medium |
| D-02 | Resonances blue-shifted | 2 | Supported | none | Medium |
| D-03 | Ponderomotive origin | 2 | Partially Supported | Major | Medium |
| D-04 | Quantitative threshold agreement | 2 | Partially Supported | Minor | Medium |
| D-05 | Temperature data support the assignment | 2 | Partially Supported | Minor | Medium |
| D-06 | Signal persists above T_N | 1 | Supported | none | Medium |
| E-01 | Simulated resonances persist | 2 | Supported | none | Medium |
| E-02 | Simulated exponents | 1 | Partially Supported | Minor | Medium |
| E-03 | Near-plateau of amplitudes | 2 | Supported | none | Medium |
| E-04 | Simulations reproduce the trends | 2 | Partially Supported | Major | Medium |
| E-05 | Keldysh toy model | 1 | Supported | none | Medium |
| F-01 | Direct evidence of nonadiabatic tunneling | 3 | Partially Supported | Major | Medium |
| F-02 | Agreement with Keldysh theory | 2 | Partially Supported | Minor | Medium |
| F-03 | Robust to gamma_K about 0.3 | 2 | Unsupported | Major | Medium |
| F-04 | A finite nonadiabatic timescale observed | 3 | Unsupported | Minor | High |
| F-05 | Prior work only saw separate regions | 2 | Partially Supported | Minor | Medium |
| F-06 | Data availability | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al., PNAS (2025) | full_text | confirmed |
| C-002 | Li et al., PRL (2022) | full_text | confirmed |
| C-003 | Andrei et al., arXiv:2505.15343 | full_text | confirmed |
| C-004 | Kim et al., PRL (2018) | full_text | confirmed |
| C-005 | Lane and Zhu, PRB (2020) | full_text | confirmed |
| C-006 | Oka, PRB (2012) | full_text | confirmed |
| C-007 | Rajeev et al., PRL (2009) | abstract | unverified |

## Appendix C: Limits of this review

Data points were digitized by eye from rendered panels and the fitted curves of Fig. 3c,f,i read from the PDF vector paths; no raw data exist. Fit ranges are indicative and ignore field errors; at 0.38 eV they depend on the weighting. Ref. SI [33] was read only as an abstract; arXiv versions were read in place of journal versions. The correction listed for ref. [35] was not read. Other references were not checked. The frequency-dependence estimate in C-06 uses a recalled formula.
