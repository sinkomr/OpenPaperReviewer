# Group A: Devices and the edge/bulk separation

### A-01: Hall bars "differing only in their gate dielectrics"

**Claim (verbatim).** "we compare in Figure 1 two six-probe Hall bars fabricated from the same InAs/GaInSb/InAs TQW wafer, differing only in their gate dielectrics" (Sec. 2, p. 3)

**Internal evidence.** Same wafer A is stated in the main text and SI S1 (p. 16). SI S1 also gives the gate stacks: about 100 nm of a 10-period SiO₂/Si₃N₄ superlattice against about 75 nm of HfO₂. So the two stacks differ in material, thickness, and (from Refs. [50] and [43], not opened beyond metadata) in deposition. The HfO₂ bar was also analysed with eight probe configurations and the SiO₂/Si₃N₄ bar with four (SI S3). Different thickness changes the gate-to-well distance (≈ 145 nm against ≈ 120 nm including the 45 nm of barrier and cap), which enters gate screening independently of permittivity.

**Literature.** [43] and [50] were checked as records only (C-008, C-009) and are unverified for the permittivity values.

**Alternatives.** The difference in λ could come from thickness, gate distance, deposition damage, interface-trap density or device-to-device variation. Nothing in the paper separates these.

**Standard practice.** A like-for-like dielectric comparison fixes thickness and processing or reports several devices (P-28, P-20).

**Strongest reading.** Two Hall bars from one wafer carry two different gate stacks.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI S1, p. 16; paper: SI S3, p. 17
- **Would settle it:** a Hall-bar set with matched dielectric thickness and processing, or several devices per stack.
- **Summary:** same wafer, but the stacks also differ in thickness and processing, which SI S1 discloses.

### A-02: Bulk conduction negligible at the CNP

**Claim (verbatim).** "We first verify that bulk conduction is negligible near the charge neutrality point in both devices (bulk conductance is about 1 % or less of the edge conductance, Fig. S1)." (p. 4)

**Internal evidence.** SI S3 gives the fit sensitivity as about 0.2 µS in σb ("Gb ≈ 0.13 µS") and Gedges ≈ 13 and 19 µS. Recomputed: 0.13/13 = 1.0 % and 0.13/19 = 0.7 %. Fig. S1 shows Gb leaving the log scale within ±0.3 V (SiO₂/Si₃N₄) or ±0.1 V (HfO₂) of the CNP, i.e. the bulk is below the resolution, not measured. The statement is therefore an upper bound set by the fit sensitivity, which is what "1 % or less" says. Gedges at the CNP is a minimum that rises to ≳ 100 µS within about 1–2 V.

**Literature.** The method is Ref. [19] (not opened, C-006); the same approach with 45 resistances is in Ref. [12] (C-001), where bulk resistivity in the gap is ≈ 2 MΩ/sq for one bar and above 100 MΩ/sq for another.

**Alternatives.** A bulk path shunting the edges would show as a non-zero Gb; none is resolved.

**Standard practice.** State the sensitivity floor (done in SI S3).

**Strongest reading.** At the CNP the fit finds bulk conductance below its sensitivity, ≤ 1 % of the fitted edge conductance, for both bars at Vg,min = −5 V.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S1 and SI S3, pp. 17–18; C-001
- **Summary:** an upper bound of ≈ 1 % set by the stated fit sensitivity; the floor is disclosed.

### A-03: λ = Ge·h/e²

**Check.** The relation follows from a diffusive edge of resistance (h/e²)·l/λ (SI S3) and is the same relation, λ = Gedge·R_K, that Ref. [46] uses (C-002). Recomputed against the paper: Ge = Gedges·L/2 = 13 µS × 30 µm / 2 = 195 µS·µm, × 25.81 kΩ = 5.0 µm, against 4.95 µm read from Fig. 2a at Vg,min = −5 V; for HfO₂, 19 µS gives 7.4 µm against ≈ 7.2 µm in Fig. 2b. Both agree within the reading uncertainty (± 0.1 µm). That the fitted conduction is helical is not part of this claim and is judged in B-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the formula is the same one the same group uses elsewhere, and the paper's numbers reproduce from it; the original method paper [19] was not opened.

### A-04: Homogeneous edges in the SiO₂/Si₃N₄ device

**Check.** Only four configurations (R03,12, R15,24, R14,23, R14,25) were fitted for this device (SI S3), against eight for HfO₂. A single-Ge fit with two free parameters and four data points per gate voltage leaves two degrees of freedom; edge inhomogeneity is less detectable than in the eight-configuration fit, so the contrast "homogeneous" (SiO₂/Si₃N₄) against "inhomogeneous" (HfO₂) is not like for like. No goodness-of-fit value is given for either device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** fit the HfO₂ bar with only the same four configurations and the SiO₂/Si₃N₄ bar with eight (if wired), and report residuals.
- **Summary:** one Ge fits four configurations, but four configurations are less able to reveal inhomogeneity than eight.

### A-05: HfO₂ uncertainties reflect edge-segment variation

**Check.** The explanation is asserted; no per-segment fit or alternative cause (fit conditioning, noise in nonlocal channels) is shown. Fig. 2b band half-width ≈ 0.8 µm against ≈ 0.1 µm for SiO₂/Si₃N₄ (read ± 0.1 µm).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** separate λ for each edge segment from the eight configurations.
- **Summary:** a plausible cause stated without a per-segment analysis; stays a Minor caveat on the HfO₂ uncertainty.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03 (B-02, B-04, E-05, E-07)
- Registry changes made in this phase: none
