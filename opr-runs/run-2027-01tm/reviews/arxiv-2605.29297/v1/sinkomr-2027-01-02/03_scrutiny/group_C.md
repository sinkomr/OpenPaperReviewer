# Group C: Decomposition of the anomalous Hall effect

Notation: y = ρAyx/(Mρxx), the ordinate of Fig. 4d; values read from Fig. 4d,e,f are listed in the extraction.

### C-01: Separating intrinsic and skew terms by a straight-line fit

**Claim (verbatim).** "…the intrinsic and extrinsic contributions can be separated by linearly fitting ρAyx/(Mρxx) against ρxx." (p. 5)

**Internal evidence.** With a(M) = αM and b(M) = βM, Eq. 2 gives y = α + βρxx. A constant slope requires b/M to be constant, which is then reported as a result (C-05). The only variable is temperature, which changes ρxx by 24 % and M by a factor 2.7 together. The data span ρxx = 89–110 µΩ·cm and the intercept is an extrapolation to zero.

**Literature.** Zeng et al., who use this plot, state that the terms cannot be uniquely separated from temperature-dependent data on one sample and rest the method on an assumption about a(M) (C-002). Tian et al. show that skew scattering follows the residual resistivity ρxx0, not ρxx(T) (C-001); here ρxx0 ≈ 89 µΩ·cm is most of ρxx.

**Alternatives.** Other forms fit the same data: see C-02.

**Standard practice.** Vary ρxx0 independently (thickness or disorder series) and fit with ρxx0 and ρxx separately (P-16, P-17).

**Strongest reading.** A fit of this form is a model-dependent parameterization, not a measurement of the two terms.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 2, Fig. 4d; C-001; C-002
- **Would settle it:** a set of crystals with different residual resistivity.
- **Summary:** The separation rests on unverified assumptions that a single temperature sweep cannot test.

### C-02: Two distinct linear branches

**Claim (verbatim).** "…the plot of ρAyx/(Mρxx) versus ρxx exhibits two distinct linear dependencies with different slopes, separated at approximately 100 K." (p. 5)

**Internal evidence.** Refitting the read points (calculation; ±0.3 µΩ·cm, ±0.006 T⁻¹): slopes 0.0277 (10–100 K) and 0.0387 T⁻¹/(µΩ·cm) (120–220 K), as drawn. One quadratic through all twelve points (three parameters against four) leaves an rms residual of 0.0055 T⁻¹, comparable with the two lines (about 0.006 combined). So the slope does increase with ρxx, but the points do not require a break.

**Alternatives.** A continuously varying coefficient; a smooth residual-resistivity form. A single line of the Tian form fits worse than two (C-001 form, calculation), so that form alone does not remove the curvature.

**Standard practice.** Show residuals and compare the break model with a smooth one (P-8, P-15).

**Strongest reading.** The slope of y(ρxx) rises with temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Fig. 4d
- **Would settle it:** denser temperature points between 80 and 140 K, with uncertainties.
- **Summary:** The curve bends, but a smooth curve describes it as well as two lines.

### C-03: Intrinsic AHC of 580 Ω⁻¹cm⁻¹

**Claim (verbatim).** "At 10 K the AHC is about 580 Ω−1· cm−1 and decreases with increasing temperature…" (p. 5)

**Internal evidence.** The number is slope × M from C-01 (reproduced). The measured total is σ = ρyx/ρxx² = 1.92×10⁻⁶ / (8.9×10⁻⁵)² ≈ 242 Ω⁻¹cm⁻¹. In context (p. 5, Fig. 4e) the 580 is the model's intrinsic part, not the measured AHC; it is larger than the whole measured effect and of opposite sign to it (y < 0, slope > 0). The value also does not decrease monotonically (C-04).

**Alternatives.** A Tian-type form fitted to each temperature range separately gives about 190 and 360 Ω⁻¹cm⁻¹, both at the 10 K magnetization (calculation). One Tian-type fit to all points gives about 270 but fits poorly (rms 0.029 against 0.006 T⁻¹ for the two lines).

**Standard practice.** Quote the measured σ alongside, with model uncertainty (P-3).

**Strongest reading.** Under this particular model the intrinsic term is 580; another form of the fit gives values roughly 1.6 to 3 times smaller.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Fig. 4d,e; p. 5; C-001
- **Would settle it:** as for C-01.
- **Summary:** This intrinsic value depends on the fit model; it is more than twice the measured total.

### C-04: Abrupt change near 100 K

**Claim (verbatim).** "…before undergoing an abrupt change near 100 K." (p. 5)

**Internal evidence.** Fig. 4e jumps from 527 (100 K) to 705 Ω⁻¹cm⁻¹ (120 K). The measured total, recomputed from Fig. 4d,e as σint·y/(slope·ρxx), is 245, 239, 221, 196, 169, 144, 119, 96, 76, 57, 39, 24 Ω⁻¹cm⁻¹ from 10 to 220 K: smooth, with steps of 25 ± 3 per 20 K around 100 K. It agrees with direct values from Fig. 4b (242 at 10 K) and the Fig. 4c inset (about 140 at 100 K, 74 at 160 K). The implied skew term jumps from about −670 to −820, cancelling the jump in the intrinsic term. The jump is the change of fitted slope, placed where the data were split.

**Alternatives.** The decomposition itself (above). M(T), ρxx(T) and dρ/dT show nothing at 100 K (Figs. 3a, 4a).

**Standard practice.** A discontinuity needs to appear in a measured quantity, or survive other fit models and split points (P-8, P-10).

**Strongest reading.** The fitted coefficient differs between low and high temperature; no abrupt change is observed.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-01, C-02
- **Basis:** paper: Fig. 4b–e; Fig. 3a
- **Would settle it:** a jump or kink in the measured σxy(T) with fine temperature steps, or one that survives an independent separation of the terms.
- **Summary:** The measured Hall conductivity is smooth through 100 K; the jump arises in the two-line fit.

### C-05: Piecewise-linear σint(M)

**Claim (verbatim).** "…the intrinsic anomalous Hall conductivity exhibits a piecewise-linear dependence on magnetization, with an abrupt slope change near 100 K…" (Abstract)

**Internal evidence.** In Fig. 4f, σint/M is 433–437 for every point from 10 to 100 K and 609–613 from 120 to 220 K (calculation from read values): both branches are straight lines through the origin to within reading error. That is what σint = (fitted slope) × M gives. Even a point-by-point subtraction would inherit it, because the fit residuals are below 1 % of the subtracted term. Fig. 4f therefore restates Fig. 4d and is not a separate test of the M dependence.

**Literature.** In Zeng et al. the proportionality b ∝ M is likewise read from a straight y(ρxx), over one line and a wide range, and they assume only the form of a(M) (C-002). Wang et al. add first-principles σ at several moments for Co3Sn2S2 (C-004); no such calculation is made here.

**Alternatives.** Any M dependence can be moved between the skew and intrinsic terms when both are inferred from one sweep.

**Standard practice.** An independently determined intrinsic term, then plotted against M (P-8).

**Strongest reading.** The data can be parameterized with b ∝ M on two temperature ranges.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-01, C-02
- **Basis:** paper: Eq. 2, Fig. 4d,f
- **Would settle it:** intrinsic AHC obtained without assuming its M dependence, or calculated against M.
- **Summary:** The linearity in M is built into the way the intrinsic term was extracted.

### C-06: Consistency with Karplus–Luttinger

**Claim (verbatim).** "…consistent with the Karplus–Luttinger mechanism." (Abstract)

**Internal evidence.** The support is C-05 and the quadratic term assumed in Eq. 2.

**Literature.** Zeng et al. note that the intrinsic mechanism often gives strongly nonlinear dependence on M and explain linearity in their material by spin fluctuations (C-002). A linear σ(M) is not by itself a signature of Karplus–Luttinger theory. The original 1954 paper [41] was not opened.

**Alternatives.** Skew scattering proportional to M, which the paper's own fit makes the larger term.

**Standard practice.** Compare with a calculated intrinsic conductivity (P-6, P-23).

**Strongest reading.** The fit contains a term of the intrinsic form; the data do not discriminate.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Fig. 4; C-002
- **Would settle it:** calculated σxy(M) matching an independently separated intrinsic term.
- **Summary:** Consistency rests on a linearity that the analysis imposed.

### C-07: AHE dominated by the intrinsic mechanism

**Claim (verbatim).** "…the AHE and ANE are suggested to be dominated by the intrinsic mechanism." (Abstract; AHE part)

**Internal evidence.** The paper's own decomposition gives, at 10 K, total ≈ 242, intrinsic 580 (opposite sign to the total in Fig. 4d) and therefore skew ≈ 820 Ω⁻¹cm⁻¹ in magnitude. From 10 to 220 K the skew term exceeds the intrinsic one at every temperature (about 820 vs 580 at 10 K; 320 vs 300 at 220 K). The measured AHE has the sign of the skew term. Even if the sign in Fig. 4e is a convention, a term of opposite sign and larger size is then required. "Subtracting the skew-scattering contribution" leaves more than was measured.

**Literature.** σxx ≈ 10⁴ Ω⁻¹cm⁻¹ is not the clean limit where skew scattering is expected to lead (C-003); a skew term of 820 would be a skew angle near 0.07, whereas the skewness factor is expected to be small (C-005). That points to the decomposition being wrong, which leaves the mechanism undetermined either way.

**Alternatives.** The authors could reply that the fit itself is only approximate. The verdict judges the claim against the only analysis offered for it; with that analysis set aside the claim would be unsupported rather than shown false.

**Standard practice.** State all terms with signs (P-16).

**Strongest reading.** The mechanism of the measured AHE is not established; an intrinsic part may exist.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,d,e; p. 5
- **Would settle it:** a disorder series giving intrinsic and skew terms independently.
- **Summary:** In the paper's own fit the skew term is larger than the intrinsic one and sets the sign.

### C-08: Side jump is small

**Check.** (e²/ha)(εSO/EF) with εSO/EF ≈ 0.01 gives about 5–10 Ω⁻¹cm⁻¹ for a between 3.9 and 8.5 Å (calculation), small against hundreds. The ratio 0.01 is an assumed typical value (C-005); a few times larger would still leave it small.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005
- **Summary:** The order-of-magnitude estimate holds.

### C-09: a = V^(1/3) = 8.46 Å

**Check.** With the paper's a = 5.049 Å and c = 24.393 Å the hexagonal cell volume is 538.5 Å³ and V^(1/3) = 8.14 Å; per formula unit (nine per hexagonal cell) it is 3.9 Å (calculation). Neither is 8.46 Å. The side-jump estimate stays small (C-08).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 4, 6
- **Would settle it:** stating which volume was used.
- **Summary:** The quoted length does not follow from the quoted lattice constants.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 5 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05
- Registry changes made in this phase: none
