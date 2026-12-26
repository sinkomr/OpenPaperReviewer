# Phase 5: Methods deep-dive

## Topic 1: Josephson STM junction and the evidence for pair tunnelling

**What the paper does.** Pb-coated PtIr tips (indentation into Pb/Si(111) films), 1.6 K; one R_J series (10–150 nA at 30 mV, R_J 0.2–3 MΩ) at one point; g0 plotted against 1/R_J² with a through-origin fit (Fig. 1(c,d), p2–p3). The phase-diffusive picture is invoked from [31, 43].

**What standard practice requires.** The founding STM work fitted µV-scale I(V) to the Ivanchenko–Zil'berman form, showed the gap edge does not move with R_N (no self-heating) and confirmed pair tunnelling by microwave response [C-002]; later work compared extracted Ic with the Ambegaokar–Baratoff value and showed different tips give consistent results [C-006].

**Assessment.** Sound for a "consistent with" claim: the hard Pb gap is visible, the zero-bias peak is narrow and grows close to quadratically, and the gap edge stays at ±1.4 mV across the series (which incidentally argues against heating). Gap: there is no second independent signature of pair tunnelling, no µV I(V), no Ic estimate, and only one location and tip. g0 is the raw zero-bias conductance including background; a two-term fit is not tested, and the power-law exponent read from Fig. 1(d) is about 1.8.

**Claims affected.** B-04 (supported as worded), B-05 (overstated), A-03.

**What would close it.** µV-scale I(V) at several R_J with phase-diffusion fits and an Ic R_N estimate; temperature dependence through the Pb Tc; the R_J series repeated at O and Cu sites.

## Topic 2: Spatial mapping, setpoint and normalization

**What the paper does.** Constant-current topography; for maps, feedback opened at 30 mV/85 nA at each pixel and zero-bias dI/dV recorded (p2 L; Fig. 2(b)). Line spectra along A and B at the same setpoint (Fig. 3). Modulation amplitude given only for Fig. 1.

**What standard practice requires.** Setpoint effects can create or change contrast in conductance maps; careful JSTM imaging normalizes by a normal-state junction conductance (IJRN) so matrix-element variations cancel [C-008], or shows the pattern is independent of setpoint.

**Assessment.** Partly sound: the constant-current setpoint at 30 mV acts as a normalization by an integrated quasiparticle conductance, and the pattern does not simply track topography (low at both topographic maxima and minima, C-01). The pattern also appears in another laboratory at a different setpoint [C-004]. Gap: only one setpoint is used in this paper; the model is computed at fixed height, not at constant current; the map modulation amplitude and pixel count are not given.

**Claims affected.** A-03, C-10, D-05, E-01.

**What would close it.** The map at a second setpoint (e.g. 10 mV or a different current), and the model evaluated as Ic² at constant integrated LDOS.

## Topic 3: Lattice registration, calibration and drift

**What the paper does.** Cu and O positions are overlaid on the topography (Cu on the Bi maxima of the BiO surface) and copied to the g0 map (Fig. 2(a,b)). No procedure, drift correction or calibration is described.

**What standard practice requires.** Sub-unit-cell site assignment in Bi2212 normally uses a drift-correction and registration procedure that places Cu at the Bi-atom positions with sub-Ångström precision and averages site values over the field [C-007]. Scale bars should agree with the lattice constant (P-22).

**Assessment.** Gap in disclosure. The overlaid lattice is non-orthogonal, and the 2 Å scale bars imply about 3.2 Å for the overlaid Cu–Cu spacing against 3.83 Å (Fig. 4) and ~0.37 nm (Fig. 2(c)), so the scale bars or the overlay are mis-sized. Because the g0 map and topography are simultaneous and Cu and O differ by 1.9 Å, a registration error large enough to swap sites is unlikely; the qualitative assignment is credible.

**Claims affected.** C-02, C-03, C-07, C-08 (confidence only).

**What would close it.** A description of the registration and drift correction, corrected scale bars, and site-averaged g0 for Cu, Ox, Oy and plaquette centres with spreads.

## Topic 4: Replication and selection

**What the paper does.** One ~1.6 nm × 1.4 nm field (≈16 unit cells), two bond paths, two diagonal paths, four O and four Cu "representative" sites (Figs. 2, 3). Number of tips, cleaves and crystals not stated; doping and Tc not given.

**What standard practice requires.** Results resting on a single field should state how many fields, tips and samples were measured and how representative ones were chosen [C-006 shows tip-to-tip consistency as one example].

**Assessment.** Gap. The site contrast repeats over several lattice periods within the field (C-09), but nothing shows it across regions, tips or crystals; peak heights vary by ~1.8 along one path and by ~1.5 between O sublattices without explanation.

**Claims affected.** C-01 to C-04 (confidence), E-01.

**What would close it.** Maps from several fields and at least two tips, with site-averaged statistics; the crystal doping and Tc.

## Topic 5: Model and its comparison with data

**What the paper does.** Bilayer tight-binding [44], d-wave gap Δ0 = 19 meV, Wannier functions [45], Eq. (1) from [38], tip ~5 Å above BiO, T = 1.6 K; maps of zero-energy LDOS and |Ic| (Fig. 4). Symmetry argument for diagonal zeros (p5).

**What standard practice requires.** A model used to support an interpretation should be capable of disagreeing with it: compute competing states with the same settings (P-25), match the measured quantity (Ic², constant current) and compare quantitatively.

**Assessment.** Sound in its physics and consistent with [38] [C-001]; the symmetry argument is correct for an ideal C4 junction. Gap: only the d-wave state is computed; the comparison is visual; |Ic| is shown while g0 ∝ Ic²; the [44] doping row is not stated; the C4-symmetric model cannot produce the observed Ox/Oy asymmetry, which could point to an s admixture, tip anisotropy or intra-unit-cell nematicity [C-007] and is not discussed.

**Claims affected.** D-05, D-06, E-01.

**What would close it.** Ic² maps for d, s and d+s states at the experiment's setpoint condition, overlaid on the measured line cuts.

## Topic 6: Consistency of quantities and units

**What the paper does.** g0 is given in nS (Fig. 1(c) inset, Figs. 2, 3) and in µS (Fig. 1(d) axis); sample gap ~20 meV (with tip) and Δ0 = 19 meV in the model.

**What standard practice requires.** Same quantity, same unit throughout (P-3).

**Assessment.** One labelling error: the Fig. 1(d) axis should read nS (the values match the nS inset and the 12.5 nS map maximum at 85 nA). Scale bars in Fig. 2 as in Topic 3. The model gap is consistent with the measured coherence peaks once the 1.4 meV tip gap is subtracted.

**Claims affected.** B-03 (cosmetic note).

**What would close it.** Corrected axis label and scale bars.

## Topic 7: Availability of data and code

**What the paper does.** No data or code availability statement; no supplementary material.

**What standard practice requires.** Data behind the main figures in a repository, model code or full parameters [checklist card C-AVAILABILITY].

**Assessment.** Gap. Model parameters are partly given (Δ0, Δt, T, tip height) but not the k-mesh, Matsubara cut-off, doping row of [44] or Wannier extent.

**Claims affected.** none directly.

**What would close it.** Deposit of the maps and spectra, and the model code or a full parameter list.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Model code or full description | departs | Topic 7; D-01 |
| P-3 | Same value, same unit | departs | Topic 6; B-03; Topic 3 |
| P-4 | Figures show what text says | complies | C-02, C-03, C-07, C-08 |
| P-5 | Null comparison for Josephson | departs | Topic 1; B-04, B-05 |
| P-6 | Alternatives to d-wave reading tested | departs | D-06, C-06, E-01 |
| P-7 | Independent lines of evidence | departs | E-01; Topic 1 |
| P-8 | Conclusions no stronger than results | departs | B-05, E-01 |
| P-9 | Processing steps described | not enough detail to tell | Topic 3 |
| P-10 | Unprocessed maps shown | not enough detail to tell | Topic 3 (maps shown with overlay only) |
| P-11 | Number of fields, tips, crystals | departs | Topic 4 |
| P-12 | Contrast with uncertainty or spread | departs | C-02, C-07; Topic 3 |
| P-13 | Rule for representative sites | not enough detail to tell | C-07; Topic 4 |
| P-14 | Signal justified as Josephson map | complies | A-03, C-10 (with caveats) |
| P-15 | Different tips; distance dependence | departs | Topic 1, Topic 4 |
| P-16 | Surface and site assignment | complies | C-02 (BiO surface, Cu under Bi); Topic 3 |
| P-17 | Setpoint stated and varied | departs | Topic 2 (stated, not varied) |
| P-18 | Temperature and modulation stated | departs | Topic 2 (modulation missing for Figs. 2–3) |
| P-19 | Gap extraction | not enough detail to tell | A-04 |
| P-20 | Fit form, residuals, alternatives | departs | B-03; Topic 1 |
| P-21 | Through-origin constraint justified | complies | B-03 (physically motivated by g0 ∝ Ic² ∝ 1/R_J²) |
| P-22 | Pixel and length calibration | departs | Topic 3 |
| P-23 | Drift and scan distortion | not enough detail to tell | Topic 3 |
| P-24 | Model matches measured conditions | departs | Topic 5; D-05 |
| P-25 | Competing states computed | departs | Topic 5; D-06 |
| P-26 | Independent Josephson tests | departs | Topic 1; B-04, B-05 |
| P-27 | Normalization for junction resistance | not enough detail to tell | Topic 2 |
| P-28 | Quasiparticle background quantified | departs | A-03, C-05 |
| P-29 | Model consistent with cited theory | complies | D-02, D-03, D-04; ref_38 |

## Effect on verdicts

No verdict changed.
