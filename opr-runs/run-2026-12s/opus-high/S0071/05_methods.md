# Phase 5: Methods deep-dive

## Topic 1: Transient XUV reflection measurement

**What the paper does.**
- HHG continuum (40–60 eV) from a few-cycle white-light driver in argon, with an Al filter.
- 400 nm p-polarized pump; reflection at 10° grazing incidence (80° from normal).
- Edge-pixel referencing for source-noise suppression (Supp. Note 2, pp. 16–17).
- Signal defined as ΔOD = −log10(I_on/I_off) of reflected intensity (p. 5) and read as absorption (A-09).

**What standard practice requires.**
- Comparisons with theory made in reflectivity, converting computed absorption through the Fresnel relations at the measured angle, as the parent BSE method does for reflectivity data [C-007].
- Statement of the probe's information depth compared with the pump absorption depth (P-26, unverified judgement).

**Assessment.**
- Sound: one continuum covers both edges, and source noise is suppressed by edge-pixel referencing (Supp. Note 2).
- Gap 1: at 80° from normal the reflectivity change mixes Δn and Δk, so feature positions and shifts of a few tenths of an eV need not equal absorption shifts. Nothing in the paper shows the transient BSE output converted to reflectivity (A-09).
- Gap 2, probe depth (calculation, assumption-laden). Assume an XUV attenuation length of order 10–30 nm at 45–60 eV, not verified in this run. At 10° grazing incidence the sensitivity depth is then ≈ sin 10° × (10–30) nm ≈ 2–5 nm, i.e. a few layers (c ≈ 0.88 nm [C-009]). The pump deposits over ≈ 30 nm (A-02). The probed layer is thus the surface, where carriers can diffuse into the bulk. Surface preparation (cleaving, air exposure) is not stated.
- Sensitivity: the conclusion that the probe is much shallower than the pump holds unless the attenuation length is ≳ 150 nm, which is unlikely near these edges.

**Claims affected.** A-09, B-01, B-04, D-03, D-04.

**What would close it.** The transient BSE converted to reflectivity at 80°; the pump spot, angle and surface preparation; a statement of probe and pump depths.

## Topic 2: Excitation regime: density, heating, Auger

**What the paper does.** A single fluence, ~9 mJ/cm², stated to give ~4.1 × 10²¹ cm⁻³ (p. 4, p. 16). There is no fluence series and no damage test.

**What standard practice requires.**
- A density derived from stated optical constants.
- A check that recombination (Auger) and heating are negligible on the measured timescale, or are included [C-012].
- Separate modelling of thermal effects [C-007].

**Assessment.** Gap (calculations in A-02 and the group B header):
- The density is ≈ 1.6 electron–hole pairs per cluster.
- It is ~2,000–9,000 × the density at which exciton-to-polaron conversion saturates [C-004].
- It is in a regime where Auger recombination, whose rate rises steeply with density in this material [C-008], can reach the ps scale.
- The energy deposited, n·(hν − Eg) ≈ 1.05 kJ cm⁻³, would heat the phonon bath by ≈ 470–610 K as carriers cool.

Each of these can change the 44–45 eV and 56.5 eV kinetics on the ~1 ps timescale attributed to hole cooling. A fluence series is the standard way to separate them (density-dependent Auger, density-independent intraband cooling), and it is absent.

**Claims affected.** A-02, B-04, B-06, B-07, C-04, C-05, C-07, D-04.

**What would close it.** Transient spectra at three to five fluences spanning ~10×. A thermal (heated ground-state) BSE spectrum. The derivation of n.

## Topic 3: Time resolution, time zero and sampling

**What the paper does.** 35 fs pump-laser pulses, doubled to 400 nm, against a few-fs HHG probe. No instrument response or time-zero determination is stated. Delay step ≈ 71 fs, read from Fig. 4a; the first lineout is at 0.07 ps.

**What standard practice requires.** An IRF and t0 measured independently: Adelman et al. use neon for t0 and an IRF of 6.4 fs [C-006]; Molesky et al. state an IRF of ~50 fs [C-012]. Kinetics should be fitted with the IRF convolved (P-23).

**Assessment.** Gap:
- The phase claim (E-04) and the "minimal electron thermalization" claim (B-07, whose first delay sits in the rise) both depend on the first ~100 fs, which the stated sampling and unstated t0 do not resolve.
- A 3.6 THz mode is sampled at ≈ 3.9 points per period, near the Nyquist limit of ≈ 7 THz.

**Claims affected.** B-07, E-01, E-02, E-04, E-05.

**What would close it.** A measured IRF and t0; finer delay steps (≤ 20 fs) over the first 0.5 ps.

## Topic 4: BSE state-filling model and its use

**What the paper does.**
- OCEAN BSE with a modification that empties VB states down to Eh and fills CB states up to Ee (Eqs. S1–S2).
- Spectra computed on a grid Eh, Ee ∈ {1.5, 2.0, 2.5, 3.1} eV.
- Cutoffs chosen per edge and per delay by which curve "best agrees". Ground state validated against static reflectivity (Fig. S3).
- The model "does not account for carrier density" (SI p. 19), a limitation the paper states.

**What standard practice requires.** One carrier distribution per delay applied to every probed edge (P-27, unverified judgement). A quantitative goodness-of-fit with free parameters stated (P-28). Thermal and renormalization terms where relevant [C-007].

**Assessment.**
- Sound: the hole and electron spectra are computed from first principles with the core-hole interaction. The hole-cooling signature at both edges (loss of deep-hole absorption, rise of near-VBM absorption) is specific and is borne out by the data (B-06, C-04). Ground-state agreement at Re is good (A-10).
- Gap 1: the two edges require different Ee (2.0 against 3.1 eV) and different Eh (3.1 against 2.5 eV at 0.07 ps). In a state-filling model that is one distribution, so this is an inconsistency, not a measurement of where carriers sit (C-06, D-02).
- Gap 2: the grid is coarse (0.5–0.6 eV steps), there is no residual or metric, and the 1.7 ps cutoff is given two values (B-08).
- Gap 3: a single cutoff conflates the number of carriers with their energy, since lowering Eh removes holes as well as cooling them. That matters for any inference from integrated weights (D-04).
- Gap 4: no BGR, heating or excitonic-screening term is modelled [C-013].

**Claims affected.** B-05, B-07, C-05, C-06, D-02, D-04, D-07, D-08, F-03.

**What would close it.** A joint two-edge fit per delay with continuous Eh and Ee, uncertainties and residuals, plus thermal and rigid-shift basis spectra.

## Topic 5: SVD and kinetic fitting

**What the paper does.** SVD at the Re edge only, with three components retained and components 2 and 3 shown as a weighted average with unstated weights (Supp. Note 3, Fig. S2). Kinetic traces are averaged over windows (44–45, 45.9–46.3 eV, and unstated Se windows) and fitted with unstated functions, giving τ with ± of unstated meaning (Figs. 2d, 3d).

**What standard practice requires.** SVD followed by a target or global kinetic model with physically constrained spectra [C-006, Eq. 1] (P-29). Stated fit functions and uncertainty definitions (P-3, P-9).

**Assessment.** Gap:
- SVD components are rank one and cannot carry a spectral shift, so "component 1 … hole thermalization" is not what the decomposition can show (B-09). The BGR label is untested (B-10).
- The τ values agree with the traces by eye. Their uncertainties cannot be interpreted, and the 3d3/2 rise is only about 2× the point scatter (C-07).

**Claims affected.** B-04, B-09, B-10, C-07, F-03.

**What would close it.** A global target analysis with BSE basis spectra (hole, electron, rigid shift, heating), stated fit functions with IRF, and uncertainty definitions.

## Topic 6: Coherent-phonon analysis

**What the paper does.** One trace (45.9–46.3 eV) with a sine fit and an FFT (Fig. 4). Period stated as 270 fs (3.6 THz). Phase described as cosine. Assigned to cluster twisting by citation.

**What standard practice requires.**
- Residual oscillations after subtracting the population kinetics, mapped over energy.
- A damped-cosine fit with frequency, phase and uncertainties, referenced to an independent t0 [C-005, C-006].
- An FFT with resolution and noise floor; comparison with computed phonon frequencies [C-003] (P-30, P-31).

**Assessment.** Gap:
- The drawn fit has a 0.56 ps period, not 270 fs (E-01). The FFT has comparable peaks at four frequencies with ≈ 0.5 THz resolution and no noise floor (E-02).
- The phase is not measured (E-04). Absence of oscillation in other regions is asserted but not shown (E-05).
- DFT places twisting modes at ≈ 1.5–2.5 THz [C-003] (E-03).

**Claims affected.** E-01 to E-06, F-01, F-03.

**What would close it.** An energy-resolved oscillation map at both edges, a damped-cosine fit with phase and t0, an FFT noise floor, and a DFT phonon comparison.

## Topic 7: DFT set-up

**What the paper does.** PBE norm-conserving pseudopotentials, a 16-atom cell "a = b = c = 6.67 Å", 300 Ry cutoff, 8×8×8 k-mesh, "fully relaxed" (Supp. Note 4.A). Gap 1.2 eV.

**What standard practice requires.** The experimental lattice or a relaxed lattice with vdW correction, stated in full. Gap underestimate acknowledged. Valence spin–orbit for a 5d metal stated.

**Assessment.**
- Gap: the stated cell conflicts with the measured c ≈ 8.8 Å [C-009] (A-07); the PBE underestimate of ~0.3–0.4 eV is called "similar" (A-03); valence spin–orbit for Re is not mentioned.
- Sound: the band-edge locations and gap match an independent calculation at the experimental lattice [C-003], so the in-plane band character used in the interpretation is probably reliable.

**Claims affected.** A-03, A-07 (minor knock-on to D-02, D-04 via the band projections).

**What would close it.** The full cell before and after relaxation; a statement on SOC and on whether cutoffs were scissor-corrected.

## Topic 8: Availability and reporting

**What the paper does.** No data or code statement. The modified OCEAN code is "discussed previously". The number of crystals and scans is not stated. Raw maps are shown (Figs. 2a, 3a) but not data files.

**What standard practice requires.** Data and code deposited, or a reason given (C-AVAILABILITY). The number of independent samples (C-STATISTICS 1).

**Assessment.** Gap. The cross-edge inconsistency (Topic 4) and the phonon analysis (Topic 6) cannot be re-checked by a reader without the data.

**Claims affected.** All of groups B–E.

**What would close it.** A repository with the transient maps, the BSE spectra and the fitting scripts; the number of crystals and scans.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code availability | departs | Topic 8; A-07 |
| P-3 | Uncertainties stated | departs | B-04, C-07; Topic 5 |
| P-4 | Uncertainties propagated | departs | A-02; D-02 |
| P-5 | Energy calibration and resolution | not enough detail to tell | Topic 1 |
| P-6 | Null or control measurement | departs | E-02, E-05; Topic 2 |
| P-7 | Protection against expectation in fitting | departs | B-05; Topic 4 |
| P-8 | Alternatives tested by measurement | departs | B-06, C-05, D-04, E-05; Topic 2 |
| P-9 | Processing steps described | departs | B-04, B-09, E-01; Topic 5 |
| P-10 | Unprocessed data shown | complies | B-01, B-02 (maps in Figs. 2a, 3a) |
| P-11 | Robustness to processing | not enough detail to tell | E-02; Topic 5 |
| P-12 | Tier-3 claim evidence | departs | F-01, E-06 |
| P-13 | Independent lines of evidence | departs | D-07, D-08 (XUV + DFT only) |
| P-14 | Conclusions matched to results | departs | D-06, D-08, F-01, F-04, F-05 |
| P-15 | Values beyond established limits | departs | A-02; Topic 2 |
| P-16 | Same values everywhere | departs | B-08, D-02, A-07 |
| P-17 | Derived numbers recompute | departs | E-01 (period vs fit); A-02 recomputed in order of magnitude only |
| P-18 | Figures show what text says | departs | E-01 (Fig. 4a), C-05 (Fig. 3d caption), D-08 (Fig. 1c) |
| P-19 | Separate panels show separate data | complies | Fig. 2a and Fig. S2c differ in noise as a reconstruction should; Fig. 2b and 3b lineouts differ |
| P-20 | Number of samples stated | departs | A-01; Topic 8 |
| P-21 | Analysis choices disclosed | departs | B-05, E-02; Topic 4 |
| P-22 | Scatter fits stated uncertainty | not enough detail to tell | B-04, C-07, E-02 |
| P-23 | IRF and t0 stated and independent | departs | Topic 3; E-04 |
| P-24 | Carrier density derivation and regime | departs | A-02; Topic 2 |
| P-25 | Computed spectra converted to reflectivity | not enough detail to tell | A-09; Topic 1 |
| P-26 | Probe depth vs pump depth | departs | Topic 1 |
| P-27 | One carrier distribution across edges | departs | C-06, D-02; Topic 4 |
| P-28 | Quantified theory–experiment agreement | departs | A-10, B-05; Topic 4 |
| P-29 | SVD components assigned via a physical model | departs | B-09; Topic 5 |
| P-30 | Phonon phase fitted against independent t0 | departs | E-04; Topic 6 |
| P-31 | FFT resolution, noise floor, frequency comparison | departs | E-01, E-03; Topic 6 |

## Effect on verdicts

No verdict changed.
