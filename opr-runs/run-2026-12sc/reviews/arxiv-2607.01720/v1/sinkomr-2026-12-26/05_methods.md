# Phase 5: Methods

## Topic 1: Pulse-echo velocity and attenuation

**What the paper does.** LiNbO3 transducers, silicone bond, phase-detection and frequency-modulation methods, details in the supplement (Sec. 2).

**What standard practice requires.** A statement that attenuation is relative (or how it was made absolute), sample length, echo number, and a velocity consistent with other work [C-001], [C-003].

**Assessment.** Sound for temperature dependences: the traces are smooth, show Tc, and the field series is self-consistent. Gap for absolute values: the zero of α is not stated, and CT (34.5 GPa) is 1.5 times below resonant-ultrasound and other pulse-echo values [C-003], [C-004], though close to one earlier series listed in [C-003].

**Claims affected.** A-02, A-05, C-02, C-05, C-06.

**What would close it.** Sample lengths, echo trains, delays, and the background at each frequency.

## Topic 2: Mode comparison and symmetry

**What the paper does.** Four modes (Table I); Fig. 1(a).

**What standard practice requires.** Predict the attenuation of every mode from the proposed coupling.

**Assessment.** Measuring four modes is a strong control. The comparison was not made quantitative. With velocities 2.94, 6.28, 3.30 km/s [C-001]:

| Coupling | α11/αT (equal frequency) | α66/αT | Observed |
|---|---|---|---|
| B1g strain ε_x2−y2 | (2.94/6.28)^3 = 0.10 | 0 | α11 ≈ 0.12 (600 dB/m at 108 MHz vs 9,240×(108/150)^2 = 4,790), α66 ≈ 0.005 |
| A2g rotation ω_xy | 0 | (2.94/3.30)^3 = 0.71 | |

The α11 estimate takes the same coupling constant and relaxation time for the same strain ε_x2−y2 in both modes, and ignores any A1g part.

**Claims affected.** A-03, D-05, D-09.

**What would close it.** Fit all modes with one B1g and one A2g coupling.

## Topic 3: From attenuation to τ

**What the paper does.** Eq. (1) with C0 = CT(T), C∞ = CT(270 K).

**What standard practice requires.** A stated background; a relaxation strength known independently, or ωτ of order 1.

**Assessment.** Gap. Procedure used here: the marker centres of Figs. 2(a), 2(d) and 3 were read from the PDF's vector objects and calibrated on the axis ticks. For each τ point, need = 8.686 · τ · (C∞ − CT(T)) · (2πf)^2 / (2ρ v∞^3) in dB/m, with v∞ = (C∞/ρ)^(1/2), ρ = 5960 kg/m3, C∞ = 3.75×10^10 J/m3, CT(T) from the 0.5 T trace of Fig. 2(d) less its stated 1×10^8 offset. need minus the nearest Fig. 2(a) points is the added constant.

![Constant needed at each frequency, and two fit forms](figures/offsets_and_fit.png)

*(a) Attenuation implied by Fig. 3 minus the attenuation plotted in Fig. 2(a). (b) The 121 MHz trace with the two fit forms. Redrawn from data in the vector graphics of Figs. 2(a), 2(d) and 3 of Kurihara et al., arXiv:2607.01720v1.*

The constants depend weakly on the choice of CT(T) for their differences between frequencies; their absolute values shift with it (a change of 0.02×10^10 J/m3 in the relaxation strength moves the 150 MHz constant by several hundred dB/m). The ratio check in claim C-02 uses no modulus or density.

**Claims affected.** C-02, C-04, C-06, C-10.

**What would close it.** Publish the backgrounds and how they were fixed.

## Topic 4: Fit of τ(T)

**What the paper does.** Eq. (2), solid line in Fig. 3, parameters without uncertainties.

**What standard practice requires.** Stated free parameters and range, residuals, uncertainties, a critical range [C-005].

**Assessment.** Gap. Fit of α(T) = B + P/(a + T^n) with B free, on Fig. 2(a) from 1.5 K:

| Frequency (MHz) | a (n=2, K^2) | rms n=1 (dB/m) | rms n=2 (dB/m) | best n |
|---|---|---|---|---|
| 150 | 13.4 | 448 | 371 | 2.3 |
| 121 | 17.3 | 258 | 213 | 2.1 |
| 72 | 11.8 | 91 | 74 | 2.2 |
| 40 | 7.6 | 63 | 57 | 2.6 |

On the 10 T trace (0.3–15 K) n = 2 also fits best (rms 205 vs 320 for n = 1). The preference needs B to be free. On the Fig. 3 points with no extra constant (τ = P/(a + T^n)):

| Frequency (MHz) | rms n=1 (ps) | rms n=2 (ps) |
|---|---|---|
| 150 | 3.7 | 8.0 |
| 121 | 4.1 | 4.2 |
| 72 | 4.2 | 7.9 |
| 40 | 6.9 | 10.4 |

So the choice between the forms turns on the background, which the paper does not state. a = ρres/A of order 5–20 K^2 is what published resistivities allow (unstrained curve in Fig. 3(a) of [C-006], read by eye: A ≈ 4.4 nΩ cm/K^2, ρres < 100 nΩ cm). The crystals' own resistivity is not reported, so this is a consistency argument and not a proof.

**Claims affected.** C-07, C-08, C-09, D-01.

**What would close it.** Resistivity on the measured crystal.

## Topic 5: Controls in field

**What the paper does.** Six fields to 10 T along [110].

**What standard practice requires.** A comparison where the claimed cause is absent.

**Assessment.** Sound. It shows the rise is a normal-state effect.

**Claims affected.** B-01, B-02, B-03.

**What would close it.** Already adequate for those claims.

## Topic 6: Samples, uncertainty and availability

**What the paper does.** Floating-zone crystals; no count, size or resistivity; no uncertainties; no data statement.

**What standard practice requires.** Number of crystals, residual resistivity or Tc width, uncertainties on fitted values, data access.

**Assessment.** Gap. Presentation points: Fig. 2 caption mentions downward arrows in panel (b), which shows a dashed line; the Fig. 2(b) axis is labelled ΔCT but carries an absolute value; ε denotes both strain and reduced temperature; hτ^-1 is used where ħτ^-1 is usual; ref. 31 reads "theris"; the abstract gives Tc = 1.4 K and the figures 1.42 K.

**Claims affected.** C-06, C-08.

**What would close it.** A data deposit and a sample table.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | analysis repeatable as described | departs | C-02 |
| P-3 | values consistent everywhere | departs | A-02; Topic 6 |
| P-4 | derived numbers recomputable | departs | C-02 |
| P-5 | figures match text | departs | A-02, A-03 |
| P-6 | separate panels, separate data | departs | A-02; 150 MHz trace repeated in Figs. 1(a), 2(a) without saying so |
| P-7 | control where effect absent | complies | Topics 2, 5 |
| P-8 | alternatives tested | departs | D-01, D-07 |
| P-9 | independent lines, tier 3 | departs | D-01, D-05 |
| P-10 | conclusions match results | departs | C-08, D-09, E-05 |
| P-11 | values within established range | departs | A-05 |
| P-12 | processing described | departs | C-02 |
| P-13 | independent samples stated | departs | Topic 6 |
| P-14 | uncertainties | departs | C-07 to C-09 |
| P-15 | calibration described | not enough detail to tell | Topic 1 |
| P-16 | absolute attenuation established | departs | C-02 |
| P-17 | comparison with electronic viscosity | departs | D-07, D-08 |
| P-18 | elastic constants against independent data | departs | A-05 |
| P-19 | exponent from critical range | departs | C-08 |
| P-20 | coupling predicts mode pattern | departs | D-05; Topic 2 |

## Effect on verdicts

No verdict changed.
