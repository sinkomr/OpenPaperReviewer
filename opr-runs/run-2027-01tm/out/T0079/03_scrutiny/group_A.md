# Group A

### A-01: A-type order, TN = 19 K

**Check.** Liu et al. (C-002) report the same propagation vector and TN for their AFM crystal, and the reproduced Bragg intensity in Fig. A1 vanishes near 19 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the cited refinement and Fig. A1.

### A-02: Composition of the AFM sample

**Check.** C-002 gives (Mn0.588Sb0.412)(Sb0.871Mn0.129)2Te4 for its TN = 19 K crystal, as quoted. Note (P-10): the paper does not say that the co-aligned INS crystals come from the refined batch, and C-002 shows composition depends on growth temperature; p and q in every model rest on this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Quoted composition matches the source.

### A-03: "Pure antisite mixing with 1 − p ≃ 3q"

**Claim (verbatim).** "q = 0.13 MnSb impurity concentration to represent pure antisite mixing with 1 − p ≃ 3q" (Sec. IV.C)

**Internal evidence.** Each formula unit has one Mn-layer site and two Sb-layer sites. Mn-Sb exchange that conserves Mn moves 2q Mn per formula unit, so pure antisite mixing means 1 − p = 2q = 0.26. The simulation uses 1 − p = 0.42: total Mn = p + 2q = 0.588 + 0.258 = 0.846 per formula unit, a 15% Mn deficiency.

**Literature.** The composition is that of C-002, which itself describes Mn-Sb mixing with nonstoichiometry.

**Alternatives.** Not applicable: arithmetic.

**Standard practice.** P-9: departs.

**Strongest reading.** The values p = 0.588 and q = 0.129 match the refinement; they describe antisite mixing plus about 0.15 Mn vacancies per formula unit, not pure mixing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II.A composition; Sec. IV.C
- **Would settle it:** Correct the sentence to "antisite mixing plus Mn deficiency".
- **Summary:** 1 − p = 3q implies a Mn deficit; pure mixing requires 1 − p = 2q.

### A-04: Data openly available

**Claim (verbatim).** "The data that support the findings of this article are openly available here [49]" (Data availability)

**Internal evidence.** Reference [49] ends "[Link Here]": there is no repository, identifier or address in v1.

**Literature.** None needed.

**Alternatives.** An unfilled placeholder in a preprint is the ordinary explanation; it does not make the data available.

**Standard practice.** P-1: departs. No code statement either.

**Strongest reading.** A data deposit is intended.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Data availability; Ref. [49]
- **Would settle it:** A working repository identifier for the reduced INS data and the simulation scripts.
- **Summary:** The data link is a placeholder.

## Group A summary

- Verdicts: 2 Supported, 0 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
