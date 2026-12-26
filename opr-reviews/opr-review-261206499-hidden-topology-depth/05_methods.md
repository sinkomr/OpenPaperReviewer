# Phase 5: Methods deep-dive

## Topic 1: Model and material parameters

**What the paper does.** A single effective magnetization with net Ms (Eq. 1, Sec. II A); energy with exchange, uniaxial anisotropy, interfacial DMI, Zeeman and demagnetisation (Eq. 2); Table I parameters. Ms and the field are cited to [26]. A and Ku carry no source. Only the DyCo3 layer is magnetic.

**What standard practice requires.** Parameters for a material-specific simulation should come from measurements on that material, with uncertainties, and the sensitivity of the conclusions to them should be checked. The cited experimental works give the values available: A = 6 pJ/m, Keff = 2.5×10^4 J/m³ and D ≈ 0.25–0.35 mJ/m² at 90 K [C-001]; A = 6 pJ/m, Ms = 600 kA/m, Ku = 130 kJ/m³ and D = 1.5 mJ/m² in [27]'s simulations at 26 K [C-002].

**Assessment.** Gap. The model is internally sound and stated clearly, including its single-sublattice simplification. But Ku is unsourced and gives a Keff more than twice the one estimated for this film in [26]. The headline states are at D = 0, whereas both experimental papers infer finite DMI. The paper's results are therefore those of a generic 50 nm perpendicular film with DyCo3's Ms and field, not a calibrated DyCo3 model.

**Claims affected.** A-01, H-02, F-04, H-01.

**What would close it.** A stated source for Ku (and A) at 90 K, plus one depth-resolved run set at parameters that reproduce the measured R, w and Néel walls.

## Topic 2: Discretisation and convergence

**What the paper does.** 1×1×5 nm³ cells (ten layers) for the depth-resolved runs; 1×1×50 nm³ for the sweep; 1 µm × 1 µm lateral size; ℓex ≈ 7.3 nm (Sec. II B). No convergence test is reported.

**What standard practice requires.** Cells below the exchange length, with neighbour-angle limits [C-008], and a refinement test for the quantities reported, especially where singularities or rapid variation occur.

**Assessment.** Sound in-plane (1 nm ≪ ℓex). Gap through the thickness. 5 nm cells meet the ℓex rule, but the quantities the paper emphasises are concentrated in the outermost layers: the helicity span, the widest walls, and the type 2 layer-Q jump, which implies Bloch points (B-03, B-09; C-009). They are exactly the ones a coarse z mesh affects most. Bloch points are point singularities whose position, energy and pinning depend on the mesh. The lateral size (1 µm, about 8 bubble diameters) is probably adequate for an isolated bubble, but open boundaries tilt the edge magnetization, and that contributes to Q integrated over a whole layer (not discussed).

**Claims affected.** A-05, B-03, C-05, C-03.

**What would close it.** Repeat the D = 0 runs with 2.5 nm and 1.25 nm z cells, and report γ(z), w(z), Q(z), the energies, and whether the type 2 surface structure (Bloch points) persists.

## Topic 3: Energy minimisation and metastability

**What the paper does.** OOMMF energy minimisation from two seeds (Bloch skyrmion ansatz; sharp cylinder); MuMax3 relaxation (α = 0.01) for the sweep from a single Bloch seed (Sec. II C, F). Table II gives the energies.

**What standard practice requires.** A stated minimiser and stopping criterion (e.g. maximum torque), and, for claims of metastability, a check that the state is a local minimum (perturbation, second solver, mesh refinement). For a parameter map, a statement of seed dependence or a comparison of several seeds.

**Assessment.** Gap, partly disclosed. The paper rightly says the procedure does not model nucleation, and that the sweep starts from one seed. It does not give convergence criteria or a stability test. For the type 1 bubble this matters little. For the type 2 state, with implied surface Bloch points, it is the difference between a continuum metastable state and a mesh-held one (B-03). The energy differences in Table II are 10⁻⁴ of the totals, so convergence tolerance matters for the absolute excess energies, though not for the ordering type 1 < type 2.

**Claims affected.** B-03, B-04, B-05, E-08.

**What would close it.** State the convergence criterion. Re-relax both states after random perturbation, with OOMMF and MuMax3. For the sweep, repeat a line of points from a Néel seed and from a uniform state.

## Topic 4: Profile fitting

**What the paper does.** Fits Eqs. (5)–(7) to the mx, my and mz line scans along y = 0, layer by layer (Sec. II D), at fixed vorticity. Fig. 4(a–c) shows one layer. No uncertainties or residuals.

**What standard practice requires.** Fits shown for representative cases including the worst, residuals, parameter uncertainties, and a check that the parameters are separately determined (T-MODEL-FITTING items 1, 4, 7).

**Assessment.** Sound in design for an axisymmetric type 1 bubble: γ is well determined by the ratio of mx to my, and R and w by mz. Gap in reporting: fit quality in the surface layers is not shown, and those layers carry the largest γ and w deviations. The paper is candid that a constant-helicity ansatz is an approximation for a twisted wall (p. 7). The fit is correctly not applied to type 2.

**Claims affected.** C-03, C-05, C-08.

**What would close it.** Surface-layer fit overlays and residuals; covariance-based uncertainties on R, w, γ.

## Topic 5: Reduced model and machine-learning classification

**What the paper does.** 50×50 (Ku, D) grid of single-cell MuMax3 runs from one seed. Autoencoder (12-d latent) on the central 800×800 mx; Gaussian mixture with BIC over 2–5 components; labels by inspection (Sec. II F). Fitted R, w, γ independently (Fig. 7).

**What standard practice requires.** A described split, a BIC optimum inside the tested range, and a baseline without ML (T-MACHINE-LEARNING-ANALYSIS 1, 2, 4).

**Assessment.** Mostly sound for its limited purpose. The paper uses the ML only to group textures, says the class boundaries are not physical phase boundaries, and supports the Bloch-to-Néel interpretation with the independently fitted γ (E-04). Gaps: the BIC optimum sits at the edge of the tested range (E-01); the analysis of Fig. 7 omits the negative-Keff part of the isolated-skyrmion region seen in Fig. 6(a); the single-cell R differs by roughly a third from the depth-resolved R at the same parameters (E-08, F-04).

**Claims affected.** E-01, E-07, E-08, F-04.

**What would close it.** BIC to ≥10 components; Fig. 7 extended to Keff ≈ −35 kJ/m³; a few depth-resolved points overlaid on Fig. 7(a).

## Topic 6: Simulated imaging

**What the paper does.** mag2exp X-ray (projection along k̂, ±30° about y, 50 nm FWHM), LTEM (300 kV, −0.4 mm, Tikhonov kc = 0.1), MFM (30 nm lift, dipole tip, 30 nm blur), all for the two D = 0 states (Sec. II G).

**What standard practice requires.** For a claimed experimental discriminator: robustness to the uncontrolled variables (orientation, chirality, size, resolution, noise), and conditions matched to the target experiment (T-MAGNETIC-IMAGING 4, 6). mag2exp's X-ray module is not element-specific [C-007].

**Assessment.** Sound as a demonstration that the two simulated states give different images; the parameters are fully stated. Gap as a basis for an experimental route: one orientation, D = 0 only (though [27] reports Néel walls), R ≈ 64 nm against the measured 35–42 nm, 50 nm against the 65 nm resolution of [26], no noise, no element specificity for a ferrimagnet (G-03, G-04, H-01).

**Claims affected.** G-03, G-04, H-01.

**What would close it.** An orientation ensemble for type 2; repeat at Néel-like D, at R ≈ 40 nm with 65 nm blur and noise; tilted LTEM for the Néel case.

## Topic 7: Consistency between models and with experiment

**What the paper does.** Uses the ten-layer model for the headline states and the single-cell model for the parameter map and the comparison with the measured radius (Sec. III F).

**What standard practice requires.** Quantities obtained in two ways should be cross-checked at a common point; comparisons with experiment should use all measured quantities.

**Assessment.** Gap. At Keff ≈ 57 kJ/m³, D = 0, the two models give R ≈ 40–45 nm (Fig. 7a, read from the colour map) against 64.5 nm (Fig. 4d), not discussed. The experimental wall width (50 nm, [C-001]) is not compared. Smaller internal inconsistencies: "central layer" is z = 27.5 nm in Fig. 1 but z = 22.5 nm in Fig. 4; w(z) is described as varying "only slightly" against a factor of 1.7 in Fig. 4(e) (C-03); the DMI sweep is said to reach 1 mJ/m² but is shown to about 0.6 (D-04).

**Claims affected.** F-04, C-03, D-04, E-08.

**What would close it.** A single cross-check table: R, w, γ̄ from both models at a few common (Keff, D) points, next to the measured R and w.

## Topic 8: Availability of data and code

**What the paper does.** "Data and code to reproduce all results will be made available together with the final publication." (p. 11). The tools are open source (OOMMF, MuMax3, Ubermag, mag2exp).

**What standard practice requires.** Data and scripts in a repository with an identifier at the time of the claims (checklist card C-AVAILABILITY).

**Assessment.** Gap at review time: nothing is available, so none of the relaxed fields, fits or images could be checked independently. The open-source toolchain and the detailed parameter descriptions make re-implementation feasible, apart from the unstated minimiser settings.

**Claims affected.** All; no verdict rests on this alone.

**What would close it.** Deposit the relaxed fields (at least the two D = 0 states), the fit scripts and the classification code now.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available with identifier | departs | Topic 8 |
| P-2 | Code available or describable | departs | Topic 8; Topic 3 (minimiser settings missing) |
| P-3 | Same value everywhere | departs | Topic 7; C-03; D-04 |
| P-4 | Derived numbers recompute | complies | A-03, A-04, B-04 |
| P-5 | Figures show what text says | departs | C-03, E-07; otherwise complies (B-01, B-06, G-02) |
| P-6 | Null comparison present | complies | C-07 (single-cell γ ≈ π/2 at D = 0); G-01 (normal incidence) |
| P-7 | Alternatives tested | departs | B-03 (mesh pinning, saddle); C-04 |
| P-8 | Conclusions match results | departs | H-01, H-02, G-03 |
| P-9 | Independent lines of evidence | complies | B-02, B-06–B-10 (maps, Q, line scans) |
| P-10 | Processing steps described | complies | Topics 4–6 (fit, Q, imaging described); minimiser not |
| P-11 | Robust to processing choices | not enough detail to tell | G-03 (blur, orientation); E-01 (cluster number) |
| P-12 | Representative choices disclosed | complies | Sec. II F single seed disclosed; G-03 single orientation not flagged as a choice |
| P-13 | Uncertainties stated | departs | C-01, C-05, C-08; Topic 4 |
| P-14 | Parameter uncertainty carried through | departs | Topic 1; F-04 |
| P-15 | Fit model justified | complies | Topic 4; C-08 |
| P-16 | Residuals shown | departs | C-08 |
| P-17 | Fit uncertainties obtained how | departs | C-08; Topic 4 |
| P-18 | ML split, labels, baseline | not enough detail to tell | E-01; Topic 5 |
| P-19 | Mesh convergence | departs | A-05; Topic 2 |
| P-20 | Minimiser criteria and stability | departs | B-03; Topic 3 |
| P-21 | Parameters sourced for named material | departs | A-01; H-02; Topic 1 |
| P-22 | Bloch points identified | departs | B-03, B-09; Topic 2 |
| P-23 | Twist compared with theory | complies | C-05, C-07 agree with C-004/C-005 (the paper cites but does not compare quantitatively) |
| P-24 | LTEM phase assumptions stated | complies | G-04; Sec. II G |
| P-25 | XMCD geometry and contrast stated | complies | G-03; Sec. II G (element specificity not discussed) |

## Effect on verdicts

No verdict changed.
