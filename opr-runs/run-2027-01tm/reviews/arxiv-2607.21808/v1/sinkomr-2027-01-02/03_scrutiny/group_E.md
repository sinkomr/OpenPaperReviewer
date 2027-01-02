# Phase 3: Group E: Microscopic mechanism

### E-01: A line describes WTe2 over a narrow σ² range

**Claim (verbatim).** "Below 55 K, where the Mott–Boltzmann framework remains valid, both the NLN and NLS responses in WTe2 and TaIrTe4 are well described by the scaling" (Sec. II, p. 5; Fig. 3 insets)

**Internal evidence.** WTe2 points span σ² by a factor of about 1.5, so A and C are strongly correlated and C is an extrapolation to zero; Fig. S17b shows the linear-in-σ form fits as well. TaIrTe4 NLS values below 55 K are -0.55, 0.0, -0.07, 0.12, 0.15 (10⁻⁶), and σ is from bulk crystals of another study (E-02).

**Literature.** No outside source bears on the verdict beyond those under Basis.

**Alternatives.** No separate ordinary explanation applies to this statement.

**Standard practice.** See checklist P-15.

**Strongest reading.** Over the data range, WTe2 NLS and NLN vary smoothly with conductivity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3 insets, Fig. S17
- **Would settle it:** σ measured on the same flakes, fits with uncertainties, and a test of both forms over a wide σ range (gating).
- **Summary:** A line describes WTe2 over a narrow σ² range; TaIrTe4 NLS scatters about its line and σ comes from another sample.

### E-02: The cited study measured bulk flux-grown crystals, not thin flakes

**Claim (verbatim).** "The electrical conductivity data for thin TaIrTe4 were extracted from Ref. 9." (SI XI, Fig. S17 caption)

**Internal evidence.** Mutch et al. [C-004] state "Bulk single crystals of TaIrTe4 and NbIrTe4 were grown out of Te flux" and report transport on them; their ρ_yy (about 0.34 to 2.8 mΩ cm) reproduces the σ_bb range of Fig. S17a. Their Seebeck coefficients have opposite signs along the two axes, unlike the flakes here (SI IV), so doping or thickness differ. Read as arXiv:2207.13687v1.

**Literature.** [C-004].

**Alternatives.** No separate ordinary explanation applies to this statement.

**Standard practice.** See checklist P-15.

**Strongest reading.** The TaIrTe4 scaling uses bulk-crystal conductivity from a different sample.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** Four-probe σ(T) on the TaIrTe4 devices themselves.
- **Summary:** The cited study measured bulk flux-grown crystals, not thin flakes.

### E-03: The cited theory also has Drude and side-jump terms, which scale linearly in σ and are left out

**Claim (verbatim).** "the slope (A) and intercept (C) correspond to contributions from skew scattering and from Berry curvature dipole, respectively29 ." (Sec. II, p. 5)

**Internal evidence.** In [C-005] the thermoelectric conductivity has Drude (ND) and side-jump (NSJ) terms of order tau², skew-scattering of order tau³ and the Berry-dipole term of order tau. The coefficient plotted here is a field per gradient squared, i.e. that conductivity divided by σ (proportional to tau), so the four scale as σ, σ, σ² and σ⁰ (derivation). A two-term fit with only σ² and σ⁰ cannot separate skew scattering and Berry dipole when σ terms are present. Read as arXiv:2601.17775v1.

**Literature.** No outside source bears on the verdict beyond those under Basis.

**Alternatives.** No separate ordinary explanation applies to this statement.

**Standard practice.** See checklist P-15.

**Strongest reading.** Skew scattering would give a σ² term and a Berry dipole a constant; the converse attribution needs the σ terms excluded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-005; paper: SI XI
- **Would settle it:** Fit with all three powers over a wide σ range.
- **Summary:** The cited theory also has Drude and side-jump terms, which scale linearly in σ and are left out.

### E-04: The linear-in-σ terms of S come from Drude and side-jump processes, which the cited theory says do contribute to NLS

**Claim (verbatim).** "Recent theoretical work has shown that intrinsic mechanisms that scale linearly with the scattering time (τ ), cannot contribute to the NLS effect25 . We therefore model the nonlinear thermoelectric responses utilizing the scaling of the form Aσii^2 + C, excluding the linear-in-σii term." (SI XI, p. 31)

**Internal evidence.** The Berry-dipole term of the conductivity, linear in tau, indeed does not enter the Seebeck channel. In the coefficient S, however, that term is the constant, and the linear-in-σ terms come from the order-tau² Drude and side-jump conductivities. [C-005]: "the NSE is governed entirely by the ND, NSJ, and NSK contributions". The exclusion therefore does not follow, and Fig. S17 shows the linear form also fits.

**Literature.** [C-005].

**Alternatives.** No separate ordinary explanation applies to this statement.

**Standard practice.** See checklist P-15.

**Strongest reading.** A Berry-dipole term cannot enter NLS, which is what the first sentence says and the source supports. The second sentence, excluding the linear-in-σ term on that ground, does not follow.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-005
- **Would settle it:** Include the σ term or bound it independently.
- **Summary:** The Berry-dipole statement holds; excluding the linear-in-σ term does not follow, since Drude and side-jump processes contribute to NLS.

### E-05: For TaIrTe4 the NLS intercept is larger than most low-temperature values and the slope is negative

**Claim (verbatim).** "While both the NLS and NLN coefficients exhibit a clear σii^2 dependence, the NLS response shows a negligible offset, whereas the NLN response exhibits a finite offset." (Sec. II, p. 5)

**Internal evidence.** Fig. 3b inset: the NLS line runs from about +0.35×10⁻⁶ at σ² = 0 to about -0.4×10⁻⁶ at the largest σ². The data below 55 K are -0.55 to 0.15×10⁻⁶, so an offset of 0.35 is not negligible. For WTe2 the NLS offset is near zero, as stated.

**Literature.** No outside source bears on the verdict beyond those under Basis.

**Alternatives.** No separate ordinary explanation applies to this statement.

**Standard practice.** See checklist P-15, P-2.

**Strongest reading.** The statement holds for WTe2 only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b inset
- **Would settle it:** Quote A and C with uncertainties for each fit.
- **Summary:** Holds for WTe2; for TaIrTe4 the NLS intercept is larger than most low-temperature values and the slope is negative.

### E-06: The decomposition rests on a model that omits allowed terms, and on coefficients and conductivities that are not secured

**Claim (verbatim).** "demonstrate that both Berry-curvature-related and scattering-induced contributions govern the different nonlinear thermoelectric responses." (Abstract)

**Internal evidence.** The attribution is an intercept and a slope from a two-term fit (E-01, E-03, E-04), with TaIrTe4 conductivity from bulk crystals (E-02) and coefficients in question (D-02). The one symmetry statement that holds, no Berry dipole in NLS (A-05), does not show a Berry contribution elsewhere. The Berry-dipole relation S_baa = -2 S_aab (A-04) is not tested, and the Fig. 3 values (e.g. TaIrTe4 near 50 K: about 2.0 and 0.4×10⁻⁶, same sign) do not show it.

**Literature.** No outside source bears on the verdict beyond those under Basis.

**Alternatives.** Drude and side-jump terms; temperature-dependent carrier density and chemical potential; remainder of the odd term.

**Standard practice.** Same-sample σ, a complete scaling form, a wide σ range.

**Strongest reading.** NLS cannot arise from a Berry-curvature dipole, by symmetry. Which mechanisms act is open.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-03
- **Basis:** paper: Fig. 3 insets, Fig. S17; C-005; C-004
- **Would settle it:** Gate- or thickness-tuned σ at fixed low temperature with all scaling terms, on devices with verified intrinsic signals.
- **Summary:** The decomposition rests on a model that omits allowed terms, and on coefficients and conductivities that are not secured.

### E-07: Symmetry is shared, but the temperature dependences differ

**Claim (verbatim).** "The NLN effect seems to share a common microscopic origin with the nonlinear Hall effect (Supplementary Section I)" (Sec. II, p. 5)

**Internal evidence.** Both are allowed by the same mirror (SI I; [C-001], [C-002] for the electrical effect). The nonlinear Hall signal of the WTe2 Hall bar falls monotonically from 15 K (Fig. S16e), while WTe2 NLN rises to about 45 K and changes sign (Fig. 3a). Different devices and a thermal average could explain this, but no relation is tested.

**Literature.** No outside source bears on the verdict beyond those under Basis.

**Alternatives.** No separate ordinary explanation applies to this statement.

**Standard practice.** See checklist P-15.

**Strongest reading.** NLN and the nonlinear Hall effect share symmetry constraints.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. S16e; C-001; C-002
- **Would settle it:** Both measured on one flake, compared through a Mott-type relation.
- **Summary:** Symmetry is shared, but the temperature dependences differ.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-06
- Registry changes made in this phase: none
