# Phase 5: Methods deep-dive

Nine topics. Quantities read off plots are approximate (reading error about 0.2 K on temperatures and a few percent on resistances); the calculations are shown in `07_verification.md`.

## Topic 1: Film temperature under illumination

**What the paper does.** Four-probe R-T in a PPMS with a laser coupled in; the plotted temperature is the PPMS thermometer reading (p. 3, p. 6). Spot radius 5.9 mm, up to 833.0 mW/cm2 (about 0.91 W incident on a 1.09 cm2 spot). The only temperature control mentioned is a ramp-rate comparison (Fig. S5, not supplied). The paper itself states the I-V loops resemble hot-spot behavior (pp. 6-7) and that localized heating 'cannot be quantitatively excluded' (p. 11), while also asserting that thermal artifacts are ruled out (p. 10).

**What standard practice requires.** For a resistive transition used under light, the film temperature should be established independently (sample-side thermometer, or the film's own calibrated resistance), the absorbed power estimated, and a thermal model or pulsed-illumination test used to separate heating (YBCO films in their transition act as bolometers, C-012, abstract).

**Assessment.** Gap. A ramp-rate test addresses lag, not a steady offset. Rn data give a mixed picture: for the 15 nm film the Rn rise at 833 mW/cm2 is of the order expected for a temperature offset equal to the Tc shift, for the 300 nm film it is not, so neither heating nor its absence is demonstrated.

**Claims affected.** C-06, F-01, F-03, F-04, F-05, G-02.

**What would close it.** An effective-temperature measurement under illumination and a thermal model with absorbed power; Fig. S5 and S2.

## Topic 2: Illumination metrology

**What the paper does.** 'laser intensity calibrated in Fig. S2' (p. 3); powers quoted to four significant figures (13.8, 27.7, 87.9, 138.9, 155.9, 172.9, 181.4, 241.8, 417.6, 833.0 mW/cm2). The wavelength series is at an unstated power. Beam profile, uniformity (peak or average), sample size relative to the 11.8 mm spot diameter, reflectance and power-meter uncertainty are not given.

**What standard practice requires.** Power density with its method and uncertainty (JCGM 100:2008 is the general benchmark; not opened, unverified).

**Assessment.** Gap (and the calibration itself is unseen). The key feature (Tc recovery between 155.9 and 181.4 mW/cm2) spans a 16 percent power change.

**Claims affected.** C-11, C-03, B-01, F-01.

**What would close it.** Fig. S2 plus beam profile, uncertainty and equal absorbed power across wavelengths.

## Topic 3: Reproducibility, measurement history and statistics

**What the paper does.** One film per thickness, one series per condition; no repeats, error bars or uncertainties anywhere. The order and direction of the power sweep, thermal cycling and dwell times are not stated. Persistent photoconductivity in YBCO relaxes over hours to days below 250 K in oxygen-deficient films (ref 11, abstract, C-009), so history may matter.

**What standard practice requires.** Repeats on independent samples, a stated uncertainty, a randomized or reversed power order, and a reversibility test (P-7, P-20, P-21, P-25).

**Assessment.** Gap. The dark baselines vary between runs by about 1 K (Tc-onset) and about 4 K (Tc-zero) for the 300 nm film, comparable to or larger than the Dome I rise (0.4-1 K) and the wavelength effect (0.3 K).

**Claims affected.** B-01, C-01, D-01, D-02, F-01, G-01.

**What would close it.** Repeated power series on several films in randomized and reversed order.

## Topic 4: Consistency between figures

**What the paper does.** The same films appear with different dark values and Rn in different figures:

| Quantity (300 nm film unless stated) | Fig. 1g/1f | Fig. 2b-d (wavelength) | Fig. 2e-g (power) |
|---|---|---|---|
| Dark Tc-onset | 86.57 K | about 87.1 K | 86.1 K (text) |
| Dark Tc-zero | 81.34 K | about 85.3 K | about 84.5 K |
| Rn at 90 K (about) | 1.3-1.4 ohm | 0.61 ohm | 1.43 ohm |

For the 15 nm film: Tc-zero 67.75 K (Fig. 1g) versus about 72.7 K (Fig. 3c dark); Rn about 150-160 ohm near 90 K (Fig. 1g) versus 37.5 ohm (Fig. 3d). The text gives a Tc-onset minimum of 71.2 K, which is the Tc-zero in Fig. 2g (C-02). Fig. 5 is described as derived from the 300 nm film in its caption and from both films in the text. Fig. 1e labels the first (about 7.5 degree) peak '(100)'.

**What standard practice requires.** One value per quantity, or an explanation (a different contact configuration or cooldown) where two legitimately differ (P-16).

**Assessment.** Gap. The differences are probably contact-geometry or cooldown effects, but they are not explained, and the 2.3-fold Rn difference between Fig. 2c and Fig. 2f means the two series do not share a measurement geometry.

**Claims affected.** A-07, B-01, B-02, C-01, C-02, D-01, F-02.

**What would close it.** A table of cooldown, contacts and geometry for each figure.

## Topic 5: Data processing and selective display

**What the paper does.** Tc-onset and Tc-zero by tangent construction (Fig. 1g), Tc-0.5Rn at Rn/2 with Rn taken at 90 K; dR/dT curves in Fig. 4 with no stated smoothing or window. The 833.0 mW/cm2 curve appears in Fig. 2e, 2f and Fig. 3b-d but the 300 nm Tc series (Fig. 2g, Fig. 5) stops near 420 mW/cm2, though the 833 mW/cm2 curve in Fig. 2e shows a transition near 45-50 K. Fig. 5 is a smooth drawn curve with no data points.

**What standard practice requires.** All measured powers plotted; processing parameters stated; the feature shown for more than one Tc definition (P-9, P-11, P-22, P-23).

**Assessment.** Mixed. The raw R-T curves are shown (Fig. 2e, 3b), which is sound practice, and Tc-onset, Tc-0.5Rn and Tc-zero show the same shape in Fig. 2g, so the main features do not depend on the Tc definition (C-04). Gaps: derivative method, the omitted point, and the drawn curve in Fig. 5.

**Claims affected.** C-04, E-02, F-02.

**What would close it.** Plot every measured point, state the differentiation method.

## Topic 6: Sample preparation and structural characterization

**What the paper does.** PLD at about 750 C in 10-50 Pa oxygen on MgO(001); TEM for thickness (Fig. 1b, c); HAADF-STEM (Fig. 1d); XRD (Fig. 1e) showing strong (00l) peaks and weak a-axis and Y2O3 signals; c-axis lengths and a 99.95 percent c-axis fraction from the supplement; R-T with linear normal-state behavior and sharp (300 nm) transitions.

**What standard practice requires.** Thickness and phase purity from standard techniques (done), growth parameters (fluence, repetition rate, cooling and oxygen anneal not given), rocking curves and transition width (not given).

**Assessment.** Largely sound for the 300 nm film (strong c-axis texture, Tc-onset 86.6 K, sharp transition). Gaps for the 15 nm film (Tc-zero 67.75 K, broad transition) and for the doping assignment, which rests on one criterion (A-05).

**Claims affected.** A-01 to A-08, F-06.

**What would close it.** Rocking-curve widths, oxygen anneal protocol, and an oxygen-content calibration.

## Topic 7: Magnetotransport control

**What the paper does.** 9 T R-T curves under 172.9 mW/cm2 for both films; no dark 9 T curve and no field orientation. The Fig. 4 text compares with 'the dark condition' without showing it. Fig. S6 is cited for the field data but listed as the I-V classification.

**What standard practice requires.** A dark control at the same field and orientation; field-dependent transition structure in dark YBCO films is well known (Koch et al., C-013, abstract) (P-27).

**Assessment.** Gap. The one control that would show whether the 'two bumps' belong to the laser is absent.

**Claims affected.** E-01 to E-05, F-08, F-09.

**What would close it.** Dark 9 T curves with orientation stated.

## Topic 8: Probes of the proposed mechanism (consistency between techniques)

**What the paper does.** The mechanism (oxygen stoichiometry, nonequilibrium carriers, lattice dynamics) is argued from R-T data only. No Raman, Hall, optical or time-resolved measurement is shown. The doping statement (optimal) and the mechanism (oxygen optimization raises Tc) are in tension, as is 'low oxygen defect concentration' (p. 7) versus oxygen-content modulation (p. 10).

**What standard practice requires.** At least one independent probe for each proposed process (P-13).

**Assessment.** Gap; the paper says as much (p. 11).

**Claims affected.** F-03, F-06, F-07, F-08, F-09, F-10, G-02, G-03.

**What would close it.** In situ Raman O(4) tracking, persistence test, Hall data under light.

## Topic 9: Availability of data and supplementary material

**What the paper does.** Data 'available from the corresponding authors upon reasonable request'; no repository; eight supplementary items listed (Note 1, Figs. S1-S7), none supplied in the PDF and no ancillary files on the arXiv page.

**What standard practice requires.** A repository or a stated reason (P-1, P-2).

**Assessment.** Gap. Eight supplementary items that carry the calibration, the thermometry control and the c-axis values are missing from the version reviewed.

**Claims affected.** A-02, A-03, C-06, C-11, E-01.

**What would close it.** Supply the supplement and the raw R-T data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Analysis detail | departs | Topic 5; E-02 |
| P-3 | Uncertainty stated | departs | Topics 2, 3; A-03, B-01, C-01 |
| P-4 | Uncertainty carried | departs | Topic 3; B-01 |
| P-5 | Calibration described | not enough detail to tell | Topic 2; C-06, C-11 |
| P-6 | Control comparison | departs | Topics 1, 7; E-03 |
| P-7 | Ordering / randomization | not enough detail to tell | Topic 3; C-03 |
| P-8 | Alternatives tested | departs | Topics 1, 3, 7; F-03, F-04 |
| P-9 | Processing steps described | departs | Topic 5; E-02 |
| P-10 | Unprocessed data shown | complies | Topic 5 (raw R-T shown in Fig. 2e, 3b) |
| P-11 | Robustness to processing | complies in part | Topic 5; C-04 |
| P-12 | Evidence vs tier-3 size | departs | F-01, F-03, F-04, G-02, G-03 |
| P-13 | Independent lines of evidence | departs | Topic 8 |
| P-14 | Conclusions matched to results | departs | G-01, G-02, G-03 |
| P-15 | Values beyond limits | complies (all Tc below 92 K) | A-05; F-14 |
| P-16 | Same quantity, same value | departs | Topic 4; A-07, C-02 |
| P-17 | Recomputable numbers | complies in part (photon energies, areas correct) | B-04, F-11, C-10 |
| P-18 | Figures show what text says | departs | C-02, B-05, F-02 |
| P-19 | Separate data in separate panels | complies in part (panels differ visibly; fine detail was not compared at pixel level) | D-03 |
| P-20 | Number of samples | departs (one film per thickness) | Topic 3; D-05, G-01 |
| P-21 | Effect sizes with uncertainty | departs | Topic 3; C-01 |
| P-22 | Analysis choices disclosed | departs | Topic 5; F-02 |
| P-23 | Scatter fits the measurement | not enough detail to tell (smooth data, no error bars) | Topic 5; F-02 |
| P-24 | Film temperature under light | departs | Topic 1; C-06, F-04 |
| P-25 | Reversibility and history | departs | Topic 3; F-06 |
| P-26 | Dark reproducibility | departs | Topics 3, 4; A-07, B-01 |
| P-27 | Dark control at 9 T | departs | Topic 7; E-03 |
| P-28 | Doping state beyond R(T) linearity | departs | Topic 6; A-05 |

## Effect on verdicts

No verdict changed.
