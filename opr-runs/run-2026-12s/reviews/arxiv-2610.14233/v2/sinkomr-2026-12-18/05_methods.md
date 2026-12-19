# Phase 5: Methods deep-dive

## Topic 1: Sample preparation, thickness and the buffer layer

**What the paper does.** Room-temperature PLD of a nominal 50 nm film from a Te-rich target (SnTe2.2) onto a 10 nm evaporated Bi2Te3 buffer on annealed c-plane sapphire, then in-situ annealing at 100, 150 or 200 C under argon; film loss is seen at 250 C (p. 3).

**What standard practice requires.** A measured thickness of the film that enters every resistivity and density, and a statement of anneal time and ramp; where a conducting buffer is used, a measurement of the buffer alone, because it conducts in parallel (Taskin et al., C-004, report degenerately n-type Bi2Te3 buffers on sapphire).

**Assessment.** Gap. The substrate preparation, target, ablation parameters and the buffer's purpose are described well, and the lattice-mismatch figures check out (A-02). But the 50 nm is nominal for all three films, although the anneal drives off material at higher temperature; no thickness (XRR or profilometry) is reported. The anneal duration, ramp, gas pressure and the buffer's own temperature are missing. The buffer carries an unknown share of the conduction (illustratively 15 to 40 %, B-03) and is never measured separately.

**Claims affected.** A-01, B-03, B-04, C-02, C-08, C-10, C-11, E-01.

**What would close it.** XRR or a profilometer step on each film; a bare buffer on sapphire grown and annealed the same way, with its Hall and WAL; the anneal schedule.

## Topic 2: Structural characterisation (XRD, Raman, XPS)

**What the paper does.** Out-of-plane omega-2theta scans of the three films (Fig. 1b); Raman at 532 nm (Fig. 1c); XPS in the supplement (Fig. S1) (pp. 4 to 5).

**What standard practice requires.** XRD with peak widths and a rocking curve, in-plane scans for epitaxy (Assaf et al., C-001, use a reciprocal-space map and a phi-scan); Raman with a reference spectrum for competing phases (the Te modes of C-007, C-008).

**Assessment.** Mixed. Sound: the XRD patterns are indexed to rock-salt SnTe with a published reference, and the 200 C film's pure (222) texture and sharper line are visible. Gap: the progression of orientation with temperature is not monotonic (A-04), epitaxy is not shown (A-05), the two Raman-active assignments cannot separate SnTe from elemental Te (A-06), and the XPS data are not supplied (A-07).

**Claims affected.** A-03, A-04, A-05, A-06, A-07, E-01, E-02.

**What would close it.** FWHM and rocking curves on a common scale, a phi-scan, a Te reference spectrum.

## Topic 3: Composition by EDS

**What the paper does.** SEM-EDS at 15 kV on the films (Fig. S2, not supplied); ratios close to 1:1 for 150 and 200 C and about 2:1 Te:Sn for 100 C.

**What standard practice requires.** Quantification of a thin film needs an accelerating voltage low enough for the beam to stay in the film, or a model of the layered sample, standards and an uncertainty, and a second method (no verified benchmark; an unverified judgement based on a computed electron range).

**Assessment.** Gap. The Kanaya-Okayama range at 15 kV (about 1.5 um) exceeds the whole stack (about 60 nm), the buffer's Te is about a fifth of the film's Sn-equivalent Te, no uncertainty is given, and the 2:1 value conflicts with the Hall-based vacancy fraction (about 1.7 %) and with the single-phase XRD pattern (A-08).

**Claims affected.** A-08, A-09, E-01, E-03.

**What would close it.** Fig. S2 with spectra; RBS or a depth-profiled XPS composition; or EDS at low voltage with a layered-sample model.

## Topic 4: Resistivity and Hall transport

**What the paper does.** Hall-bar resistivity and Hall effect to 9 T from 2.5 to 300 K; the single-carrier formulas give n and mobility (pp. 5 to 7).

**What standard practice requires.** A measured thickness; symmetrised field sweeps; a statement of what the Hall data can tell about two carriers or parallel layers.

**Assessment.** Sound within its limits. The three panels of Fig. 2 are consistent: the plotted mobility reproduces from the plotted density and resistivity within 3 %, the Hall slope of the 200 C film reproduces its density within 7 %, and the RRR values agree with Fig. 2(a) except for one (B-01). The limits are the nominal thickness and the effective single-carrier reading of a stack (B-03). A panel of the same film (Fig. 2c) is offset by 17 % from Fig. 2(a, b) without comment (B-08).

**Claims affected.** B-01, B-03, B-04, B-05, B-06, B-08.

**What would close it.** Thickness, buffer control, an explanation of Fig. 2(c).

## Topic 5: WAL and the HLN fits

**What the paper does.** Fits Delta G(B) to Eq. (1) with alpha, B_phi and beta free over 0 to 2 T and 2.5 to 10 K; extracts L_phi, 2 alpha and, through Eq. (2), L_so with L_e from n and mu (pp. 8 to 11).

**What standard practice requires.** A stated fit window and parameter uncertainties (Assaf et al., C-001, give error bars from a threefold change of the fit field range); a test of dimensionality, either field-angle dependence or in-plane subtraction (Akiyama et al., C-002; Shen et al., C-009); a statement of the elastic length formula.

**Assessment.** Gap with a sound core. The HLN form describes the cusps well and the quadratic coefficient is consistent with Eq. (2) at the quoted L_so and L_e (C-08). But the reported 2 alpha is twice what the plotted curves need under Eq. (1) (C-08, Contradicted), L_e does not follow from the paper's n and mu by any obvious formula (C-15), L_so in the text differs from Fig. 4(b) (C-16), L_phi differs between Fig. 3(d) and Fig. 4(b) (C-03), no uncertainties are given on any extracted parameter (C-04), and there is no angle, thickness or buffer test (C-02, C-11). Standard-practice credit: the strong-SO check is made for one film (C-17), the exponent fits carry errors (C-05), and the paper discusses its limits partly (it notes that the surface assignment is not unique, p. 8).

**Claims affected.** C-01 to C-11, C-15 to C-17, E-01, E-02.

**What would close it.** Raw Delta G(B) data and fit output; angle dependence; a bare-buffer control; L_e formula.

## Topic 6: Kohler and extended-Kohler analysis

**What the paper does.** MR from 20 to 250 K; conventional Kohler plots; plots with the Hall-density ratio; an empirical n_T from collapsing each curve onto the 250 K data (pp. 11 to 14).

**What standard practice requires.** Xu et al. (C-005): n_T is a thermal factor whose meaning depends on the bands; use it as a diagnostic and state its limits.

**Assessment.** Sound within its stated scope. The paper reports its own failed first attempts (Hall density; a single power-law shift), states that n_T is empirical, and states that the 20 K deviation "cannot be uniquely attributed to WAL". Limits: ρ0 varies little with T, so the test has weak leverage; each curve has its own free shift; the guides' exponents differ by film; there is no collapse measure.

**Claims affected.** D-01 to D-05, E-03.

**What would close it.** A quantitative collapse measure, and the same analysis on a film with a larger ρ0(T) range.

## Topic 7: Statistics, replication and uncertainty

**What the paper does.** One film per condition is implied; Fig. 3(d) exponents carry errors from the fits; no other uncertainties are given on L_phi, 2 alpha, n_T, composition, L_e or L_so.

**What standard practice requires.** Stated sample numbers, repeated films, and uncertainties on the quantities used for comparison between films (P-3, P-19, P-20).

**Assessment.** Gap. The comparisons between films (L_phi 123, 134, 134 nm; 2 alpha) are differences of about 10 to 25 %, of the size of the systematic spread seen between Fig. 3(d), Fig. 4(b) and an independent refit (C-04). Each conclusion in the paper about differences between films rests on one specimen per condition and an unreplicated analysis.

**Claims affected.** C-03, C-04, C-05, C-09, E-01, E-02, E-03.

**What would close it.** Repeat films and fit uncertainties.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** No data or code statement; the supplement is announced as "[URL will be inserted by the publisher]" and was not available.

**What standard practice requires.** A repository or stated reason for the data, and code or a precise description of the fit and the n_T collapse (C-AVAILABILITY).

**Assessment.** Gap. Four claims depend on the supplement (A-07, A-08, B-08 and parts of B-03, D-03). A reader cannot repeat the HLN fits from the paper alone: the factor-of-two question in C-08 is open for want of the raw curves.

**Claims affected.** A-07, A-08, B-03, B-08, D-03, C-08.

**What would close it.** The supplement; the raw data of Figs. 2, 3 and 5.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code or analysis detail | departs | Topic 5; C-15 |
| P-3 | Uncertainty on headline quantities | departs | Topic 7; C-04 |
| P-4 | Uncertainty carried into derived quantities | departs | B-04; C-15 |
| P-5 | Calibration described | not enough detail to tell | Topic 1, 3 |
| P-6 | Control comparison | departs | E-01, E-02; Topic 1 |
| P-7 | Randomisation, blinding, fixed analysis | not applicable | none (materials measurements; analysis choices are in P-21) |
| P-8 | Alternatives tested | departs | C-02, C-11, A-06, A-08 |
| P-9 | Processing steps described | departs | Topic 5; C-15 |
| P-10 | Unprocessed data shown | departs | C-01; Topic 8 |
| P-11 | Robustness to processing choices | departs | C-02, C-05 |
| P-12 | Independent lines of evidence | departs | A-08, C-11 |
| P-13 | Conclusions match results | departs | E-01, E-02, E-03 |
| P-14 | Values beyond established limits | complies | B-05, B-06 (nothing beyond known ranges) |
| P-15 | Same samples and values everywhere | departs | C-03, C-16, B-01 |
| P-16 | Numbers recomputable | departs | C-08, C-15; complies for B-02, B-04 |
| P-17 | Figures show what text says | departs | A-04, B-01, B-08, C-16 |
| P-18 | Separate measurements show different data | complies | Fig. 3 and Fig. 5 panels show distinct curves |
| P-19 | Sample size and unit of replication | departs | E-01; Topic 7 |
| P-20 | Effect sizes with uncertainties | departs | C-04, C-09, E-01 |
| P-21 | Analysis choices disclosed | departs | C-02, D-02 |
| P-22 | Scatter fits the measurement | complies | C-01 (data scatter about the fits 0.01 e2/h, plausible for the noise level); Fig. 2c data not visible |
| P-23 | HLN fit range, uncertainties, reproduction of curves | departs | C-08 |
| P-24 | 2D character shown | departs | C-02, C-07, C-11 |
| P-25 | Buffer and parallel conduction | departs | B-03, C-02 |
| P-26 | 2 alpha interpretation consistent with cited work | departs | C-10, C-12 |
| P-27 | n_T meaning and leverage of the test | complies | D-02, D-03, D-05 |
| P-28 | EDS depth, buffer, substrate, uncertainty | departs | A-08 |
| P-29 | Raman separates SnTe from Te | departs | A-06 |
| P-30 | In-plane epitaxy evidence; texture trend | departs | A-04, A-05 |

## Effect on verdicts

No verdict changed in this phase. Verdicts in the Phase 3 files already reflect the methods findings (the review's cross-claim checks were made while the claims were judged).
