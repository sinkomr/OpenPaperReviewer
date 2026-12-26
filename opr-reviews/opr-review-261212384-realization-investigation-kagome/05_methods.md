# Methods deep-dive

This paper is a review of earlier work by the authors and others: every figure is reproduced from [37]-[43], [100] or [101], and no new data are reported. So this phase asks how faithfully the review passes on the methods of its sources, and which methodological caveats are lost on the way. Methods were checked against the arXiv full texts of [37], [38], [39] and [100], and the abstracts of [41] and [43].

## Topic 1: Neutron diffraction and magnetic-structure refinement

**What the paper does.** Sec. 2.2, Fig. 4 and Sec. 3.1, Fig. 7 report refined magnetic structures (KII, √3×√3 ground state, plateau states) from single-crystal neutron diffraction with polarization analysis; Sec. 3.3 reports the two 1/3-plateau refinements.

**What standard practice requires.** Symmetry analysis with alternative models refined and compared by R factors; moment size from refinement; magnetic origin shown by polarization or temperature dependence (T-NEUTRON-SCATTERING 1-5). [C-001] and [C-002] do this: polarized diffuse scattering, MSG analysis, and equal R factors (13.85 %) for S1/3 and S′1/3.

**Assessment.** Sound in the sources. In the review: alternative models and R factors are not quoted; "resolves" in Sec. 3.3 misstates what equal R factors mean (G-03); the Fig. 3(d) caption describes CEF moments in a way that can be read as ordered moments (B-06). Absorption corrections for Ho and Ag are not mentioned in the review (handled in the source).

**Claims affected.** B-06, C-02, C-03, F-02, G-03.

**What would close it.** Quote the refinement factors of competing models and reword "resolves".

## Topic 2: Critical-exponent fitting and data collapse

**What the paper does.** Sec. 2.3, Fig. 6(a): β ~ 0.342(5) from the (1/3,1/3,0) intensity "very close to T2", called "direct experimental evidence" for 3D XY; Fig. 5 cites finite-size scaling of MC data.

**What standard practice requires.** Fit window, how Tc was fixed, background, and the sensitivity of β to these choices (T-MODEL-FITTING 1, 6, 7; CL-PHASE-TRANSITIONS 5). Collapse with free or independently fixed exponents, and the quality of collapse shown. [C-003] reports β = 0.321(3) for 9-11.6 K and only "reasonable data collapse close to T2"; [C-012] shows that 3D XY in a related pyrochlore was argued with β = 0.33(2) plus symmetry arguments, not β alone.

**Assessment.** Gap. β moves by 0.021 between windows (0.321(3) versus 0.342(5)), seven times the smaller uncertainty, while 0.342 is only 1.3 of its standard errors from 3D XY (0.3485); 3D Ising (about 0.326) lies inside the window spread. The review drops this. The collapse is described, not shown, with exponents imposed.

**Claims affected.** D-05, D-06, D-07, D-09, D-10.

**What would close it.** β versus fit window and T2, with the earlier result; a collapse plot with exponents fitted freely and an error estimate.

## Topic 3: Monte Carlo modelling

**What the paper does.** Sec. 2.3 cites 2D MC [37] and 3D MC [39] (L = 6-30) for the transition sequence and the intermediate phase.

**What standard practice requires.** The simulation should reproduce data where it can, with discrepancies stated, and convergence and size effects reported (T-MONTE-CARLO-INFERENCE 1, 3-5).

**Assessment.** Gap in the review's reporting: the 3D MC gives T2 = 17.8 K against 11.6 K measured (a factor 1.53), which [C-003] calls qualitative agreement; the review does not say so. Size dependence (Fig. 5(e)) is shown and is consistent with a continuous transition, which is sound. Convergence and MC errors are not quoted.

**Claims affected.** D-01, D-02, D-04, D-07, H-02.

**What would close it.** State the simulated transition temperatures beside the measured ones and the parameter set used.

## Topic 4: Specific heat and entropy

**What the paper does.** Sec. 2.1, Fig. 3: Cmag after lattice subtraction; entropy plateau near 1.248R at T2 and saturation near R ln 17.

**What standard practice requires.** Stated lattice reference (non-magnetic analogue or fit) and Schottky handling (T-SPECIFIC-HEAT 7, 8).

**Assessment.** Sound at the level of the sources; the review does not state the lattice reference. The numbers recompute: 10.38/8.314 = 1.249; R ln 17 = 23.55 J mol⁻¹ K⁻¹. The comparison of the plateau with the kagome-ice value (1/3)ln2 = 0.231 per spin follows [37].

**Claims affected.** B-03, C-01.

**What would close it.** Name the lattice reference used.

## Topic 5: Nonlinear susceptibility and magnetostriction processing

**What the paper does.** Sec. 2.4, Fig. 6: χ(1) = d²M/dH² near zero field, with sign reversal between field histories, and magnetostriction λb branches.

**What standard practice requires.** Definition of the derivative, smoothing, field-sweep protocol, remanent-field correction near zero field, and display of measured rather than symmetry-constructed branches (T-MAGNETOMETRY 7; T-SAMPLE-ENVIRONMENT 1-3; C-PROC 2).

**Assessment.** Gap. [C-003] obtains the increasing-field λb branch "by antisymmetric operation", which the review presents as a measured hysteresis loop (E-05). The tensor statement "exclusively along b" conflicts with the four components given in the source (E-02). Remanent field and smoothing are not described.

**Claims affected.** E-02, E-05, E-07, H-03.

**What would close it.** Mark constructed branches; give the full χ(1) tensor; state the remanent-field procedure.

## Topic 6: Hall-effect separation (ordinary, anomalous, intrinsic, topological)

**What the paper does.** Sec. 3.2, Fig. 8(a-d): AHC values, an intrinsic AHC of about 700 Ω⁻¹cm⁻¹ from a scaling fit, and a residual called topological Hall.

**What standard practice requires.** Antisymmetrization, a stated subtraction model (ρ_yx = R0B + RsM + ρ_T), scaling against ρxx over a stated range, and checks that the residual is not an artefact of assuming AHE ∝ M (T-TRANSPORT 3; CL-TOPOLOGICAL-SEMIMETALS 5).

**Assessment.** Gap. The subtraction is not described; Sec. 3.3 itself shows AHE differing between states of equal M, which undermines a residual defined by AHE ∝ M; a coplanar ice-rule order gives no scalar spin chirality without canting. The AHC comparison with Mn3Sn and Mn3Ge compares field-polarized plateau values (one at 12 K, above T2) with zero-field values.

**Claims affected.** F-03, F-04, F-05, F-08, F-11.

**What would close it.** Describe the subtraction; show the residual for alternative M-scaling assumptions; compare like-for-like AHC values.

## Topic 7: Hysteresis protocols and sample history

**What the paper does.** Sec. 3.3, Fig. 9: Hall and MR hysteresis on plateaus; statements about zero-field-cooled and field-cooled sweeps; a kinetic interpretation.

**What standard practice requires.** Thermal and field history per data set, sweep rate, minor loops and rate dependence (T-SAMPLE-ENVIRONMENT 2, 3).

**Assessment.** Gap. Up and down sweeps are shown (sound), but no sweep rate or rate dependence, and the ZFC/FC comparison is not shown in the review or the preprint of [38].

**Claims affected.** G-02, G-06, G-07, G-08.

**What would close it.** Sweep-rate and waiting-time dependence; ZFC/FC sweeps shown with protocols.

## Topic 8: Sample count, data availability, consistency across sections

**What the paper does.** No data or code statement; sample numbers not given; figures reproduced with permission.

**What standard practice requires.** C-AVAIL 1-2; C-STAT 1; C-CONS 1.

**Assessment.** Acceptable for a review article as to data availability, which lies with the sources. Internal consistency has gaps: Table 1 lists "1/3, 2/3" plateaus for HoAgGe while Sec. 3.1 lists four; the Fig. 8 caption mislabels panels (b) and (e); Ce3MgBi5 TN given as 4.5 K versus 4.4 K in [100]; ref [43] and ref [5] records are garbled.

**Claims affected.** F-01, F-03, F-09, G-09.

**What would close it.** Correct the table, captions and reference records.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | not applicable | Topic 8 (review article) |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 3, 6 |
| P-3 | Uncertainties on quantities | departs | Topic 2; F-03 |
| P-4 | Propagated uncertainties | departs | F-04; Topic 4 |
| P-5 | Field and temperature calibration | not enough detail to tell | Topic 5 |
| P-6 | Null comparison | complies | E-03; F-09 |
| P-7 | Fit windows fixed beforehand | departs | Topic 2; D-06 |
| P-8 | Alternatives tested | departs | F-08; G-02; D-07 |
| P-9 | Processing steps described | departs | Topic 6 |
| P-10 | Unprocessed data shown | departs | E-05; Topic 5 |
| P-11 | Robust to processing choices | departs | Topic 2; F-08 |
| P-12 | Independent support for headlines | complies | C-02; G-01; F-09 |
| P-13 | Conclusions match results | departs | D-09; G-10; H-03 |
| P-14 | Values beyond others | departs | F-05; F-11 |
| P-15 | Consistent values | departs | Topic 8; D-04 |
| P-16 | Derived numbers recompute | complies | Topic 4; F-02 |
| P-17 | Figures match text | departs | B-06; F-03; Topic 8 |
| P-18 | Duplicated panels | complies | Phase 0 figure check |
| P-19 | Number of samples | not enough detail to tell | Topic 8 |
| P-20 | Effect sizes with uncertainties | departs | G-01; E-03 |
| P-21 | Analysis choices disclosed | departs | Topic 2 |
| P-22 | Scatter consistent | complies | Fig. 6(a); F-09 |
| P-23 | Order-parameter probe | complies | C-01 |
| P-24 | Sharp transition vs crossover | not enough detail to tell | D-08; Topic 3 |
| P-25 | Bulk thermodynamic signature | complies | C-01; Topic 4 |
| P-26 | Order of transition | complies | D-04 |
| P-27 | Exponent fit details | departs | Topic 2 |
| P-28 | Broad transition width | not enough detail to tell | D-08 |
| P-29 | Static long-range order | complies | C-03; C-04 |
| P-30 | Signal from main phase | complies | C-02 (source) |
| P-31 | Disorder excluded | not enough detail to tell | G-02; C-05 |
| P-32 | Scattering shown magnetic | complies | C-04 |
| P-33 | Alternative structure models | not enough detail to tell | Topic 1; G-03 |
| P-34 | Ordered moment derivation | complies | F-02; B-06 |
| P-35 | Absorption correction | not enough detail to tell | Topic 1 |
| P-36 | Spurious scattering excluded | complies | C-04 |
| P-37 | Inelastic assignment | complies | B-05 |
| P-38 | Sample dimensions and mounting | not enough detail to tell | Topic 8 |
| P-39 | Moment normalisation | complies | F-01 |
| P-40 | Demagnetizing correction | complies | G-01 (in source) |
| P-41 | χ(1) definition and smoothing | not enough detail to tell | Topic 5 |
| P-42 | Lattice subtraction | not enough detail to tell | Topic 4 |
| P-43 | Entropy checked against state | complies | C-01; Topic 4 |
| P-44 | Terminal configuration | not enough detail to tell | Topic 6 |
| P-45 | Hall offset separation | not enough detail to tell | Topic 6 |
| P-46 | Excitation, heating, frequency | not enough detail to tell | F-09 |
| P-47 | Weyl nodes located | not enough detail to tell | F-06 |
| P-48 | Intrinsic vs extrinsic AHE | not enough detail to tell | F-04 |
| P-49 | Nonlinear signal checks | not enough detail to tell | F-09 |
| P-50 | Simulation reproduces data | departs | Topic 3; D-07 |
| P-51 | MC convergence and errors | not enough detail to tell | Topic 3 |
| P-52 | Finite-size effects | complies | D-04 |
| P-53 | Remanent field near zero | not enough detail to tell | Topic 5 |
| P-54 | Thermal and field history | departs | G-07; Topic 7 |
| P-55 | Sweep direction and rate | departs | Topic 7; G-06 |
| P-56 | Fitted model stated | departs | D-06 |
| P-57 | Fixed parameters and sensitivity | departs | Topic 2; D-09 |
| P-58 | Fit uncertainties | not enough detail to tell | D-06 |

## Effect on verdicts

No verdict changed.
