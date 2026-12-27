# Group C: Model construction and inputs

### C-01: "Previously reported parameters except B and C"

**Claim (verbatim).** "In Eq. (4), we use previously reported parameters [19, 23, 44–58] except for the recombination coefficients B and C." (Sec. III C, p.6)

**Internal evidence.** The paper's own text and SM contradict the sentence for parameters of Eq. (4): C_e "although not explicitly measured or reported, was approximated" (SM p.2); the mobility slope a = 0.5 cm² V⁻¹ s⁻¹ K⁻¹ has no source (SM p.2); C_p = 10% of C_l is chosen within a quoted 5–17% range (SM p.2); A = 1×10⁵ s⁻¹ "was set" (p.6, two sentences after the one judged). Outside Eq. (4) the spectral-model amplitudes are fitted or prescribed, and the paper says so where it introduces them: C_BF is "determined … from fitting" (p.8; SM p.3); dE_g/dT is adjusted to late-time spectra (p.8); C_S = −0.4(1 − ΔT_p,norm) (SM p.3); N scaling and dE_g/dT are floated in Figs. S4, S7. The cited G_ep is a simulation result for another material form (ref. [47], C-003). (Phase 7 narrowed the list: Phase 3 had counted the spectral amplitudes as Eq. (4) parameters.)

**Literature.** The abstract of ref. [47] gives 1.44×10¹⁷ W m⁻³ K⁻¹ as the bulk counterpart value in a simulation of polycrystalline silicon with 6.9×10²¹ cm⁻³ carriers [C-003]; ref. [19] reports Si–H stretching-mode lifetimes (C-004). Neither is a measurement for a-Si:H free-carrier energy relaxation.

**Alternatives.** The sentence may mean "parameters taken from the literature wherever one exists". The SM shows several that do not exist.

**Standard practice.** Inputs chosen or fitted should be listed with the data constraining them and propagated into the quoted uncertainties (P-4, P-22).

**Strongest reading.** Most material constants (density, specific heat, thermal conductivity, m*, τ_D) are taken from literature; the energy-coupling inputs (C_e, G_ep, C_p, a, A) and the amplitudes C_BF, dE_g/dT, C_S are assumed or fitted.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM II.A–C, SM p.2–3; paper: p.6, 8; C-003
- **Would settle it:** A table of every input with its source, its role (fixed, fitted, assumed) and the uncertainty carried into B, C, dE_g/dT and D(t).
- **Summary:** The SM and p.6 show C_e, a, C_p and A are assumed, and C_BF, C_S, dE_g/dT fitted or prescribed, not previously reported.
- **Severity note (Phase 7):** lowered from Major. The paper itself states each of these in the SM (II.A "although not explicitly measured or reported, was approximated"; III.A) and on p.6 ("was set to"), so after rewording the sentence every conclusion stands as written; the failure to propagate these inputs into the ± of B and C is carried by D-01.

### C-02: B and C from a fluence series

**Claim (verbatim).** "we determine B and C using a set of transient optical measurements over which the fluence is varied from 12.5 to 50 µJ · cm−2." (Sec. III C, p.6)

**Internal evidence.** Only two data sets are shown: 233 nm at 50 μJ cm⁻² (Figs. 3, 5, S2–S4) and 355 nm at 21 μJ cm⁻² (Figs. S5–S7). Neither the 12.5 μJ cm⁻² measurement nor any intermediate fluence appears in the paper or the SM; the fit procedure (objective, bounds, joint or separate fits) is not described. The next sentence says uncertainties come from "both films", which suggests the two shown data sets.

**Literature.** Esser et al. varied the pump power "by several orders of magnitude" to identify the order of recombination (C-001); a factor-of-4 fluence range is a much weaker lever arm.

**Alternatives.** With one fluence per film, B and C are separated only through the depth profile within each film and the difference between films; first-order loss, C_S and the N scale (D-01) are degenerate with them.

**Standard practice.** Show the fluence dependence that constrains the orders (P-10, P-24) and the global fit.

**Strongest reading.** B and C were adjusted to reproduce the shown data sets; a fluence series may exist but is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.4, 6; SM Figs. S2–S7; C-001
- **Would settle it:** The fluence-dependent transients (12.5–50 μJ cm⁻², both films) with the global fit and its residuals.
- **Summary:** The fluence series said to fix B and C is not shown; only one fluence per film appears.

### C-03: One-dimensional treatment

**Check.** Pump FWHM 767 μm, probe FWHM 63 μm: at the probe edge (r = 31.5 μm) the pump intensity is exp(−4 ln2 (31.5/767)²) = 0.995, so the excitation is uniform over the probe (recomputed). L_D in Fig. 6b is ≤ 85 nm and the 2 ns thermal diffusion length is ≈ 80 nm (√(4αt), α = 1.6/1.87×10⁶ = 8.6×10⁻⁷ m² s⁻¹), both far below 31 μm. Hack et al. report ≈ 210 nm minority-carrier diffusion lengths in thick a-Si:H films (C-013 abstract), also far below the spot size.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The pump is uniform to 0.5% over the probe and all diffusion lengths are ≪ the spot, so 1-D is adequate.

### C-04: First-order rate fixed at 10⁵ s⁻¹

**Claim (verbatim).** "The first-order recombination coefficient, while negligible at the injected carrier densities presented here, was set to 1 × 105 s−1 , corresponding to a trapped carrier lifetime of 10 µs." (Sec. III C, p.6)

**Internal evidence.** The value is asserted with no source or fit. By construction it is negligible: BN = 1.3×10⁸ s⁻¹ already at N = 10¹⁷ cm⁻³ (recomputed). Trapped carriers stay in N, and localization is carried by C_S (SM III.A), so no fast trapping loss exists in the model.

**Literature.** Esser et al. find that below 5×10¹⁸ cm⁻³ "the reflectivity transients display the dynamics expected from a trapping mechanism" (C-001 abstract), i.e. first-order-like picosecond dynamics in a-Si:H in the density range used here. Photoinduced absorption by trapped carriers is a separate optical response in a-Si:H (C-015 abstract).

**Alternatives.** A fluence-independent first-order loss at 10⁹–10¹⁰ s⁻¹ would be comparable to BN at N ≲ 10¹⁸ cm⁻³ and would be absorbed into B if A = 10⁵ is imposed; a change in probe cross-section on trapping is absorbed by C_S. Nothing shown separates them.

**Standard practice.** Test for a fluence-independent decay component with normalized kinetics at several fluences (P-6, P-24).

**Strongest reading.** If trapped carriers keep contributing to ΔAbs and the 10 μs lifetime is right, the model needs no first-order loss. Neither is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.6, Table II, SM III.A; C-001
- **Would settle it:** Fits of the fluence series with A free, reporting its best value and its correlation with B.
- **Summary:** A = 10⁵ s⁻¹ is assumed without source while the literature reports ps trapping at these densities.

### C-05: Electron–phonon coupling and C_e

**Claim (verbatim).** "The hot carrier thermalization was captured through the electron-optical phonon coupling term Gep (Te − Tp ), with the hot electron lifetime τep = Ce /Gep ≈ 0.3 ps [2] correlated to the electron-phonon coupling factor of 1.44 · 1017 W m−3 K−1 [3]." (SM II.A, SM p.2)

**Internal evidence.** C_e = τ_ep G_ep = 0.3×10⁻¹² s × 1.44×10¹⁷ = 4.3×10⁴ J m⁻³ K⁻¹, as stated. The heat capacity of a carrier gas at the injected density is 3k_BN (electrons and holes, 3/2 k_B each): at N = 7.8×10¹⁸ cm⁻³ this is 3 × 1.381×10⁻²³ × 7.8×10²⁴ = 3.2×10² J m⁻³ K⁻¹, at the mean density 3.3×10¹⁸ it is 1.4×10², so the value used is ≈ 130–300 times larger. With it the excess energy ΔE/E_s × absorbed energy density = 0.277 × 2.96×10⁶ J m⁻³ gives ΔT_e ≈ 20 K at the surface before energy transfer to T_p, the same order as the 12–15 K of Figs. 4b and 6a, while the excess energy of 0.67 eV per pair (0.33 eV per carrier) corresponds to a carrier-gas temperature of order 2.6×10³ K (3k_BT = 0.67 eV). T_e is therefore an energy bookkeeping variable, not an electron temperature.

**Literature.** The 1.44×10¹⁷ value is the abstract's "bulk counterpart" value in a simulation of polycrystalline silicon with 6.9×10²¹ cm⁻³ carriers (the concentration of the bulk case is not stated in the abstract); the source says the coupling constant increases with carrier concentration (C-003). White et al. measured a 0.2 ps cooling time (C-009), not 0.3 ps.

**Alternatives.** Values in a different regime are used for G_ep, so τ_ep is imposed while C_e follows from it.

**Standard practice.** An energy equation should use a heat capacity consistent with the carrier density (P-26).

**Strongest reading.** The electron–phonon exchange is parametrized by an effective time τ_ep ≈ 0.2–0.3 ps, supported by C-009; the K-valued T_e that results is only an effective variable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM II.A p.2, Fig. 4b, 6a; C-003; C-009
- **Would settle it:** Use of C_e = 3k_BN (or a justified value) and a G_ep scaled with N, and a statement of what quantity the plotted T_e represents.
- **Summary:** τ_ep is supported, but C_e is 130–300× a carrier gas and G_ep is a simulation value for another material form, so T_e is an effective variable.
- **Severity note (Phase 7):** lowered from Major. The paper calls T_e "an effective electron temperature" (p.6) and says C_e "was approximated" (SM p.2); T_e enters the results only through μ(T_e) and hence D(t), and the 100 ps profile does not depend on the shape of D(t) (constant D gives 1.66 against 1.64, F-02), so B, C and every headline conclusion stand as written.

### C-06: Optical-phonon lifetime of 10 ps

**Check.** τ_pl = C_p/G_pl = 1.87×10⁵ / 1.87×10¹⁶ = 10 ps, as stated (recomputed). SM refs. [4, 5] are the first-principles study of a-Si:H/D (paper [19]) and a theory of phonon decay in Si nanocrystals (paper [46]). The abstract of [4] reports average lifetimes of "localized HSMs" (Si–H stretching modes) of about 51–92 ps at 25–200 K (C-004); no ≈ 10 ps figure for optical-to-acoustic decay appears there. The abstract of [5], opened in Phase 7, gives "The decay rate of the optical phonon into two phonons of smaller energy is found to be in the 1--10 ps range" for silicon nanocrystals (C-016). So the value 10 ps is at the upper end of a theoretical range for a different system, and the only a-Si:H source gives a different quantity. Full texts of [4, 5] (journal versions) not read.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** The passages of refs [4, 5] that give the 10 ps value for the relevant modes of a-Si:H at room temperature.
- **Summary:** 10 ps is the upper end of a theoretical 1–10 ps range for Si nanocrystals; the a-Si:H source gives 51–92 ps for Si–H stretch modes.
- **Change (Phase 7):** was Cannot Evaluate (Low) because [5] had not been opened; the abstract of [5] allows a narrower verdict.

### C-07: Mobility values

**Check.** Silver et al.: electron drift mobility "approximately 1 cm²/V s" (single injection) and ≈ 15 under double injection (C-008 abstract); Le Comber & Spear: extended-state mobility "about 10 cm² sec⁻¹ V⁻¹" (C-014 abstract). These support μ_e > 5 and μ_d ≈ 1. The lower end of "0.1–1" and ref. [12] were not confirmed. All values are for electrons; hole mobility is not discussed (see F-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Electron mobilities of ≈ 1 and ≈ 10 cm² V⁻¹ s⁻¹ are confirmed by the abstracts.

### C-08: Time-dependent D linked to cooling

**Claim (verbatim).** "The dynamics of charge-carrier cooling, as shown in Fig. 4(b), are directly linked to the decrease in carrier mobility (Fig. 1(b))… Hence, we observe a time-dependent diffusion coefficient (D), directly linked to the carrier mobility." (Sec. III C, p.6)

**Internal evidence.** D(t) is not measured: it is the Einstein relation D = μk_BT/e (SM S3) with μ = μ_d + a(T_e − T_l) bounded between 1 and 7.3 cm² V⁻¹ s⁻¹ (SM II.C). Fig. 6b is consistent with that: μ = 1 gives 0.0254 cm² s⁻¹ = 2.5 nm² ps⁻¹ (the late-time floor), μ = 7.3 gives 18.5 (peak ≈ 17.5). The slope a is unsourced and T_e is set by C_e (C-05); μ reaches its ceiling at ΔT_e = 12.6 K. So the "link" is an assumption.

**Literature.** Esser et al. (ref. [31]) analyse hopping/Drude responses at ~100 fs (abstract); no reference reports a cooling-driven D(t).

**Alternatives.** A constant D = 0.0254 cm² s⁻¹ gives the same 100 ps profile contrast as D(t) in my reproduction (1.66 against 1.64, see F-02), so the profile evolution cannot confirm the cooling-linked shape.

**Standard practice.** An assumed constitutive law should be labelled so and tested against the data (P-8, P-30).

**Strongest reading.** The model contains a mobility that decays with the excess energy, which gives the D(t) of Fig. 6b; this is a model output.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM II.C p.2, S3 p.4; Fig. 6b
- **Would settle it:** Fits with constant D and with D(t), and an independent measurement of D (e.g. spatially resolved imaging).
- **Summary:** D(t) is produced by an assumed linear mobility law; "we observe" overstates a model input.
- **Severity note (Phase 7):** lowered from Major. On p.8 the paper says "We define the carrier diffusion coefficient D(t) using the Einstein relation [44], noting that it evolves with time since the mobility varies with the electronic temperature T_e", i.e. it presents D(t) as a model construct, and the Conclusions do not list D(t) as a result. The only change needed is "observe" → "model"; the dependence of the diffusion headline on the size of D is carried by F-02.

### C-09: Smith parameter after 5 ps

**Claim (verbatim).** "We find that after a delay time of approximately 5 ps the data can be fit with a constant Smith parameter (CS ∼ −0.4), consistent with carrier relaxation into the tail states (Fig. 1(b))." (Sec. III D, p.7)

**Internal evidence.** The SM prescribes C_S = −0.4(1 − ΔT_p,norm), with ΔT_p,norm = (T_p − T_l)/max(T_p − T_l) (SM p.3). In Fig. 6a ΔT_p ≈ 3.3 K at ≈ 5 ps with ΔT_l ≈ 0.1 K, so ΔT_p,norm ≈ 0.97 and C_S(5 ps) ≈ −0.01; C_S reaches −0.4 only when T_p ≈ T_l, near 100 ps. This disagrees with "constant after ≈ 5 ps". It is also a prescribed function, not a fitted value. Re-read in Phase 7 (pixel extraction of Fig. 6a at 600 dpi; ± 0.1 K; depth not stated, and the normalization may be per depth): ΔT_p ≈ 3.2 K and ΔT_l ≈ 0 at 5 ps, so ΔT_p,norm ≈ 1.0 and C_S ≈ 0.0; ΔT_p ≈ 2.9, ΔT_l ≈ 0.2 at 10 ps, C_S ≈ −0.06; 2.1 and 0.4 at 20 ps, C_S ≈ −0.18; 1.6 and 0.5 at 30 ps, C_S ≈ −0.26; 1.1 and 0.7 at 50 ps, C_S ≈ −0.34; ≈ −0.4 only from ≈ 100 ps, when T_p and T_l merge. The paper also says on p.8 that its model "evolv[es] the Smith parameter (C_S) to account for the effect of carrier localization", so the two descriptions are both in the paper.

**Literature.** C-007: c lies between −1 and 0, and the Drude–Smith form can arise from diffusion-limited confinement, not necessarily backscattering or relaxation into tail states. Tanguy et al. report that intraband absorption decreases strongly with localization (C-010).

**Alternatives.** The main text may describe a different fit than the SM prescription; either way the phrase "we find" and "consistent with relaxation into tail states" describe an assumed time course.

**Standard practice.** A time-dependent parameter should be fitted per delay with its uncertainty (P-21, P-28).

**Strongest reading.** The model includes a localization-dependent decrease of the free-carrier response towards C_S = −0.4 at late times.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.7; SM III.A p.3; Fig. 6a; C-007
- **Would settle it:** Per-delay fits with C_S free, or a statement of which prescription produced Figs. 5, S2–S7.
- **Summary:** Main text says C_S ≈ −0.4 constant after 5 ps; the SM prescription gives ≈ 0 at 5 ps, −0.4 only near 100 ps.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05 (C-08, F-03), C-08 (F-02, F-04), C-09 (E-01, E-02, D-08, F-07), C-02, C-04 (D-01)
- Registry changes made in this phase: none
