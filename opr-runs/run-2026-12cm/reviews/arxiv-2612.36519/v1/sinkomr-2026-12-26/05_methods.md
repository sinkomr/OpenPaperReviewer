# Phase 5: Methods deep-dive

## Topic 1: Testing a subgroup model by Rietveld refinement

**What the paper does.** Refines R-3c and C2/c against one synchrotron pattern, with and without Stephens strain terms; fixes five monoclinic strain terms at zero (§3.1, Table 1).

**What standard practice requires.** Profile-based error indices and difference plots judge a fit; Bragg-type R factors are derived with model-dependent intensity partitioning [C-013]. Compared models should be nested, converged, and share one peak-shape description.

**Assessment.** Gap. No Rp, Rwp, Rexp or χ²; no strain or size parameters; the trigonal model reports lower R factors without anisotropic broadening (1.74, 1.04 %) than with it (2.28, 1.34 %), unexplained; the constrained monoclinic strain model does not contain the trigonal one. Sound: one high-resolution instrument, LaB6 instrumental function, both models refined and shown, correlations tabulated.

**Claims affected.** B-02, B-05, B-06, B-11, D-05, D-07.

**What would close it.** Full agreement indices and parameter files for nested, converged refinements.

## Topic 2: The significance test

**What the paper does.** Hamilton ratio on Bragg R (§4, p. 9).

**What standard practice requires.** A weighted R factor, a linear restriction between the models, and the critical value at the stated level [C-004, not opened].

**Assessment.** Gap. 1.074 is the 0.5 % value; counts give dimension 7 (critical 1.044 against 1.041); Rf, also printed, gives 1.25. Powder reflections overlap, so the number of independent observations is itself uncertain.

Critical values computed here, R_crit = sqrt(1 + b/(n−m) F(b, n−m, α)):

| b, n−m | α = 0.05 | α = 0.005 |
|---|---|---|
| 9, 161 | 1.053 | 1.074 |
| 8, 161 | 1.048 | 1.069 |
| 7, 162 | 1.044 | 1.064 |

**Claims affected.** B-10, B-11, D-06, D-07.

**What would close it.** Rwp-based comparison with stated parameter lists.

## Topic 3: Cell setting and correlations

**What the paper does.** Refines C2/c in the setting a = 9.62 Å, b = 5.04 Å, c = 13.75 Å, β = 162.4°.

**What standard practice requires.** A well-conditioned description (β near 90° or symmetry-mode amplitudes) before correlations are read as physics.

**Assessment.** Gap. The setting alone predicts corr(x,z) ≈ 0.95; the I-centred cell (a+c, b, 2a+c; β = 95.9°) predicts ≈ 0.10 (calculation in B-14).

**Claims affected.** B-13, B-14, B-15, C-02, C-06.

**What would close it.** Repeat in the better-conditioned setting.

## Topic 4: Sensitivity to a 1e-4 distortion

**What the paper does.** Argues from the absence of splitting and forbidden peaks (§4).

**What standard practice requires.** A statement of what size of distortion would have been detected.

**Assessment.** Gap. From Table 1, the d-spacing spread is at most 1.9e-4 (Δ2θ ≤ 0.0043° to Q = 7 Å⁻¹ at λ = 0.35465 Å; about 0.001–0.002° for the strong low-angle peaks). No measured peak widths are given; ID22 is a very high resolution instrument [C-014], but sample broadening sets the limit. The forbidden 1̄11 peak is stated to be unidentifiable.

**Claims affected.** B-07, B-08, D-06, D-07, D-08.

**What would close it.** Simulated patterns with the distortion, analysed as the data were.

## Topic 5: PDF analysis

**What the paper does.** PDFgetX3 reduction (Qmax 26.5 Å⁻¹), PDFgui fits over several ranges (§3.2).

**What standard practice requires.** Correlated-motion and instrumental damping terms where relevant [C-012]; larger nested models started from the smaller model's solution.

**Assessment.** Gap. Neither term is listed; the 27-parameter fit is worse than the 10-parameter one (8.08 vs 7.98 %); the lattice-only fit (14.61 %) has unstated fixed values; no local-range monoclinic Rw; Table S1/S2 references swapped. Sound: two length scales, correlations reported, Table 2 agrees with Rietveld.

**Claims affected.** C-01 to C-06.

**What would close it.** The fixed values, damping terms, restarts, and a simulation-based sensitivity test.

## Topic 6: Magnetic structure and spin symmetry

**What the paper does.** Takes neutron results from ref. 6, gives representation analysis and magnetic-structure tables, classifies with FINDSPINGROUP.

**What standard practice requires.** Communication tables as in the IUCr guidelines; a statement of what powder data cannot determine [C-007]; the analysis inputs.

**Assessment.** Sound for representation analysis and table format; gap on the in-plane direction (C2/c vs C2'/c'), on the zero net moment of the tabulated 'weakly ferromagnetic' structure, on coordinate frames and on program input and output. Small typographical errors: "-y -x, z+½" in Table 6 lacks a comma; Fig. 7 labels "R3̄/c".

**Claims affected.** E-04, F-02, F-03.

**What would close it.** mcif files and a statement on the azimuth.

## Topic 7: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Deposited patterns, CIFs and refinement controls, or a reason why not.

**Assessment.** Gap.

**Claims affected.** B-05, B-11, C-03.

**What would close it.** Deposit the raw pattern, G(r), FullProf and PDFgui files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topics 1, 5, 6 |
| P-3 | Uncertainties stated | departs | B-07; strain values absent |
| P-4 | Uncertainties propagated | departs | B-07 |
| P-5 | Calibration described | complies | §2 (LaB6); Qdamp not stated, Topic 5 |
| P-6 | Sensitivity to the distortion | departs | Topic 4 |
| P-7 | Alternatives tested | departs | B-06, C-05 |
| P-8 | Processing described | not enough detail to tell | Topic 5 |
| P-9 | Unprocessed data available | departs | Topic 7 |
| P-10 | Robust to model choices | departs | Topics 1, 3 |
| P-11 | Evidence for exclusion | departs | D-07 |
| P-12 | Independent lines | departs | XRPD and PDF are one X-ray sample; C-06 |
| P-13 | Conclusions matched | departs | D-06, D-07, D-08 |
| P-14 | Values within limits | complies | cell and moments are in the expected range |
| P-15 | Consistency of values | departs | C-02, B-12 |
| P-16 | Numbers recomputable | departs | B-10 |
| P-17 | Figures match text | complies | Fig. 1, 2, 5 |
| P-18 | Separate panels, separate data | complies | Figs 1 and 4 panels share data by design, with different models |
| P-19 | Sample size and replication | not applicable | one sample, one pattern; stated in §2 |
| P-20 | Effect sizes and choices disclosed | departs | B-11 (Rf not tested) |
| P-21 | Scatter fits measurement | not enough detail to tell | residual noise not resolvable at plotted scale |
| P-22 | Profile R factors | departs | Topic 1 |
| P-23 | Hamilton test applied correctly | departs | Topic 2 |
| P-24 | In-plane azimuth | departs | E-04 |
| P-25 | Symmetry imposed by magnetic order | departs | A-03 |
| P-26 | PDF damping terms and nesting | departs | Topic 5 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
