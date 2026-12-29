# Group A: Device and design

### A-01: Uniform line without on-chip phase-matching structures

**Check.** Sect. II and Fig. 1 describe 912 nominally identical SNAIL cells with fishbone capacitors and no resonators or periodic modulation. This is a description of the design; whether phase matching is achieved by it is judged under E-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The design as described has no on-chip phase-matching structures.

### A-02: Junction yield near 100 %

**Check.** No count of junctions or devices tested and no yield data appear. The cited works [34], [35] concern the process elsewhere and were not opened.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sect. II, p.3
- **Would settle it:** the number of junctions tested at room temperature and the number that failed.
- **Summary:** The yield figure is asserted without data.

### A-03: Fishbone capacitors match 50 Ω at a working point

**Internal evidence.** No impedance measurement or design value is given. The only related number is 0.5 dB insertion loss at 4–8 GHz (App. A), with no flux stated. Calculation by this review with the App. B values (Ic = 2.1 µA, α = 0.12, Cg = 100 fF): Z = √(L/Cg) is 59 Ω at Φ = 0, 73 Ω at 0.354 Φ0 and 86 Ω at 0.5 Φ0; with Cg = 80 fF (App. C) 66, 82 and 96 Ω. With these model values no flux gives 50 Ω (L is smallest at Φ = 0). The gain spectra of Figs. 2c,d carry large narrow peaks, which impedance mismatch would produce, though other causes are possible.

**Alternatives.** The real Ic or Cg may differ from the model values, in which case the match could hold.

**Strongest reading.** The capacitors are part of the impedance design.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sect. II p.3, App. B p.13, App. C p.15
- **Would settle it:** time-domain reflectometry or S11 at the working flux, with the design Ic and Cg.
- **Summary:** No impedance data; the model parameters imply 59–96 Ω.

### A-04: Edge SNAILs receive 22 % less flux

**Check.** Recomputed: with σ² = −9 mm²/(2 ln 0.85) = 27.7 mm², the chain ends at x = ±3.75 mm give exp(−14.06/55.4) = 0.776, and digitizing Fig. 3b gives 0.775 at both ends and 0.99 at the maximum. It is a property of the fitted model, not a direct measurement (see D-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The number follows from Eq. 2 and Fig. 3.

## Group A summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
