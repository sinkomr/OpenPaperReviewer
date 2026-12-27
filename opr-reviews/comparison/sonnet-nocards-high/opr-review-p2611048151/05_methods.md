# Phase 5: Methods deep-dive

## Topic 1: Identification of the Josephson signal and the scaling test (Fig. 1)

**What the paper does.** One position, 30 mV setpoint, 10 to 150 nA, lock-in dI/dV with 200 µV modulation; shows the zero-bias peak growing with 1/R_J and a line through the origin in g0 against 1/R_J² (pp. 2–3, Fig. 1c,d).

**What standard practice requires.** The identification of a phase-diffusive Josephson signal in an STM junction uses the I–V peak at finite voltage, its dependence on junction resistance and temperature, and a microwave response [C-002]. A baseline-subtracted signal is used for maps [C-005].

**Assessment.** Sound in part, with gaps. The scaling is a strong discriminator against a linear quasiparticle term, and this review's digitisation finds exponent about 1.8 in 1/R_J with a small residual. The phase-diffusive regime is expected for these resistances (E_J/kB T below 0.16 even for an ideal junction, 07_verification.md). Missing: temperature or field dependence, an I–V curve, any second position (a Cu site against an O site), uncertainties, and the unit error on the Fig. 1d axis. The fit is forced through the origin, so it cannot reveal a linear term.

**Claims affected.** B-02, B-04, B-05.

**What would close it.** Fig. 1d at an O and at a Cu site with an intercept allowed, the peak above a stated baseline, and one temperature series through the Pb Tc or a field series.

## Topic 2: Definition of g0, background and the state of the junction in maps

**What the paper does.** g0(r) is the zero-bias differential conductance after stabilising at a setpoint and disabling the feedback (p. 2). No baseline subtraction, normalisation or smoothing is described.

**What standard practice requires.** Report the peak above a stated off-peak conductance [C-005] and state the tip-height control, since g0 scales as the square of junction conductance [C-002].

**Assessment.** Gap. In the inset of Fig. 1c the zero-bias value at the highest conductance (about 38 nS) is more than twice the off-peak conductance at ±0.3 mV (about 15 nS), so "g0" mixes peak and baseline; diagonal and Cu-site values of about 2 nS (Fig. 2c,d) show a floor of unknown origin (a 4×10⁻⁵ thermal quasiparticle estimate cannot account for it). It is not stated whether the setpoint was re-established at each map pixel or the tip was at constant height. The gap-edge conductance at O and Cu sites is similar in the Fig. 3a,b insets, which limits the concern but does not remove it.

**Claims affected.** A-04, C-01, C-03, C-04, C-05, C-10, D-07.

**What would close it.** A map of the zero-bias peak above its baseline, the setpoint procedure, and the 1/R_J dependence of the floor.

## Topic 3: Registry, lattice calibration and replication

**What the paper does.** Cu and O positions are "assigned" and overlaid (Fig. 2). The map covers about 1.3 nm; two parallel paths and two diagonals are profiled; spectra at four O and four Cu sites are "selected" (Fig. 3a,b).

**What standard practice requires.** A stated registry rule, a length-scale calibration and independent repetition (several maps, tips, regions) [P-18, P-25]. The concurrent study fixes the registry by Bi above Cu [C-005].

**Assessment.** Gap. The registry rule is not given, the Cu spacing in Fig. 2c is about 7% below a = 0.383 nm (read by eye), the number of independent measurements is not stated, and the A and B paths differ by about 1.5× in mean O-site amplitude without comment. The pattern itself is symmetry-defined and is reproduced by an independent experiment [C-005], which is the main reason the observation (C-01) is credited.

**Claims affected.** A-05, C-01, C-02, C-05, C-07.

**What would close it.** A statement of the registry method and uncertainty, a calibrated length scale, and a second region or tip.

## Topic 4: Sample characterisation

**What the paper does.** Pb-doped Bi2212 crystals, formula Bi1.2Pb0.8Sr2CaCu2O8+δ, cleaved in situ; Pb suppresses the supermodulation [42]; coherence peaks at ±20 meV (pp. 2–4). No Tc, doping, measured composition or crystal growth details are given.

**What standard practice requires.** Report Tc and doping, and measured composition, because both affect the gap and the band structure used in the calculation.

**Assessment.** Gap, partly closable from the literature. For the nominal x = 0.8 composition the cited source reports a measured Pb content of about 0.58, Tc about 84 K and overdoped bilayer-split bands, and a weak residual modulation [C-003]. The paper uses Δ0 = 19 meV in the calculation and does not link it to a doping. The sample claim A-01 is Supported.

**Claims affected.** A-01, C-08, C-09, D-01.

**What would close it.** Tc and doping for the crystals used, and the doping in the tight-binding model.

## Topic 5: Calculation inputs and the bilayer construction

**What the paper does.** Bilayer tight-binding model "with parameters reported for Bi2212 [44]", d-wave gap Δ0 = 19 meV, tip gap 1.4 meV, T = 1.6 K, tip about 5 Å above the BiO surface, Wannier functions from [45], tip coupled to both layers, Eq. (1) (p. 4, Fig. 4).

**What standard practice requires.** List the inputs so the result can be repeated; state how the second layer enters [C-001, C-004].

**Assessment.** Gap. No parameter values are given; the reachable record of [44] is an ARPES doping study (abstract only), and [45] runs its own simulations in a one-band reduction of a two-band Wannier Hamiltonian, so the lower-layer weighting in Eq. (1) is the paper's own. The structure of Eq. (1) matches [C-001], where a one-band model was used. The pattern is determined by symmetry according to [C-001], so the gap does not endanger the qualitative result, but it limits the statements about "bilayer" and "realistic" matrix elements.

**Claims affected.** D-01, D-02 (note only), D-03, D-04, D-07.

**What would close it.** A parameter table and a comparison between one-layer and bilayer results.

## Topic 6: Comparison of model and data, and the sign-change inference

**What the paper does.** Fig. 4b is placed beside Fig. 2b; the text says the calculation "reproduces the principal spatial features". A symmetry argument explains the diagonal zeros (pp. 4–5).

**What standard practice requires.** A quantitative comparison on equal terms (Ic² against g0, or Ic against its square root), a control calculation for a state without sign change, and ideally a control measurement on an s-wave surface with the same tip [C-001, C-005].

**Assessment.** Gap. The comparison is by eye, uses Ic against g0 ∝ Ic², lacks the experimental floor, and has no control calculation. The measured quantity is phase-blind, so the sign change is inferred from the symmetry of the pattern. The symmetry argument itself is sound (D-05, High).

**Claims affected.** D-05, D-06, D-07, D-08.

**What would close it.** Line cuts with an overlay, an s-wave or extended-s calculation, and an s-wave surface measured with the same tip.

## Topic 7: Statistics, uncertainty and availability

**What the paper does.** No uncertainties or error bars on any figure, no fit statistics, no number of tips, samples or regions, and no data or code availability statement (Figs. 1–3; end matter).

**What standard practice requires.** Uncertainties on slope and peak heights, the number of independent units, and a data statement [P-1, P-3, P-18, P-19].

**Assessment.** Gap. The scatter that is visible in Fig. 1d (about 3% of the maximum) is what the measurement should give, and the profiles are smooth enough to read. The omissions limit how far the replication claims (C-02, C-07) can go.

**Claims affected.** B-04, C-02, C-05, C-07.

**What would close it.** Error estimates, counts of independent measurements and a deposited data set.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7; no statement |
| P-2 | Analysis detail to repeat | departs | Topics 2, 5; A-04, D-01 |
| P-3 | Uncertainty stated | departs | Topics 1, 7; B-04, C-05 |
| P-4 | Uncertainty carried through | departs | Topic 7; B-04 |
| P-5 | Calibration described | departs | Topic 3; A-05 |
| P-6 | Control where effect absent | departs | Topic 1; B-02 |
| P-7 | Alternatives tested | departs | Topics 1, 2, 6; B-02, C-04, D-08 |
| P-8 | Processing steps described | departs | Topic 2; A-04, A-05 |
| P-9 | Unprocessed data available | not enough detail to tell | Topic 2; Figs. 2b, 3 appear unsmoothed but this is not stated |
| P-10 | Robustness to processing | not enough detail to tell | Topic 2; C-01 |
| P-11 | Independent lines of evidence | departs | Topic 6; D-07, D-08 (one technique; an outside study, C-005, supplies a second experiment) |
| P-12 | Conclusions matched to results | departs | D-07, D-08; Abstract "reveal how" against p. 5 "consistent with" |
| P-13 | Values beyond established limits | complies | B-02, B-05; g0 is far below the normal conductance and E_J/kB T is small |
| P-14 | One value and units per quantity | departs | B-04; Fig. 1d axis µS against nS |
| P-15 | Numbers recomputable | complies | R_J and 1/R_J from setpoints (0.2 to 3 MΩ; 0.33 to 5 µS); fit slope gives 12.4 nS at the 85 nA setpoint; lattice spacing 7% low noted under A-05 |
| P-16 | Figures show what text says | departs | B-04, C-05; Fig. 1d label; "pronounced" peaks at O-1 and O-4 |
| P-17 | Separate panels, separate data | not enough detail to tell | C-06; Fig. 2c and Fig. 3d,g may be the same acquisition |
| P-18 | Number of independent units | departs | Topic 3; C-02, C-07 |
| P-19 | Effect sizes with uncertainties | departs | Topic 7; B-04, C-01 |
| P-20 | Analysis choices disclosed | departs | C-05 ("selected" sites); Topic 3 |
| P-21 | Scatter fits the measurement | complies | B-04; Fig. 1d scatter about 3% |
| P-22 | Josephson controls beyond scaling | departs | Topic 1; B-02 |
| P-23 | Josephson signal separated from background | departs | Topic 2; A-04, C-03, C-04 |
| P-24 | Junction conductance fixed or normalised in maps | not enough detail to tell | Topic 2; A-04, C-01 |
| P-25 | Registry explained | departs | Topic 3; A-05 |
| P-26 | E_J compared with kB T | departs | B-05 (not given; this review's estimate supports the claim) |
| P-27 | Calculation inputs listed | departs | Topic 5; D-01, D-02 |
| P-28 | Model and data compared on equal terms | departs | Topic 6; D-07 |
| P-29 | Sign-change inference tested against alternative | departs | Topic 6; D-08 |

## Effect on verdicts

No verdict changed.
