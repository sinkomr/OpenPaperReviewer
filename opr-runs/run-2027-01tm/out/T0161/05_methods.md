# Phase 5: Methods deep-dive

## Topic 1: Zero- and longitudinal-field µSR

**What the paper does.** ZF series 0.07–2 K with active compensation, damped Kubo-Toyabe fit, one LF spectrum at 5 mT and 0.07 K (Sec. III B, Fig. 2).

**What standard practice requires.** A temperature series through T_c, stable nuclear term, LF to show staticity [C-010].

**Assessment.** Sound for the detection: λ_ZF is flat over seven normal-state points and rises at T_c. Gap: fixed fit parameters and the background fraction are not given, and LF is presented as excluding extrinsic sources, which it does not.

**Claims affected.** B-01, B-02, B-03, B-04.

**What would close it.** List fixed parameters; show λ with A0, A_BG and σ_KT fixed and free; a second batch.

## Topic 2: TF-µSR analysis chain (σ_sc → λ → gap)

**What the paper does.** Gaussian fit, quadrature subtraction of σ_nm, Brandt fit of σ_sc(H) at each T, then Eq. 5 fits (Eqs. 3–5, Figs. 3, 9, Table I).

**What standard practice requires.** H_c2(T) consistent with the sample at each temperature, the formula's stated range [C-009], and a test of whether the data separate gap models [C-014].

**Assessment.** The raw low-temperature flatness is clear. Gap: the drawn curves correspond to H_c2 ≈ 42 mT while the text states 70 mT; the H_c2(T) used is not given; 20–30 mT data persist above the single-crystal bulk H_c2(T) [C-001]; moderate nodeless anisotropy is not tested.

**Claims affected.** C-02, C-03, C-05, C-06, C-04 (unaffected).

**What would close it.** Publish H_c2(T) used, refit with it free and fixed, fit anisotropy as a free parameter, and deposit σ_sc(H, T).

## Topic 3: Sample characterization

**What the paper does.** Powder XRD with Rietveld refinement (App. A).

**What standard practice requires.** Bulk evidence of superconductivity and a disorder measure for the batch used, when an unconventional state is proposed [C-010].

**Assessment.** Structure: sound. Gap: no T_c measurement, shielding fraction, residual resistivity or mean free path for this powder. µSR itself shows that a large fraction of the sample has a vortex state (Fig. 8).

**Claims affected.** E-10, F-02.

**What would close it.** Heat capacity and resistivity on the same batch.

## Topic 4: Electron-phonon and Eliashberg calculations

**What the paper does.** DFPT and EPW; λ, ω_log, McMillan T_c; anisotropic Eliashberg gap at 0.5 K (App. B, Fig. 4).

**What standard practice requires.** Dense interpolation meshes with convergence shown [C-011]; T_c over a range of µ*.

**Assessment.** Phonon spectrum and λ: sound, and λ agrees with an earlier calculation [C-007]. Gap: no convergence information for the gap; T_c quoted at one µ*.

**Claims affected.** D-02, D-03, D-04.

**What would close it.** Grids, smearing, cutoff, µ*, convergence plots and the input files.

## Topic 5: Symmetry analysis and gap structure

**What the paper does.** D4h irreps, quartic GL invariants, BdG gap on a sphere (Sec. IV, Fig. 5).

**What standard practice requires.** Lattice-periodic basis functions evaluated on the calculated Fermi surface, and comparison of the resulting thermodynamics with data (reviewer judgement).

**Assessment.** The GL minimization is correct. Gap: the step from the sphere to SrPd2As2 is qualitative; no gap, density of states or superfluid density is computed on the real sheets; the quadratic character of the triplet nodes is not noted; disorder is not discussed.

**Claims affected.** E-08, E-09, E-10, E-11.

**What would close it.** Compute λ⁻²(T) for the proposed state on the DFT sheets and fit the measured curve.

## Topic 6: Data, code and supplementary material

**What the paper does.** Cites two beamtime DOIs; no availability statement; refers to an "SM" that does not exist on arXiv.

**What standard practice requires.** Data and inputs deposited with identifiers.

**Assessment.** Gap.

**Claims affected.** C-03, D-03.

**What would close it.** Deposit raw µSR files (or state the ISIS access route and embargo), fit tables and EPW inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 6 |
| P-2 | analysis repeatable | departs | Topics 2, 4; claim A-04, B-06 |
| P-3 | same values everywhere | departs | claim C-09; T_c 0.92 vs 0.94 K are sourced differently |
| P-4 | derived numbers recompute | departs | claims E-04, C-02; B-04 and C-08 recompute |
| P-5 | figures match text | departs | claims A-02, A-07 |
| P-6 | separate data distinct | complies | Figs. 2, 3, 8, 9; Fig. 8(a,b) restates Fig. 3(a) data as the same measurement |
| P-7 | control where effect absent | complies | normal-state ZF points, claim B-01 |
| P-8 | alternatives measured | departs | claims B-02, C-07 |
| P-9 | evidence for tier-3 claims | departs | claims E-09, E-10, F-02 |
| P-10 | independent evidence | departs | TRSB rests on ZF-µSR alone |
| P-11 | conclusions match results | departs | claims E-11, F-01 |
| P-12 | values beyond limits | departs | claim D-03 |
| P-13 | processing described | departs | PCA pre-processing, fixed fit parameters |
| P-14 | unprocessed data shown | complies | Figs. 2(a), 3(a), 8, 9 |
| P-15 | robust to processing | departs | claim C-02, C-03 |
| P-16 | independent samples | departs | one powder batch, not discussed |
| P-17 | effect sizes with errors | not enough detail to tell | χ² undefined; Δλ has no quoted error |
| P-18 | choices disclosed | departs | µ*, H_c2(T), model set |
| P-19 | scatter against errors | complies | λ_ZF and σ_sc scatter is of the order of the bars; some PC scores scatter more than their bars |
| P-20 | uncertainty stated | departs | H_TRSB, n_s, T_F |
| P-21 | uncertainty carried | departs | claims C-05, C-06 |
| P-22 | calibration described | not enough detail to tell | field zero stated to µT level; thermometry not described |
| P-23 | LF and ZF significance | departs | claim B-03; significance adequate |
| P-24 | Brandt range and H_c2(T) | departs | claim C-02 |
| P-25 | gap models distinguishable | departs | claim C-03 |
| P-26 | Eliashberg convergence | departs | claim D-03 |
| P-27 | gap on real Fermi surface | departs | claims E-08, E-09 |
| P-28 | disorder compatibility | departs | claim E-10 |

## Effect on verdicts

No verdict changed.
