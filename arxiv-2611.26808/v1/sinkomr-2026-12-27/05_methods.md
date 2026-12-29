# Phase 5: Methods deep-dive

## Topic 1: One magnetic volume and one Ms

**What the paper does.** Ms of each sample is measured per nominal 0.7 nm CoFeB (Fig. 1(c),(d)). Ms = 1650 kA/m and t_eff are then used for D (Sec. II). Keff (106.28 kJ/m3 at 0.3 nm) is from loop areas.

**What standard practice requires.** A, Ms, K and t in one formula refer to the same magnetic volume (judgement).

**Assessment.** Gap. Keff appears to be per nominal volume (assumption: integrated from the Fig. 1 units); per live volume it is 187 kJ/m3. Domain-based D at 0.3 nm then becomes 2.55 (edge intercept), 2.37 (finite-wall), 1.66 (sharp wall), against BLS 1.50. The other consistent set (measured Ms, t = 0.7 nm) gives 1.99, 1.91 and 1.53 against BLS 0.85. The anisotropy field 2Keff/(μ0 Ms) is independent of the volume when both are per the same one: 181 kA/m at 0.3 nm, against the 102.5 kA/m used in Eq. (1).

**Claims affected.** A-02, B-03, C-02, C-03, E-01, E-02.

**What would close it.** State the normalization and recompute.

## Topic 2: Edge-nucleation measurement and fit

**What the paper does.** 200 × 100 µm2 rectangle, pulsed Hz under DC Hx, area-fraction threshold (Fig. 3).

**What standard practice requires.** Compensate or symmetrize field tilt; state pulse length; show the fit on the data [C-001].

**Assessment.** Gap. Sound: four quadrants were measured and the edge selection is clear. Missing: tilt treatment (about 0.76° inferred), pulse length, fit curve, threshold definition. Nucleation fields of 1.4–2.7 kA/m are several times the switching field of Fig. 1(b) (about 0.3 kA/m at most); the paper does not say whether the sample or time scale differ.

**Claims affected.** B-03.

**What would close it.** Tilt-nulled data with the fit overlaid.

## Topic 3: Stripe-domain period and energy model

**What the paper does.** 2D FFT in two regions; sharp-wall formula and Lemesh-type model (Eqs. S4–S10), with a convergence test (Fig. S7).

**What standard practice requires.** State how the period is extracted; propagate A, t, K [C-008].

**Assessment.** Sound in part: the series convergence is shown, and both D values reproduce from the stated inputs (0.95; 1.70 against 1.60). Gap: Fig. 4(a) regions give 5.0 and 6.0 µm while 5.6±0.2 is quoted; Δ = 9.6 nm does not follow from Eq. (S5) (15.1 nm); Fig. S6 and λ/Δ ≈ 10^3 (about 400–600 from the numbers given) need correction.

**Claims affected.** C-01, C-02, C-03.

**What would close it.** Disclose the FFT procedure and the Δ used.

## Topic 4: BLS

**What the paper does.** Both field polarities, Stokes and anti-Stokes, Lorentzian fits, all five films on Si.

**What standard practice requires.** Stated k, Ms, fit uncertainties [C-003, C-002].

**Assessment.** Sound: the non-reciprocity is large, consistent between Stokes and anti-Stokes for 0–0.3 nm, and is the strongest evidence in the paper. Gaps: k printed as half its value; fit uncertainties not given; 0 nm intensity order reversed; absolute frequencies not checked against magnetometry. A thin-film estimate f = (γ/2π) sqrt((B+Bex)(B+Bex−Bk)) with B = μ0 × 405 kA/m, Bk = 2Keff/Ms from Fig. 1(d) gives about 9.0, 11.5 and 11.1 GHz for 0.1–0.3 nm; the spectra give about 8.6, 7.6 and 8.4 GHz (calculation; neglects dipolar terms of order 10 mT). For 0.4 nm, Bk (0.60 T) exceeds B (0.51 T), so the film would not be saturated in plane. Either the Si films differ from the magnetometry films or a Keff value is off.

**Claims affected.** D-01, D-03.

**What would close it.** VSM on the Si pieces used for BLS; frequency-versus-field data.

## Topic 5: Samples, replication and uncertainty

**What the paper does.** One film per thickness; "four samples" in the text, five in Figs. 1(d), 6(a), S2, S8.

**What standard practice requires.** Stated replicates and an error budget (JCGM 100).

**Assessment.** Gap. The origins of the error bars on D, Ms and Keff are not stated; substrate of the VSM and Kerr samples is not stated; no data or code statement.

**Claims affected.** D-03, E-01, E-04.

**What would close it.** Error budget per value; repeat films; data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Analysis repeatable | departs | Topics 2, 3 |
| P-3 | Uncertainty origin stated | departs | Topic 5 |
| P-4 | Model-input uncertainties propagated | departs | C-03, D-01 |
| P-5 | Instrument and thickness calibration | not enough detail to tell | Topic 5 |
| P-6 | Control measurement | complies | 0 nm film; D-03 |
| P-7 | Alternatives tested | departs | A-02, B-03 |
| P-8 | Processing described | departs | C-01 |
| P-9 | Robust to choices | departs | E-01; Fig. 6(b) |
| P-10 | Evidence proportionate | departs | B-03 |
| P-11 | Methods independent | departs | E-01 |
| P-12 | Conclusions match results | departs | D-04, E-05 |
| P-13 | Samples and values consistent | departs | Topic 5 |
| P-14 | Numbers recomputable | departs | D-01, C-03 |
| P-15 | Figures show what text says | departs | A-01, C-01 |
| P-16 | Replicates | departs | Topic 5 |
| P-17 | Scatter fits uncertainty | not enough detail to tell | Fig. 2(g) scatter is small; pulse statistics not given |
| P-18 | Edge model reproduces data | departs | B-03 |
| P-19 | Field tilt handled | departs | B-03 |
| P-20 | BLS consistency | departs | D-01, D-02, Topic 4 |
| P-21 | One magnetic volume | departs | Topic 1 |
| P-22 | Offsets and volume stated | departs | A-01, Topic 1 |

## Effect on verdicts

No verdict changed.
