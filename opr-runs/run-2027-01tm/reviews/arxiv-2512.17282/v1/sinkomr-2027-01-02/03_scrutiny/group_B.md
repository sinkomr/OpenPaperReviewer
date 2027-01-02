# Scrutiny, group B: Zero-field µSR

### B-01: ZF fit parameters

**Check.** The 0.05 K and 4 K spectra overlap. Reading the inset, Δ differs by 0.0010(7) µs⁻¹ and Λ by 0.0004(7) µs⁻¹. Neither is significant.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Summary:** Spectra overlap; Δ and Λ differ by no more than about 1.5 combined errors.

### B-02: Bound on the spontaneous field

**Claim (verbatim).** "δ∆ = 0.0007(4) for SnAs … The calculated magnitude of the spontaneous field is 0.012(3) Oe" (II.d)

**Internal evidence.** Calculation: √2 δΔ/γµ with γµ = 8.516×10⁸ rad s⁻¹ T⁻¹ gives 1.16×10⁻⁶ T = 0.012 Oe for δΔ = 0.0007 µs⁻¹, and 0.0066 Oe for its error 0.0004 µs⁻¹. The inset points differ by about 0.0010 µs⁻¹ (read from the axis), which gives 0.017 Oe.

**Literature.** A comparable study states an upper limit instead [C-005].

**Alternatives.** Rounding of δΔ cannot turn ±0.007 into ±0.003.

**Standard practice.** State an upper limit with its confidence level (P-13).

**Strongest reading.** Any spontaneous field is at most a few hundredths of an oersted.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: II.d, Fig. 2 inset
- **Would settle it:** Tabulated ZF fit parameters and a stated upper limit.
- **Summary:** Propagating ±0.0004 gives ±0.007 Oe, not ±0.003; the inset shows δΔ near 0.0010.

### B-03: Time-reversal symmetry preserved

**Claim (verbatim).** "Zero-field (ZF) µSR data reveal that this system is a time-reversal invariant superconductor" (Abstract; II.d)

**Internal evidence.** ZF spectra above and below Tc overlap (B-01). The null bounds any spontaneous field at roughly 0.02–0.03 Oe, from the B-02 numbers; field compensation is quoted as 1 µT, and the normal-state spectrum serves as the reference.

**Literature.** Kataria et al. [C-005] draw the same conclusion from the same kind of null for another compound, and note that fields below their limit cannot be excluded.

**Alternatives.** A state breaking time-reversal symmetry with a very small moment, or one with spontaneous fields cancelling at the muon site, would not be seen. The paper does not state this limit; it is inherent to the method.

**Standard practice.** State an upper limit (P-13). Only two temperatures are compared, which is enough for a bound.

**Strongest reading.** The claim in its conventional sense: no time-reversal-symmetry breaking is detected at the sensitivity of the measurement.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Summary:** No spontaneous field is detected between 4 K and 0.05 K, the usual meaning of this statement.

### B-04: TRS and Sn valence

**Claim (verbatim).** "The preserved time-reversal symmetry indicates a single valence state of Sn, as valence fluctuations could lead to an unconventional superconducting ground state" (II.d; also I and III)

**Internal evidence.** No measurement of the Sn valence is made. The step from preserved time-reversal symmetry to a single valence assumes mixed valence would break it; no argument for that is given, and negative-U pairing mediated by valence skipping can be spin singlet and time-reversal invariant.

**Literature.** The paper's ref. [41] itself reports preserved time-reversal symmetry in valence-skipped AgSnSe2 from ZF-µSR [C-005]. Wang et al. report a single Sn valence in SnAs [C-004, abstract only; the abstract ties it to the single crystallographic Sn site], and Bezotosnyi et al. describe that result as experimental [C-001].

**Alternatives.** Time-reversal-invariant pairing is expected for either valence picture.

**Standard practice.** A valence-sensitive probe (P-5).

**Strongest reading.** The ZF result does not argue for mixed valence and does not test it. The single valence of Sn rests on earlier work.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: II.d; C-005; C-004; C-001
- **Would settle it:** Core-level spectroscopy or Mössbauer on these crystals.
- **Summary:** A valence-skipped superconductor can also preserve time-reversal symmetry, so the null does not discriminate.

## Group B summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
