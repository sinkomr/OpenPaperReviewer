# Group D: dynamical decoupling and relaxation

### D-01: CPMG coherence of about 1.3 µs

**Claim (verbatim).** Registry D-01 (pp. 4–5).

**Internal evidence.** Fig. 4c (vector positions) gives 0.18, 0.49, 1.35 ± 0.17 and 1.40 ± 0.50 µs at N = 1, 10, 50, 100; 1.35/0.18 = 7.6. The first delay plotted is 8 ns × N for every N, so the interval between π pulses there is 8 ns, shorter than the stated ~10 ns π pulse. The time axis therefore counts free evolution only (P-9): at N = 50 the pulses add about 0.5 µs, and the sequence lasts about 1.85 µs at the 1/e point.

**Literature.** Decoupling extends V_B^- coherence to the microsecond range [C-005].

**Alternatives.** Spin locking by imperfect pulses can inflate CPMG times; phase cycling such as XY8 is not reported.

**Standard practice.** State whether pulse time is included.

**Strongest reading.** As written, for free-evolution time.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** About 1.35 µs of free evolution at N = 50; pulse time is excluded and not mentioned.

### D-02: saturation set by T1

**Claim (verbatim).** Registry D-02 (p. 5).

**Internal evidence.** Only N = 50 and 100 sit at the T1 line, and the N = 100 point (1.4 ± 0.5 µs) cannot show whether T2 has stopped rising. The loss of contrast is not shown.

**Literature.** Saturation at a fraction of T1 is known: about 0.5 T1 for NV ensembles [C-006], and about 4 µs against T1 ≈ 6 µs in V_B^- [C-005]. For a two-level coherence the lifetime bound is 2 T1.

**Alternatives.** Pulse errors accumulating with N, which would also cut contrast.

**Standard practice.** Intermediate N values and the contrast against N (P-8).

**Strongest reading.** The decoupled T2 at N = 50–100 is comparable to T1, consistent with relaxation-limited coherence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,c; C-006
- **Would settle it:** T2,CPMG and contrast at several N between 20 and 200.
- **Summary:** Consistent with a T1 limit, but saturation is not resolved and contrast data are not shown.

### D-03: T1 value

**Check.** A single-exponential fit to the 15 points of Fig. 4d gives T1 = 1.27 µs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The central value is reproduced.

### D-05: T1 uncertainty

**Claim (verbatim).** "A monoexponential fit yields T1 = 1.27(1) µs" (p. 5): the uncertainty, 0.01 µs.

**Internal evidence.** The grey T1 band of Fig. 4c has a half-width of 0.10 µs. A refit of the Fig. 4d points gives a standard error of 0.08–0.10 µs, and 0.13–0.15 µs if a stretch exponent is left free.

**Literature.** Not needed.

**Alternatives.** A typographical slip for 1.27(10) is the likely reading.

**Standard practice.** Quoted uncertainty should match the fit and the figure (P-2).

**Strongest reading.** T1 = 1.3 ± 0.1 µs.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c band, Fig. 4d points
- **Would settle it:** The fit output for Fig. 4d.
- **Summary:** The paper's own figure and points give about ±0.1 µs, ten times the quoted value.

### D-04: earlier work on T1 in thin flakes

**Check.** Ref. [18] reports T1 of about 13 µs in a thick flake, about 1 µs in few-layer hBN, millisecond values at 4 K for both, and leaves the mechanism open [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The source says what it is cited for.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: D-05 added (the uncertainty, split from D-03)
