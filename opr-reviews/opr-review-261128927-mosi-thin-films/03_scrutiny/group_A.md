# Group A: Deposition, composition, thickness and measurement methods

Re-read before writing: Sec. II.A–II.D (pp. 1–2), Eq. (1), Fig. 3, Sec. IV.

### A-01: Composition range x = 0.14–0.5

**Claim (verbatim).** "Film stoichiometry was controlled by independently adjusting the deposition rates applied to each target … The Si fraction x in the resulting films was varied in the range x = 0.14–0.5." (Sec. II.A; Abs-2; Sec. IV)

**Internal evidence.** The composition is computed from QCM-calibrated linear rates through Eq. (1); no measurement of composition on any film is reported (no EDX, WDS, RBS, XPS or EELS). Recomputing Eq. (1) with bulk densities and molar masses (Mo 10.28 g/cm³, 95.95 g/mol; Si 2.33 g/cm³, 28.09 g/mol) gives n_Mo/n_Si ≈ 1.29·(r_Mo/r_Si); the stated rate windows (Mo 1–4.5 Å/s, Si 0.8–1.3 Å/s) give x ≈ 0.12–0.50, consistent with the stated range. No uncertainty on x is given, although D-03 invokes "the combined uncertainty of the nominal composition". The text itself calls x "nominal" (Sec. III.C) and asks for "a dedicated thickness series at independently verified composition" (Sec. III.D). Values used for one film differ between places (x = 0.16 in Table I, "x ≈ 0.17" in the text).

**Literature.** Banerjee et al. measured the composition of comparable co-sputtered MoSi films by EELS [C-001]; the use of bulk densities for sputtered amorphous films, and of a QCM tooling factor per material, is the usual source of error in rate-derived compositions.

**Alternatives.** Differences between the actual and bulk densities of the sputtered Mo and Si, rate drift during a run, resputtering and the different sticking/angular distributions of the two targets would all shift the real composition from the nominal one. Nothing in the paper measures this.

**Standard practice.** T-THIN-FILM-GROWTH item 4 and T-COMPOSITION-ANALYSIS item 1 (P-23) ask for the composition measured on the reported films; this paper, whose subject is tuning by stoichiometry, needs it. Uncertainties on x (P-3) and the QCM calibration (P-5) are missing.

**Strongest reading.** The nominal composition, computed from calibrated rates, spans x ≈ 0.14–0.5; the actual composition of the films is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II.A, Eq. (1); Sec. III.C ("nominal composition"); C-001
- **Would settle it:** A direct composition measurement (RBS, WDS or EDX on thick calibration films; EELS on thin ones) for several films spanning the range, compared with the nominal x.

### A-02: Composition formula, Eq. (1)

**Check.** Eq. (1) is the standard conversion from linear rates to an atomic ratio, and recomputation reproduces the stated range (see A-01). The text defines symbols "rMo and rSi" that do not appear in the equation (which uses d and n), and lower-case "mo/si" subscripts; a Cosmetic notation error that changes nothing. The cited basis, Erbe et al. [C-008], was reached only as an abstract, which does not mention the formula; the formula needs no outside support.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: XRR confirms the QCM thicknesses

**Claim (verbatim).** "The QCM-derived thicknesses were confirmed within the experimental uncertainty." (Sec. II.B; Abs-2; Sec. IV)

**Internal evidence.** XRR is shown for two thick films only (41 nm Mo0.65Si0.35, 72 nm Mo; Fig. 3). No fitted curve, no fitted thickness, density or roughness, no residuals and no value of "the experimental uncertainty" are given, although Sec. II.B says XRR was used "to determine film density and surface roughness". Reading the fringe period of the Mo0.65Si0.35 curve (≈0.096° between minima from 0.5° to 1.5°): if the abscissa is θ, as the position of the critical edge (≈0.4°) suggests, Δθ ≈ λ/2d gives d ≈ 46 nm for Cu Kα, near the stated 41 nm; if it is 2θ as labelled, d ≈ 92 nm. The wavelength is not stated. Nothing is shown for the 1–6 nm films on which the thickness dependence (C-07, C-09) and the substrate comparison (Group E) rest. Table II has R□(1.92 nm) < R□(2.4 nm) on all three substrates, a non-monotonic step that a thickness-calibration error would produce.

**Literature.** For thicknesses from reflectivity, the data should be shown with the fit and layer model (T-THIN-FILM-GROWTH item 2); no source needed beyond the card.

**Alternatives.** For ultrathin films, the QCM-to-film thickness relation can differ from that for thick films (nucleation delay, substrate-dependent sticking, the in-situ Si cap partially oxidising or intermixing). Nothing shown tests the thin regime.

**Standard practice.** P-22, P-35: thickness measured on the reported films with fit and values; P-4: thickness uncertainty propagated into ρ. Neither is done. A table of QCM vs XRR thickness is the minimum the claim needs.

**Strongest reading.** XRR of one 41 nm alloy film and one 72 nm Mo film shows clear Kiessig fringes whose period is consistent with ≈45 nm for the alloy film if the axis is θ; the QCM thickness of the ultrathin films is not verified.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II.B, Fig. 3, Table II (1.92 vs 2.4 nm rows)
- **Would settle it:** A table of QCM-nominal versus XRR-fitted thickness (with fits shown) for ultrathin films, e.g. 2, 3, 5 and 10 nm, on each substrate.

### A-04: Sample set "21 … films … d = 2–6.1 nm"

**Claim (verbatim).** "we characterised the normal-state resistance of 21 ultrathin amorphous Mo1−x Six films deposited by DC magnetron co-sputtering with x = 0.14– 0.5 and d = 2–6.1 nm." (Sec. IV)

**Internal evidence.** The paper's own data include films outside 2–6.1 nm whose resistance is characterised and used in the conclusions: Fig. 4 has x ≈ 0.2 films at ≈7.5, 42, 42 and 61 nm and x ≈ 0.5 films at ≈1.5, 30 and 42 nm; Table II has 1.0, 1.54, 1.92 and 30 nm films; Sec. II.B gives the primary series as "2 to 50 nm". The conclusion's own resistivity floor (125 µΩ·cm) comes from thick films (Fig. 4: 21 Ω/□ × 61 nm ≈ 128 µΩ·cm). Counting the plotted points (8 in Fig. 1, ≈16 in Fig. 4, 21 entries in Table II, partly overlapping) does not give a clear 21.

**Literature.** Not applicable.

**Alternatives.** "21 films" may refer to a subset not identified anywhere; the paper does not say which.

**Standard practice.** C-STATISTICS-1 and T-REPRODUCIBILITY item 1 (P-16, P-30): state how many films were made and which enter each result.

**Strongest reading.** Some subset of about 21 films lies in 2–6.1 nm; the description does not match the data set the conclusions use.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV; Sec. II.B; Fig. 4; Table II
- **Would settle it:** A sample table listing every film (nominal x, d, substrate, run, R□, and which figure/table it appears in).

### A-05: Geometric correction factors 3.11–4.31

**Claim (verbatim).** "The correction factor for finite sample geometry was applied according to the van der Pauw formalism, with values in the range 3.11–4.31 depending on sample dimensions." (Sec. II.D)

**Internal evidence.** The values lie below the infinite-sheet collinear four-probe factor π/ln 2 ≈ 4.53, as finite-size reductions should, so they are physically possible. But the method is named both as a (collinear) four-point probe (Ref. 18, Topsoe) and as "the van der Pauw formalism", which is a different contact geometry; probe spacing, sample size and contact positions are not given, so the factor cannot be recomputed. A 30% range in the factor across samples is a large correction that enters every R□ directly.

**Literature.** Ref. 18 has no venue or identifier and could not be checked.

**Alternatives.** Probe positions relative to the edge, and the conducting in-situ Si cap (thickness unstated) or a partly conducting substrate, would alter the effective factor.

**Standard practice.** T-TRANSPORT item 2 (P-19): formula, factor and dimensions stated together. Missing.

**Strongest reading.** Correction factors in a physically possible range were applied; their correctness for each sample cannot be checked.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.D
- **Would settle it:** The probe geometry and sample dimensions for each sample, with the formula used to compute the factor.

### A-06: δTc used as a homogeneity measure

**Check.** No transition width, no resistive transition curve and no homogeneity result appears anywhere in the paper; Table I gives Tc only. The statement describes an analysis whose output is not reported (P-28, P-11). Would settle it: R(T) curves and δTc (with criterion) for the Table I films.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II.D; Table I

### A-07: Sample-inclusion criterion

**Check.** "Well-defined composition and thickness" is not defined, the number of films deposited and excluded is not given, and the only reference (Ref. 20, conference proceedings) has no identifier and was not available. Selection of which films to report can shape trends such as Fig. 1 (C-STATISTICS-3; P-16). Would settle it: the criterion stated explicitly and the list of excluded films with reasons.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II.D

## Group A summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01 (C-05, D-02, F-06), A-03 (C-02, C-07, C-09, C-11, F-06)
- Registry changes made in this phase: none
