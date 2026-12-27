# Group A: Sample, measurement and reconstruction set-up

### A-01: Operating point 310 K inside the equilibrium skyrmion phase

**Check.** The material paper [55], read in its arXiv version [C-002], reports that the skyrmion phase "is most pronounced at a temperature of 310 K" and persists between 100 Oe and 450 Oe (0.010–0.045 T), with the transition onset at 320 K. The fields used here, 0.015–0.035 T at 310 K, lie inside that window. The PSI phase diagram mentioned on p. 11 is not shown, but [55] covers the point.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 310 K and 0.015–0.035 T lie inside the skyrmion window reported in [55].

### A-02: Neutron wavelength 8 Å

**Claim (verbatim).** "…performed on GP-SANS … for a wavelength of 8 Å." (Results, p. 3)

**Internal evidence.** The supplement (p. 11) states "a central wavelength of 10 Å" with Δλ/λ ≈ 0.13, and says that "These instrument parameters were consistent across all measurements". The two values cannot both describe the same measurement. Recomputation: if the reduction used the wrong wavelength, q = 4π sin(θ/2)/λ scales by 10/8, so q0 = 0.0052 Å⁻¹ and the real-space scale (period 121 nm, lattice constant 140 nm, voxel 14.8 nm) would be off by 25 %. The ratio of the period to the value reported for this material is not given in this paper, so the error cannot be located from the paper alone.

**Literature.** No reference addresses this.

**Alternatives.** A typographical error in one place is the ordinary explanation; the reduction software normally takes the wavelength from the instrument record.

**Standard practice.** One stated wavelength, with the q calibration (P-5, P-16).

**Strongest reading.** One of the two stated wavelengths was used; which one is not established.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 ("8 Å"); paper: Supp. p. 11 ("10 Å")
- **Would settle it:** a statement of the wavelength used, and confirmation that q0 was reduced with it.
- **Summary:** The main text gives 8 Å and the supplement 10 Å for the same measurements.

### A-03: Angular range ±10° and ±5°

**Check.** A statement of the acquisition, consistent with the main text's two axes (p. 3) and the schematic in Supp. Fig. 1. Its consequence for depth resolution is assessed under B-01 and C-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Acquisition parameter stated consistently; its implications are treated in B-01.

### A-04: Voxel size 14.8 nm and volume 1.9 × 1.9 × 7.6 µm

**Check.** Recomputed: dx = 2π/(3.3 µm⁻¹ × 128) = 14.87 nm; 128 × 14.87 nm = 1.90 µm; 512 × 14.87 nm = 7.62 µm. All agree. The reconstruction shown in Supp. Fig. 1 measures ≈ 3.8 ± 0.5 µm tall against its 1 µm scale bar (open question Q-9), which may be a sub-volume and does not affect the arithmetic.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The voxel size and volume follow from the stated inputs.

### A-05: Zeeman weight h tuned so that ⟨mz⟩ matches susceptibility

**Claim (verbatim).** "The selected values of h were chosen such that the average magnetization, ⟨mz ⟩, computed from the reconstruction matched those estimated from DC susceptibility measurements in [4]." (Supp. p. 13)

**Internal evidence.** Only the range "⟨mz⟩ = 0 to ⟨mz⟩ = −0.66" from 0 T to 0.035 T is given. Neither the target nor the achieved ⟨mz⟩ for each of the four reconstructed states is reported, nor the values of h. The reconstructed slices in Fig. 3 show a background with mz ≈ +1 and reversed cores, the opposite sign to the stated negative ⟨mz⟩ (open question Q-8); this is probably a sign convention, but it is not stated.

**Literature.** [55] [C-002] reports susceptibility; I did not find tabulated ⟨mz⟩ values in its arXiv text.

**Alternatives.** None needed: the issue is missing reporting.

**Standard practice.** [21] [C-001] reports, per reconstruction, the h value, starting and final ⟨mz⟩ (its Table 1). That is what P-3 and P-9 ask for.

**Strongest reading.** h was tuned to some target ⟨mz⟩; the match is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supp. p. 13; C-001
- **Would settle it:** a table of h, target ⟨mz⟩ and reconstructed ⟨mz⟩ for each state, with the sign convention.
- **Summary:** The ⟨mz⟩ matching is asserted; no per-state values of h or ⟨mz⟩ are given.

## Group A summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04 (resolution estimates in B and C)
- Registry changes made in this phase: none
