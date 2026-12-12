# Phase 5: Methods deep-dive

## Topic 1: NV relaxometry baseline and how the flake's contribution is isolated

**What the paper does.** T1 is measured on an implanted NV ensemble with a π-pulse/no-π-pulse difference sequence (Methods, p.10). The flake effect is judged by comparing raw on-flake T1 with one off-flake curve at 9.59 mT (Fig. 2a, S6). No off-flake reference is reported at 27.86 mT or near flakes 2 and 3. Eq. 3 states that intrinsic and sample rates add, but the analysis never subtracts them.

**What standard practice requires.** Isolating the sample-induced rate Γ = 1/T1 − 1/T1,intrinsic at each temperature and field, from NVs as close as possible to the sample spot (the paper's own Eq. 3; P-35), and testing the dependence of Γ on frequency and distance [C-009].

**Assessment.** Gap. The off-flake T1 changes four-fold with temperature, so raw on-flake T1 mixes background and flake. Recomputed from the printed values (group B table), the flake-induced rate under flake-1 is ~0.01–0.03 ms⁻¹ and flat between ~180 and ~70 K and grows below ~60 K. The "~100 K onset" and the "~160 K anomaly" both rest on raw-T1 shapes; the ~160–175 K change of slope occurs off the flake as well. Sound: an off-flake control exists, the flake contribution below 60 K is large compared with the scatter, and raw curves for every temperature are shown.

**Claims affected.** B-03, B-04, B-06, B-09, C-03, E-01, E-04, F-05.

**What would close it.** Γ_ex(T) with propagated errors, from an off-flake reference measured next to each flake at each field.

## Topic 2: Fit models, sampling window and the two-component claim

**What the paper does.** Stretched exponential (Eq. 5, η free, offset C) above 50 K; double exponential (Eq. 6, no offset, no stretching) from 45 K down for flakes 2 and 3. Fit errors are quoted; amplitudes τ0F, τ0S, residuals, parameter correlations and any model-comparison statistic are not. τ starts at ~10 µs.

**What standard practice requires.** The number of components justified by the data (residuals, information criterion) and by physics; parameters determined by the data; time constants well inside the sampled window (T-MODEL-FITTING 1, 2, 4, 5, 8).

**Assessment.** Gap. (i) The switch of model between 50 and 45 K defines the "onset below 50 K"; η falls continuously from ~70–100 K, so the onset is gradual. (ii) T1_f is 8–100 µs, at or near the first τ point; below ~20 K it is set by one or two points, so its temperature dependence and the low-T "fast component decreases" trend are near the sampling floor. (iii) The two models differ in offset treatment (Eq. 5 has C, Eq. 6 does not), which can shift T1 values between the regimes. (iv) Under flake-1 at 27.86 mT the starting contrast collapses at low T (Fig. S5), consistent with a component faster than 10 µs that would be invisible. Sound: the two-step shape under thick flakes is visible by eye in the raw curves, so the existence of a fast fraction is not a fitting artefact.

**Claims affected.** D-02, D-03, D-05, F-10, F-13.

**What would close it.** τ grids starting ≤ 1 µs; reported amplitudes; residuals and an information criterion at each temperature for one, stretched and two-component models.

## Topic 3: Samples, coverage and the NV–flake contact

**What the paper does.** Flakes exfoliated with tape, transferred by PDMS/silicone gel; thickness by AFM after NV measurements, with VGE varnish residue visible (Note S1). One flake per thickness. The laser beam diameter is 23 µm (Methods); the collection volume and whether each flake covers the probed area are not stated. No confocal or T1 map is shown.

**What standard practice requires.** Images locating bubbles, wrinkles, edges and residue relative to the probed spot, and the probed spot's coverage (T-VAN-DER-WAALS 1, 4, 7).

**Assessment.** Gap. Spatial heterogeneity of NV–flake coupling (partial coverage, gaps under thick flakes, edges) is the main alternative to the paper's reading of the two-component relaxation, and the slow-component T1 matches the off-flake T1, as expected for weakly coupled or uncovered NVs. The thickness assignments themselves are sound (AFM profiles shown).

**Claims affected.** D-03, D-06, D-07, F-13, G-03.

**What would close it.** A T1 map, or a series of spots at increasing distance from the flake edge, at 10 K under a thick flake, with the optical spot size at the NV plane stated.

## Topic 4: Temperature of the probed region

**What the paper does.** Closed-cycle refrigerator; diamond on a sapphire platform; temperature stable to 50–100 mK during off-flake runs. Laser ~38 mW, 23 µm diameter, on an optically absorbing flake. Thermometer location and calibration and any local temperature check are not given; settling times are not stated.

**What standard practice requires.** Showing that the sample is at the thermometer temperature under the measurement conditions (T-CRYOGENICS-THERMOMETRY 2, 7), here easily done with the temperature shift of the NV zero-field splitting.

**Assessment.** Not enough detail to tell. Diamond's high thermal conductivity limits heating, but the flake itself is not checked. A shift of the on-flake temperature scale would move the assigned 100 K, 50 K and 7/14 K features.

**Claims affected.** B-04, B-07, G-03 (non-invasive).

**What would close it.** ODMR zero-field splitting measured under and off the flake at the T1 laser power at several temperatures.

## Topic 5: Replication and scatter

**What the paper does.** One temperature sweep per flake per field; one flake per thickness; no repeat at any temperature. Error bars are fit errors.

**What standard practice requires.** Independent repeats to separate real anomalies from scatter (C-STATISTICS 1, 4; T-REPRODUCIBILITY 1, 2).

**Assessment.** Gap. Neighbouring points differ by more than their error bars in places (e.g., flake-1 at 95 vs 100 K: 7.32 ± 0.26 vs 6.66 ± 0.26 ms; flake-3 at 170 vs 180 K: 8.86 vs 6.02 ms), so fit errors understate the scatter. Single ~2σ features (8–9 K dip, 20 K maximum at 27.86 mT, 180 K low point) cannot be distinguished from scatter. The large trends (growth of flake noise below 60 K, field bifurcation below ~80 K, two components under thick flakes) exceed the scatter and are reproduced qualitatively across the three flakes.

**Claims affected.** B-07, B-08, C-04, E-01, D-03.

**What would close it.** Repeated sweeps, at least on flake-1 in 4–20 K and across 140–200 K, and a second flake of each thickness.

## Topic 6: Internal consistency of the description

**What the paper does / finds.** Flake-3 field: 27.66 mT (main text, Fig. 4) vs 22.66 mT (Note S2, Fig. S11). Eq. 4 sums over both transitions and centres on the zero-field frequency (~2.87 GHz), whereas one transition at ~2.1–2.6 GHz is used. "Figure S14" (Note S1) does not exist. "inset of Fig 3a" (p.8) should be Fig. 4a. Fig. S11 lists T1_f = 4.61 ± 6.94 µs at 15 K. Fig. S7 gives T1_s = 15.12 ms at 4.3 K, which Figs. 3c and S8 do not show. The Fig. 4a caption says η has "a maximum ~150 K, like T1_s". Ref. 23 is attached to the paper's own observation (p.8). The paper assigns ~160 K to a structural change (p.4) and to magnetic correlations (p.8).

**What standard practice requires.** One value per quantity; figures that match the text (C-CONSISTENCY 1, 3).

**Assessment.** Gap (mostly cosmetic). The 27.66/22.66 mT discrepancy changes the probed frequency by ~0.14 GHz but not any conclusion; the ~160 K double attribution is substantive (E-03, E-04).

**Claims affected.** E-01, E-03, E-04, D-05, A-02 (Eq. 4 note).

**What would close it.** A corrected manuscript.

## Topic 7: Bulk susceptibility as an independent line of evidence

**What the paper does.** Bulk SQUID χ at 50 mT (Fig. 4b), plotted as 1/χ − 1/χ_CW. Sample identity, orientation, CW fit range and cooling/warming protocol are not stated.

**What standard practice requires.** T-MAGNETOMETRY 7: fit range, field and protocol for χ(T)-derived quantities; a probe on the same flakes for "correspondence" claims (P-10).

**Assessment.** Gap. The bulk deviation near 150–160 K coincides with the known structural transition (Do et al. report a structural specific-heat spike at 165 K and a χ deviation from Curie–Weiss below 140 K [C-001]); without the protocol it cannot be told apart. The comparison is between bulk and flake, not on the same sample.

**Claims affected.** E-02, E-03, E-04.

**What would close it.** Cooling and warming χ(T) with the fit range stated; a structural probe on the same crystal.

## Topic 8: Availability

**What the paper does.** Data "available from the corresponding author upon reasonable request"; no code. Raw T1 curves with fits are shown for every temperature (Figs. S4–S11), which is good practice.

**What standard practice requires.** Data deposited with an identifier (C-AVAILABILITY 1, 2).

**Assessment.** Gap for deposition; sound for showing raw curves.

**Claims affected.** none directly.

**What would close it.** Deposit the T1 traces and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 2, 8 |
| P-3 | Same values throughout | departs | Topic 6; E-01 |
| P-4 | Derived numbers recomputable | departs | A-03; F-03; F-11 |
| P-5 | Figures match text | departs | B-07; E-01; Topic 6 |
| P-6 | Control where effect absent | departs | Topic 1; C-03; E-04 |
| P-7 | Analysis choices disclosed | departs | Topic 2; D-02 |
| P-8 | Alternatives tested by measurement | departs | D-06; F-06; G-01 |
| P-9 | Tier-3 evidence strength | departs | F-06; F-07; G-01 |
| P-10 | Independent line of evidence | departs | Topic 7; E-04 |
| P-11 | Conclusions match results | departs | G-01; G-03 |
| P-12 | Processing steps described | complies | Methods p.10 (reference subtraction, fit functions) |
| P-13 | Raw data shown | complies | Figs. S4–S11; Topic 8 |
| P-14 | Robust to processing choices | departs | Topic 1 (rate subtraction moves onset); Topic 2 |
| P-15 | Number of independent samples | departs | Topic 5; D-01; D-03 |
| P-16 | Effect sizes for anomalies | departs | B-07; C-04 |
| P-17 | Scatter matches error bars | departs | Topic 5 |
| P-18 | Uncertainties on T1 | complies | Figs. S4–S11 (fit errors) |
| P-19 | Field and temperature calibration | not enough detail to tell | Topics 4, 6 |
| P-20 | Charge-state dynamics excluded | departs | A-04 |
| P-21 | Fit function and η given | complies | Eq. 5; D-04 |
| P-22 | Positive evidence for QSL | departs | F-06; G-01 |
| P-23 | Disorder as source of features | departs | D-07 |
| P-24 | Transition vs scatter/crossover | departs | B-07; E-01 |
| P-25 | Hysteretic transition protocol | departs | B-09; E-03; Topic 7 |
| P-26 | CW fit range, sample, protocol | departs | E-02; Topic 7 |
| P-27 | Thickness and clean probed spot | departs | A-01 (thickness complies); Topic 3 (coverage departs) |
| P-28 | Processing history stated | complies | Methods; Note S1 (PDMS, VGE residue stated) |
| P-29 | Number of components justified | departs | Topic 2; D-02 |
| P-30 | Parameters well determined | not enough detail to tell | Topic 2; D-05 |
| P-31 | Residuals and model comparison | departs | Topic 2 |
| P-32 | Time constants vs sampling window | departs | Topic 2; D-05 |
| P-33 | Sample at thermometer temperature | not enough detail to tell | Topic 4 |
| P-34 | Equilibration time | not enough detail to tell | Topic 4 |
| P-35 | Intrinsic rate subtracted | departs | Topic 1; B-06 |
| P-36 | Quantitative comparison with expected noise | departs | F-06; F-07 |

## Effect on verdicts

No verdict changed.
