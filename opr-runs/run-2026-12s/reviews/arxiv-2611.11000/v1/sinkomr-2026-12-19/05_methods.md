# Phase 5: Methods deep-dive

## Topic 1: Acceptor conjugation and binding to the silica surface

**What the paper does.** ATTO 590 NHS ester is reacted with a 5-fold molar excess of APTES in anhydrous DMSO (30 min), 210 µL of water is added, and the mixture is used without purification (p. 14). The product is identified by accurate-mass LC-MS in a separate acetonitrile reaction, with the starting materials as controls and several hydrolysed silane forms assigned (SI Figs. S1-S4). The conjugate is added to the silica-TDBC dispersion, incubated overnight and filtered through a 100 kDa filter (pp. 14-15).

**What standard practice requires.** Identification of the active species in the conditions used, and a control for non-specific association of the dye with the carrier [C-006, benchmark for donor-acceptor control design; text not opened].

**Assessment.** Gap. The identification is sound for the conjugate (A-03, Supported) but done in another solvent; the preparation uses unpurified conjugate, ATTO 590 acid and excess APTES (all seen in Fig. S3, S4), and no control separates covalent attachment from adsorption (A-04).

**Claims affected.** A-04, A-02, B-05 (indirectly).

**What would close it.** Incubation of the sheets with ATTO 590 acid or with unreacted dye at the same loading and the same filtration; retained dye measured by absorption; repeated washes.

## Topic 2: Structural characterization and donor-acceptor separation

**What the paper does.** SEM of dried deposits of bare, encapsulated and functionalized sheets (Fig. 2a-c); AFM in air of one encapsulated sheet (two line profiles, Fig. 2e: steps of 8.6 ± 0.4 nm each, quoted as 8.9 nm); bare-sheet thickness (2.7 nm) from ref. 23; linker length from an Avogadro model (0.767 nm); z = 3.9 nm (pp. 6-7).

**What standard practice requires.** A distance-dependence claim in FRET needs a distance that is measured or varied and an account of where the transition dipoles sit [C-008, Stryer and Haugland; text not opened, judgement unverified].

**Assessment.** Gap. Morphology by SEM is adequate for the qualitative claims (A-05, A-06). The AFM is one sheet, two profiles; the shell is inferred from a thickness from another sample; the position of the dipole planes is not defined; no AFM was done on functionalized sheets; z has no uncertainty (A-02, D-03, D-04).

**Claims affected.** A-02, A-07, D-03, D-04, D-06.

**What would close it.** Thickness statistics on many sheets before and after functionalization; a shell-thickness series.

## Topic 3: Quantification of acceptor loading

**What the paper does.** Pellets of hybrids (8000 rpm, 25 min) and of a donor-only reference are dissolved in methanol; TDBC and ATTO 590 are determined by standard addition; TDBC in the hybrids is taken from the donor-only reference; the ratios are "assumed to be representative" of the 100 kDa-filtered samples used for optics (p. 15, SI Fig. S5).

**What standard practice requires.** An uncertainty on each ratio, and assay of the sample actually measured (core card C-UNCERTAINTY).

**Assessment.** Gap. Standard addition removes matrix effects and the ATTO 590 ratio between the 44:1 and 19:1 samples is consistent (2.3 against 2.3). But the intercepts carry 25% (19:1) and 63% (44:1) relative uncertainty (printed fit tables), nothing is reported on replicates, and a mass balance from the stated volumes puts the maximum added ratio near 1:24, so 1:19 requires TDBC loss. The ordering of the loadings is supported (B-04); absolute values are good to tens of percent.

**Claims affected.** A-08, D-05, B-04.

**What would close it.** Both chromophores assayed on the filtered optical sample, with replicates.

## Topic 4: Statistics, replication and uncertainty

**What the paper does.** One sample per condition for every efficiency (19:1 only), one decay pair, one AFM sheet, one QY series per species. Fit uncertainties are given for the lifetimes (± 1.2 and ± 2.2 ps) and in the printed standard-addition tables. No efficiency, QY, thickness, ratio, J, z, ρ_A or k_ET has an uncertainty or a replicate. The SI gives a ± for the lifetimes only.

**What standard practice requires.** An uncertainty on each headline quantity and the number of independent samples [JCGM 100:2008 via the core cards].

**Assessment.** Gap. The comparisons that matter (donor-only against construct in the same spectrum; lifetime against lifetime) are internally controlled and the shortening and quenching are large against any plausible scatter, so the qualitative conclusions are secure. The quantitative values (75-81%, 55%, 91%) cannot be given an error bar from the paper.

**Claims affected.** C-01 to C-06 (supported but without uncertainty), C-04, D-01, D-06.

**What would close it.** At least three independent preparations per loading, with the spread reported.

## Topic 5: Steady-state efficiency analysis

**What the paper does.** Donor quenching from the peak and from the integrated area of a fitted residual donor line; sensitization from a spectral decomposition after subtraction of an acceptor-only spectrum, with and without QY correction (SI 6.1-6.2, Fig. 4, S9). 450 nm excitation.

**What standard practice requires.** Correction for direct acceptor excitation and for the donor tail; use of both species' QYs for the sensitization estimate; agreement with an independent estimate [C-006; text not opened].

**Assessment.** Sound with gaps. The formulas are correct (recomputed: 80-81% from 75-76%), the three steady-state estimates agree (75, 79, 81%), and the loading series gives E/(1-E) proportional to acceptor number within about 15% (B-04). Gaps: how the acceptor-only spectrum was scaled, the single sample, the ΦA taken from solution, the axis factor of 10 between Fig. 3e and Fig. 4a (Q-7), the 76% against 75% inconsistency (Q-8), no PLE-versus-absorption efficiency. Reabsorption is small by my estimate (B-03).

**Claims affected.** C-01, C-02, C-03, C-04, B-02, B-04.

**What would close it.** The scaling of the direct-excitation component stated; efficiency for all four loadings; PLE normalised to absorption.

## Topic 6: Time-resolved photoluminescence

**What the paper does.** 515 nm pulsed excitation (180 nW, 10 MHz, 45 µm spot); streak camera; single-exponential reconvolution fit; donor emission of the construct separated by global spectral fitting (p. 17, Fig. S10). 206.9 ± 1.2 ps against 93.3 ± 2.2 ps.

**What standard practice requires.** A measured instrument response, a decay model checked by residuals, and where the sample is heterogeneous a multi-component fit [C-006].

**Assessment.** Sound for the qualitative result, gap for the quantitative one. The shortening is visible in the raw traces. The construct lifetime is close to the instrument response shown, the fit is single-exponential while the authors explain the gap to steady state by heterogeneity, no residuals are shown and ±2.2 ps is the fit curvature only. Reabsorption or photon recycling at J-band absorbance of about 0.46 in 0.1 mm is not discussed for the lifetime sample (Q-20).

**Claims affected.** C-05, C-06, C-07, C-09.

**What would close it.** Bi-exponential fit with the response width given, and lifetimes in a thin dilute geometry.

## Topic 7: Quantum yields and spectral overlap

**What the paper does.** Relative QY against R6G (methanol, 0.93) and Rh101 (ethanol, 0.91) from slopes of integrated PL against absorptance, with refractive indices and excitation power ratios (SI 4, 5); J from normalised donor emission and the acceptor extinction (SI 3, Eq. 12).

**What standard practice requires.** Low absorbance for both standard and sample, matching conditions, stated reference values and uncertainty [C-007; text not opened].

**Assessment.** Sound arithmetic (94.5% and 69.5% recomputed), departures in practice: R6G absorptances up to 0.06 against 0.003-0.018 for the sample; no uncertainty; ΦA measured in 50:50 DMSO/water, not on silica in water; scattering of micrometre sheets not separated. The extinction coefficient behind J is not stated, and my order-of-magnitude check (speculative in the extinction input) gives about three times the printed value (D-02).

**Claims affected.** D-01, D-02, C-03, D-06.

**What would close it.** Extinction coefficient and source given; QY of the construct measured; uncertainties.

## Topic 8: The Förster-type model and its link to experiment

**What the paper does.** SI 7 derives the dipole-plane coupling for an isotropic acceptor plane and a point-dipole donor cluster (z^-4), the vanishing infinite-coherence limit, and a rate expression with the measured k_rad; the main text gives regimes (1)-(4) and a point value k_ET = 4.77 × 10^10 s^-1, E = 91% for 19:1 (pp. 10-12, SI p. 46).

**What standard practice requires.** A derivation shown for every regime used, a stated regime of validity checked for the case computed, a prediction with its input uncertainty, and a test against data that could contradict it; the distance law is standard for a dipole above a 2D layer [C-001, opened].

**Assessment.** Mixed. The algebra I rechecked (Eq. 5, Eq. 7, Eq. 14 constant and result) is right and the z^-4 result is the known one (E-01, E-02). The regime between the limits is asserted (E-04), the coherence size is neither measured nor estimated, the inputs z and ρ_A and J are uncertain by factors that move E from about 50% to 97% (D-06), the rate is 2-8 times above the measured ones, and the experiment has one separation so it cannot test z^-4 (F-01).

**Claims affected.** D-04, D-05, D-06, D-07, E-03, E-04, F-01.

**What would close it.** A numerical sum of couplings for finite-coherence domains giving k(z, N_coh); a series in z.

## Topic 9: Availability of data and code

**What the paper does.** No data or code availability statement. Spectra, decays, AFM data and the calculation are shown only as figures.

**What standard practice requires.** A repository or a stated reason [FAIR principles via the core card].

**Assessment.** Gap. The rate calculation is simple enough to repeat from the printed inputs (I did); the decomposition and the streak-camera global fit could not be repeated without the data.

**Claims affected.** C-01 to C-06 (reproducibility).

**What would close it.** Deposit spectra, decay data and fits.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available with location | departs | Topic 9 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 5, 6, 9; C-02 |
| P-3 | Uncertainty on each quantity | departs | Topic 4; A-07, C-04 |
| P-4 | Uncertainty carried through | departs | Topic 8; D-04, D-06 |
| P-5 | Calibration described | departs | Topics 3, 7; D-02 |
| P-6 | Control where effect should be absent | departs | Topic 1; A-04, B-05 |
| P-7 | Randomization and blinding | not applicable | dropped in Phase 1 |
| P-8 | Alternatives tested by measurement | departs | Topic 1; A-04, C-07 |
| P-9 | Processing steps described | not enough detail to tell | Topic 5, 6; C-02 |
| P-10 | Raw and processed together | complies | Fig. 4a, 4b, S9, S10 (maps and decays shown) |
| P-11 | Robustness to processing choices | not enough detail to tell | Topic 5; C-01 |
| P-12 | Tier-3 claim evidence | not applicable | no tier-3 claims |
| P-13 | Independent lines of evidence | complies | B-05, C-09 (absorption, PL, PLE, lifetime) |
| P-14 | Conclusions matched to results | departs | F-02, F-01 |
| P-15 | Values beyond limits | complies | ΦD = 0.94 is high but below unity and consistent with k_rad = 4.5 × 10^9 s^-1 |
| P-16 | Same values everywhere | departs | C-02 (76 vs 75%); Q-7 (Fig. 3e vs 4a axis) |
| P-17 | Derived numbers recomputable | complies | D-01, D-06, E-01, E-02, C-06 |
| P-18 | Figures show what the text says | complies | Figs. 2-4; Fig. 3e/4a axis label is Cosmetic |
| P-19 | Separate measurements differ | complies | Fig. 3e, 4a and S9 show one 19:1 spectrum by design; Fig. S5 panels differ |
| P-20 | Sample sizes and replicates | departs | Topic 4 |
| P-21 | Effect sizes with uncertainty | departs | Topic 4; C-04 |
| P-22 | Analysis choices disclosed | departs | C-04 (19:1 only); C-02 (direct component scaling) |
| P-23 | Scatter fits measurement | complies | Fig. S5 fits (r 0.9986, 0.9989); S10 noise as expected for counting |
| P-24 | FRET efficiency by three routes | departs | C-07, C-08; Topics 5, 6 |
| P-25 | Non-FRET and non-covalent controls | departs | A-04, B-05 |
| P-26 | Relative QY practice | departs | Topic 7; D-01 |
| P-27 | Distance law applied in the regime where it holds | departs | E-04, D-06 |
| P-28 | Distance independently measured or varied | departs | A-02, D-04, F-01 |

## Effect on verdicts

No verdict changed.
