# Phase 3: Group D

### D-01: Metallic resistivity

**Check.** Fig. S13 rises monotonically from about 1.1 to about 23 µΩ cm, consistent with a ratio of 22.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S13
- **Summary:** The ratio matches the plotted curve.

### D-02: Large nonsaturating MR

**Claim (verbatim).** "Magnetotransport measurements reveal large nonsaturating magnetoresistance" (Abstract; Fig. 4a)

**Internal evidence.** (3.15 − 1.08)/1.08 = 1.9, above the quoted 180%.

**Literature.** No source needed.

**Alternatives.** Current jetting or geometry effects are possible in FIB devices; the voltage probes are spaced along a narrow arm (Fig. S11).

**Standard practice.** One device is shown (P-10); repetition is optional for reporting the observation.

**Strongest reading.** The device measured has MR of about 190% at 14 T and 2 K, still rising.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** ρxx rises from about 1.08 to 3.15 µΩ cm at 14 T with no sign of saturation.

### D-03: Nonlinear Hall effect

**Claim (verbatim).** "The Hall resistivity exhibits a clear nonlinear field dependence [Fig. 4(b)], consistent with contributions from multiple types of carriers." (p. 7)

**Internal evidence.** |ρyx| ≈ 0.4 µΩ cm at 5 T and ≈1.7 at 14 T, against 1.1 for a linear law. For carriers of one sign |dρyx/dB| cannot be smaller at low field than the high-field value, so both signs are needed.

**Literature.** No source needed.

**Alternatives.** Admixture of ρxx into the Hall voltage (contacts 3 and 6 are not directly opposite, Fig. S11) would be even in B; the plotted data are close to odd. Whether they were antisymmetrized is not stated (P-5).

**Standard practice.** State the antisymmetrization (P-5).

**Strongest reading.** The Hall response is nonlinear and implies electron-like and hole-like carriers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** The slope of ρyx grows with field, which needs carriers of both signs.

### D-04: Two-carrier parameters

**Claim (verbatim).** "yielding effective electron and hole densities of ne = 3.0 × 1021 cm−3 and nh = 1.7 × 1021 cm−3, and mobilities of μe = 1.2 × 103 cm2 V−1 s−1" (p. 7)

**Internal evidence.** Fit: ne = 3.0, nh = 1.7×10^21 cm^-3. Ba (2) plus two Au (11 each) is an even count, so filled states are integral and electron and hole volumes must be equal. ne − nh = 1.3×10^21 cm^-3 × 82.3 Å^3 = 0.11 electrons per formula unit. A two-carrier Drude model with n = p (constant mobilities) gives ρyx = B(µh − µe)/[en(µe + µh)], exactly linear, unlike the data; so two carriers cannot describe a compensated sample here. The model at B = 0 gives 1/[e(neµe + nhµh)] = 1.19 µΩ cm against about 1.08 measured. ρxx is for I⊥a and ρyx for I∥a (P-12).

**Literature.** No outside source needed.

**Alternatives.** Off-stoichiometry of order 0.05-0.1 per formula unit could also unbalance the carriers; EDX (1.91 ± 0.14) cannot test that. More than two carrier types with n = p can produce a nonlinear Hall effect.

**Standard practice.** Uncertainties and a neutrality check are expected (P-2, P-11). The main text already calls the model minimal and not a unique decomposition.

**Strongest reading.** A two-carrier parametrization reproduces the curves approximately; its densities are effective fit values, not pocket densities.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7; SI pp. 20-23
- **Would settle it:** A fit with three or more carrier types constrained by n = p, compared with calculated sheet volumes, with ρxx and ρyx from the same current path.
- **Summary:** The fit values are phenomenological: ne − nh conflicts with compensation required for stoichiometric BaAu2, no uncertainties are given and the zero-field point is missed.

### D-05: Electron-hole coexistence

**Check.** The nonlinearity with growing slope requires both signs (D-03), and the mobilities of about 10^3 cm^2/Vs match the MR scale √1.9/14 T ≈ 0.1 m^2/Vs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b
- **Summary:** Both carrier signs follow from the Hall curvature.

### D-06: Near compensation

**Claim (verbatim).** "This confirms that the conclusion of nearly compensated electron–hole transport, with a slightly higher electron density than hole density, is robust within the two-carrier approximation." (SI p. 23)

**Internal evidence.** Table S2: n = 29.8-30.5, p = 16.9-17.6 (10^20 cm^-3), so n/p ≈ 1.74. Fig. S14 compresses this on a logarithmic scale spanning several decades. All 20 solutions fit the same data with MSE within 0.7%, showing convergence to one minimum.

**Literature.** No source needed.

**Alternatives.** The model itself may be inadequate (D-04).

**Standard practice.** Robustness to initial guesses is not robustness to model or data choices (P-4, P-8).

**Strongest reading.** The optimizer reaches the same two-carrier minimum from different starting points.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI p. 23; Table S2
- **Would settle it:** Fit uncertainties from the data (covariance or profile likelihood) and a test of an n = p model with more carriers.
- **Summary:** A density ratio of 1.74 is not near compensation, and agreement between starting points does not measure uncertainty.

### D-07: Angle dependence

**Check.** Fig. 4c: ρxx(14 T) falls from ≈3.15 at θ = 0 to ≈2.45 µΩ cm at 90°, in order; I⊥a stays normal to the field throughout.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Summary:** The curves are ordered as described.

### D-08: Three-dimensionality

**Check.** MR of about 127% remains with H in the plane, which a strictly two-dimensional Fermi surface would suppress; the statement claims consistency only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Summary:** Moderate anisotropy fits a three-dimensional surface.

### D-09: Kohler scaling

**Claim (verbatim).** "The incomplete Kohler scaling suggests the presence of multiple effective scattering scales." (p. 8)

**Internal evidence.** Low-field curves leave the high-field trend (Fig. 4d). Temperatures are not stated (P-5).

**Literature.** No source needed.

**Alternatives.** Temperature-dependent densities or mobility ratios in a multiband metal, and noise and zero-field subtraction error at MR of 10^-4 to 10^-2, give the same departures.

**Standard practice.** Show the temperatures and ρxx(H,T) curves (P-5).

**Strongest reading.** Kohler's rule is not obeyed over the full data set.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Would settle it:** Hall data versus temperature to separate density changes from scattering-time changes, with the temperature range stated.
- **Summary:** Deviation from Kohler scaling is shown, but several scattering scales are one of several possible causes.

## Group D summary

- Verdicts: 6 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04
- Registry changes made in this phase: none
