# Phase 3: Group C, TLS parameters

### C-01: TLS T1 from the swap fit

**Claim (verbatim).** "In the dressed-state picture, we fit the coherent swap oscillations to extract the TLS energy-relaxation time." (Abstract)

**Internal evidence.** At δω = 0 eq. S3 gives Γa = Γ1/2 for any Markovian dressed-state rate (checked algebraically), so T1TLS = (2/Trelax − 1/T1Q)⁻¹. Fig. S2 values recompute: 1.05 µs and 23.6 µs.

**Literature.** Consistent with ref. [19] [C-008].

**Alternatives.** A selected slice off resonance biases the result upward: for Γ1TLS ≫ Γ1Q eq. S3 gives an overestimate of about 1/(1 − |cos ξ|), up to about 1.5 for a half-step (0.05 MHz) error at 2g/2π = 0.15 MHz. This matters only for the smallest couplings.

**Standard practice.** No independent T1TLS measurement is offered; the paper explains why iSWAP protocols are impractical here (P-3). Optional.

**Strongest reading.** As written, for on-resonance slices.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: S1, S2; Fig. S2; C-008
- **Summary:** The resonance relation Γrelax = Γ1/2 is right and two regimes are shown.

### C-02: Example T1TLS and its error

**Check.** (2/30 − 1/380)⁻¹ = 15.6 µs. σ = T1TLS²·2σ(Trelax)/Trelax² = 243 × 6/900 = 1.6 µs. S1 says only the Trelax error is propagated, while the Fig. 4 caption says the T1Q uncertainty is included; T1Q adds a negligible amount here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 3–4; S1
- **Would settle it:** The unrounded inputs or the stated error formula.
- **Summary:** The value recomputes (15.6 µs); the quoted inputs give ± 1.6 µs, not ± 3.

### C-03: Range of 2g and T1TLS

**Check.** Both ratios exceed 100 in Fig. 4(a). The upper end of T1TLS rests on a point with a very large error bar; without it the range is about 110.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Summary:** 2g/2π spans about 0.11–21 MHz; T1TLS about 1–210 µs.

### C-04: Median TLS T1 of 10 µs at weak coupling

**Claim (verbatim).** "These Rabi chevrons reveal coherent TLSs with a median energy-relaxation time of 10 µs, at coupling strengths previously associated with incoherent TLSs." (Abstract)

**Internal evidence.** Digitising 107 of the 118 points of Fig. 4(a) (overlaps hide the rest) gives a median of 9.5 µs and a median 2g/2π of 0.55 MHz.

**Literature.** Barends et al. describe incoherent defects with g/2π of about 0.2 MHz and up [C-005]; ref. [12] finds most such dips incoherent and a few percent coherent [C-001].

**Alternatives.** The median is of detected TLSs, which the detection condition biases to long T1; the paper states this. Marginal detections (B-03) could shift it.

**Standard practice.** No uncertainty or sensitivity to the acceptance rule is given (P-2). Optional for a rounded median.

**Strongest reading.** As the median of the accepted fits.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a); C-005; C-001
- **Summary:** The digitised median is 9.5 µs, and sub-MHz surface defects were mostly reported as incoherent.

### C-05: Couplings ten times weaker than junction TLSs

**Check.** The digitised median 2g/2π is 0.55 MHz against several MHz and up for the shaded ranges, but about 12 of 107 points exceed 3 MHz and several fall inside the shading.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Would settle it:** Saying 'typically'.
- **Summary:** True of the typical defect; about one in ten lies inside the shaded junction-TLS ranges.

### C-06: Slower and longer-lived than earlier swaps

**Check.** Against strongly coupled TLSs, as worded: 0.32 MHz is more than ten times below the couplings of [14], [18]; Tosc = 9 ± 3 µs exceeds by about ten the longest coherence read (0.91 µs TLS T2* in [14]) [C-003, C-004]. Those are TLS coherence times, not swap-envelope times.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003; C-004
- **Summary:** Shalibo's TLS coherence is at most 150 ns and Chen's quoted T2* 0.9 µs; swaps there are MHz.

### C-07: Sample: 16 qubits, 5 chips, 118 chevrons

**Check.** 3+7+3+3 = 16; 35+26+15+42 = 118; 25+18+14+31 = 88 = 118 − 30.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1
- **Summary:** Table S1 sums to 16 qubits, 118 TLSs and 88 resolved.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
