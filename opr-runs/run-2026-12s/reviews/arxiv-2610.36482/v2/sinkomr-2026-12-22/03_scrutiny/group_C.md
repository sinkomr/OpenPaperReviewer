# Group C: Length scales

### C-01: coherence-volume energy

**Check.** With the paper's inputs, n(Δ/E_F) = 1e22 × 2e-4 = 2e18 cm⁻³; times (1e-5 cm)³ = 2000 pairs-equivalents; times 1 meV = 2 eV, not 1.0 eV (P-10). The conclusion U ≫ Δ is unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 4-5
- **Summary:** The arithmetic gives 2 eV.

### C-02: coherence length from v_F

**Claim (verbatim).** "Thus, from the calculation made in 8 we come to a value inξ ≈ 1220 Å, which is a typical value for LTSC's." (Eqs. 6-8, p. 14-15)

**Internal evidence.** Eq. 6 with v_F = 1e6 m/s and 2Δ = 3.5 k_B T_c gives ξ T_c = 1.38 µm K, or 168 nm at 8.2 K, not 122 nm (1220 Å).

**Literature.** Clean bulk Nb has ξ0 = 39.9 ± 2.5 nm [C-007], three to four times smaller.

**Alternatives.** The v_F used is not a measured value for these grains; impurity scattering would shorten ξ further.

**Standard practice.** Use a sourced v_F and state clean or dirty limit (P-16).

**Strongest reading.** Eq. 6 is a standard BCS estimate.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 6-8; C-007
- **Would settle it:** ξ from the measured slope of H_c2 near T_c.
- **Summary:** The number does not follow from the inputs and far exceeds Nb's coherence length.

### C-03: 21 Å difference

**Check.** 1430 Å − 1220 Å = 210 Å, and 1220 Å is the paper's own Cu-Nb estimate, not pure Nb. Eq. 6 gives a zero-temperature length, so inserting T_cJ does not give ξ(T_cJ) (P-10).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 8-10
- **Summary:** Arithmetic and the comparison are wrong.

### C-04: coherence lengths from H_c2

**Check.** Φ0/(2πμ0H) with H = 1.5 T and factor (1 − 2/8.2) gives ξ = 12.9 nm (129 Å), not 187.5 Å; with H = 199.25 Oe it gives 112 nm, not 1248 Å. Eqs. 13-14 are blank. Applying an H_c2 relation to an intergranular field H_c2J has no stated basis (P-10).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 11-14
- **Summary:** The stated equation does not give the stated values.

### C-05: ξ, λ, κ near pure Nb

**Claim (verbatim).** "we will realize that there are very small differences in the values ofλ ( T ) ξ ( T )and κ ( T )" (Eqs. 15-18, p. 19)

**Internal evidence.** κ = 535.94/187.5 = 2.858 is arithmetic on ξ that does not follow from Eq. 12 (C-04) and λ0 = 535 Å, the mean of an assumed-density estimate and a table value; no λ is measured.

**Literature.** Clean Nb has κ = 0.70 ± 0.05 [C-007], so 2.9 is about four times larger, not a very small difference.

**Alternatives.** Dirty-limit Nb can have larger κ, but that is not argued from data.

**Standard practice.** Measure λ, or do not quote κ as a result (P-7).

**Strongest reading.** An order-of-magnitude estimate of λ.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 11-18; C-007
- **Would settle it:** Independent λ and H_c2(T) measurements.
- **Summary:** κ is not measured and differs greatly from clean Nb.

### C-06: coupling energy E_J

**Claim (verbatim).** "from the results calculated in equations 32, 33, 34 and 35 of items 1 and 2, we establish the … following relations" (Sec. III, Eqs. 31-37, p. 28)

**Internal evidence.** Eqs. 32-33 use 7.31-7.64 K as T_cJ from M×T at 15-150 Oe. Figs. 1-2 give T_cJ = 6.5-7.01 K at those fields; 7.31-7.64 K are the T_c(H) labels of Figs. 3-6. Setting E_J = k_B T_cJ only rewrites a temperature in joules.

**Literature.** Textbook order-of-magnitude criterion for a Josephson array.

**Alternatives.** Not applicable.

**Standard practice.** Compare with E_J from measured I_c and junction number (P-9, P-10).

**Strongest reading.** k_B T_cJ of 6-7 K is about 9e-23 J.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 31-37; Figs. 1-6
- **Would settle it:** Redo with the T_cJ values of Figs. 1-2.
- **Summary:** Wrong temperatures enter the magnetization-based E_J.

## Group C summary

- Verdicts: 0 Supported, 0 Partially Supported, 0 Unsupported, 6 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
