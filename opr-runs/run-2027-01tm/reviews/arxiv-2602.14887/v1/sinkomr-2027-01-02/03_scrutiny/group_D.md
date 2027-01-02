# Phase 3: Group D: Magnetotransport measurements and analysis

### D-01: Large MR value

**Claim (verbatim).** "We observed large positive magnetoresistance (MR = [ρxx (B) − ρxx (0)]/ρxx (0)), reaching 1450% at 5 K and 7 T" (Sec. IV, Fig. 4(b))

**Internal evidence.** Fig. 4b reads 1440 ± 30% at 7 T. Fig. 4d at −4° reads 850 ± 10% at 6.9 T (cos²4° changes this by under 1%). From Fig. 4g at 7 T: σxx = 4.1e6, σxy = −1.0e6 S/m, so ρxx = σxx/(σxx²+σxy²) = 23.0 µΩ cm; with ρ(0) = 1/41e6 = 2.44 µΩ cm, MR = 840% (about 720–1000% within reading error). The derived ρxy = 5.6 µΩ cm matches Fig. 4f. The quoted two-band parameters give 920%. Also, ρxy is identical at 5 and 20 K while MR differs by 40%.

**Literature.** None needed.

**Alternatives.** Different crystal, contacts or temperature for Fig. 4b or 4d; none is stated.

**Standard practice.** State sample and temperature per panel (P-8).

**Strongest reading.** Fig. 4b does show about 1440% at 5 K, so a large MR is established; the other panels give about 850%. The value is between these until the sample and temperature of each panel are stated. No conclusion depends on which is right.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4b, 4d, 4f, 4g
- **Would settle it:** Identify crystal and temperature for each panel and replot from one data set.
- **Summary:** Large MR is shown, but 1450% (Fig. 4b) is not reproduced: Fig. 4(d) near θ = 0 gives about 850% and the Fig. 4(g) conductivities about 840%.

### D-02: Two-band compensation values

**Claim (verbatim).** "yielded a near-perfect electron-hole compensation at 5 K, with electron carrier density ne = 2.78(1) × 1020 cm−3 and mobility µe = 5.66(3) × 103 cm2 /Vs" (Sec. IV, Fig. 4(g))

**Internal evidence.** Recomputed: the parameters give σ(0) = 39.4e6 S/m (data 41e6), σxx(7 T) = 3.6e6 (data about 4.1e6), ρxy(7 T) = 7.1 µΩ cm against 5.6 from Figs. 4f,g. ne/nh = 1.086. Fit range and error definition are not given.

**Literature.** DFT expects a near-compensated TaSb2 with more electrons [C-001].

**Alternatives.** Three carrier pockets and anisotropic mobilities.

**Standard practice.** Systematic uncertainty from fit range and model (P-2).

**Strongest reading.** Electron and hole densities agree to roughly 10–20%, electrons in excess.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4g
- **Would settle it:** Fit residuals and parameter spread across fit ranges and three-band fits.
- **Summary:** The fit is reasonable, but the quoted 0.4–1% errors are smaller than its visible misfit and omit model dependence.

### D-03: Anisotropy minimum for I parallel B

**Check.** Top panel of Fig. 4c: minima at 0° and 180°, maxima near 90° and 270°, amplitude 2.0 mΩ at 5 K, 6 T. The explanation by Lorentz force is the standard one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Summary:** The in-plane angular trace shows this.

### D-04: Maximum for field normal to surface

**Check.** Figs. 4c (bottom) and 4d both peak at θ = 0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d
- **Summary:** Both panels show the maximum at θ = 0, although their angular contrasts disagree (D-05).

### D-05: Angular evolution in Fig. 4(d)

**Claim (verbatim).** "MR(B, θ ) reveals a clear deviation from parabolic field dependence with increasing θ [Fig. 4(d)]. The deviation becomes prominent above θ = 73◦ ." (Sec. IV, Fig. 4(d))

**Internal evidence.** Both panels put θ = 90° at B in the cleavage plane, normal to I. Fig. 4c (6 T) gives R(normal) − R(B∥I) = 1.25 + 2.0 = 3.25 mΩ and R(in-plane ⟂ I) − R(B∥I) = 2.0 mΩ; so the in-plane/normal MR ratio should be about 2.0/3.25 = 0.6 (MR at B∥I is about 0, Fig. 4e). Fig. 4d at 6 T gives about 13% at 86° against about 640% at −4°, a ratio of 0.02. The factor of about 30 is far beyond the 4° angle difference or reading error. The 73° threshold has no stated criterion.

**Literature.** None.

A check without Fig. 4e: if Fig. 4d is right, R(in-plane ⟂ I)/R(normal) is about 0.15, and the 1.25 mΩ step of Fig. 4c (bottom) then puts R(in-plane ⟂ I) near 0.2 mΩ, less than the 2.0 mΩ by which Fig. 4c (top) says it exceeds R(B∥I). A resistance cannot be that small, so the panels conflict.

**Alternatives.** Different crystals or mislabelled rotation planes.

**Standard practice.** Consistent geometry per panel (P-8).

**Strongest reading.** MR falls strongly and changes curvature as θ increases in Fig. 4d.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4c, 4d
- **Would settle it:** Raw R(B,θ) for both rotations with contact and crystal identification.
- **Summary:** Curves flatten at high angle, but Fig. 4(d) is irreconcilable with Fig. 4(c) for the same field orientation.

### D-06: LMR turns negative above 3 T

**Check.** Read from Fig. 4e. This is the measured voltage ratio; whether it is intrinsic is a separate question (E-01, E-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4e
- **Summary:** The 90° trace rises to about 7% near 3 T and falls to about −3% at 7 T.

### D-07: Negative component vanishes 5° away

**Check.** At 85° MR flattens near 29% with scatter of a few percent; no negative slope is resolved.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e
- **Summary:** The 85° trace saturates without turning down within 7 T.

### D-08: Multiband, electron dominated

**Check.** ρxy is negative and nonlinear at 5 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4f,g
- **Summary:** Negative, nonlinear Hall resistivity supports it.

## Group D summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-06, D-07
- Registry changes made in this phase: none
