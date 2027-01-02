# 03 Scrutiny, group A: Device, calibration and electrostatics

### A-01: Two regions, one twist angle

**Check.** ED Fig. 1 shows the cut-and-stack sequence and the two outlined regions. That both regions share exactly one angle is a design expectation; only the A-AB angle is shown to be measured (A-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: ED Fig. 1
- **Summary:** Fabrication scheme and micrograph support two regions from one cut flake.

### A-02: Twist angle calibration

**Check.** Recomputed: δθ/θ = δn/(2n) = 0.15/(2×3.90) = 1.9%, giving 0.07°. θ = a·sqrt(√3·nM/2) with a = 3.5 Å gives 3.69°. Calibration was done on A-AB; the A-A angle is assumed equal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: ED Fig. 2b
- **Summary:** 3.8% density uncertainty propagates to 0.07°, as quoted.

### A-03: Record mobility

**Claim (verbatim).** "The obtained μq and μH are the highest value in the tMoTe2 moiré devices so far, demonstrating the high quality of our device." (ED Fig. 2 caption)

**Internal evidence.** The two mobilities recompute correctly: (2.2/1.2)×322/754 = 0.78 m²/Vs; onset 2 T gives 0.5 m²/Vs. No other device's value is listed.

**Literature.** [C-004] reports onset of SdH at about 3 T (D = −5 mV/nm, fan from ν = 1, 300 mK) in its device characterization and quotes monolayer, not moiré-device, Hall mobilities, so it neither confirms nor refutes the superlative. The two onsets are at different fillings.

**Alternatives.** A higher mobility elsewhere that is not cited.

**Standard practice.** A table of prior values with the same definition and filling. (P-14)

**Strongest reading.** µH ≈ 7800 and µq ≈ 5000 cm²/Vs at ν = 1.51 indicate a good device.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 2 caption; C-004
- **Would settle it:** List the literature values measured the same way.
- **Summary:** No comparison with other devices is given.

### A-04: Dipole moment estimate agrees with optics

**Claim (verbatim).** "the effective interlayer electric dipole moment is De≈0.16 e·nm is extracted from the optical measurements (Extended Data Fig. 5), in good agreement with the estimated D≈0.17 e·nm from electrostatics" (p.4-5, p.11)

**Internal evidence.** Methods: De = (ε_hBN/ε_M)·e·t with ε_hBN ≈ 3.7, ε_M ≈ 9, t ≈ 0.7 nm. (3.7/9)×0.7 nm = 0.29 e·nm, 1.7 times the quoted 0.17. The measured slopes in ED Fig. 5 read 0.14-0.16 e·nm and agree with the quoted 0.16.

**Literature.** None needed; arithmetic on the paper's own values.

**Alternatives.** A typographical error in one of ε_hBN, ε_M or t: 0.17 would need ε_M ≈ 15 or t ≈ 0.41 nm.

**Standard practice.** Quoted estimates should follow from quoted inputs. (P-17)

**Strongest reading.** The measured De ≈ 0.16 e·nm stands; the independent electrostatic check does not as printed. The gap values use the measured number, so they are unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.11 formula and parameters
- **Would settle it:** The inputs actually used for the 0.17 estimate.
- **Summary:** The stated formula and inputs give 0.29 e·nm, not 0.17.

## Group A summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
