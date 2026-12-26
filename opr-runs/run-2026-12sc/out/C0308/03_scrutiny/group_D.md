# Phase 3: Group D, Scaling analysis

### D-01: 2D power-law scaling

**Claim (verbatim).** "Despite the macroscopic 3D nature of the superconductivity, the magnetoresistance isotherms at selected adjacent temperatures follow the theoretical prediction of power-law scaling for 2D superconducting systems, rather than that for 3D systems." (Abstract; III.B, Fig. 7)

**Internal evidence.** One example is shown: 0.6, 0.7, 0.8 K, x≃1.35, ⊥. The three curves differ by about 0.05 % near Bc. The collapse is obtained "by adjusting t" per curve, and the only test is that ln(T/T0) against ln t is linear for three points, one of which is fixed at the origin (inset: zν = 3.45 ± 0.18). The bulk of the collapsed points in Fig. 7(b) sit on a flat branch that would overlap for any t.

**Alternatives.** Any three smooth, nearly linear curves through one point rescale onto each other locally.

**Standard practice.** How triplets were chosen, how Bc and ρc were found, and the collapses for other windows are not shown (P-4, P-8).

**Strongest reading.** Locally, adjacent isotherms can be rescaled with a T-independent ρc, as a d = 2 form allows. This is a weak test of universality.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Would settle it:** Fit dρ/dB at each crossing over a stated field window for all windows, with residuals and uncertainties.
- **Summary:** Three-curve collapses with fitted factors are shown once and test little.

### D-02: zν diverges

**Claim (verbatim).** "The effective critical exponent zν, obtained by analyzing the magnetoresistance isotherms using the 2D power-law scaling, increases with decreasing temperature and diverges as the quantum phase transition is approached." (Abstract; III.B, Fig. 8)

**Internal evidence.** zν rises from 0.25-0.9 to 2.6-5.5 toward the low-temperature end in all four panels. No error bars on the points and no temperature labels. For x = 1.50 there are 14 (⊥) and 13 (∥) distinct points; three-isotherm windows at 0.1 K spacing from 0.5-1.3 K (Fig. 5) give 7, and from 0.5-1.6 K (Fig. 6) give 10. With 0.1 K steps from 0.5 K, 14 three-isotherm windows would end at 2.0 K, above this film's Tc (1.73 K) and the stated T ≲ 0.7 Tc (1.2 K). The data or windows behind the points are therefore not all described. III.B, p.6 itself says zν "appears to diverge"; the Abstract and IV state it outright.

**Literature.** A diverging zν is the accepted signature used for 2D QGS [C-012].

**Alternatives.** A crossing slope that stops sharpening on cooling (Bc2(T) saturating, inhomogeneity-broadened transition) makes the fitted zν grow large without a rare-region critical point; not addressed.

**Strongest reading.** The fitted effective zν grows steeply on cooling down to 0.5 K. Divergence at T = 0 is an extrapolation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8; Figs. 5, 6
- **Would settle it:** Tabulate every window (temperatures, Bc, ρc, zν ± σ) and extend to below 0.1 K.
- **Summary:** The steep rise is shown; the divergence is extrapolated and the point set is undocumented.

### D-03: activated fit of zν(Bc)

**Check.** The three-parameter form Eq. (6) follows the plotted points closely for x = 1.35 and 1.50 (x = 1.30 and 1.42 are not plotted). Fit uncertainties are absent, and the form itself does not depend on dimension. The description of the points is supported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Summary:** The curves pass through the plotted points.

### D-04: νψ range

**Check.** Table II with ψ = 0.5 gives νψ = 0.70-0.86; Fig. 8 prints exponents 0.74, 0.79, 0.82, 0.86. Three of eight values exceed 0.8 (0.82, 0.85, 0.86) and the excess over 0.61 is 15-41 %. Ref. [41] gives ψν ≈ 0.61 [C-005].

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II; Fig. 8; C-005
- **Would settle it:** Correct the statement to agree with the paper's own numbers.
- **Summary:** Values reach 0.86, outside the stated range.

### D-05: 0.60 also fits

**Check.** The dashed curves are close near the divergence but lie above the data at low fields, visibly so in Fig. 8(d). No goodness-of-fit or uncertainty on νψ is given, so 'substantially' cannot be tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** Report χ² or residuals and σ(νψ).
- **Summary:** Close over most points, with systematic low-field offsets and no statistic.

### D-06: T0 from Eq. (8)

**Claim (verbatim).** "The parameter T̃0 is determined from the least-squares fits to Eq. (8)." (III.B, p.7, Eq. (8), Table II)

**Internal evidence.** Eq. (8) gives zν = νψ ln(T̃0/T). With Table II's ν and T̃0 and ψ = 0.5, its largest value at T ≥ 0.5 K (the lowest measured) is 2.14 (x = 1.35 ⊥), 2.28 (∥), 1.30 (x = 1.50 ⊥) and 1.67 (∥). Fig. 8 reaches 5.46, 5.44, 3.19 and 2.59, 1.6-2.6 times higher. Reaching 5.46 would need T of about 5 mK. The T̃0 values themselves are of the size a least-squares fit gives: for x = 1.35 ⊥, fitting the digitized points with windows from 0.5 K upward in 0.1 K steps returns about 9.5 K (Table II: 9.36 K). So the values may well come from the stated fit; the fit does not describe the data, and it is not plotted.

**Literature.** Eq. (8) is the form of Ref. [14], fitted there with the exponent product and T0 both free [C-004].

**Alternatives.** The authors could say Eq. (8) holds only near the quantum critical point (III.B, p.7 says so of Eq. (7)). The largest misses are at the lowest temperatures, where it should hold best.

**Strongest reading.** T̃0 may be the output of a least-squares fit, but it is not a scale that accounts for the measured zν(T).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (8); Table II; Fig. 8
- **Would settle it:** Plot zν against T with the Eq. (8) curve using Table II values, with residuals.
- **Summary:** Eq. (8) with the tabulated parameters cannot reach the measured zν, so the fit does not establish T0.

### D-07: activated collapse

**Claim (verbatim).** "the resistivity data near the superconductor-insulator or superconductor-metal transitions obey an activated scaling form that describes the quantum phase transition of 2D superconducting systems governed by an infinite-randomness critical point." (Abstract; III.B, Fig. 9)

**Internal evidence.** Fig. 9 (0.5-1.0 K) shows the falling branches roughly together, with visible horizontal spread of order 10 % and an upper branch that fans with temperature. The ordinate is raw ρ; near B* the isotherms differ by less than 0.1 %, so their overlap on the flat branch is automatic. Eq. (7) with d = 2 and no correction term also requires all isotherms to cross at one point B*, while the paper's starting observation is that they do not; only the narrow 0.5-1.0 K window hides this. B* and ν are carried over from Fig. 8, and T0 comes from a fit that the data do not satisfy (D-06).

**Literature.** Ref. [14] obtains smeared crossings by adding an irrelevant-variable correction [C-004]; Ref. [43] does the same [C-010]. No correction is applied here, although III.B, p.7 says temperature corrections "must be taken into account" as temperature rises.

**Alternatives.** Other forms (power law with a fitted exponent, activated 3D) were not tried on the same plot.

**Strongest reading.** Over 0.5-1.0 K the data can be approximately overlaid with this variable. That does not single out activated, or 2D, scaling.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9; Eq. (7); Table II; C-004
- **Would settle it:** Collapse with independently fitted T0, ν ψ and an irrelevant-variable term, comparing residuals with the alternatives.
- **Summary:** Only an approximate, weakly discriminating overlay.

### D-08: 2D law of zν(Bc)

**Claim (verbatim).** "Interestingly, despite this 3D superconducting nature, the critical magnetic field dependence of zν follows the scaling law typically associated with 2D superconductors with QGS." (I, p.2; III.B, p.7)

**Internal evidence.** Eq. (6), zν = C|Bc − B*|^(−νψ), has the same form in any dimension; only the value of νψ distinguishes. Here νψ = 0.70-0.86, without uncertainties.

**Literature.** 2D infinite-randomness value ≈ 0.61 [C-005]; 3D expectation ≈ 0.45 [C-006]; prior 3D superconductor reports give ≈ 0.33-0.4 [C-006, C-013]. The values here are closer to 2D than to 3D, but 15-41 % above it. Ref. [25] reports 3D MoTiN films described with νψ = 0.6 [C-014], so a 2D-type law in 3D films has a precedent.

**Alternatives.** The authors can point to III.B, p.6: they call the excess acceptable and the fixed-0.60 curves follow the data reasonably (Fig. 8). That supports compatibility with the 2D value, but no uncertainty on νψ is given and 3D activated scaling is not fitted.

**Strongest reading.** The exponent is nearer the 2D than the 3D value; the 2D identification is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (6); Table II; C-005; C-006; C-014
- **Would settle it:** Give σ(νψ) and fit the 3D activated form to the same data.
- **Summary:** The functional form does not identify dimension and the exponent matches neither value well.

## Group D summary

- Verdicts: 1 Supported, 6 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-06, D-07
- Registry changes made in this phase: none
