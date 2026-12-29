# Scrutiny, group E: DFT

### E-01: Ground state among five configurations

**Check.** Within one 80-atom SQS, fixed U and five initial configurations, (i) is lowest by 63-86 meV/f.u. Stated as a calculation this is shown; other disorder realizations and U values were not tested, and Ref. [15] used different U (5.5, 3.0 eV) [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Table III shows configuration (i) lowest within the model.

### E-02: DFT half-metal at x = 0 and 0.5

**Check.** Fig. 8(b),(c) (cited as (a),(b)) shows this. Mishra et al. predicted half-metallicity for disordered Ca2MnRuO6 (abstract) [C-006]; Ref. [15] found it for x = 0.5 [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The computed DOS shows a one-channel metal.

### E-03: DFT narrow gap at x = 1.0

**Claim (verbatim).** "On the other hand, a small gap opens in the spin-up channel of x = 1.0, while a large gap is still present in the spin-down channel" (Sec. III, p.10; Fig. 8(d))

**Internal evidence.** In Fig. 8(d) the spin-up DOS falls to about zero at EF, with no resolvable width; no gap value is given.

**Literature.** None.

**Alternatives.** A pseudogap or broadening-dependent minimum.

**Standard practice.** Quote the gap from the eigenvalues. (P-2, P-11)

**Strongest reading.** The DOS has a deep minimum at EF.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(d)
- **Would settle it:** Band-edge energies and a finer k-mesh DOS.
- **Summary:** A dip at EF is visible; no gap width is shown.

### E-04: Computed moment for x = 0

**Claim (verbatim).** "(i) AFM FM FM 0.000/1.10 0.000/1.50 0.000/2.00" (Table III, p.11)

**Internal evidence.** Table IV and the text give 1.00 µB/f.u. for x = 0. A half-metal cell must have an integer spin moment: 1.00 × 8 = 8, but 1.10 × 8 = 8.8.

**Literature.** None.

**Alternatives.** Rounding cannot produce 1.10 from 1.00.

**Standard practice.** One value per quantity. (P-9, P-10)

**Strongest reading.** 1.00 µB is the consistent value.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables III, IV
- **Would settle it:** The DFT output.
- **Summary:** Table III's 1.10 µB conflicts with Table IV and with half-metallicity.

### E-05: DFT reproduces the moment trend

**Check.** Computed 1.0, 1.5, 2.0 versus measured M(5 T) 2.1, 2.8, 3.0: both rise; the computed values are lower by 1-1.3 µB, as the sentence says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Trend and underestimate are both as stated.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03
- Registry changes made in this phase: none
