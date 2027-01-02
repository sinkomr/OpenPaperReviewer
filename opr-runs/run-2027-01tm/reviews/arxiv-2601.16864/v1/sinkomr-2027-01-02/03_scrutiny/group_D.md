# Group D: Hall effect

### D-01: Hall coefficient order of magnitude above 1/Pe

**Claim (verbatim).** "the measured Hall coefficient, RH = ρxy /B, is nearly an order of magnitude larger than the single-carrier value 1/P e" (Sec. IV, p. 4)

**Internal evidence.** 1/Pe = 1/(3.2×10¹⁵ m⁻² × 1.602×10⁻¹⁹ C) = 1.95 kΩ/T, which is the dashed line of Fig. 2b (0.68 kΩ at 0.35 T). Data at 0.35 T are 2.1–2.45 kΩ: ratio 3.1–3.6. Low-field slopes from the deposit (linear fit |B| < 0.03 T, intercept removed; one polarity only) give ratios 3.6–4.5 (A) and 3.8–5.4 (B) [C-006].

**Literature.** Not needed.

**Alternatives.** Point-by-point ρxy/B near B = 0 without removing an offset reaches 8–11 at high T, but that offset is not a Hall signal.

**Standard practice.** Antisymmetrize in B (P-9); the deposit holds one polarity.

**Strongest reading.** R_H is three to five times 1/Pe, which still rules out single-carrier transport.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b; C-006
- **Would settle it:** Publish both field polarities and quote the ratio with its field.
- **Summary:** The ratio is about 3.5 at 0.35 T and at most about 5 at low field.

### D-02: Hall resistivity nonmonotonic in T

**Check.** Sample A, ρxy(0.29 T): 1.91 kΩ (8 K), 2.07 kΩ (32 K), 1.93 kΩ (50 K) [C-006]. Sample B repeats at one temperature differ by up to 15%, so it cannot test an 8% effect.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-006
- **Summary:** Sample A rises to about 32 K and falls again.

### D-03: why Hall is nonmonotonic

**Claim (verbatim).** "This distinction arises because the Hall resistivity is much more sensitive to the carrier density than to the scattering mechanisms." (Sec. IV, p. 4)

**Internal evidence.** Asserted. Eq. (10) depends on both densities and rates; no derivative or test is given.

**Literature.** None cited.

**Alternatives.** A T-dependent mobility ratio of the two carriers also changes ρxy non-monotonically; in a two-carrier fit to the deposit both densities and mobilities vary.

**Standard practice.** Show ρxy computed with rates frozen and with densities frozen (P-6).

**Strongest reading.** Carrier redistribution may contribute.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** Recompute Fig. 2d holding rates, then densities, fixed.
- **Summary:** No sensitivity calculation or comparison is shown.

### D-04: two-band description needed

**Check.** Magnetoresistance, curvature of ρxy and R_H 3–5 times 1/Pe cannot come from one isotropic band. A two-carrier fit to the deposit describes them to about 1–6% (Topic 3) [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-006
- **Summary:** Curved ρxy, large MR and R_H ≠ 1/Pe require at least two carrier types.

### D-05: sample B behaves the same

**Check.** Fig. 4 and the deposit: magnetoresistance about 110–130% at low T falling to about 12%, Hall ratio 4–5 at low field, similar zero-field T dependence [C-006]. Both devices are nominally alike; this is reproducibility across two devices.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; C-006
- **Summary:** Sample B shows the same magnitude of MR, Hall ratio and temperature trend.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
