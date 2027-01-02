# Group B: Detection and linear regime

### B-01: Duffing fit

**Check.** The solid curves follow the up-sweep data and the down-sweep jump in Fig. 1e with two free parameters (β = 8.7, η*/2π = 9.2 MHz), which footnote 30 states are not computed from h1. The attribution of the extra width to four-wave mixing is not tested and is not part of this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two-parameter curve describes the +15 dBm data.

### B-02: Kerr effect is the leading nonlinearity

**Check.** The shift grows linearly with drive frequency along the up branch (P-4). The review checked heating as an alternative: absorbed power of order 0.1-1 mW into the GGG substrate (thermal resistance about 1/(4κa) ≈ 400 K/W) gives of order 0.1-0.4 K at +15 dBm, hence at most a few MHz of the 80-87 MHz shift; at −7 dBm it is negligible. These are order-of-magnitude estimates with assumed κ ≈ 7 W/(m K) and dMs/dT ≈ 0.2 %/K, not checked against a source.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The foldover shape and size fit a Kerr shift; heating is too small by estimate.

### B-03: line detected at −7 dBm

**Check.** In the embedded Fig. 1e image the black points dip by about 7 ± 1 µT near 0.860 GHz, against a scatter of about 0.6-1 µT in 1.8 MHz bins away from resonance (P-9). The dip is visibly asymmetric.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A clear dip is present in the −7 dBm trace.

### B-04: 2 MHz Lorentzian width

**Claim (verbatim).** Registry B-04 (p. 3).

**Internal evidence.** No fit curve, residual or uncertainty is shown (P-2). The annotation "η/π ≈ 4 MHz" in Fig. 1e matches. The −7 dBm dip rises slowly and falls steeply, unlike a Lorentzian; by the paper's own relations its Kerr shift is 0.6 MHz (drive calibration) to 2 MHz (7 µT through Eqs. 1 and 3), comparable with η (P-12).

**Literature.** The abstract of the cited disk study [C-003] gives no linewidth.

**Alternatives.** Power or Kerr distortion of the line; noise-limited width.

**Standard practice.** Show the fit and the width at two or more powers.

**Strongest reading.** The half width is a few MHz, about 2 MHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 1e; C-003
- **Would settle it:** The fitted line with uncertainty at −7 dBm and at one lower power.
- **Summary:** Width of a few MHz is visible; the fit behind 2 MHz is not shown and the line is asymmetric.

### B-05: detection down to θ ≈ 1°

**Claim (verbatim).** Registry B-05 (p. 2; abstract).

**Internal evidence.** The weakest drive shown is −7 dBm (B-03). No datum is labelled 1°, and no noise-equivalent angle is derived (P-9, P-10). Scaling the calibration (h1 = 1.5 µT) gives γµ0h1/η = 1.25° on resonance. The measured dip of 7 µT, put through Eq. (1) with the J0 profile (coefficient 0.053, reproduced by the review), gives θ0 = 2.3°; with a flat profile 3.1°. At θ0 = 1° Eq. (1) predicts 1.4 µT, one to two times the binned scatter, and a Kerr shift {θ = 0.72°} of 0.4 MHz (0.74 MHz without the profile factor), against the stated 1 MHz.

**Literature.** See B-06.

**Alternatives.** Not an artefact question: the issue is which angle the smallest detected signal corresponds to.

**Standard practice.** Quote a measured noise floor and convert it with an uncertainty.

**Strongest reading.** A line is detected at a cone angle of roughly 1-3°, depending on which of the paper's two calibrations is used; extrapolating the noise suggests 1° might be reachable with averaging.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e, Eqs. (1), (3), p. 3
- **Would settle it:** A power series down to the noise floor with the field-derived θ and its uncertainty at each power.
- **Summary:** Smallest demonstrated signal corresponds to about 1.2° by drive calibration but 2.3° by the paper's Eq. (1).

### B-06: far below previously reported values

**Claim (verbatim).** Registry B-06 (p. 2).

**Internal evidence.** No values from refs 20-23 are quoted.

**Literature.** Ref. 23 [C-001] measures cone angles from the change of static dipolar field with NV centres down to about 2° (2.0 ± 0.5°, Fig. 5k of the arXiv version, read from the plot; its smallest drive, not a stated floor), states that the response is linear in drive for the lowest four amplitudes, and needs no frequency matching. Ref. 20 [C-002] already detected the drive-induced change of a disk's stray field far from the NV resonance; it reports no cone-angle floor that the review found. Ref. 22 [C-007] discusses angles of 0.1-15° in a BLS study of waveguides and ref. 21 [C-008] (abstract) angles above 10°; neither is a detection floor comparable to this one.

**Alternatives.** "Previously reported" may mean the angles typically quoted in the nonlinear studies (refs 21, 22); that reading does not cover ref. 23.

**Standard practice.** Compare against the best prior detection floor with numbers (P-10).

**Strongest reading.** The angle reached here is below ref. 23's smallest by at most a factor of two: about 1.6 by the paper's drive calibration (1.25°), none by its Eq. (1) (2.3°), 2 if 1° is taken as claimed. "Far below" is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Would settle it:** A table of the smallest angle and integration time in each of refs 20-23 beside this work.
- **Summary:** Ref. 23 already reports about 2° in the linear regime; a margin of "far below" over it is not shown.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05
- Registry changes made in this phase: none
