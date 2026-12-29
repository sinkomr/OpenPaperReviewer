# Methods deep-dive

## Topic 1: Electrical transport and the definition of Tc

**What the paper does.** Four-lead resistance of dried agglomerates on nanofabricated electrodes, annealed at high temperature; oven to 500 K, PPMS below about 400 K; Tc taken as a maximum of dR/dT (Results C, Figs. 4, 6).

**What standard practice requires.** A stated criterion with uncertainty, current dependence, repeat cycles, a control agglomerate on the same electrodes (reviewer's judgement, unverified as a benchmark).

**Assessment.** Gap. Current reversal and a series-resistor current check are sound. The criterion picks broad features on a turnover (350 K) or a nearly straight curve (250 K). Slopes read from the plotted curves show no distinct 350 K maximum in the PPMS data of the same sample. Derivative window and smoothing are not given.

**Claims affected.** C-03, C-04, C-06, C-08, D-06.

**What would close it.** R(T,H,I) from 10 to 450 K on several devices with a non-sorted control, raw data and derivative parameters.

## Topic 2: Zero resistance and V(I)

**What the paper does.** Reports zero readings at low temperature (Figs. 4a, 6a) and V(I) at 220 and 240 K (Fig. 4c).

**What standard practice requires.** Noise floor, lead permutations, up and down sweeps (unverified judgement).

**Assessment.** Gap. Zeros are hysteretic, abrupt and differ between samples; the 240 K trace is not zero at low current. The series-resistor current monitor is a useful safeguard whose readings are not shown.

**Claims affected.** C-05, C-09, C-10, C-11, C-12, E-02.

**What would close it.** Repeated V(I) with swapped leads through the hysteretic range.

## Topic 3: Field dependence and the normal-state background

**What the paper does.** Fields of 1–9 T; a WHH-type extrapolation from dR/dT maxima.

**What standard practice requires.** Separation of the normal-state magnetoresistance, which in graphite is large [C-007].

**Assessment.** Gap. Resistance rises with field well above the assigned Tc; the second sample's slope maximum does not resolvably move (Fig. 6b); no unsorted in-field data; field orientation not stated; error bars undefined.

**Claims affected.** C-06, C-07, C-08, E-03.

**What would close it.** The same field series on non-sorted powder and on the sorted device above 400 K.

## Topic 4: Magnetometry and background subtraction

**What the paper does.** ZFC moment at 1–7 T; fit of M0(H)[1 − (T/T0)²]^1/2 above 380 K, subtracted (Fig. 5).

**What standard practice requires.** FC and ZFC, M(H) loops, blank holder, a background fixed over a range well outside the region of interest; graphite ferromagnetism saturates at low field [C-006].

**Assessment.** Gap. The raw curves are shown, which lets the subtraction be judged. The onset follows from the fit boundary, the subtracted and fitted parts both scale with field, and no FC or loop data are shown. Sample mass, separation route and holder signal are not given.

**Claims affected.** D-02, D-03, D-04, D-06.

**What would close it.** M(H) loops at several temperatures, FC/ZFC, data to above 600 K, blank run.

## Topic 5: XRD phase fractions

**What the paper does.** Rietveld refinement and Lorentzian decomposition of 40–50° (Fig. 1).

**What standard practice requires.** The area-ratio procedure of ref. 12 [C-004], with replicates and an uncertainty.

**Assessment.** Sound as a measurement of these two specimens: two analyses agree and the areas re-estimated from the plotted fits reproduce 27 % and 40 %. Gap for generalisation: one pattern each, no uncertainty, no blank separation; the sorted fit underestimates the data between the peaks; refinement uncertainties on the 2H cell are implausibly large.

**Claims affected.** B-01, B-03, B-04, B-05, B-06, E-01.

**What would close it.** Independent separations with retained and rejected fractions, refinement files.

## Topic 6: Raman mapping

**What the paper does.** Maps of 2D width, virgin and sorted (Figs. 2, 3).

**What standard practice requires.** Stacking read from the 2D shape is accepted; disorder from the D band [C-008]; a colour bar and a classification rule.

**Assessment.** Partly sound: fitted 2H-like and 3R-like spectra are shown. Gap: no colour bar, threshold or statistics, one map each with different fields of view, two unlabeled traces per panel.

**Claims affected.** B-07, B-08, B-09.

**What would close it.** Width histograms over several maps and I(D)/I(G) statistics.

## Topic 7: Sample provenance, controls and selection

**What the paper does.** Two separation routes; anneals to high temperature (stated as 800 K in Results, about 700 K or more in Methods).

**What standard practice requires.** A list linking each dataset to a preparation, counts of devices tried and showing the effect, sorted against unsorted and rejected fractions.

**Assessment.** Gap. "HC30" is undefined; the route is stated for one dataset (Fig. 6); no counts. Ref. 1, sharing the protocol text, reports zero resistance in about 10 % of samples [C-001]. Ref. 11 reports that a related anomaly in other graphite samples disappears on cycling above 700 K [C-015], so the thermal history matters and is not reported per sample.

**Claims affected.** B-10, C-01, C-05, E-09.

**What would close it.** A device table and a preparation record.

## Topic 8: Availability and consistency

**What the paper does.** No data or code statement.

**What standard practice requires.** Raw data for headline curves.

**Assessment.** Gap. Values disagree: zero resistance ~150, ~140, ~100, ~70 K; second Tc 250 or 210 K; Hc2 88 or 90 T; T_Curie ±20 or ±10 K; diamagnetic onset 370 ±20 or ±10 K. Fig. 4a has two temperature axes whose ticks do not coincide (the top axis is offset from the bottom by up to about 18 K near the low end). Ref. 24 cites a different program [C-009, C-013].

**Claims affected.** C-04, C-05, C-08, D-03.

**What would close it.** One value per quantity, deposited data, corrected axis and reference.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 1, 4, 6 |
| P-3 | Uncertainties stated | departs | B-03, D-03; Topic 5 |
| P-4 | Uncertainty propagation | departs | C-08 |
| P-5 | Calibration described | not enough detail to tell | Topic 7 |
| P-6 | Control without effect | departs | B-10; Topics 1, 3 |
| P-7 | Selection stated | departs | C-01 |
| P-8 | Alternatives tested | departs | C-03, C-06, E-01 |
| P-9 | Processing described | departs | Topics 1, 4 |
| P-10 | Raw data shown | complies | Figs. 4a, 5a, 6a |
| P-11 | Robust to processing | departs | D-02 |
| P-12 | Strength of tier-3 evidence | departs | C-03, C-05, D-06 |
| P-13 | Independent methods agree | departs | D-06 |
| P-14 | Conclusions match results | departs | B-06, E-01 |
| P-15 | Values beyond limits | departs | E-03, E-04 |
| P-16 | Consistent values | departs | Topic 8 |
| P-17 | Recomputable numbers | departs | B-06, C-11 |
| P-18 | Figures match text | departs | C-07, C-10 |
| P-19 | Separate data | complies | curves of Figs. 4 and 6 and spectra of Figs. 2 and 3 differ |
| P-20 | Sample numbers | departs | C-01 |
| P-21 | Effect sizes with uncertainty | departs | B-04 |
| P-22 | Exclusions disclosed | departs | C-01 |
| P-23 | Scatter against error bars | departs | C-08 |
| P-24 | Magnetoresistance separated | departs | C-06 |
| P-25 | Zero-resistance artefacts | not enough detail to tell | C-05 |
| P-26 | FC, loops, holder | departs | D-02 |
| P-27 | Background field dependence | departs | D-02, D-04 |
| P-28 | 3R quantification procedure | complies for procedure, departs for replicates | B-04 |
| P-29 | Raman band assignment | departs | B-09 |

## Effect on verdicts

No verdict changed.
