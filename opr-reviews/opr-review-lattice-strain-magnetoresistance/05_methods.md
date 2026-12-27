# Phase 5: Methods deep-dive

## Topic 1: Angle-dependent transport and the residual extraction

**What the paper does.** Hall bars along [100] and [110], PPMS, 9 T, rotations in xy, yz, zx (Appendix A; Fig. 2). Three cubic parameters are fitted from the two in-plane curves and the out-of-plane curves are predicted with no free parameter; the residual is a single twofold term (p.2). Background resistivity is subtracted from all curves.

**What standard practice requires.** Stated temperature, excitation current, contact geometry and device dimensions (P-24, P-25, P-28); fitted values with uncertainties (P-42); residuals shown (P-40).

**Assessment.** Sound in design, with a gap in reporting. Using the in-plane data of two current directions to predict four out-of-plane curves, and then describing all four residuals with one parameter, is a strong internal test; the θ = 0° yz rotation, where cubic symmetry forbids a twofold term, is decisive (B-05). The gaps: temperature of Figs. 2–3 not stated; no excitation current, device dimensions (S1 missing) or ohmic check; no uncertainties; individual residual amplitudes not given; zero-field resistivity never reported.

**Claims affected.** B-01 to B-05, E-05.

**What would close it.** Measurement temperature, device dimensions and excitation; ρ0 of each film; fit values with uncertainties for every thickness.

## Topic 2: Film growth and strain determination

**What the paper does.** MBE growth on MgO(001) at 100 °C with 3-nm Al cap; RHEED, θ-2θ for five thicknesses, φ-scans (Appendix A, Fig. 4). Out-of-plane strain against "the bulk lattice constant [32]" (S4 missing); Fe50Co50 growth from [21].

**What standard practice requires.** In- and out-of-plane lattice parameters on the films measured (P-33); a calibrated angular scale and displacement correction (P-37); a measured bulk reference; thickness calibration (P-30); measured composition (P-32).

**Assessment.** Gap. Epitaxy and the relaxation trend are well shown (A-01, A-02). The absolute strain is not: one lattice parameter, no uncertainty, and the reference [32] is a first-principles study whose abstract does not include x = 0.85 [C-006]; no reference is named for Fe50Co50. Since C-02 rests on near-proportionality of ρε and ε, and C-04 on ε ≈ 0, an offset in the reference changes these conclusions. Thickness and composition calibration are not described.

**Claims affected.** A-03, C-02, C-04, C-05, E-09.

**What would close it.** Reciprocal-space maps giving both lattice parameters for each film, the reference values and their source, uncertainties, and X-ray reflectivity thicknesses.

## Topic 3: Separating strain from other thickness-dependent factors

**What the paper does.** Varies strain only by varying thickness, in two alloys (Fig. 3).

**What standard practice requires.** For a causal attribution, an independent handle on the proposed cause and tests of the ordinary alternatives by measurement (P-9, P-10, P-11, P-45). The strained-(Ga,Mn)As study [C-001] set strain with templates independently of thickness.

**Assessment.** Gap. The near-proportionality of ρε and ε in Fe85Mn15 (C-02) and the null in relaxed Fe50Co50 (C-04) favour strain, and a pure 1/t interface term fits the Fe85Mn15 plateau poorly. But interfacial-field MR with the same symmetry [C-002, C-003], the geometric size effect (for Fe50Co50, B-07) and thickness-dependent morphology [C-004] are not tested. One device per thickness, no replicate growth.

**Claims affected.** C-05, B-09, D-03, F-01, F-02.

**What would close it.** Same thickness, different strain (substrate, buffer, piezo); same strain, different cap/substrate interfaces; replicate films.

## Topic 4: Phenomenological theory

**What the paper does.** Extends the cubic tensor expansion with a strain vector ε (Eqs. 4–9; derivation in S6 missing); applies it to ρxy (Appendix B).

**What standard practice requires.** Coefficients of the correct parity in m under reciprocity (P-46, [C-002]); relation to the established tetragonal-distortion expansion (P-47, [C-001]); a test that distinguishes the strain term from other uniaxial terms (P-48).

**Assessment.** Gap. The angular result (ρ9 cos2β = ρ9 cos2γ, none in-plane, θ-independent) is correct for an mz² term, but Eq. (6) as printed has a term linear in mz (D-01). ε enters only as a direction, so the theory cannot distinguish strain from an interface normal (D-03). The transverse "validation" tests only the in-plane PHE, which the strain term does not change, after a 1.15 normalization (D-04, D-05).

**Claims affected.** D-01 to D-05.

**What would close it.** S6 with the parity of D0 stated; relation of ρ9 to the strain-linear parameters of the tetragonal expansion; out-of-plane transverse data compared with Eqs. (14)–(15).

## Topic 5: Microscopic theory and the quantitative estimate

**What the paper does.** Decoherence model (S7, Fig. S8 missing) and an estimate via Eq. (11) (p.5).

**What standard practice requires.** Derived numbers that can be recomputed from stated values (P-3, P-4); uncertainties carried through (P-22); a test of a distinctive prediction (P-50); a stated source of inversion asymmetry for Rashba SOC (P-49).

**Assessment.** Gap. The ratios ρε/ρD stated are 11× (Fe85Mn15) and about 25–40× (Fe50Co50) larger than the paper's own ρε and ρD give (E-06); ρD values are not traced to any measurement and are consistent with σxx^dia only for t = 10 nm (E-05). The distinctive σxx^off ∝ ni scaling is not tested. The source of Rashba SOC in a uniformly strained centrosymmetric film is not stated (E-02).

**Claims affected.** E-01, E-02, E-05 to E-08, F-03.

**What would close it.** Measured resistivities; consistent recomputation; ρε against residual resistivity at fixed strain; S7–S8.

## Topic 6: Data, supplementary material and statistics

**What the paper does.** No data or code statement; supplementary material cited throughout (S1–S7, Fig. S8) but not posted; no uncertainties or replicate samples.

**What standard practice requires.** P-1, P-2, P-17, P-18, P-21, P-43, P-44.

**Assessment.** Gap. Several claims (B-08, E-02, parts of A-03, C-01, C-03, D-02, E-07) depend on material a reader cannot see.

**Claims affected.** B-08, E-02, E-07 and those listed above.

**What would close it.** Post the supplementary material and the data behind Figs. 2, 3 and 5.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 1, Topic 4 (S6 missing) |
| P-3 | Same value everywhere | departs | E-06, E-09 |
| P-4 | Derived numbers recomputable | departs | E-05, E-06, E-07 |
| P-5 | Figures show what text says | complies | C-02 (offset dual axes noted) |
| P-6 | Separate panels show different data | complies | B-03 |
| P-7 | Control where effect absent | complies | B-05 (in-plane), C-04 (relaxed Fe50Co50) |
| P-8 | Protection against expectation | not enough detail to tell | Topic 1 |
| P-9 | Alternatives tested by measurement | departs | B-07, B-09, C-05, Topic 3 |
| P-10 | Tier-3 evidence strength | departs | C-05, E-01, F-01 |
| P-11 | Independent lines of evidence | departs | C-05, E-01 |
| P-12 | Conclusions match results | departs | F-01, F-02, F-03, E-08 |
| P-13 | Values beyond limits | not enough detail to tell | E-05 (ρD of 400–640 μΩ·cm unexplained) |
| P-14 | Processing steps described | departs | Topic 1; D-04 (factor 1.15) |
| P-15 | Unprocessed data shown | departs | Topic 1 (background subtracted, ρ0 not given) |
| P-16 | Robust to processing | not enough detail to tell | B-04 |
| P-17 | Sample size stated | departs | Topic 6 |
| P-18 | Effect sizes with uncertainties | departs | B-04, C-02 |
| P-19 | Analysis choices disclosed | not enough detail to tell | C-01 ("representative" data in S3) |
| P-20 | Scatter fits measurement | not enough detail to tell | C-02 (no error bars) |
| P-21 | Uncertainty stated | departs | Topics 1, 2 |
| P-22 | Uncertainty propagated | departs | E-06, E-07 |
| P-23 | Calibration described | departs | Topic 2 |
| P-24 | Contacts and terminal configuration | not enough detail to tell | Topic 1 (S1 missing) |
| P-25 | Resistance to resistivity conversion | not enough detail to tell | Topic 1, E-05 |
| P-26 | Hall offsets separated | not enough detail to tell | D-04 |
| P-27 | Uniform current, contact-pair independence | departs | D-04 (1.15 normalization) |
| P-28 | Excitation and heating | not enough detail to tell | Topic 1 |
| P-29 | Growth conditions | complies | A-01 (rate not given) |
| P-30 | Thickness calibration | not enough detail to tell | Topic 2 |
| P-31 | RHEED confirmed ex situ | complies | A-01, A-02 |
| P-32 | Composition measured | not enough detail to tell | Topic 2 |
| P-33 | Both lattice parameters measured | departs | A-03 |
| P-34 | Interface intermixing | not enough detail to tell | Topic 3 |
| P-35 | Signal from film, not cap or substrate | not enough detail to tell | Topic 3 (Al cap not discussed) |
| P-36 | XRD peaks assigned | complies | A-01 |
| P-37 | XRD scale calibrated | not enough detail to tell | A-03 |
| P-38 | Epitaxy beyond symmetric scan | complies | A-02 |
| P-39 | Model form justified | departs | D-01 |
| P-40 | Residuals shown | complies | B-03, B-04 (red curves) |
| P-41 | Test for an added component | complies | B-04, D-03 (one parameter for four curves) |
| P-42 | Fit uncertainties | departs | B-01 |
| P-43 | Samples made and measured | departs | Topic 6 |
| P-44 | Independent preparations | not enough detail to tell | Topic 3 |
| P-45 | Variation related to properties | complies | C-02, C-03 (only strain reported) |
| P-46 | Reciprocity parity of coefficients | departs | D-01 |
| P-47 | Prior strain-dependent AMR acknowledged | departs | B-06, F-01 |
| P-48 | Strain vs interface vector distinguished | departs | D-03, C-05 |
| P-49 | Source of inversion breaking for Rashba | departs | E-02 |
| P-50 | Distinctive prediction tested | departs | E-01 |

## Effect on verdicts

No verdict changed.
