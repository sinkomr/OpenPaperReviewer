# Phase 5: Methods deep-dive

## Topic 1: Identification of the zero-bias peak as Josephson pair tunneling

**What the paper does.** Records spectra at one position for 16 setpoint currents (10-150 nA at 30 mV) and plots the zero-bias conductance against 1/R_J^2 with a line through the origin (Fig. 1(c,d), p. 2-3). The model argument is the Ivanchenko-Zil'berman result g0 proportional to I_c^2 at fixed environment.

**What standard practice requires.** The established demonstration for an STM Josephson peak combines the scaling of the peak with junction conductance, the lineshape of the diffusive model and a response to an independent knob such as microwave power ([C-002]). The regime must have E_J below k_B T, which holds for the resistances used (07_verification.md, Numbers). The companion study [C-006] separates the peak from the background at nonzero bias.

**Assessment.** Sound for the claim as worded ("consistent with"): scaling, regime and the gapped tip together make a pair origin the ordinary reading (B-03, B-04). Gap: one position only, no fitted exponent or uncertainty, no lineshape fit, and a junction resistance defined at 30 mV and not at the normal-state resistance (P-24, P-25). The y-axis unit of Fig. 1(d) is mislabelled (microsiemens for nanosiemens).

**Claims affected.** B-02, B-03, B-04.

**What would close it.** A free-exponent fit with uncertainty on log axes at several positions (including a Cu site and a diagonal point), a fit of the peak shape, and a power or temperature dependence.

## Topic 2: Registry of the lattice and construction of the maps

**What the paper does.** Shows the topography and the zero-bias conductance map of the same area with Cu and O positions overlaid (Fig. 2(a,b)); paths A-D are drawn on both. The text says the sites are "assigned" and that the junction was stabilized before disabling the feedback, with no statement of how often.

**What standard practice requires.** Atomic-resolution site assignments name the surface atoms that are imaged and the rule that places the buried CuO2 sites (the companion study [C-006] states that the imaged Bi atoms lie above the Cu atoms); a map has a stated pixel size, acquisition protocol (constant height or setpoint per pixel), drift treatment and smoothing.

**Assessment.** Gap. The central claim is site-resolved (O versus Cu), so the registry matters more than usual and it is not explained (P-9, P-26). The maps and profiles are internally consistent: the topographic overlay in Fig. 2(a) and the conductance overlay in Fig. 2(b) place the Cu markers at the same lattice points, and the profile markers agree with the map. Smoothing or interpolation of the maps is not described (P-9, P-11).

**Claims affected.** C-01, C-02, C-03, C-04, D-05.

**What would close it.** A statement and figure of how the Cu and O positions follow from the topography, the acquisition protocol and pixel size, and the raw (unsmoothed) map next to the displayed one (P-10, P-11).

## Topic 3: Definition of the measured quantity and its background

**What the paper does.** Takes the raw zero-bias conductance g0(r) as "the local Josephson response" (p. 2). The inset of Fig. 1(c) shows a background beside the peak, Fig. 2(d) a finite diagonal level of 1-4.7 nS attributed to a quasiparticle background, and Fig. 3 spectra in arbitrary units.

**What standard practice requires.** Subtract a nonzero-bias baseline or show that the background is spatially uniform ([C-006] subtracts the mean at +-140 microvolt); state the unit calibration of the spectra.

**Assessment.** Gap, but with a limited effect. The contrast between O sites (5.6-10 nS) and Cu sites and diagonals (about 2 nS) is several times the background; the quantitative Josephson response at Cu sites and on the diagonals is unknown, and the "quasiparticle background" attribution is untested (A-06, C-06). The spectra of Fig. 3 are in "a.u." while Figs. 1 and 2 are in nS; the 200 microvolt lock-in modulation of Fig. 1 is comparable to the peak width, which affects peak heights equally across curves.

**Claims affected.** A-06, C-06, C-07, C-10.

**What would close it.** Peak-minus-background maps, calibrated conductance units in Fig. 3, and the modulation amplitude for Figs. 2 and 3.

## Topic 4: Replication, selection and statistics

**What the paper does.** One region, one map, two line scans, four O and four Cu spectra ("selected"), one position for the scaling; no statement of the number of tips, crystals, cleaves, regions or maps; no error bars anywhere.

**What standard practice requires.** The unit of replication named, a statement of how representative spectra were chosen, and either all spectra or a statistic by site type; uncertainties on quoted values.

**Assessment.** Gap. The pattern is clear in the map shown and is corroborated by an independent measurement ([C-006]), but this paper's own replication is one scan area. The O-site peak heights vary by up to about a factor of 1.8 along A and are lower along B, which an uncertainty analysis would put in context (P-20, P-22, P-3).

**Claims affected.** C-01, C-03, C-07, C-09.

**What would close it.** A second region and a second tip (or tip state), histograms of g0 by site type from the map, and the stated number of independent measurements.

## Topic 5: The calculation and its comparison with the data

**What the paper does.** A bilayer d-wave tight-binding model with parameters of [44], Cu d_x2-y2 Wannier functions of [45], tip at 5 Angstrom, Delta0 = 19 meV, Delta_t = 1.4 meV, T = 1.6 K; Eq. (1) evaluated on a grid; maps of the LDOS and of |I_c| (Fig. 4), compared by eye with Fig. 2(b); a symmetry argument for the diagonal zeros.

**What standard practice requires.** The same observable on both sides (g0 proportional to I_c^2 plus background), an overlay or line cuts, sensitivity to the tip height and to the gap function, and calculation for the alternative symmetry that the interpretation is meant to exclude ([C-001] states the d-wave signature is robust to tip and Wannier details, which supports the symmetry-based part of the claim).

**Assessment.** Sound for the symmetry features (Fig. 4(b), D-04, in agreement with [C-001]); gap for the quantitative statement "reproduce the observed spatial pattern" and for the role of the bilayer and the Wannier details. Doping used in the calculation is not stated (P-2, P-28).

**Claims affected.** D-05, D-06, E-04.

**What would close it.** The calculated I_c^2 on the experimental line cuts, a single-layer and an s-wave comparison, and two tip heights.

## Topic 6: Controls and alternative explanations

**What the paper does.** Uses the Cu sites and the diagonals as internal nulls, and the quasiparticle LDOS (Fig. 4(a)) as a contrast observable. No normal tip, no s-wave sample, no second superconducting tip are used in this paper; no change of setpoint for the maps.

**What standard practice requires.** An internal contrast of this kind is acceptable and the calculation shows that the LDOS pattern is opposite to the Josephson pattern, which argues against matrix-element artefacts; an experimental control with an s-wave sample (as in [C-006]) or a second setpoint on the same map would test the alternatives directly (P-6, P-8).

**Assessment.** Partly sound: the internal controls and the calculated LDOS contrast make a tip-height artefact unlikely (C-01, Alternatives); untested: the setpoint dependence of the map, tip asymmetry, and other gap symmetries.

**Claims affected.** C-01, C-10, D-05, E-04.

**What would close it.** The same map at a second setpoint, and the same measurement on an s-wave sample with the same tip.

## Topic 7: Consistency between figures, units and numbers

**What the paper does.** Quotes setpoints, resistances and gaps in captions and text.

**What standard practice requires.** One value and one unit per quantity (P-16, P-17).

**Assessment.** Mostly sound. The quoted numbers agree: R_J of 0.20 to 3.00 MOhm follows from 30 mV and 150 to 10 nA; 1/R_J of 0.33 to 5.0 microsiemens and 1/R_J^2 up to 25 microsiemens squared agree; the tip gap of 1.4 meV and Delta0 = 19 meV agree between text, caption and the 20 meV peaks of Fig. 3(e); the Cu-Cu spacing of about 0.38 nm agrees with a = 3.83 Angstrom. One departure: Fig. 1(d) is labelled in microsiemens (values up to 38), while the inset of Fig. 1(c) shows the same peak at about 36 nS; the value of Fig. 1(d) at the Fig. 2 setpoint (about 14 nS) is similar to the Fig. 2 maximum (12.5 nS). The Fig. 2(b) colour bar starts at 0.02 nS while the profiles do not go below about 1.8 nS; whether the profiles are averaged or smoothed is not stated.

**Claims affected.** B-02, A-06 (units only).

**What would close it.** Correct the unit of Fig. 1(d) and state whether the cross of Fig. 1(b) is at an O site.

## Topic 8: Availability of data and code

**What the paper does.** No data or code statement; the calculation is described by one equation and the inputs [44], [45].

**What standard practice requires.** A statement of where the map data and calculation code are held, or why not (P-1, P-2).

**Assessment.** Gap. The maps cannot be reanalysed and the calculation cannot be repeated from the text alone (tip height, doping, grid and the treatment of the bilayer are partly stated).

**Claims affected.** D-05 (reproducibility); no verdict hinges on it.

**What would close it.** A data and code availability statement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable from the text | departs | Topics 2, 5, 8; D-05 |
| P-3 | Uncertainty on reported quantities | departs | Topics 1, 4; B-02, C-04 |
| P-4 | Uncertainties carried to derived quantities | departs | B-02, C-04 |
| P-5 | Calibration of conductance and tip | not enough detail to tell | Topic 3; A-01, A-02 |
| P-6 | Control comparison | complies in part (internal nulls only) | Topic 6; C-01 |
| P-7 | Protection against selection | departs | Topic 4; C-07 |
| P-8 | Alternatives tested by measurement | departs in part | Topic 6; B-03, C-01, D-05 |
| P-9 | Processing steps described | departs | Topic 2; A-06 |
| P-10 | Raw data alongside processed | not enough detail to tell | Topic 2 |
| P-11 | Robustness to processing | not enough detail to tell | Topic 2 |
| P-12 | Evidence for tier-3 claims | not applicable (no tier-3 claim) | registry |
| P-13 | Independent lines of evidence | complies in part (map, spectra, scaling, calculation; the literature adds [C-006]) | B-03, E-04 |
| P-14 | Conclusions matched to results | complies in part | E-04, E-05, D-05 |
| P-15 | Values beyond established limits | complies | A-03, B-06 (E_J/k_B T, gap values within the usual range) |
| P-16 | Same quantity, same value and unit | departs (one unit label) | Topic 7; B-02 |
| P-17 | Numbers recomputable | complies | Topic 7; 07_verification.md |
| P-18 | Figures show what text says | complies | A-05, C-02, D-02 |
| P-19 | Separate panels show separate data | not enough detail to tell (Fig. 3(c,d) and Fig. 2(c) may be the same acquisition) | C-08 |
| P-20 | Independent units stated | departs | Topic 4; C-01, C-09 |
| P-21 | Effect sizes with uncertainties | departs | B-02, C-01 |
| P-22 | Analysis choices disclosed | departs | Topic 4; C-07 |
| P-23 | Scatter fits the measurement | complies in part (Fig. 1(d) residuals of about +-1-2 nS; diagonal noise about +-0.5-1 nS) | B-02, C-04 |
| P-24 | Josephson identification by more than one signature | complies in part (scaling plus gapped-tip argument) | Topic 1; B-03 |
| P-25 | Junction resistance and E_J < k_B T | complies for the regime; R_J is a proxy for R_N | Topic 1; B-06 |
| P-26 | Registry of tip position to Cu and O | departs | Topic 2; C-01 |
| P-27 | Background separated from the Josephson part | departs | Topic 3; A-06, C-06 |
| P-28 | Calculation compared like-for-like | departs | Topic 5; D-05 |

## Effect on verdicts

No verdict changed.
