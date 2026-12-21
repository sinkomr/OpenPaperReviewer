# Group E: Resistive tail above Tc

Re-read before this group: Sec. III D (p. 6), Eq. (6), Fig. 6, S6.

### E-01: AL fluctuations matter only within 15 and 32 mK of Tc

**Check.** σAL = e²/(16ħε) = 1.52 × 10⁻⁵ S/ε. A 1% lowering of R needs σAL R□ = 0.01, i.e. ε = 1.52 × 10⁻⁵ × R□/0.01. For R□ = 3.10 Ω, ε = 4.7 × 10⁻³, or 15 mK at Tc = 3.189 K; for 9.98 Ω, ε = 0.0152, or 32 mK at 2.125 K. Both agree with the text. S6's "within 0.3 mK" for σAL ≈ 1/R□ also checks (ε ≈ 1.5 × 10⁻⁴ at 10 Ω). The AL source [43] (C-016) was not opened; the formula is the standard 2D result and was recomputed, not checked against the source.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: BKT transition within about 1 mK of Tc

**Check.** The abstract of Ref. [45] (C-006) states that there is a simple relationship between the BKT temperature and the sheet resistance and that it is compared with broadened transitions of high-sheet-resistance films. The relative depression scales as R□ divided by a resistance of order ħ/e² (≈ 4 kΩ) times a number of order 0.1; for R□ ≤ 10 Ω that gives a few × 10⁻⁴, i.e. about 1 mK at 2–3 K. The exact prefactor is from recollection and was not read in the source; the order of magnitude, which is all the claim needs, is robust.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-03: Excess conductance far above AL, median ratio about 40 and 7

**Check.** Read from Fig. 6(a): for the 122 Å film, Δσ□ ≈ 1.7 × 10⁻² S at ε ≈ 0.065 against σAL ≈ 2.3 × 10⁻⁴ S (ratio about 70), ≈ 2.2 × 10⁻² at ε ≈ 0.034 (ratio about 50), and ≈ 3 × 10⁻⁴ at ε ≈ 0.2 (ratio about 4). For the 90 Å film, about 1.1 × 10⁻³ at ε ≈ 0.1 against 1.5 × 10⁻⁴ (ratio about 7). Medians of about 40 and 7 are consistent with the plotted points. Values read from a log plot by eye.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-04: Onset temperatures

**Check.** Fig. 6(b): the dotted extrapolation of the 122 Å H99 line reaches zero field at about 3.65 K, and the 90 Å line at about 2.35 K, matching 3.66 and 2.36 K. These are 0.47 and 0.235 K above Tc, inside the stated ranges 0.35–0.72 K and 0.08–0.28 K, which S6 obtains from criteria of 97–99% and two Rn backgrounds. The ranges for the two films do not overlap.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-05: Rounding attributed, tentatively, to higher-Tc regions

**Claim (verbatim).** "We attribute the rounding to regions whose Tc lies up to several tenths of a kelvin above the midpoint, further in the 122 Å film than in the 90 Å film. ... Our attribution remains tentative" (Sec. III D, p. 6)

**Internal evidence.** E-01 to E-04 show that the rounding extends far beyond the Gaussian AL range and the BKT shift. The paper lists two reasons for caution: the onset depends on the normal-state background, and the Maki-Thompson (MT) term is not quantified. S6 adds that the 99% line has the slope of the 50% line, while the 97% line has a lower slope, so the critical field of the higher-Tc fraction cannot be determined.

**Literature.** Refs. [47], [48] (MT) and [49] (surface layer in thick V films) were not opened. The excess ratio of about 40 in the 122 Å film, which has the lower sheet resistance and is the cleaner film, is where an MT contribution would be largest; the paper does not estimate the pair-breaking parameter that sets it.

**Alternatives.** (1) MT fluctuation conductivity: not quantified. (2) Normal-state magnetoresistance or a temperature-dependent background: acknowledged. (3) Regions of higher Tc (e.g. near edges, under the bonds, or a distinct surface or interface layer): the paper's preferred reading.

**Standard practice.** P-38 (intrinsic width or Tc spread): argued, with the alternative left open as the paper states.

**Strongest reading.** The rounding cannot be explained by Gaussian AL fluctuations or by the BKT shift; regions of higher Tc are one candidate explanation, MT fluctuations another, and the data do not choose between them. The paper's sentence, with its "tentative", says almost this; the attribution itself is not established.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III D p. 6, Fig. 6, S6
- **Would settle it:** an MT estimate using a pair-breaking rate from the low-field magnetoresistance above Tc, or a local or field-dependent probe that sees a superconducting fraction above the midpoint Tc (e.g. ac susceptibility).

## Group E summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02 (F-02)
- Registry changes made in this phase: none
