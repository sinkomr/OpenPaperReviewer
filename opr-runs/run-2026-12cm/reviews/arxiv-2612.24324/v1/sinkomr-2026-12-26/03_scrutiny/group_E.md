# Group E: Angle-dependent transport

### E-01: Twofold periodicity is shown, but the AMR values are unphysical

**Claim (verbatim).** "Angular-dependent measurements demonstrate twofold-symmetric anisotropic magnetoresistance and a planar Hall effect." (Abstract; Sec. 2.5, Fig. 4a,b)

**Internal evidence.** Fig. 4a,b show 180° periodic signals that grow with field. Fig. 4a is not physical as labelled: ρxx vanishes at θ = 0° and 180° at every field, and reaches 145 mΩ·cm at 9 T, 118 times ρ(0) = 1.23 mΩ·cm. Fig. 4c plots the same quantity from about 10 to 155 mΩ·cm, so even its minima are about eight times ρ(0). So an offset or background has been treated in an unstated way, and the scale conflicts with the MR of Fig. 2.

**Literature.** For an in-plane resistivity anisotropy, AMR ∝ cos²φ and PHE ∝ cosφ sinφ [C-004].

**Alternatives.** Orbital magnetoresistance from the angle between field and current, or from a small tilt of the rotation plane, gives twofold signals [C-004].

**Standard practice.** Raw ρxx(θ), both field polarities, a misalignment check (P-19).

**Strongest reading.** Twofold angular signals of ρxx and ρxy exist; the plotted ρxx values are not reliable.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4c, Fig. 2a; C-004
- **Would settle it:** Raw ρxx(θ) without offset removal, with current direction and ρ(0).
- **Summary:** Twofold periodicity is shown, but the AMR values are unphysical.

### E-02: The AMR/PHE amplitude ratio is about 34 instead of 2

**Claim (verbatim).** "AMR and PHE originate from the same underlying anisotropic resistivity tensor" (Sec. 2.5, p. 7, Fig. 4c)

**Internal evidence.** For one rotating in-plane tensor the AMR peak-to-peak change equals Δρ and the PHE peak equals Δρ/2, a ratio of 2. At 9 T the figures give 145 mΩ·cm and 4.3 mΩ·cm, a ratio of about 34.

**Literature.** R_xx = R⊥ + (R∥ − R⊥)cos²φ and R_yx = (R∥ − R⊥)cosφ sinφ [C-004].

**Alternatives.** A large longitudinal signal of separate origin, for example orbital MR from field tilt or an artefact of contact placement.

**Standard practice.** Compare amplitudes (P-19).

**Strongest reading.** Both signals are twofold; they are not two components of one tensor with these amplitudes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a, Fig. 4b; C-004
- **Would settle it:** Consistent ρxx and ρxy from the same geometry.
- **Summary:** The AMR/PHE amplitude ratio is about 34 instead of 2.

### E-03: Monotonic growth holds; exponent needs an unstated offset and units are wrong

**Claim (verbatim).** "The amplitude increases monotonically with field and follows a power-law dependence, ∆ρ ∝ B 1.73" (Sec. 2.5, p. 8, Fig. 4d)

**Internal evidence.** The increase is clear. The log–log slope of the five points (0.17 to 2.15) is about 1.15; a curve with exponent 1.73 passes through them only with an added constant of about 0.12, which is not stated. The ordinate is in µΩ·cm while Fig. 4b is in mΩ·cm, and the values are half the Fig. 4b peaks.

**Literature.** No outside source needed.

**Alternatives.** An offset, or a mixture of linear and quadratic terms.

**Standard practice.** State the fit function (P-16).

**Strongest reading.** The PHE amplitude grows superlinearly over 3–9 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b, 4d
- **Would settle it:** The fit function and parameters in correct units.
- **Summary:** Monotonic growth holds; exponent needs an unstated offset and units are wrong.

### E-04: The plotted points do not follow T to the −1.35

**Claim (verbatim).** "The extracted amplitude, plotted in Fig. 4(f), follows a power-law dependence of ∆ρ ∝ T −1.35" (Sec. 2.5, p. 8, Fig. 4f)

**Internal evidence.** Plotted points are 4.05, 3.0, 2.2, 1.35, 0.68, 0.08 at 2–100 K. A T^−1.35 law anchored at 4.05 (2 K) predicts 0.46 at 10 K, where the point is 2.2; adding a constant cannot repair this, since the data fall roughly logarithmically (local slope about −0.4 from 2 to 10 K). The panel label reads T^1.35. The 2 K, 9 T value (4.05) is nearly twice that in Fig. 4d (2.15) for the same condition, and the unit is again µΩ·cm against mΩ·cm in Fig. 4e.

**Literature.** No outside source needed.

**Alternatives.** Not applicable.

**Standard practice.** Recomputable fit (P-12).

**Strongest reading.** The PHE amplitude decreases monotonically on warming.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d, 4e, 4f
- **Would settle it:** Correct units and a fit that matches the points.
- **Summary:** The plotted points do not follow T to the −1.35.

### E-05: Power-law growth does not identify Berry curvature

**Claim (verbatim).** "This closely follows the quadratic variation of longitudinal magneto-conductivity as discussed in Sec. 3.2, indicating the Berry curvature-mediated transport." (Sec. 2.5, p. 8; Secs. 2.3, 4)

**Internal evidence.** No longitudinal B ∥ I magnetoconductivity is shown; Sec. 3.2 discusses band structure, not magnetoconductivity. A B² law is what ordinary low-field orbital magnetoresistance gives.

**Literature.** Taskin et al. show that orbital MR from field tilt produces a cos² signal with B² growth that mimics AMR, and that PHE in a topological insulator needs controls such as gating [C-004].

**Alternatives.** Orbital magnetoresistance anisotropy; misalignment; anisotropic bulk Fermi surface.

**Standard practice.** Gate or thickness dependence, misalignment control (P-19).

**Strongest reading.** The amplitude grows with field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.5; C-004
- **Would settle it:** Controls separating orbital from Berry-curvature contributions.
- **Summary:** Power-law growth does not identify Berry curvature.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
