# Group D: Response speed

### D-01: ten times faster than ETF-TES mode

**Claim (verbatim).** "The measured time constant was 445 ns, approximately ten times faster than that in the ETF-TES mode" (p. 3)

**Check.** 4.82 µs / 0.445 µs = 10.8 against the 6 mK value of Table I. The 445 ns is L/Rs at 21.4 mΩ (A-04); at 2.13 mΩ it would be about 4.6 µs, so the factor describes the circuit chosen. The sentence that follows, on a behaviour different from SSPDs, does not follow from it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I, Sec. III B
- **Summary:** The ratio is arithmetically right for the 21.4 mΩ shunt.

### D-02: vortex velocity from NbC

**Check.** The arXiv version of [17] [C-002] reports 10–15 km/s in a directly written Nb-C strip, under applied field near the flux-flow instability; "approximately 10^4 m/s" is faithful. Applying it to Ti/Au at 0.1 K is the paper's own assumption, judged in D-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** The cited velocity matches the source.

### D-03: sub-nanosecond intrinsic response achievable

**Claim (verbatim).** "…the measured response time is limited by the readout circuit bandwidth, suggesting that sub-nanosecond intrinsic timescales are achievable through circuit optimization" (p. 8)

**Internal evidence.** The bandwidth limit is shown (A-04). The 800 ps is w/v with v borrowed from Nb-C. No measurement below the microsecond scale of the intrinsic step. The paper's slow component (B-06) and the 4.82 µs thermal time are not addressed.

**Literature.** [C-002] is a different material, field and drive.

**Alternatives.** Recovery limited by thermal relaxation or by kinetic inductance of the film.

**Standard practice.** One faster readout point, or a rise-time bound.

**Strongest reading.** The present decay time is set by L/Rs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III B; C-002
- **Would settle it:** Pulses recorded with larger Rs or a GHz amplifier.
- **Summary:** The circuit limit is shown; sub-nanosecond operation is a borrowed estimate.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
