# Phase 5: Methods deep-dive

## Topic 1: Samples, phase identification and which crystal was measured

**What the paper does.** Bi-flux growth with full temperature profile (II.A); EDS composition 31.3:35:33.7 (Fig. S1(c)); one Laue pattern (Fig. S1(b)); photo of mm-size crystals (Fig. S1(d)). No powder XRD, no lattice parameter, no check for Bi inclusions or Bi on the Sb site, no statement of how many crystals were measured or which crystal was used for magnetization, heat capacity, transport, AMR (two geometries) and optics.

**What standard practice requires.** Phase identification and a lattice parameter for a compound reported for single crystals; a check for flux residues; the specimen used for each data set (T-CRYSTAL-GROWTH 4, 5, 8; T-REPRODUCIBILITY-ACROSS-SAMPLES 1, 2).

**Assessment.** Gap. The growth description is sound and the composition is close to 1:1:1. The missing lattice parameter matters beyond characterization: the calculations show a tenfold gap change for a 1 % lattice change (E-01, E-02), so the experimental lattice parameter is needed to say where the real compound lies. The resistivity in the S5 geometry (about 7.4 mΩ cm at 4 K, 1 T) differs by about 40 % from Figs. 2(a) and S4(b) (about 5 mΩ cm), suggesting a different crystal or geometric factor, which is not stated.

**Claims affected.** A-02, E-01, F-03; indirectly all transport claims (which crystal).

**What would close it.** Powder XRD with refined lattice parameter, a statement of Bi content, and a table of which crystal (with dimensions) was used for each measurement.

## Topic 2: Transport geometry, contacts and the AMR symmetry

**What the paper does.** Four-probe AC, contacts with silver epoxy on the (001) surface; MR symmetrized and ρ_xy antisymmetrized (II.A). AMR with I ∥ [010], B rotating in the (010) plane (III.C, Fig. 3(a)); a second geometry (I ∥ [100], B in (010)) is shown in Fig. S5 but not discussed. No sample dimensions, contact layout, current, rotator alignment, or demagnetization treatment.

**What standard practice requires.** Contact layout and dimensions for each data set, excitation current and heating checks (T-TRANSPORT 1, 2, 6), and for angle-dependent MR in a cubic crystal an account of which harmonics the crystal symmetry allows and how extrinsic contributions (shape and demagnetizing field, current distribution, misalignment) are excluded (P-29, P-30; demagnetizing factors: C-007).

**Assessment.** Gap, and the most consequential one in the paper. In the stated geometry the cubic symmetry, with Onsager's relation, makes ρ(θ) 90°-periodic for an ideal crystal, so the two-fold component that dominates at 4 K (above T_N) is extrinsic or reflects a symmetry breaking the paper does not identify. With μ0M ≈ 1 T at 6 μB/f.u., demagnetizing fields are large enough to matter; a simple demagnetization model would, however, predict a C2 sign change at the TMR minimum, which is not seen, so the source of C2 is open. Symmetrization and antisymmetrization of MR and Hall are sound.

**Claims affected.** C-02 (interpretation only), C-06, C-07, E-06, F-02.

**What would close it.** Sample dimensions and orientation of the faces; AMR on a second crystal of different aspect ratio; AMR well above T_N (e.g. 20 K) as a control; harmonic analysis with the phases fixed and uncertainties.

## Topic 3: Hall analysis and the anomalous Hall effect

**What the paper does.** σ_xy = ρ_xy/(ρ_xx² + ρ_xy²) fitted with an ordinary multiband Drude form (Eq. S2), three bands at 2 K and two at 4-50 K; σ_xx not fitted; no anomalous term; no uncertainties (S3).

**What standard practice requires.** In a rare-earth magnet with large, nonlinear magnetization, separating the anomalous Hall term (using the measured M(B)) before multiband analysis, fitting σ_xx and σ_xy together, and reporting uncertainties and model-comparison statistics (T-TRANSPORT 4; T-MODEL-FITTING 1, 2, 5, 7; CL-TOPOLOGICAL-SEMIMETALS 5).

**Assessment.** Gap. The 2 K three-band parameters imply ρ ≈ 0.65 mΩ cm against the measured 4.3 mΩ cm (recomputed in B-11), which shows the σ_xy-only fit is not constrained by the longitudinal data. The temperature dependence of the two-band parameters is erratic. The anomalous Hall alternative is plausible for exactly the shape observed and is not tested, even though the paper cites large anomalous Hall effects in DyPtBi and DyPdBi.

**Claims affected.** B-09, B-10, B-11, B-12, C-08, F-01, F-02.

**What would close it.** Fit ρ_xy = R_0B + R_sM(B) using the measured M(B) at 2-8 K; then a simultaneous two-carrier fit of σ_xx and σ_xy to the remainder, with uncertainties.

## Topic 4: Magnetoresistance analysis (WAL and the 4 T upturn)

**What the paper does.** HLN fits of the low-field cusp with α ~ 10⁶ (S2); qualitative interpretation of the negative MR and of the upturn near 4 T (III.B).

**What standard practice requires.** A WAL analysis in the correct dimensionality with a physical prefactor, and exclusion of classical MR (T-QUANTUM-TRANSPORT 4). For negative MR in a local-moment system, a decomposition into a magnetization-driven term and an orbital term (P-7).

**Assessment.** Gap. α ~ 10⁶ shows the HLN function is used as a fit form. The high-field upturn has an ordinary explanation (saturating magnetic MR plus orbital MR) that is not tested, and the same upturn appears above T_N, at 4 K. The chiral-anomaly exclusion (negative TMR as well as LMR) is sound.

**Claims affected.** B-05, B-07, C-06, C-07, C-08.

**What would close it.** Fit MR(B,T) with a term in M(B)² plus an orbital term constrained by the Hall mobilities; compare the fitted turning field with 4 T across temperature.

## Topic 5: Infrared reflectivity and Drude-Lorentz analysis

**What the paper does.** FTIR microscope reflectivity 130-18000 cm⁻¹ with a gold-coated reference area on the sample; Kramers-Kronig with Tanner's x-ray-function routines [36]; Drude-Lorentz with RefFIT [37]; ω_p^scr from Lorentz fits to the loss-function peak; error bars in Fig. 5(b) (II.A, III.D).

**What standard practice requires.** The low- and high-frequency extrapolations and their effect on the claims; the fit range and alternatives; how the dc value is used; parameter uncertainties (T-OPTICAL-SPECTROSCOPY 3, 4, 8; T-MODEL-FITTING 6, 7).

**Assessment.** Mostly sound, with a gap in disclosure. Using a gold coating on part of the sample as reference and Tanner's high-frequency extrapolation are good practice. The low-frequency extrapolation is not stated, and the Drude width (about 260 cm⁻¹) and the screened plasma frequency (230-280 cm⁻¹) lie close to the 130 cm⁻¹ cut-off and to the phonons at 130-150 cm⁻¹, so ω_p and γ depend on that choice; whether the dc conductivity anchors the extrapolation (which would make the agreement in Fig. 5(a) partly built in) is not said. The temperature trend of ω_p^scr is visible directly in the loss function and does not depend on the Drude fit. Fig. S6 plots σ1 beyond the measured range and labels an extrapolated maximum as "E_gap" (D-11).

**Claims affected.** D-04, D-05, D-06, D-11.

**What would close it.** State the extrapolations; show ω_p(T) and γ(T) for two or three reasonable low-frequency extrapolations; mark measured and extrapolated parts of σ1 in Fig. S6.

## Topic 6: First-principles calculations

**What the paper does.** VASP with GGA and MBJGGA, GGA+U (U_eff = 8 eV) on Dy 4f, SOC, 600 eV cutoff, 16×16×16 mesh, optimized lattice parameter (value not given); NM and FM only; ±1 % lattice; magnetization along [001], [011], [111] (II.B, IV).

**What standard practice requires.** The functional justified for the quantity (band order in half-Heuslers is functional-sensitive, as the paper itself notes); the structural model compared with experiment; the treatment of 4f electrons and sensitivity to U; the magnetic configuration relevant to the measurements; and a calculation that could disagree with the interpretation (T-FIRST-PRINCIPLES 1, 3, 4, 5, 7).

**Assessment.** Partly sound, partly a gap. Reporting both GGA and MBJGGA and a lattice-parameter variation is good practice and makes the sensitivity transparent. Gaps: no lattice parameter (experimental or computed) is given; the 4f treatment in the NM calculation is not stated; no AFM configuration; U sensitivity is discussed for the 4f peak position only. The calculations illustrate rather than test: no AMR or σ1 is computed, and the magnetization directions compared cannot produce the two-fold AMR (E-06).

**Claims affected.** E-01, E-06, E-07, F-03.

**What would close it.** Lattice parameter used versus experiment; results at the experimental value; a calculated σ1(ω) and AMR.

## Topic 7: Consistency between techniques

**What the paper does.** Compares optical and dc σ (Fig. 5(a)); quotes Hall carrier densities and mobilities; derives MR and AMR field scales; compares calculated DOS with σ1.

**What standard practice requires.** Quantities obtained in different ways agree in scale (C-CONSISTENCY 1, 2).

**Assessment.** Mixed. Sound: optical and dc σ agree within about 35 % with the same trend; the high-field Hall slope (n ≈ 1.4×10¹⁸ cm⁻³) and ρ (4-8 mΩ cm) are consistent with μ ~ 10³ cm² V⁻¹ s⁻¹. Gaps: the 2 K three-band Hall parameters overstate σ_xx about 6-7 times (B-11); the optical n/m* rises on cooling while the two-band Hall n_h rises on warming between 4 and 30-50 K, a disagreement not discussed (B-02); the abstract says both AMR components change sign, the figure shows only C4 doing so (C-09); the measured optical range ends at 2.23 eV but a 2.4 eV "gap" is quoted (D-11); the free-ion moment is mis-stated (A-04).

**Claims affected.** A-04, B-02, B-11, C-09, D-11.

**What would close it.** Reconciling Hall, optical and dc carrier estimates on the same crystal; correcting the abstract.

## Topic 8: Uncertainties, replication and data availability

**What the paper does.** Error bars only in Fig. 5(b); no uncertainties on T_N, μ_eff, θ_P, B_c, carrier parameters, C2, C4; one crystal per measurement as far as can be told; no data or code statement.

**What standard practice requires.** Uncertainties on headline quantities and fitted parameters; the number of samples; data availability (C-UNCERTAINTY 1, 2; C-STATISTICS 1; C-AVAILABILITY 1, 2).

**Assessment.** Gap. The C4 sign change near 4 T (C-04) and the field coincidence (C-06) are judged on single field sweeps with coarse field steps and no uncertainties.

**Claims affected.** B-10, B-11, C-04, C-06.

**What would close it.** Fit uncertainties, a second crystal for the AMR, and deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 3, 5; C-03 |
| P-3 | Same value everywhere | departs | C-01, C-09, D-11; Topic 7 |
| P-4 | Derived numbers recompute | departs | A-04, B-11, D-04; Topic 7 |
| P-5 | Figures match text | departs | C-01; Fig. 2 caption (no panel d), Fig. 4 legend, Fig. S5 panel letters |
| P-6 | Control for AMR and 4 T feature | departs | C-06; Topic 2 |
| P-7 | Alternatives tested by measurement | departs | B-07, B-09, C-06, C-07; Topics 3, 4 |
| P-8 | Independent lines of evidence | departs | C-08, D-10, F-02 |
| P-9 | Conclusions match body | departs | C-09 (abstract), F-02, F-04 |
| P-10 | Values beyond established limits | departs | B-05 (α ~ 10⁶) |
| P-11 | Processing described, robust | not enough detail to tell | Topic 5 |
| P-12 | Number of crystals, which crystal | departs | Topic 1 |
| P-13 | Uncertainties stated | departs | Topic 8 |
| P-14 | Contacts and geometry | not enough detail to tell | Topic 2 |
| P-15 | Hall offsets, raw ρ_xy | complies | B-08 (antisymmetrized; ρ_xy shown) |
| P-16 | Hall model and assumptions | departs | B-09 to B-12; Topic 3 |
| P-17 | Current homogeneity for LMR | not enough detail to tell | B-04, B-06 (the paper does not claim a chiral anomaly, so this is not decisive) |
| P-18 | Excitation and heating at 2 K | not enough detail to tell | Topic 2 |
| P-19 | Absolute reflectance | complies | Topic 5 (gold coating of the sample) |
| P-20 | KK extrapolations | not enough detail to tell | Topic 5 |
| P-21 | Drude-Lorentz model and uncertainties | not enough detail to tell | D-04 to D-06; Topic 5 |
| P-22 | Magnetometry shape, demagnetization, CW fit | not enough detail to tell | A-04, A-05, A-06 |
| P-23 | Heat capacity addenda, Schottky, entropy | departs | A-07, A-08 |
| P-24 | Phase purity and composition | departs | A-01, A-02; Topic 1 |
| P-25 | Functional, U, magnetic configuration, lattice | departs | E-01, E-04; Topic 6 |
| P-26 | Calculated vs measured gaps | departs | D-11, E-01, E-07 |
| P-27 | Calculation tests interpretation | departs | E-06, E-07; Topic 6 |
| P-28 | WAL regime | departs | B-05; Topic 4 |
| P-29 | Two-fold AMR allowed by symmetry | departs | C-06, E-06; Topic 2 |
| P-30 | Internal field, demagnetization | not enough detail to tell | C-06; Topic 2 |
| P-31 | AMR fit phases, residuals | departs | C-03, C-04, C-09 |
| P-32 | AFM transition sharp, bulk, field scale | complies | A-03, A-07, A-09 |
| P-33 | Sample temperature at 2 K | not enough detail to tell | B-04 (2 K vs 2.5 K LMR) |
| P-34 | Other origins of negative MR; Dirac/Weyl at E_F | complies | B-06 (negative MR); D-08, D-10 (Dirac at E_F: the paper hedges appropriately) |

## Effect on verdicts

No verdict changed.
