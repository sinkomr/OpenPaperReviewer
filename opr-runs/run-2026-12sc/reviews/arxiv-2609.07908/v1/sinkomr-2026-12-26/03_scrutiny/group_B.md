# Group B

### B-01: Steady-state response formula

**Claim (verbatim).** "The magnitude of the steady-state perpendicular magnetization is given by Mxy = λ(ω0 − ωa )Mz Ωa" (Sec. I, Eq. (1))

**Internal evidence.** For Bloch spins, on resonance and unsaturated, Mxy = Mz Ω T2. A unit-area Lorentzian with that width has λ(0) = T2/π if normalized over angular frequency and 2T2 if over ordinary frequency. So Eq. (1) as written needs a factor π (angular) or 1/2 (ordinary) in front of λ. Fig. 4's axis indicates ordinary frequency. Eq. (1) also keeps only one lineshape component, while a PSD search responds to both quadratures (|Mxy|).

**Literature.** Ref. [58] writes the inhomogeneous response as M = u M0 Ω T2 with u ≈ π h(ω)/T2, i.e. M = π h M0 Ω with h the angular-frequency distribution [C-001].

**Alternatives.** A different definition of Ωa or λ could absorb the factor; none is given.

**Standard practice.** State the normalization and the frequency variable (P-11).

**Strongest reading.** Mxy is proportional to λ, Mz and Ωa; the prefactor is not as written.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), Fig. 4; C-001
- **Would settle it:** The formula actually coded, with units of λ.
- **Summary:** The prefactor is off by π or 2 depending on the unstated frequency variable, which can move g_d by the same factor.

### B-02: Weak-drive regime

**Check.** With Ω ≈ 2 rad/s at g_d = 4e-4 (from the paper's E*, ρDM) and T1 = 17 s, T2* = 30 µs, Ω²T1T2 ≈ 2e-3 even taking T2* as the homogeneous time, so saturation is negligible. Ref. [58] showed linear response at small drive [C-001] (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II; C-001
- **Summary:** Order-of-magnitude estimate confirms negligible saturation.

### B-03: Axion coherence time

**Check.** Ref. [56] Eq. (15) gives τc = 2ħ/(ma v0²), about 0.12 s at 4.8 MHz for v0 = 220 km/s, and notes an ambiguity of up to 2π [C-005]. 60 ms is within it, and either value lies far between T2* and the 30 s block.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-005
- **Summary:** Order of magnitude follows the cited lineshape work.

### B-04: Dark-matter density value

**Claim (verbatim).** "the estimated dark matter energy density is approximately ρDM = 21 m2a a20 ≈ 3.6 × 10−42 GeV4" (Sec. I, p.1)

**Internal evidence.** 1 GeV/cm³ = 7.68e-42 GeV⁴, so 3.6e-42 GeV⁴ is 0.47 GeV/cm³.

**Literature.** The cited Graham and Rajendran paper uses ρDM ∼ 0.3 GeV/cm³ (2.3e-42 GeV⁴) [C-004]. Ref. [58] uses 3.6e-42 [C-001].

**Alternatives.** A convention carried from the earlier CASPEr analysis.

**Standard practice.** State the density adopted and its source (P-6).

**Strongest reading.** The limit assumes 0.47 GeV/cm³. At 0.3 GeV/cm³ it would be weaker by sqrt(0.47/0.3) = 1.25; at 0.4, by 1.08.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. I; C-004
- **Would settle it:** A statement of the local density adopted.
- **Summary:** The cited source gives a density 1.6 times lower than the quoted number.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
