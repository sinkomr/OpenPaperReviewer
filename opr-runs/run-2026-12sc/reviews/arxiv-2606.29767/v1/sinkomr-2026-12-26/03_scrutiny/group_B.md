# Group B: Superconductivity and critical fields

### B-01: bulk superconductivity

**Claim (verbatim).** "Bulk superconductivity with a transition temperature TC = 1.1(2) K is confirmed by electrical resistivity, magnetization, and specific-heat measurements." (Abstract)

**Internal evidence.** Resistivity drops to zero (Fig. 1d), the ZFCW signal reaches about -0.87 (Fig. 1e; no demagnetization correction stated) and Cp has a large jump (Fig. S3). The 1.1 K value is an onset; the specific-heat jump is centred near 0.96 K and TF-µSR gives 0.9(1) K (p. 14).

**Literature.** One cited single-crystal study reports a different TC (B-02); this does not affect bulk superconductivity here.

**Alternatives.** Filamentary superconductivity is excluded by the specific-heat jump.

**Standard practice.** Three probes is the usual standard and is met.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Three probes show bulk superconductivity with onset near 1.1 K.

### B-02: agreement with earlier TC

**Claim (verbatim).** "TC = 1.1(2) K, consistent with earlier reports [37–40]." (p. 2)

**Internal evidence.** None; it rests on the references.

**Literature.** Ref. [39] (Schaak et al. 2005) reports a superconducting sample of Ag2Pd3S with TC = 1.10 K, which agrees [C-009]. Ref. [38] (Yoshida et al. 2017) reports single crystals with TC = 2.25 K [C-002], twice the value here. The abstract of ref. [37], the mineral description, reports no superconductivity [C-001]. Ref. [40] was not opened.

**Alternatives.** Composition, disorder or phase differences between samples could explain the 2.25 K value. The paper does not discuss it.

**Standard practice.** A factor-two disagreement with one of the cited studies of the same compound is stated (P-11).

**Strongest reading.** 1.1 K agrees with at least one earlier report [39]; it does not agree with [38].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009; C-002
- **Would settle it:** stating the 2.25 K single-crystal value beside the agreeing reports, with a comparison of the samples.
- **Summary:** Agrees with ref. [39] (1.10 K) but not with cited ref. [38] (2.25 K), a difference the paper does not mention.

### B-03: lower critical field

**Claim (verbatim).** "HC1 (0) is extrapolated to be 2.7(1) mT." (p. 12)

**Internal evidence.** One M(H) curve at 0.5 K (Fig. S2) gives 2.2(2) mT, scaled by 1-t² with TC = 1.1 K to 2.77 mT. The quoted ±0.1 is smaller than the ±0.25 that follows from ±0.2 on the input alone (P-3). The departure from the line in Fig. S2 is visible from about 1.7 mT, and no demagnetization correction is stated (P-4).

**Literature.** None needed.

**Alternatives.** Flux entry at corners or surface barriers shift a single-curve estimate.

**Standard practice.** Several temperatures and a demagnetization correction.

**Strongest reading.** HC1(0) is of order 2-3 mT.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2
- **Would settle it:** HC1 at several temperatures with the demagnetization factor.
- **Summary:** One-temperature extrapolation with understated uncertainty and no demagnetization correction.

### B-04: upper critical field

**Claim (verbatim).** "The GL fit yields HC2 (0) = 168.5(3) mT and 218.7(2) mT from the analysis of temperature-dependent magnetization and resistivity data, respectively." (p. 12)

**Internal evidence.** Fig. 1i shows the fits. They extrapolate from T/TC ≥ 0.42 and differ by 50 mT, so the ±0.2-0.3 mT are fit errors only (P-3). Both exceed the WHH orbital limit of 125 mT the same page computes, without comment (P-10). The fit form has slope HC2(0)/TC, so WHH applied to it would give 117 and 152 mT. Fig. 1g labels its last curve 220 mT, but Fig. 1i has no point above 151 mT, and the resistive fit gives about 170 mT at 0.39 K, so a 220 mT curve should show no transition (P-11).

**Literature.** [C-002] also notes a WHH violation.

**Alternatives.** Surface superconductivity or granularity could raise the resistive value.

**Standard practice.** Quote one bulk value with model dependence.

**Strongest reading.** HC2(0) is roughly 0.12-0.22 T depending on probe and model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1g, 1i; p. 12
- **Would settle it:** data to lower T and a corrected field label.
- **Summary:** Model-dependent extrapolations exceed the paper's own WHH estimate; one Fig. 1g field label conflicts with Fig. 1i.

### B-05: Pauli limiting

**Check.** Even the largest HC2 (0.22 T) is about a ninth of the Pauli estimate of 2 T, so the conclusion holds. HP = 2.10(2) T should be 2.05 T with an uncertainty near 0.4 T from TC = 1.1(2) K, a note only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** HC2 is far below the Pauli estimate.

### B-06: type II

**Check.** ξ = 44 nm and λ = 370 nm follow from the quoted fields (recomputed), and κ near 8 is far above 0.71; the large TF-µSR λ agrees. The ±0.02 on κ is too small (B-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** κ is far above the type-II threshold under any of the values.

### B-07: Debye temperature

**Claim (verbatim).** "which yields θD = 506(3) K for Ag2 Pd3 S." (p. 13)

**Internal evidence.** β = 0.09(2) mJ/mol K⁴ with N = 6 gives 506 K (recomputed). A 22% uncertainty on β means about 7%, ±37 K, on θD, not ±3 K (P-3). The T³ term is only about 0.7 of 14.7 mJ/mol K at 2 K.

**Literature.** None needed.

**Alternatives.** The fit range 1.1-2 K barely constrains β.

**Standard practice.** Fit over a wider range and propagate.

**Strongest reading.** θD is roughly 500 K with a large uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 13, Fig. S3
- **Would settle it:** Cp to about 10 K.
- **Summary:** Value recomputes, but its uncertainty is about ten times understated.

### B-08: weak coupling

**Check.** The inverse McMillan formula with θD near 500 K, TC = 1.1 K and µ* = 0.13 gives λ = 0.42 (recomputed); the result is insensitive to θD.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Weak coupling follows from the low TC.

## Group B summary
- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04
- Registry changes made in this phase: none
