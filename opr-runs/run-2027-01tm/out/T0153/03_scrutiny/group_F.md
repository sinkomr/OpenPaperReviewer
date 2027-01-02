# Phase 3: Group F, Magnetoresistance and weak antilocalization

### F-01: WAL cusps in both orientations
**Claim (verbatim).** "Both transverse and longitudinal magnetotransport exhibit weak antilocalization behavior" (Abstract; Sec. V, Fig. 5a,b)

**Internal evidence.** Fig. 5a (H∥c, 2 K) has a sharp cusp; Fig. 5b (H∥ab, 3 K) a weaker V shape. The caption gives 2 K for both and the text says H is perpendicular to the basal plane for both, which panel (b) contradicts.

**Literature.** Ando [C-002] notes that antilocalization arises from strong spin–orbit coupling alone and is not evidence for Dirac fermions.

**Alternatives.** Classical magnetoresistance is quadratic at low field and would not give the H∥c cusp.

**Standard practice.** Temperature dependence of the cusp is shown only for H∥c (Fig. 6).

**Strongest reading.** Positive cusp-like magnetoresistance consistent with antilocalization, in a strong-SOC metal. It carries no topological weight.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a,b; C-002
- **Summary:** Both traces show a positive low-field magnetoresistance cusp, the usual antilocalization signature.

### F-02: Phase coherence length
**Claim (verbatim).** "The extracted phase coherence length decreases from 58.92 nm at 2 K to 27.49 nm at 5 K" (Sec. VI, Fig. 6, Eq. 8)

**Internal evidence.** Fig. 5a: MR(1 T) = 0.12 %. With ρ = 6.7 mΩ·cm, Δσ = −0.0012 × 1.49×10^4 S/m = −18 S/m = −0.018 (mΩ·m)^-1. Fig. 6a plots −4.9 (mΩ·m)^-1 at 1 T (0.14 %, counting the plotted zero offset, gives −0.021). Even if the printed prefixes are wrong, no choice of milli or micro brings the two within a factor of three. Eq. 8 has C = αe²/πh, a sheet conductance, while Δσxx is a bulk conductivity; no thickness or α is given. Eq. 8 as printed has h where the standard expression has ħ. The text says extra bulk and spin–orbit terms are included; none appear in Eq. 8.

**Literature.** Ando [C-002] gives the Hikami–Larkin–Nagaoka expression for 2D systems, with ħ.

**Alternatives.** A different unit or normalization in Fig. 6; the fit then needs to be restated.

**Standard practice.** Report α, thickness, fit range and the conversion (P-9, P-14).

**Strongest reading.** The 2 K cusp is narrower in field at 5 K in the plotted curves; the lengths quoted cannot be checked and may be wrong by large factors.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6a; Fig. 5a; Fig. 4a; Eq. 8
- **Would settle it:** Fit sheet conductance ΔG(H) = σ × thickness with α reported, consistent with Fig. 5a.
- **Summary:** As labelled, the fitted conductance change is over 200 times what Figs. 4a and 5a imply, and the 2D formula is fitted to a 3D conductivity without α or thickness.

### F-03: Predominantly 3D WAL
**Claim (verbatim).** "Since the estimated coherence length remains significantly smaller than the crystal thickness, the observed WAL response is consistent with predominantly 3D transport." (Sec. VI)

**Internal evidence.** If the transport is 3D, the 2D expression of Eq. 8 does not apply and its lφ is not meaningful. The crystal thickness is nowhere stated.

**Literature.** None.

**Alternatives.** Many parallel 2D channels, or bulk 3D antilocalization with a different field dependence.

**Standard practice.** A 3D localization form, or thickness and angle dependence (P-14).

**Strongest reading.** Bulk conduction is likely for a metal with 10^21 cm^-3 holes, but this analysis does not show it. The statement is hedged, Sec. VI limits the HLN analysis to characterizing the antilocalization and estimating the length, and Sec. VIII draws nothing from the 3D statement.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** F-02
- **Basis:** paper: Sec. VI, Eq. 8
- **Would settle it:** Angle dependence of the cusp with a 3D fit.
- **Summary:** The length comes from a 2D formula, and no thickness is given.

### F-04: Coexisting channels from Δσ
**Claim (verbatim).** "The overall field dependence of ∆σxx further suggests the coexistence of both surface and bulk transport channels." (Sec. VI)

**Internal evidence.** The text names no feature; a one-term HLN fit is shown as describing the data.

**Literature.** None.

**Alternatives.** A single bulk channel reproduces cusp-like magnetoconductance.

**Standard practice.** A two-channel fit, thickness or gate dependence (P-6).

**Strongest reading.** The data do not distinguish one channel from two.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. VI, Fig. 6
- **Would settle it:** Thickness-dependent transport.
- **Summary:** No feature of the field dependence is identified and no two-channel analysis is done.

## Group F summary

- Verdicts: 1 Supported, 0 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
