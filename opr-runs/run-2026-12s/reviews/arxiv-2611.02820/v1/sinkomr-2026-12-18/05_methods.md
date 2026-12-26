# Phase 5: Methods deep-dive

## Topic 1: Neutron powder diffraction and the temperature-difference magnetic refinement

**What the paper does.** WISH time-of-flight diffraction on a 0.8708 g combined sample in a vanadium can, a long run at 1.5 K and 40 K and short runs at 13 further temperatures, five banks refined together with a common lattice parameter (Sec. 2.4, p. 2–3). The magnetic part is fitted to the difference between the 1.5 K (or other T) pattern and the 40 K pattern using ISODISTORT mΓ$_4^+$ modes with Co and Cr moments constrained parallel (Sec. 3.2.3, p. 5).

**What standard practice requires.** Magnetic intensity on nuclear peaks is isolated by subtracting a paramagnetic pattern, with the scaling stated and the nuclear change between the two temperatures estimated; alternative models are fitted and compared with fit statistics [C-012, record only, unverified; C-013 abstract]. For this sample a hydrogen-rich background makes quoting R$_{wp}$ alone uninformative [C-013].

**Assessment.** Sound for the central observation; gap in documentation. The difference approach, the order-parameter-like intensity at nuclear positions, the coincidence of the onset with the SQUID T$_C$, and the physical size of the moment make the observation of magnetic Bragg scattering and the parallel arrangement robust (C-01, C-03). Missing: the scaling of the subtraction, the magnetic fit statistics, a statement of which banks were searched for extra peaks, the form factors, and fit results for competing models.

**Claims affected.** C-01, C-02, C-03, C-05, C-08.

**What would close it.** A table of the difference-fit statistics for the parallel, antiparallel and other-irrep models, the scale and form-factor choices, and the fit in a second bank.

## Topic 2: The nuclear model that sets the absolute moment scale

**What the paper does.** Rietveld refinement at 40 K with the vacancy fraction fixed at 1/3, coordinated water on the vacancy sites, interstitial water omitted, C–N bond constrained to 1.10–1.18 Å, a single B$_{eq}$ for all atoms (Sec. 3.1, Table 1); R$_{wp}$ = 2.05; "deviations in intensity originating from the approximations made". The scale of each bank for the magnetic refinement comes from this model (Sec. 2.4).

**What standard practice requires.** The nuclear scale used to put magnetic intensities on an absolute moment scale should come from a model whose systematic misfit is small or whose effect is propagated [C-013, abstract].

**Assessment.** Gap. Recomputed bond lengths from Table 1 are Cr–C 1.989 Å and C–N 1.184 ± 0.016 Å (at the upper constraint), and the difference curve in Fig. 3b shows misfit at several reflections. The hydrogen/water omission affects the relative intensities. The quoted moment uncertainties, 0.03–0.05 μ$_B$, are statistical. Cr at 3.13(4) μ$_B$ is above the spin-only 3 μ$_B$, which points to a systematic error.

**Claims affected.** A-03, C-05, C-06, C-07.

**What would close it.** Refine with interstitial water (or use a deuterated sample) and compare moments; give R$_p$, R$_{Bragg}$ and χ².

## Topic 3: Sample preparation, hydration and sample identity across techniques

**What the paper does.** Five coprecipitated batches, air-dried at ambient conditions (Sec. 2.1); PXRD for all (cell 10.545–10.560 Å) and shown for A only; SQUID on A only; NPD on the A–E mix, which was "after removal of the sample from the vacuum oven" and then evacuated twice in the cryostat (Sec. 2.4); hydration assumed as z = 5 for the SQUID molar scale (Sec. 3.2.1).

**What standard practice requires.** For a compound whose magnetism depends on hydration (as the paper itself states, citing Ref. 18), the hydration of each sample used in each technique is measured, or the conditions are chosen so that it cannot change between techniques.

**Assessment.** Gap, and the most consequential one for claims that go beyond the neutron observation. The 40 K neutron cell (10.4922(4) Å) is 0.50–0.64 % smaller than the ambient-temperature PXRD cells of the same batches (the two temperatures differ by ≈ 255 K, so thermal contraction contributes an unknown part and the difference alone does not show a different hydration), a vacuum-oven step is mentioned only in Sec. 2.4, and no TGA, CHN or deuteration was used. T$_C$ and moment comparisons with "high hydration" literature values, and the application of the null magnetostriction to the hydrated compound, depend on the NPD sample being in the same state as the reference states; the neutron onset (27–28 K) and moment are those the paper associates with high hydration, but guest water is not constrained by them.

**Claims affected.** A-02, B-04, B-05, C-07, D-05, D-06.

**What would close it.** TGA (or elemental analysis) of the SQUID sample and of the neutron sample, and a PXRD pattern of the neutron sample after the experiment.

## Topic 4: SQUID magnetometry and Curie–Weiss analysis

**What the paper does.** One sample (A), ZFC/FC at 100 Oe from 2 to 300 K, Curie–Weiss fit above 250 K, T$_C$ as the temperature of "a discontinuity is observed in the gradient" (Sec. 3.2.1, p. 4–5).

**What standard practice requires.** A stated fit window with the effect of window choice, a diamagnetic correction, the molar mass basis, and a T$_C$ criterion with an uncertainty (for example Arrott or a derivative maximum) [C-010, abstract; C-014, abstract; C-015, abstract].

**Assessment.** Sound for the qualitative picture (FC onset at ≈ 28 K, ZFC peak at 22–23 K, positive $\Theta_{CW}$ of 31–33 K). Gap: no M(H) loop, no stated diamagnetic correction, no uncertainty for T$_C$, fit-only uncertainties for $\Theta_{CW}$ and C, a visible deviation from linearity of 1/$\chi_m$ near 130 K that means the value depends on the window, and a molar scale that depends on an assumed z.

**Claims affected.** B-01, B-03, B-04, B-05, C-13.

**What would close it.** M(H) at 2 K, Arrott plots or dχ/dT, fits with several windows, and measured z.

## Topic 5: The magnetostriction test

**What the paper does.** Lattice parameter from a five-bank Rietveld fit with a common a, at 15 temperatures from 1.5 to 40 K (Fig. 5a); the cubic space group is stated to be appropriate throughout.

**What standard practice requires.** A lattice-parameter plot across T$_C$ with uncertainties and a stated sensitivity to both volume and symmetry-lowering strain.

**Assessment.** Sound for the volume (δa/a ≈ 5 × 10$^{-5}$, 1σ; points flat to ± 0.0002 Å). Gap for the symmetry inference: no lower-symmetry fit or sensitivity limit is shown. The result applies to the neutron sample in its unknown hydration state (Topic 3).

**Claims affected.** D-01, D-02, D-03, D-05, D-06.

**What would close it.** Cubic against rhombohedral and tetragonal fits, and the test repeated in a measured hydration state.

## Topic 6: Vacancy-configuration MC and its parameters

**What the paper does.** A lattice-gas MC with the Hamiltonian of Ref. 27 (A = J$_1$/J$_2$, B = T/J$_2$) on a 9 × 9 × 9 cell, 360 sweeps per site, 30 configurations per (A, B). A = 1 and logB = 0.25 are taken from the only previously assigned Co compound, Co[Co]$_{2/3}$ (Sec. 3.3.2).

**What standard practice requires.** Equilibration shown, the degree of correlation in the ensemble characterised, and the parameters constrained by the sample's own data or spanned.

**Assessment.** Gap. The Hamiltonian and parameter transfer are described and honestly flagged as assumptions (E-01); equilibration is asserted; the correlation in the ensemble is not quantified; the (100) feature in the paper's own data is not used to constrain (A, logB).

**Claims affected.** A-05, E-01, E-02, F-05, F-10.

**What would close it.** Energy and pair-fraction traces, calculated diffuse scattering or powder pattern for the ensembles, and a comparison with Fig. 3c.

## Topic 7: Spin MC and the order parameter

**What the paper does.** Classical Heisenberg spins on all occupied P and R sites with a single nearest-neighbour J, equal spin lengths, simulated annealing from random orientation, φ = |Σ**S**|/N$_s$ averaged over 30 runs (Sec. 2.5.2, 3.3).

**What standard practice requires.** T$_C$ from finite-size scaling or cumulants for several L, statistical errors from independent runs, and a check of the model against a known limit [C-016, record only, unverified; C-017, abstract].

**Assessment.** Sound for what it is: a transparent model, and Fig. 6 at x$_{vac}$ = 0 gives a transition at T$_{MC}$ ≈ 1.4 (reading ± 0.15), which agrees with the simple-cubic nearest-neighbour Heisenberg ferromagnet's value of ≈ 1.44 for unit spins as I recall it (not verified here). Gap: φ in a 4860-spin cell is rounded near the transition; no T$_C$ is extracted; what the "Standard uncertainties are smaller than the symbols" are is not defined; no larger L is run.

**Claims affected.** F-01, F-05, F-07, F-08, F-10.

**What would close it.** Binder cumulants for L = 6, 9, 12, 18 and T$_C$(A, logB) with errors.

## Topic 8: Consistency between techniques

**What the paper does.** Compares T$_C$ (SQUID ≈ 28 K; NPD fit 26(1) K), $\Theta_{CW}$ (31–33 K), total moment (NPD 4.79(5) μ$_B$ against a literature 4.7 μ$_B$), and cell parameters (PXRD against NPD).

**What standard practice requires.** Quantities obtained in different ways are compared at matched sample state and with their uncertainties.

**Assessment.** Largely consistent: the SQUID onset and the neutron order parameter agree to ≈ 1 K (neutron intensity zero at 28 K, non-zero at 27 K), $\Theta_{CW}$/T$_C$ = 1.1–1.2, and the neutron total moment is 4 % under the 5 μ$_B$ expectation for g = 2. One inconsistency: the PXRD and NPD cell parameters differ by 0.5–0.64 %, which the paper does not discuss (Topic 3). The fit value 26(1) K sits below the model-free onset of 27–28 K.

**Claims affected.** B-01, C-07, C-08.

**What would close it.** Discussion of the cell-parameter difference and a state-matched comparison.

## Topic 9: Availability of data and code

**What the paper does.** Raw neutron data are deposited at ISIS (doi:10.5286/ISIS.E.RB2420345, Acknowledgements p. 8); nothing is said about SQUID data, PXRD data, refinement files, MC configurations or the MC code (adapted from Ref. 40).

**What standard practice requires.** Data and code behind the main results available with an identifier, or the analysis described precisely enough to repeat.

**Assessment.** Gap on code and on the SQUID, PXRD and MC outputs; sound on the raw neutron data, which allows the difference analysis to be repeated.

**Claims affected.** none (reproducibility).

**What would close it.** A repository with the SQUID data, TOPAS inputs and the MC code with the configurations used for Figs. 6 and 7.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available with identifier | departs (only raw NPD) | Topic 9 |
| P-2 | Code or analysis detail | departs | Topic 9; E-02 |
| P-3 | Uncertainty on headline quantities | departs | C-05, B-01; Topics 2, 4 |
| P-4 | Uncertainty carried through derived quantities | departs | B-05, C-05; Topics 2, 3 |
| P-5 | Calibration described | not enough detail to tell | Topic 4 (SQUID, WISH normalisation not described) |
| P-6 | Control where effect should be absent | complies | C-01 (40 K pattern, T$_C$ coincidence); F-05 (random reference) |
| P-7 | Ordinary alternatives tested | departs | A-05, C-03, D-02, F-04 |
| P-8 | Processing steps described | departs | C-01; Topic 1 |
| P-9 | Unprocessed data available | complies | Topic 9 (raw NPD DOI); Fig. 3 |
| P-10 | Robustness to processing choices | departs | B-01, C-08, D-02 |
| P-11 | Evidence in proportion to claim | departs | G-02, F-10 |
| P-12 | More than one independent measurement | complies for the order, departs for the MC conclusion | C-03 (NPD and SQUID); F-10, G-01 |
| P-13 | Conclusions match results | departs | C-04, D-05, G-07 |
| P-14 | Values beyond established limits | departs | C-05 (μ$_{Cr}$ above 3 μ$_B$, not commented on) |
| P-15 | Same samples and values everywhere | departs | A-02, B-05; Topic 3 |
| P-16 | Derived numbers recomputable | complies for moments and f; departs for coordination | B-03, C-05, F-02 |
| P-17 | Figures show what the text says | departs (minor) | Fig. 5c axis against caption (√I against "integrated intensities"); Fig. 3 bank labels "4–7", "2–9" unexplained |
| P-18 | Separate panels show separate data | complies | Fig. 3b,c (different banks); no repeated trace seen |
| P-19 | Number of independent samples stated | departs | Topic 3 (SQUID: one sample; NPD: combined sample) |
| P-20 | Effect sizes with uncertainties | departs | F-05, F-07, F-10 ("minor", "small" without numbers) |
| P-21 | Analysis choices disclosed | departs | C-08, F-10, Topic 1 |
| P-22 | Scatter fits the measurement | complies | D-01 (points flat to ± 0.0002 Å inside ± 0.0005 Å bars); Fig. 5c smooth |
| P-23 | Magnetic intensity separated from nuclear change | not enough detail to tell | C-01 (estimated small here; scaling not stated) |
| P-24 | Alternative magnetic models compared | departs | C-03 |
| P-25 | Co and Cr moments separately determined | departs | C-05 |
| P-26 | Nuclear model adequate for the scale | departs | A-03; Topic 2 |
| P-27 | CW window, T$_C$ criterion, molar mass | departs | B-01, B-05; Topic 4 |
| P-28 | T$_C$ from the MC by finite-size analysis | departs | F-07, F-10; Topic 7 |
| P-29 | MC checked against a known limit | not enough detail to tell | F-01 (consistent at x = 0 by reading; not shown by the paper) |
| P-30 | Simulated vacancy structure validated against the sample | departs | A-05, E-01; Topic 6 |
| P-31 | Real coupling structure represented, or limit stated and conclusion scoped | departs | G-01, G-02 (limit stated in Sec. 4; conclusions not scoped) |

## Effect on verdicts

No verdict changed. The methods review confirmed the Phase 3 findings and the hydration issue of Topic 3, which bears on D-05 (Major) and is carried into the synthesis as I-2.
