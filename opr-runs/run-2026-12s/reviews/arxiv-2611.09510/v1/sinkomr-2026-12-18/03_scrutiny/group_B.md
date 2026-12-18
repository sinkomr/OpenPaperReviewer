# Group B: Resistive transition, BKT physics and dimensionality

### B-01: SF fit of R(T), sample B18

**Claim (verbatim).** "The combined SF fit yields Tc = 76.19 K, with extracted scattering time τ = 2.83 × 10−15 s and phase-coherence time τφ = 2.06 × 10−9 s." (p. 3)

**Internal evidence.** Fig. 1d shows the red curve through the data over 78–100 K; the text says the fit window is 78–88 K. Eq. 6 has Tc, τ, τφ and three free amplitudes (AAL, AMT, ADOS) beyond the linear normal-state line; no amplitude and no uncertainty is printed anywhere (P-3). The stated τφ = 2.06 × 10⁻⁹ s lies above the "∼ 10⁻¹¹ to 10⁻⁹ s" range the parameter was said to be constrained to (p. 3). The same sample gives Tc0 = 79 K in Table S3. Eq. 4 as written has no dependence on T − Tc, so with a free amplitude it acts as a slowly varying term.

**Literature.** Phenomenological amplitudes replace the AL/MT/DOS prefactors; standard forms are in [37], not opened (C-022, record only). [34], cited for the τ and τφ ranges, fits τφ = 1–3 × 10⁻¹² s for Bi-2212 whiskers (C-006, Phase 7), below the quoted ∼ 10⁻¹¹–10⁻⁹ s; the τφ fitted here is 690–1900 times larger (different sample type).

**Alternatives.** A different Tc with different amplitudes fitting equally: six free parameters against a smooth sigmoid over 10 K. Nothing in the paper tests this.

**Standard practice.** Report parameters with uncertainties and the sensitivity of Tc to the window (P-3, P-11, P-26).

**Strongest reading.** An AL-like divergent term plus two log terms can be fitted to B18's R(T) over 78–88 K; the numbers are not constrained by the paper.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 1d, Table S3
- **Would settle it:** the fitted amplitudes with covariance and Tc for several fit windows.
- **Summary:** An SF-type form fits 78–88 K, but its parameters are unconstrained, unreported and one lies outside the stated bound.

### B-02: SF governs 78–100 K in B18

**Claim (verbatim).** "The good agreement between experiment and the SF fit indicates that transport in the range 78–100 K is governed primarily by SF." (p. 3)

**Internal evidence.** The fit window is 78–88 K (p. 3); Fig. 1d draws the curve to 100 K as an extrapolation. A sum of three free-amplitude terms against a smooth rounded transition does not identify a mechanism. What the figure does show model-independently: R(T) falls well below any extrapolation of the high-temperature line near 78 K; the linear line for B18 is not given, only for B08D (Fig. S3a).

**Literature.** SF-type excess conductivity above Tc is the textbook explanation for rounding of cuprate transitions; [34] (C-006, opened in Phase 7 through its arXiv version) reports it for Bi-2212 whiskers and microcrystals.

**Alternatives.** Pseudogap or other normal-state curvature of R(T), and inhomogeneity (a spread of local Tc) give similar rounding; neither is excluded.

**Standard practice.** Show excess conductivity against a stated normal-state baseline with ε = ln(T/Tc), and test the power-law in ε (P-27).

**Strongest reading.** R(T) of B18 shows excess conductivity above the transition, described by an SF-type expression between 78 and 88 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 1d
- **Would settle it:** excess conductivity versus ε against a baseline fitted at T ≫ Tc, with the fit window varied.
- **Summary:** Excess conductivity is present, but that SF dominate, and up to 100 K, rests on a six-parameter fit to 78–88 K.

### B-03: Amplitudes consistent with earlier work

**Check.** The amplitudes AAL, AMT, ADOS are not given in the text, the figure or the SI, so the comparison with [37], [27], [38] cannot be made from the paper (P-2, P-3).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Summary:** The amplitudes the claim says agree with earlier work are not reported.

### B-04: HN fit value TBKT = 66.85 K, sample B18

**Claim (verbatim).** "Applying this model over ≈ 68–78 K yields TBKT = 66.85 K." (pp. 3–4)

**Internal evidence.** Fig. 1d: the black HN curve is drawn over about 68–78 K; the arrow labelled TBKT points at T ≈ 71.7 ± 0.4 K (axis ticks 70 and 80 K, 300 dpi crop), 4.9 K above the quoted value. For the same sample the paper also gives 66.15 K (SI Sec. 2) and 67 K (Table S3, with Tc0 = 79 K). The fit window reaches 78 K, above Tc = 76.19 K from the paper's own SF fit, where the HN expression (valid between TBKT and Tc0) does not apply. A and b are not reported, so b cannot be checked against Tc0/TBKT (P-29). No uncertainty is given.

**Literature.** HN form in [39] (record only); [C-004] fits it with b reported.

**Alternatives.** Fit-window dependence: for B08D the fit over 55–65 K gives TBKT = 39.9 K against 33 K in Table S3.

**Standard practice.** Window-dependence and parameters should be shown (P-11, P-29).

**Strongest reading.** An HN-form curve fitted to B18 gives a temperature of order 66–67 K (the stated values), with an undetermined error.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; SI Sec. 2; Table S3
- **Would settle it:** HN parameters with uncertainties for several windows lying between TBKT and Tc0.
- **Summary:** The value is quoted as 66.85, 66.15 and 67 K, the figure marks ≈ 71.7 K, and the fit window exceeds Tc.

### B-05: "An excellent fit to the model implies" a vortex-antivortex origin

**Check.** The HN expression has three free parameters (A, b, TBKT); a good fit of such a form to a rounded resistive transition does not by itself show the mechanism. The paper's own reference [41] (opened, C-003) shows that nonlinear transport features can come from inhomogeneity, and [C-004] notes that fluctuation broadening of the transition mimics power laws. The fit window includes T above the paper's Tc (B-04). "Implies" is too strong; "consistent with" is supported (P-8, P-29).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, Eq. 7; C-003
- **Would settle it:** HN parameters with b consistent with Tc0/TBKT, plus a test against an inhomogeneous-transition model.
- **Summary:** A three-parameter fit that matches the data does not identify a vortex-unbinding mechanism.

### B-06: I–V power laws "consistent with" BKT

**Claim (verbatim).** "The transport measurements performed on the BSCCO thin films exhibit this characteristic power-law scaling in the I–V curves, consistent with the theoretical predictions of the BKT transition [Fig. 1(e)]." (p. 4)

**Internal evidence.** Fig. 1e shows V ∝ I^α with α rising smoothly from 1.02 at 80 K to 3.3 at 64.5 K (Fig. 1f). In the left panel the fit lines are drawn only at I ≈ 1–2.3 mA, where V reaches 0.1 V, i.e. V/I ≈ 43 Ω (about a fifth of the 222 Ω normal resistance), whereas R(T) from Fig. 1d at 68 K is below 1 Ω: this is a strongly nonlinear, dissipative regime at ≈ 0.2 mW. The excitation current of the R(T) data is not stated. α changes by factor 3 over ≈ 14 K without a jump.

**Literature.** [C-004] states that heating can mimic a power law in V(I); [C-003] shows inhomogeneity reproduces BKT-like I–V.

**Alternatives.** Joule heating, critical-current depairing and inhomogeneity all give V ∝ I^α with T-dependent α. The paper does not separate them (it notes Joule heating only for the α ≈ 1 branch).

**Standard practice.** Vary current windows, check pulsed or low-power measurements, fit at low I (P-5, P-28).

**Strongest reading.** I–V curves are power-law-like with a T-dependent exponent that passes through 3 near 66 K; this is a necessary, not a sufficient, BKT signature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e, 1f; C-003; C-004
- **Would settle it:** α(T) from low-current windows with heating excluded, and sample-size or current-density dependence.
- **Summary:** Power-law I–V with α(T) crossing 3 is seen, but over high-current windows and smoothly, so it does not discriminate from heating or inhomogeneity.

### B-07: Intersection with α = 3

**Check.** In Fig. 1f the dotted TBKTα line sits at 66.0 ± 0.3 K and α = 3 is crossed there, matching 66.06 K. The value depends on the current windows used for the exponents (B-06) and has no uncertainty (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The α = 3 crossing in Fig. 1f is at ≈ 66 K as stated.

### B-08: "further confirming" a BKT transition

**Claim (verbatim).** "This value is in close agreement with TBKT = 66.85 K obtained independently from the resistive transition measurements, further confirming the occurrence of a BKT transition in the BSCCO thin films." (p. 4)

**Internal evidence.** The two numbers agree within 1.2 %, but (a) each is a smooth-curve reading with no uncertainty; (b) α(T) rises smoothly over ≈ 14 K, with no jump, so the crossing of α = 3 marks nothing sharp: [C-003] states "the intersection of Js(T) with the universal 2T/π BKT line has no particular meaning" in the presence of a smeared jump; (c) the same sample's TBKT is 66.15 K (SI) and 67 K (Table S3) in other places, and Fig. 1d marks ≈ 71.7 K; (d) for B08D TBKT/Tc is 0.60 (39.9/66.5 K) and for B06C 0.95 (Table S3), widely different values for similar films; (e) the BKT jump criterion for a 35 nm film at 66.85 K corresponds to a Pearl length Λ = πħ²/(4μ0e²kBT) ≈ 0.29 mm (calculated; independent of thickness), while the Hall bar is millimetre-scale (Fig. 1a scale bar 2 mm; its dimensions are not stated), which [C-003] says matters ("the system is thin and dirty enough that the Pearl length exceeds the sample size"). The authors' strongest reply is the abstract (p. 1), which says only "signatures consistent with" BKT correlations (B-10, Supported); the objection is to the body sentence and to B-11, which rests on it, so the severity stays Major.

**Literature.** [C-003], [C-004]; the paper's own ref. [19] abstract notes that "inhomogeneity posed challenges for distinguishing BKT physics" in Bi2212 (record only).

**Alternatives.** Inhomogeneous transition with a Tc distribution; heating; finite-size broadening. Not excluded.

**Standard practice.** Report the width of the α(T) crossover, test finite-size scaling, show λ or superfluid stiffness (P-8, P-13, P-28).

**Strongest reading.** Two analyses of B18 give a characteristic temperature near 66–67 K; both are consistent with a BKT-type transition, neither confirms it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1d, 1f, Table S3, SI Sec. 2; C-003
- **Would settle it:** the jump of superfluid stiffness (penetration depth or a smaller device) or finite-size scaling of α(T).
- **Summary:** Two smooth-curve temperatures agree, which is consistent with BKT but does not confirm it against inhomogeneity.

### B-09: Origin of the 0.8 K discrepancy

**Check.** The explanation (current ramps inject vortices from the edges; R(T) nucleates them homogeneously) is asserted with no measurement. The 0.8 K difference is 1.2 % and is smaller than the spread in the paper's own values of TBKT for B18 (66.15–67 K, B-04), so there is nothing established to explain (P-3, P-8).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Summary:** An explanation of a discrepancy smaller than the unquantified fit uncertainty is asserted, not shown.

### B-10: Signatures consistent with BKT

**Claim (verbatim).** "Closer to the transition (TBKT), we observe signatures consistent with Berezinskii–Kosterlitz–Thouless (BKT) correlations" (Abstract)

**Internal evidence.** Observed: R(T) of B18 follows an HN-form near 68–78 K (Fig. 1d); α(T) in the I–V curves crosses 3 near 66 K (Fig. 1f); R(T) of B08D and B06C follow HN fits (Figs. S3c, S4a). All are the standard BKT signatures and are all observed as stated; the phrase is hedged ("consistent with").

**Literature.** [C-003] and [C-004] describe the same signatures as necessary but not sufficient.

**Alternatives.** See B-08. The hedge keeps this claim within what the data show.

**Standard practice.** At least two signatures are normally shown (R(T) and I–V): done for B18 only (P-13, P-20).

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1d–1f, S3c, S4a
- **Summary:** HN-form R(T) and an α(T) crossing 3 are seen, which is all "consistent with" asserts.

### B-11: Quasi-2D transport "as observed via the BKT transition"

**Claim (verbatim).** "Furthermore, the results demonstrate a quasi two-dimensional transport as observed via the BKT transition in our thin films." (p. 7)

**Internal evidence.** The case for 2D rests on (i) ℓφ ≈ 277 nm at 68 K ≫ 35 nm (p. 4; the value itself is inconsistent with the stated bounds, C-02, but even the 200 nm maximum that those bounds allow is ≫ 35 nm, so the paper's criterion, ℓφ larger than the thickness, is met at 68 K), (ii) τφ ≫ τ (p. 4), a condition met by any metal and not a dimensionality test, (iii) the BKT evidence (B-08, partial). In the window the paper calls WAL, ℓφ = 27.5 and 34.8 nm (Fig. 2f, 2g), at or below the film thickness (35 nm), which is not the 2D limit that Eq. 9 assumes. XRD shows non-c-axis (119) and (319) grains (Fig. 1b). BSCCO is layered, so 2D fluctuations of the CuO2 bilayers are physically plausible and long known (the paper's ref. [20], opened in Phase 7 as C-019: its ac conductivity of epitaxial films and crystals "reveals clear signatures for 2D-ordering"); what the data do not show is a 2D–3D crossover or the film-thickness dependence.

**Literature.** [C-019] (ref. [20], arXiv version); [C-003].

**Alternatives.** A 3D or anisotropic-3D fluctuation regime in a 35–100 nm film; a granular film with 2D-like I–V from weak links.

**Standard practice.** Compare ξ(T) with thickness; show a thickness series (only one thickness per property is analysed) (P-8, P-25).

**Strongest reading.** Near Tc the films behave as 2D fluctuation conductors in the AL/MT fits, and R(T) and I–V are BKT-consistent; the claim that BKT demonstrates quasi-2D transport is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-08
- **Basis:** paper: p. 4; Fig. 1b; Fig. 2c–g
- **Would settle it:** a thickness series of ℓφ, TBKT and fluctuation scaling, or ξ(T) against thickness.
- **Summary:** 2D behaviour near Tc is plausible, but the dimensionality argument is weak and BKT is not shown to be demonstrated.

### B-12: 2D theories appropriate for MC

**Check.** Valid near Tc where ℓφ(68 K) ≈ 277 nm > 35 nm. In the 82–90 K window the paper's own ℓφ is 27.5–34.8 nm, comparable to the thickness, so 2D HLN applicability is not shown there; the argument "τφ ≫ τ" is automatic. The conclusion that 2D forms apply holds for the SF fits near Tc and is open for the WAL fits (P-25).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 2f, 2g
- **Would settle it:** MC at several thicknesses, or a 3D HLN comparison.
- **Summary:** 2D forms are justified near Tc, not where the WAL fits have ℓφ ≈ thickness.

### B-13: Zero resistance up to Hc1

**Check.** Hc1 is not measured. In a thin film in perpendicular field the resistance sets in at the depinning or irreversibility field, not at Hc1; Fig. 2a shows R rising from ≈ 0 smoothly with |B| for T ≈ 25–50 K with no distinct onset. A statement of cosmetic scale for the main conclusions (P-8, P-14).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** Hc1 is asserted as the onset field of resistance without a measurement.

## Group B summary

- Verdicts: 2 Supported, 7 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04 (for B-08, B-10), B-08 (for B-11)
- Registry changes made in this phase: none
