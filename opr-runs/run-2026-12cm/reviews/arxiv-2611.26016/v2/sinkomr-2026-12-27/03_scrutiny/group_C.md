# Phase 3: Group C, Design applications

### C-01: Design values

**Check.** Recomputed: 2R_H/258 ≈ 100.05 Ω, 78 R_H ≈ 1.007 MΩ, 77528 R_H ≈ 1.0006 GΩ, about 0.998 TΩ, 2R_H/3 ≈ 8604 Ω.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed: 2R_H/258 ≈ 100.05 Ω, 78 R_H ≈ 1.007 MΩ, 77528 R_H ≈ 1.0006 GΩ, about 0.998 TΩ, 2R_H/3 ≈ 8604 Ω.

### C-02: Star-mesh amplification of μ_n

**Check.** Derivatives recomputed: 1761 Ω (arm) and 1936 Ω (shunt); 5.48, 4.80, 7.63 and 5.15 MΩ; 1 MΩ gives 25 and 9 Ω.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Derivatives recomputed: 1761 Ω (arm) and 1936 Ω (shunt); 5.48, 4.80, 7.63 and 5.15 MΩ; 1 MΩ gives 25 and 9 Ω.

### C-03: 100 Ω and 1 MΩ exceed 5σ at n=3

**Claim (verbatim).** "both the 100 Ω and 1 MΩ star-mesh designs already surpass 5𝜎𝜎 at the minimum order 𝑛𝑛 = 3" (p. 14)

**Internal evidence.** Recomputed values agree. The inputs are assumed noise floors, not measurements. The 100 Ω design needs 774 elements, above the 300 benchmark used in the same figure.

**Literature.** No outside test.

**Alternatives.** See B-03.

**Standard practice.** A measured noise floor for each design.

**Strongest reading.** The formula of Eq. 8 exceeds the chosen threshold under assumed inputs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-03
- **Basis:** paper: Fig. 2; SM Sec. 5
- **Would settle it:** Single-fault detection analysis with achieved noise.
- **Summary:** Eq. 8 arithmetic is right (P = 1.5e-7 and 6.9e-10), but it is not a fault probability; a single fault hides with probability 7e-3 and 1e-3.

### C-04: 1 GΩ and 1 TΩ reach 5σ below 300 elements

**Claim (verbatim).** "with higher rotational order (𝑛𝑛 = 5 for 1 GΩ and 𝑛𝑛 = 4 for 1 TΩ) is specifically what achieves > 5𝜎𝜎 confidence while remaining below" (p. 14)

**Internal evidence.** Arithmetic at 100 nΩ/Ω reproduces Fig. 2. With ε ten times larger: ε/μ = 0.57 (1 GΩ) and 0.21 (1 TΩ), P = 0.5(ε/μ)^n = 0.030 and 9.4e-4.

**Literature.** A NIST DSB study quotes standard uncertainties of 1.3 and 1.6 µΩ/Ω for typical 10 and 100 MΩ calibrations [C-007]; see C-07.

**Alternatives.** Noise, drift and leakage at TΩ values.

**Standard practice.** Achieved Type A noise for DSB readings at these values.

**Strongest reading.** If a bridge reached 100 nΩ/Ω repeatability at 1 GΩ and 1 TΩ, Eq. 8 would cross its threshold at the stated n.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-03, C-07
- **Basis:** paper: Fig. 2; SM Sec. 3; C-007
- **Would settle it:** Allan-deviation data for the DSB on 1 GΩ and 1 TΩ loads.
- **Summary:** Rests on a 100 nΩ/Ω floor that is not shown; at 1 µΩ/Ω, Eq. 8 gives P of about 0.03 (1 GΩ, n=5) and 9e-4 (1 TΩ, n=4).

### C-05: 1 MΩ element counts

**Check.** 117 = 3×39 and 17 = 3×3 + 8; both give about 1 MΩ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 117 = 3×39 and 17 = 3×3 + 8; both give about 1 MΩ.

### C-06: Star-mesh is favoured for self-diagnosis

**Claim (verbatim).** "This provides a clear mathematical justification for favoring star-mesh transformations in high-resistance self-diagnosing QHARS" (p. 16)

**Internal evidence.** η_R = 0.54 vs 0.054 at n=3 recomputes. SM Sec. 5 does analyse a shunt fault (μ_n = 9 Ω at 1 MΩ), but such a fault shifts all pair readings equally, so agreement between pairs cannot see it; comparison with nominal (p. 10) can.

**Literature.** None cited.

**Alternatives.** Series-only designs have no shared shunt.

**Standard practice.** Compare single-fault detectability, including the shunt.

**Strongest reading.** Star-mesh uses fewer elements and amplifies faults (9–25 Ω against 1 Ω), so even a single fault hides less often (ε/μ about 1e-3 against 1e-2) if readings are also compared with nominal. The preference survives in that form; the size of the η_R gain does not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Fig. 3, Eq. 9
- **Would settle it:** Single-fault detectability of both topologies, shunt included.
- **Summary:** Fewer elements and larger fault signals favour star-mesh, but η_R uses the all-arms model, and shunt faults need a comparison with nominal, not pair agreement.

### C-07: DSB noise slightly under 100 nΩ/Ω

**Claim (verbatim).** "a dual source bridge is preferred for improved compatibility with the QHARS device (though not explicitly used for the above device), and it can achieve noise levels slightly under 100 nΩ/Ω" (pp. 6–7)

**Internal evidence.** No DSB data in the paper.

**Literature.** [25], abstract and page text: difference between bridges below 1 µΩ/Ω up to 1 TΩ; no 1 GΩ or 1 TΩ noise figure seen [C-008]. A NIST DSB study reports µΩ/Ω-level uncertainties at 10–100 MΩ [C-007]. [26] not reached; the full text of [25] was behind a login.

**Alternatives.** Short-term noise can be far below a comparison difference.

**Standard practice.** Quote the achieved noise with resistance value, voltage and averaging time.

**Strongest reading.** A DSB may have low short-term noise at some values; the paper does not show it at 1 GΩ–1 TΩ.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** C-007; C-008
- **Would settle it:** The passage in [25] or [26], or DSB data, giving noise at 1 GΩ and 1 TΩ.
- **Summary:** The cited support could not be read: the opened part of [25] gives bridge agreement below 1 µΩ/Ω, not a noise floor, and [26] was not reached.

### C-08: 300-element benchmark

**Claim (verbatim).** "a soft engineering fabrication limit of 𝐷𝐷𝑇𝑇 ≈ 300 Hall elements, per recently demonstrated high-uniformity EG arrays [32]" (p. 13)

**Internal evidence.** 100 Ω at n=3 uses 774 elements.

**Literature.** He et al. report a 236-element array [C-001].

**Alternatives.** Not applicable.

**Standard practice.** State the benchmark as demonstrated.

**Strongest reading.** Arrays of a few hundred elements have been demonstrated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: Fig. 2(a)
- **Would settle it:** Cite a ≥300-element array or state 236.
- **Summary:** [32] demonstrates 236 elements, so 300 is an extrapolation; Fig. 2(a) also omits the limit although 100 Ω needs 774 elements.

### C-09: Single-element four-reading test passes 5σ

**Claim (verbatim).** "And this result is stronger than 5σ (≈ 99.99994 %), marking a deep compatibility between historical practice and proposed adoption of the SPQR criterion." (SM Sec. 6)

**Internal evidence.** 1/√3 × (6.45e-4)^2 = 2.4e-7; exact 0.75 × (6.45e-4)^2 = 3.1e-7, still below 5.7e-7. ε comes from the array chip.

**Literature.** None.

**Alternatives.** See B-03.

**Standard practice.** Use data from a single Hall bar.

**Strongest reading.** Under the paper's formula and inputs the value passes its threshold.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-03
- **Basis:** paper: SM Sec. 6
- **Would settle it:** Apply to measured single-device data.
- **Summary:** Arithmetic holds (2.4e-7; exact volume 3.1e-7), but it borrows the array ε, sets μ = 1 Ω and uses no single-element data.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
