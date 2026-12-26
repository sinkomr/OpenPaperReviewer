# Phase 5: Methods

## Topic 1: AFM height measurement
**What the paper does.** Δf(z) with a metal tip on hill, valley, missing row and along a line (Fig. 2); repeats with different tips and areas (§4).
**What standard practice requires.** A height marker independent of electronic contrast, with tip and site dependence considered [C-006].
**Assessment.** Sound in approach; the number of repeats is not given.
**Claims affected.** A-04.
**What would close it.** N, and Δf(z) over more than one atomic site per region.

## Topic 2: Spectroscopy assignment and references
**What the paper does.** (dI/dV)/(I/V) over −3.8 to 2.6 V (Fig. 3) and dI/dV over ±1 V (Fig. 4); clean Pt only in the wide window; one stabilization point per panel.
**What standard practice requires.** Substrate references in the same window and conditions, and spatial maps at feature energies (unverified judgement, P-14).
**Assessment.** Gap. No clean-Pt or missing-row reference near EF, no maps, no line cut near EF; the clean-Pt set point is unclear.
**Claims affected.** B-03, B-04, C-03, C-04, E-02.
**What would close it.** Same-tip references, maps and a dense ±1 V line cut.

## Topic 3: DFT comparison
**What the paper does.** PBE-D3, six-layer slab, 10×10 h-BN, 2×2×1 k-points (§4); N-projected LDOS; Bader; electrostatic potential.
**What standard practice requires.** Comparison with STS through a simulated vacuum signal [C-002] and stated orbital decomposition.
**Assessment.** Electrostatic potential analysis is sound and useful. Gap for spectroscopy: no Pt-d projection, vacuum LDOS, broadening or LDOS k-mesh; Bader normalization unstated.
**Claims affected.** C-02, C-03, C-06, C-09.
**What would close it.** Orbital- and site-resolved outputs and a Tersoff–Hamann comparison.

## Topic 4: FERS acquisition and fitting
**What the paper does.** Spectra to 8 V, feedback opened at 2 V, three peaks fitted to Eq. 1 (Fig. 5).
**What standard practice requires.** Constant-current acquisition [C-003, C-002].
**Assessment.** Gap as described; relative contrast is robust in sign, absolute values are not established.
**Claims affected.** D-01, D-02, D-03, D-08.
**What would close it.** Feedback state, z(V), refit.

## Topic 5: Statistics and uncertainties
**What the paper does.** SD for corrugation and FERS; no uncertainties on spectral energies, stated openly (§4).
**What standard practice requires.** Estimator and N for each number.
**Assessment.** Gap: the FERS uncertainties do not match the stated estimator; N of spectra and tips is not given. Two crystals and about 10 preparations are stated, which is a strength.
**Claims affected.** D-02, D-04, A-04.
**What would close it.** Tabulated values and N.

## Topic 6: Processing and presentation
**What the paper does.** FFT low-pass on images; normalization; a contrast-enhanced overlay in Fig. 3b with its own colour scale, with the plain data said to be in Fig. S4.
**What standard practice requires.** Parameters stated; raw data available.
**Assessment.** The overlay is disclosed. FFT parameters are not given. Cross-reference errors: potential maps are "Figure S5" in the Fig. 6 caption and S6 in the text; Fig. 3 caption lists "orange and red" against "hill and valley", reversed relative to the legend.
**Claims affected.** none.
**What would close it.** Filter parameters and corrected captions.

## Topic 7: Availability
**What the paper does.** No data or code statement; SI not in the arXiv version.
**What standard practice requires.** Data for main results available.
**Assessment.** Gap.
**Claims affected.** B-02, D-05.
**What would close it.** Deposited spectra, images, structures and the SI with the preprint.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data, code, SI availability | departs | Topic 7 |
| P-2 | uncertainties with meaning | departs | D-02; Topic 5 |
| P-3 | uncertainties carried through | departs | D-01, D-03 |
| P-4 | null comparison for effects | departs | C-03; Topic 2 |
| P-5 | alternatives tested by measurement | departs | B-03, C-03, C-04 |
| P-6 | processing described and robust | not enough detail to tell | B-04; Topic 6 |
| P-7 | evidence scaled to tier | departs | C-03, E-02 |
| P-8 | conclusions match results | departs | C-09, E-03 |
| P-9 | captions and cross-references | departs | Topic 6 |
| P-10 | numbers recompute | departs | A-04 recomputes; D-02 uncertainty does not |
| P-11 | N stated | departs | Topic 5 |
| P-12 | AFM tip and site dependence | not enough detail to tell | A-04 |
| P-13 | FERS field condition | departs | D-01 |
| P-14 | STS substrate reference | departs | Topic 2 |
| P-15 | DFT quantity matched to STM | departs | C-02; Topic 3 |

## Effect on verdicts

No verdict changed.
