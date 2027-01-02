# Group B: Samples, bands and measurement

### B-01: hybrid band structure

**Check.** Fig. 1c and Ref. [21] (single-valley Dirac cone plus lateral heavy-hole valleys) agree [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005; paper: Fig. 1c
- **Summary:** Consistent with Ref. [21] and Fig. 1c.

### B-02: heavy-hole density of states dominates

**Check.** Recomputed: D_hh/D_d = mh v²/ε = (0.15×9.11×10⁻³¹ kg)(7×10⁵ m/s)²/(15 meV×1.602×10⁻²² J/meV) ≈ 28, times the valley number if counted (Ref. [21] uses two valleys [C-005]). The quoted 1.5 meV window is of the right order for the gate range only with more than one valley or band-tail broadening; the paper does not state the valley number.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. (11)–(13); C-005
- **Summary:** mh v²/ε ≈ 28 from the stated parameters.

### B-03: asymmetric peak from pinning

**Check.** Fig. 1d: hole-side resistance stays several times above the electron side. A large heavy-hole density of states pins the chemical potential on that side (B-02); Ref. [21] gives the same picture [C-005]. No direct measurement of µ is made here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; C-005
- **Summary:** Fig. 1d shows the asymmetry; pinning follows from the large heavy-hole density of states.

### B-04: excitation current

**Claim (verbatim).** "The measurement approach employed low-frequency AC excitation (1-10 nA, 1-27 Hz) to minimize noise, with four-probe configurations" (Sec. III, p. 2)

**Internal evidence.** Asserted.

**Literature.** The paper's own Zenodo record says "The current was 10^-7 A" for all four files [C-006]. With I = 100 nA, Vxx(W/L) reproduces Fig. 2a (sample A, W/L = 0.5: 0.60 to 3.65 kΩ) and Fig. 4a (sample B, W/L = 0.2: 0.82 to 3.83 kΩ). With 1–10 nA the resistivities would be 10 to 100 times those plotted.

**Alternatives.** The 1–10 nA may be carried over from earlier work: Ref. [21] states the same range [C-005].

**Standard practice.** Report the current actually used (P-7).

**Strongest reading.** Four-probe low-frequency AC measurement at 100 nA.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006; paper: Figs. 2a, 4a
- **Would settle it:** Correct the current in Sec. III or in the record.
- **Summary:** The deposit states 100 nA, and only that value reproduces the plotted resistivities.

### B-05: working gate voltage and density

**Claim (verbatim).** "at a fixed gate voltage Vg − VCNP = 3.4 V, corresponding to a total carrier density P = 3.2×1011 cm−2" (Sec. IV, p. 3)

**Internal evidence.** 0.95×10¹¹ cm⁻²V⁻¹ × 3.4 V = 3.23×10¹¹ cm⁻². Fig. 1d and Sec. IV put the hole side at Vg − VCNP < 0.

**Literature.** Not needed.

**Alternatives.** Sign typo, repeated for sample B.

**Standard practice.** P-7.

**Strongest reading.** Vg − VCNP = −3.4 V, P = 3.2×10¹¹ cm⁻².

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 1d; Sec. III
- **Would settle it:** Fix the sign.
- **Summary:** Magnitude is right; for hole transport the sign must be negative.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: none
