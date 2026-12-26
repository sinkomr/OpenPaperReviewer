# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and characterization

**What the paper does.** A 385 nm CrSBr crystal on a 187 nm BSCCO flake exfoliated from a bulk underdoped crystal with Tc = 62 K, thicknesses from atomic force microscopy (p. 2, p. 4); a second stack with a 10 nm hBN spacer (p. 3). Crystal sources are listed under Author contributions (p. 7); electrical characterization of exfoliated BSCCO flakes is credited there (p. 7).

**What standard practice requires.** A transition temperature used for a quantitative comparison is measured on the sample used; the doping level, the stacking environment and the surface condition of an exfoliated cuprate are stated, because a degraded surface layer changes the screening. The precedent method reported the film thickness and checked the extracted λL against an independent measurement [C-001].

**Assessment.** Gap. No transport or susceptibility data, no doping level, no AFM image, no environment or exposure time are given. The thickness enters the model (Eq. 4) and has no stated uncertainty. The velocity onset near 62 K corroborates the stated Tc to a few K.

**Claims affected.** A-01, C-01, D-03.

**What would close it.** A Tc(T) curve of each flake used (and in field), the AFM line scans with uncertainties, and the doping and stacking conditions.

## Topic 2: Optical measurement and extraction of the group velocity

**What the paper does.** Pump 520 nm and probe 700 nm, line foci 1.4 µm FWHM, galvo-controlled separation, two separations per condition with 25 alternating repeats; ⟨v_g⟩ = Δs/τmax from the envelope of the cross-correlation (SI pp. 23 to 24, pp. 2 to 3). Δs is chosen larger than √2 times the beam diameter and below the bound of Eq. S116 (SI Fig. S2a).

**What standard practice requires.** An estimator is validated on synthetic data and its bias carried into the result; the reference (bare-flake) velocity is taken under the same field, temperature and method; pump power and heating are stated and tested, since a laser can heat a superconductor locally (the precedent notes the influence of its excitation laser on vortices [C-001]).

**Assessment.** Partly sound, partly gap. Sound: the in-situ comparison on one flake (Fig. 1), the alternating-position protocol against galvo hysteresis, a derivation of the estimator's validity condition (Fig. S2a), and a 25-repeat average. Gap: the bias of up to 6.5% (Fig. S2b) is not stated to be applied; the bare velocity differs between figures (about 5.5, 5.9, 6.4 and 6.5 to 6.6 km/s, Q-2); pump power and heating tests are absent; the temperature and field of Fig. 2b, c are unstated.

**Claims affected.** A-03, A-04, A-05, C-01, D-03.

**What would close it.** The ratio of Fig. S2b applied and stated; bare-flake velocity at every field and temperature used in Fig. 4; a power series showing no dependence of the step position.

## Topic 3: Model and inversion to λL and ρs

**What the paper does.** Dispersion Eq. 3 from SI Sec. 1, with ω0 and v0 from the bare flake, L and h from AFM, one unknown λL; ⟨v_g⟩ computed from Eq. S96 with a Gaussian |A|²; inversion by Fig. S3c; ρs from Eq. 6 with d = 1.54 nm (pp. 4 to 5; SI Secs. 3 to 6).

**What standard practice requires.** The model's approximations hold at the temperature, field and frequency of the data, and the extracted quantity is checked against an independent measurement with an uncertainty budget. The precedent states its approximation conditions and checks its λL against nano-SQUID data [C-001].

**Assessment.** Mixed. Sound: Eq. 3 is derived, dimensionally consistent and structured like the published one; I reproduced v0 = 7.61 km/s (paper 7.58) and Fig. S3c within about 0.15 km/s from Eqs. S96, S129, S130 (work/R0011/chk2.py), and Eq. 6 is a correct layer conversion consistent with the standard jump condition (C-06). Gap: no uncertainty budget (my recomputation shows 1% in velocity is about 7% in ρs; 3% in the bare velocity about 18%; 10% in beam width about 15%; doubling d doubles ρs); no independent λL; neglected damping and vortex response untested near and through the transition.

**Claims affected.** C-01, C-02, C-05, C-06, C-07, C-08, D-03.

**What would close it.** An independent λL(T) on the same flake and an uncertainty budget propagated through Eqs. S129, S130 and S96.

## Topic 4: Controls and nulls

**What the paper does.** Bare CrSBr beside the heterostructure on one flake (Fig. 1); the bare flake over 10 to 83 K and the heterostructure above Tc (Fig. 2d); a 10 nm hBN spacer (Fig. 2e, f; Fig. 4c, d).

**What standard practice requires.** A comparison where the effect should vanish, and, for a mechanism claim, tests of predictions peculiar to the mechanism.

**Assessment.** Sound for the question "does superconductivity cause the velocity change": three controls point the same way and the effect is large. Gap for "which coupling mechanism" and for "field-induced": there is no spacer series, no scan in L or h, no zero-field or low-field ρs, no field-misalignment test, and no second superconductor.

**Claims affected.** B-03, B-04, B-05, E-01.

**What would close it.** Velocity against spacer thickness from 10 nm to about 1 µm; ρs at 0 and 0.15 T; the field-angle dependence.

## Topic 5: Uncertainty, replication and statistics

**What the paper does.** Fig. 1e quotes ±0.1 and ±0.2 km/s; the other figures have no error bars; ρs in Fig. 4b, d has none; the number of devices is two (without and with hBN), the number of flakes and cooldowns is not stated.

**What standard practice requires.** An uncertainty on each headline quantity with its components, the number of independent samples, and conclusions stated at the precision the data allow [C-001 for the precedent's practice; JCGM 100 as the general standard, recorded in the checklist cards, not opened in this run].

**Assessment.** Gap. The headline comparison with 2T/π is at a 10% level and rests on points without uncertainties. The scatter in the plotted points is visible (bare velocity ±0.2 km/s, ρs scatter of about ±5 to ±10 K below 57 K) and is not carried into the result.

**Claims affected.** A-03, A-05, D-02, D-03, D-04.

**What would close it.** Error bars on every plotted point; the number of flakes, devices and cooldowns; a repeat of Fig. 4 on a third device.

## Topic 6: Consistency between figures and between techniques

**What the paper does.** The same quantities appear in Figs. 1 to 4 and the SI under different conditions.

**What standard practice requires.** One value for each quantity wherever it appears, or an explanation of why they differ.

**Assessment.** Gap, and recorded as questions. The bare velocity differs by up to 1.1 km/s between Fig. 1e, 2d, 2e, f and SI p. 24 (field, temperature and estimator differ, and are not compared); ω0 is 33.7 GHz in Fig. 3c and 26 GHz in the SI; the 8.2 km/s of Fig. 2b, c has no stated temperature or field; Fig. 4a, c are vertically displaced without comment; the convergence "approximately 5 K above Tc" is 4 to 9 K in Fig. 2d. The recomputed numbers (8.2 km/s, 30%, 7.63 km/s, B* = 0.198 T, the 100 K ↔ 10.5 µm⁻² axis) agree.

**Claims affected.** A-03, B-02, C-03, C-04, D-01.

**What would close it.** A table of v0, ω0 and the bare velocity at each field and temperature, and the stated conditions of each figure.

## Topic 7: The BKT test

**What the paper does.** Compares the step in ρs(T) with a dashed line (2/π)T and reports a crossing; states agreement within 10% (p. 2, p. 5).

**What standard practice requires.** The jump is the value of ρs just below T_BKT, with an uncertainty, in a system that is two-dimensional; finite-frequency measurements are interpreted with the dynamics of vortices [C-009; its abstract treats the linear response of a film near the transition but does not state how the jump is rounded]; inhomogeneity broadens the step and leaves a tail in the superfluid density below T_BKT [C-010]; the original statement of the jump applies to the static limit of the two-dimensional XY model [C-006] and to films [C-005].

**Assessment.** Gap. The crossing is by definition where ρs(T) meets the line and is weakly discriminating for a steep fall; the paper gives no uncertainty, no definition of the step height, no frequency dependence, and ρs is not shown at fields where the step should be absent. The strongest reading (a fall of about 40 to 50 K to zero over 1 to 2.5 K) is established.

**Claims affected.** D-02, D-03, D-04, E-01.

**What would close it.** Error bars, a defined step height, ρs at B ≤ 0.2 T and at zero field, and the stiffness at more than one magnon frequency.

## Topic 8: Field, orientation and the vortex state

**What the paper does.** A bias field of 0.15 to 0.40 T along the CrSBr a-axis, assumed parallel to the CuO2 layers; B* from Efetov's formula with γ ≈ 700 (Eq. 7).

**What standard practice requires.** The field angle against the layers is stated and shown not to matter, because a small perpendicular component adds pancake vortices in a layered superconductor; γ is measured on the crystal used, since B* scales as 1/γ; opposing theory is discussed [C-003, C-004].

**Assessment.** Gap. Alignment is not stated; γ is quoted from other samples (C-002 reports γ ≈ 600 at 0.5Tc for Tc = 69.4 K and a decreasing γ(T)); the static moment of CrSBr under the bias field is not discussed (B-06).

**Claims affected.** B-06, E-01, E-02.

**What would close it.** The field-angle dependence of the step, the γ of the crystal from Josephson plasma resonance, and a discussion of the Korshunov and Larkin result.

## Topic 9: Availability of data, code and supplementary material

**What the paper does.** No data or code availability statement. The SI is complete for the main text and gives the equations and parameters of the analysis (SI Secs. 3 to 6).

**What standard practice requires.** A repository or stated reason for the data of the main results; analysis code or a description precise enough to repeat [Wilkinson et al. and Munafò et al., named in the checklist card; not opened in this run].

**Assessment.** Gap for data and code. The analysis is described well enough to recompute the inversion from the stated parameters (I did so), but not the choices that enter Fig. 4 (which bare velocity, whether the S2b ratio is applied, the offsets).

**Claims affected.** C-01, D-03.

**What would close it.** A data statement and the raw traces and analysis script for Fig. 4.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | departs | Topic 9 |
| P-2 | Analysis repeatable from description | not enough detail to tell | A-04; C-01; Topic 3, 9 |
| P-3 | Uncertainty on each quantity | departs | A-03; C-01; D-03; Topic 5 |
| P-4 | Uncertainty propagated into λL, ρs | departs | C-01; D-03; Topic 3 |
| P-5 | Calibration described | not enough detail to tell | A-01; Topic 1, 2 |
| P-6 | Control where effect absent | complies | B-03; Topic 4 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 4, 5 |
| P-8 | Alternatives tested by measurement | departs | B-05; E-01; Topic 4 |
| P-9 | Processing steps described | not enough detail to tell | A-04; Topic 2, 3 |
| P-10 | Raw data shown | complies | A-02 (Fig. 1c, d); Fig. 2b; Fig. S3a |
| P-11 | Robustness to processing choices | departs | C-01; C-05; Topic 3 |
| P-12 | Evidence for tier-3 claims | departs | D-03; E-01 |
| P-13 | Independent lines of evidence | departs | E-01; F-01 |
| P-14 | Conclusions matched to results | departs | E-01; F-01; F-02 |
| P-15 | Values beyond established limits | complies | C-01 (Q-8 noted) |
| P-16 | Same quantity, same value | departs | A-03; C-04; Topic 6 |
| P-17 | Derived numbers recomputable | complies | A-03; C-06; C-08; E-02 |
| P-18 | Figures show what the text says | departs | B-02; D-01; Topic 6 |
| P-19 | Separate measurements are separate data | complies | A-02; B-04; D-05 |
| P-20 | Number of independent samples | departs | A-01; B-01; D-05; Topic 5 |
| P-21 | Effect sizes with uncertainties | departs | D-01; D-02; D-03; D-04 |
| P-22 | Analysis choices disclosed | departs | D-01; D-02; D-04 |
| P-23 | Scatter fits the measurement | not enough detail to tell | A-05; D-04; Topic 5 |
| P-24 | Baseline and estimator bias | departs | A-03; A-04; Topic 2 |
| P-25 | Independent check of the extracted λL | departs | C-01 |
| P-26 | Model assumptions hold at the data conditions | departs | B-05; B-06; C-07 |
| P-27 | Jump identified with uncertainty and rounding | departs | D-03; E-01; Topic 7 |
| P-28 | Decoupling against the alternative; field alignment | departs | E-01; E-04; Topic 8 |

## Effect on verdicts

No verdict changed.
