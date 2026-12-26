# Phase 5: Methods deep-dive

This is a theory paper. "Methods" here means the model, the mean-field solution, the Raman-response formalism, how results are read off the computed spectra, and how they are compared with experiment.

## Topic 1: Model and parameters

**What the paper does.** An eight-band Amam tight-binding model [37, 38] plus a staggered on-site potential ΔCO for the Am2m charge disproportionation (Eqs. 1–2); Hubbard–Kanamori interactions with U/tz⊥ = 1.98, JH = U/4 for all results (Fig. 2, Fig. 3 captions); pressure via the crystal-field splitting Δxz (Sec. II), with the GPa mapping taken from [38].

**What standard practice requires.** Parameters justified for the material, and the conclusions shown to hold over a reasonable range of them (T-FIRST-PRINCIPLES-EVIDENCE item 4); the structural model matched to the sample (item 3). The companion model paper [38] [C-005] uses JH = U/10.

**Assessment.** Gap. The construction is a reasonable minimal model and is clearly stated, but the numerical value of tz⊥ in eV, the electron filling, the Δxz values corresponding to each pressure and the self-consistent Mz2, Mx2 values are not given, and only one (U, JH) is used. The energy-scale identification (E-01, E-02) and the Mx2/Mz2 inversion (F-08) depend on how Mz2 and Mx2 respond to these parameters, and in all calculations shown Mx2/Mz2 stays near 0.6, so the formulas are never tested at other ratios.

**Claims affected.** A-02, A-03, A-07, E-01, E-02, E-03, F-08, G-02, G-03.

**What would close it.** A table of parameters (tz⊥ in eV, filling, Δxz per pressure, Mz2, Mx2, TSDW) for each figure, and spectra for two or three other (U, JH) pairs that change Mx2/Mz2.

## Topic 2: Mean-field solution and choice of ordered state

**What the paper does.** Unrestricted Hartree–Fock via free-energy extremization (BFGS for M, maxima in ϕ, Brent for µ) on a static, orbital-diagonal, collinear single-QY saddle point (App. A); "We have checked that the orthorhombic structure induces a single-QY = (0, π) order" (Sec. II).

**What standard practice requires.** Comparison of the free energies of candidate orders for the parameters used (CL-EXOTIC-GROUND-STATES item 7, applied to a model).

**Assessment.** Sound in formulation: the free-energy functional and its Jacobian are derived in full (Eqs. A28–A47), and the extremum structure (minimum in M, maximum in ϕ) is handled correctly. Gap: the competing-order check is asserted, not shown, for the parameters of this paper; [38] shows it for different parameters.

**Claims affected.** A-03, B-01.

**What would close it.** Free energies of QY, QX and double-Q solutions at the parameters of Fig. 3.

## Topic 3: Raman response formalism

**What the paper does.** Effective-mass vertex γ = ∂²h/∂ki∂kj in the orbital basis (Eq. 6, App. C); response χ = −Tr[ĜΓĜΓ] with mean-field propagators (Eqs. D23, D37); broadening 0+; A1g computed without screening (App. E). App. D describes the result as containing "dressed bubble and ladder diagrams".

**What standard practice requires.** Devereaux & Hackl [C-006]: the effective-mass vertex is the standard non-resonant approximation; for B1g and B2g in D4h the Coulomb backflow terms vanish at q = 0; A1g needs screening. A response consistent with a Hartree–Fock state includes RPA vertex corrections (ad hoc items P-19, P-20).

**Assessment.** Partly sound. Using the full orbital-resolved tight-binding Hamiltonian for the vertex, rather than single-band form factors, is a strength, and the choice to drop screening is justified for B1g and B2g. Gaps: (a) the response is a bare bubble — the "ladder diagrams" sentence is contradicted by Eq. (D23) (A-06) — so excitonic/amplitude-mode corrections from U and JH in the ordered state are absent; (b) the orthorhombic structure makes the pseudo-D4h B1g/B2g only approximately free of A1g admixture, so the backflow argument holds only approximately (not quantified); (c) the effective-mass vertex omits interband (resonant/mixed) contributions [C-006], which may matter in a multiband system with interband transitions at the energies of interest; (d) the scale of the peaks relative to the gaps (M vs 2M, P-21) is not discussed.

**Claims affected.** A-06, E-01, E-02, F-10, F-11.

**What would close it.** RPA-corrected spectra in at least one case; an estimate of A1g admixture in the orthorhombic B1g/B2g channels; a statement of the peak energy relative to the band splitting at the relevant crossings.

## Topic 4: Reading results off the computed spectra

**What the paper does.** Peak positions (Fig. 3(d)) and trends (Sec. III text) are read from the spectra; vertical lines mark (Mz2+Mx2)/2 and sqrt(Mz2^2+Mx2^2). No peak-extraction rule, uncertainty or broadening dependence is given.

**What standard practice requires.** Each processing step stated and features shown robust to it (C-PROCESSING items 1, 3); figures that show what the text says (C-CONSISTENCY item 3).

**Assessment.** Gap, and the central one of this review. The figures are internally consistent with each other (Fig. 3(b,d,f,h), Fig. 1(a) and Fig. 7(a) agree on the direction of every pressure trend), but the text describes the opposite trend in five places: B2g intensity and energy under pressure (D-03), B1g energy, intensity and width under pressure (D-04), the ratio ωB2g/ωB1g (D-08), A1g under pressure (D-09), and the B1g response under ΔCO (D-02); in Fig. 1(b) the charge disproportionation decreases where the text says it is enhanced (B-04). The Conclusions' pressure claims (F-05, F-06) inherit this. The figure reference "[Fig. 1(h)]" should be Fig. 3(h). Measuring the scale lines in Fig. 3 shows that the ratio of the two scales is constant (0.686–0.689), so the "tracking" of peaks by the formulas does not discriminate between candidate formulas.

**Claims affected.** B-02, B-04, B-05, D-01, D-02, D-03, D-04, D-08, D-09, E-01, E-02, E-03, F-03, F-05, F-06, F-08, F-12.

**What would close it.** Tabulated peak positions, heights and widths for every curve; a corrected description of the trends; peak positions plotted against each candidate scale over calculations with different Mx2/Mz2.

## Topic 5: Comparison with experiment

**What the paper does.** Qualitative comparison with [26–28] in Sec. III and IV; one quantitative inference (Mx2/Mz2 ∼ 0.15 from [26]); one quantitative consistency claim citing [29].

**What standard practice requires.** Like-for-like quantities, the level of agreement including disagreements, and a test that could have failed (T-FIRST-PRINCIPLES-EVIDENCE items 6–7); alternatives computed on the same footing (C-CONTROLS item 3).

**Assessment.** Mixed. Sound: the B1g/B2g label convention matches [26, 27] in substance (A-04), and the ordering, intensity hierarchy and ratio of the two peaks (model ≈ 0.62, experiment ≈ 0.57) are genuine points of agreement. Gaps: absolute peak energies relative to TSDW (model ≈ 2.4 and 3.9 at T/TSDW = 0.76; experiment ≈ 3.5 and 6.2 at T/TSDW ≈ 0.33 [C-001], and 2Δ/kBTSDW ≈ 7.5 [C-003]) are not compared, and the calculation is not done at the experimental temperature; the cited source for the "B1g ratio" comparison is a phonon study [C-004]; the pressure comparison is contradicted by the paper's own figures; the two-magnon alternative, which [27] [C-002] shows reproduces the same features, is not computed. The Mx2/Mz2 inversion is not tested on the model's own output, where it is off by about a factor 2.

**Claims affected.** F-03, F-05, F-06, F-07, F-08, F-10, G-02, G-03.

**What would close it.** Spectra at low temperature (T/TSDW ≈ 0.3); a table of computed vs measured peak energies, widths, intensity ratios and pressure slopes; the inversion applied to computed spectra; the intended reference for F-07.

## Topic 6: Availability and reproducibility

**What the paper does.** "In our openly available code, an example of application is given for the Q = (π, π) square lattice Hubbard model" (App. A), with no link; TRIQS [51] and scipy are named. No data statement.

**What standard practice requires.** Code in a repository or a description precise enough for independent reimplementation (C-AVAILABILITY items 1–2).

**Assessment.** Gap. The formalism is described in detail, but without tz⊥, filling, k-mesh, Δxz values and a code link the figures cannot be reproduced.

**Claims affected.** All model results (groups B–E) in their reproducibility, not their verdicts.

**What would close it.** A repository link with the scripts and inputs for Figs. 1–7.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Code and inputs available | departs | Topic 6; A-02 |
| P-2 | Uncertainty on derived quantities | departs | Topic 4; D-07, F-07, F-08 |
| P-3 | Control calculation shown | complies | ΔCO = 0 (Fig. 3(a,e), Fig. 4) and T > TSDW (Fig. 3(c,g)); B-09, D-05; single-orbital control absent (optional, G-01) |
| P-4 | Alternative (two-magnon) tested | departs | Topic 5; F-03, F-10, B-08 |
| P-5 | Peak extraction and broadening stated | not enough detail to tell | Topic 4; D-07 |
| P-6 | Scale identification derived and robust | departs | Topics 1, 4; C-03, E-01, E-02, E-03 |
| P-7 | Conclusions match figures | departs | Topic 4; D-03, D-04, D-08, F-05, F-06 |
| P-8 | Several independent observables compared | complies | Topic 5; F-03 (energy, intensity, line shape, pressure all addressed, with mixed outcome) |
| P-9 | Same parameters and references throughout | departs | ΔCO/U = 0.06 vs 0.04 in Fig. 3(c,g) and Fig. 7 (stated in captions); "[Fig. 1(h)]" for Fig. 3(h); Topic 4 |
| P-10 | Derived numbers recomputable | complies | F-08: Mx2/Mz2 = 0.15 recomputed from 370/650 cm−1 |
| P-11 | Figures show what text says | departs | Topic 4; B-02, B-04, D-02, D-03, D-04, D-08, D-09 |
| P-12 | Choice of displayed parameters disclosed | not enough detail to tell | Topic 1; only one (U, JH) shown |
| P-13 | Competing ordered states compared | departs | Topic 2; A-03 |
| P-14 | Parameters justified, robustness shown | departs | Topic 1; A-07 |
| P-15 | Numerical convergence reported | departs | Topic 1 (k-mesh, broadening, convergence not given) |
| P-16 | Structural model matches samples | complies | A-01; stated as a first approximation with reasons |
| P-17 | Prediction that could fail; disagreements reported | departs | Topic 5; F-03, F-07 |
| P-18 | Channel labels matched to experiment | complies | A-04 (substance matches [26]; wording inconsistent) |
| P-19 | Response consistent with mean field | departs | Topic 3; A-06 |
| P-20 | Effective-mass vertex appropriate | not enough detail to tell | Topic 3 |
| P-21 | Peak scale M vs 2M explained | departs | Topic 3; C-03, E-01 |

## Effect on verdicts

No verdict changed.
