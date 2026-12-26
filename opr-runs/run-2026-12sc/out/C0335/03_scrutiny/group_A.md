# Group A: Samples, measurement and analysis inputs

### A-01: Array length

**Check.** Captions of Figs. 2, 3 and Sec. 3.1.3 give N = 1000. The conclusion's mention of other lengths is judged at F-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2
- **Summary:** Stated consistently; N = 1000 in all captions.

### A-02: Two-point resistance

**Check.** Array resistances (1000 junctions at 0.5 to 150 kΩ each) are 0.5 MΩ or more, so series lead resistance is negligible. No four-point control is shown; none is needed at this level.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2
- **Summary:** Array resistances of order megaohms far exceed lead and contact resistance.

### A-03: Threshold definition

**Check.** Ref. [15] states the same three-orders criterion [C-001] and adds a switching-distribution rule for hysteretic devices and a noise level below 60 fA for its example. This paper states neither value nor rule (P-12); a note, not a reason to lower the verdict.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2; C-001
- **Summary:** Same criterion as the cited work; noise floor value and hysteretic-case rule are not restated.

### A-04: Which Bloch bandwidth

**Claim (verbatim).** "VC was analysed as a function of the Bloch bandwidth" (Sec. 3.1.1, p. 8, Eq. 2)

**Internal evidence.** Eq. 1 with Λ = 5.5 turns each tabulated K0 into g = 2(K0 Λ/π)². With the numerically diagonalised lowest-band width of the single junction, ln(W/ħωp) computed from that g (ħωp = sqrt(2 EJ ECP)) returns the tabulated ln w with Λ = 5.50 for 25 of the 32 distinct (ln w, K0) pairs in the tables (05_methods.md, Topic 2). With the printed Eq. 2 the same rows need Λ = 4.84 to 4.98, and ln w differs by 0.25 to 0.5.

**Printed prefactor.** Eq. 2 has 4π under the root where Ref. [15] has π [C-001]; direct diagonalisation at large g approaches the π form, so the printed expression is low by a factor of two. The tables follow neither asymptotic form.

**Literature.** Ref. [15] states that W was obtained by numerical diagonalisation and that Eq. 2 holds for large g [C-001]. The arrays here reach g ≈ 0.07.

**Alternatives.** A different convention for ħωp could shift ln w, but no constant convention makes Eq. 2 give a single Λ across the rows.

**Standard practice.** P-10: the bandwidth actually used should be stated.

**Strongest reading.** The plotted and tabulated data use a numerically computed W, which is the appropriate quantity; only the description is wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 2, Tables 1-3; C-001
- **Would settle it:** State how W was computed and define ωp.
- **Summary:** The printed asymptotic formula does not reproduce the tables; a numerically diagonalised bandwidth does.

### A-05: Screening length

**Claim (verbatim).** "the screening length of the arrays was determined to be Λ = 5.5" (Sec. 3.1.1, p. 10)

**Internal evidence.** One value is given for all families, including Type-B arrays with different island length and no metal strips. No gate-voltage data, uncertainty or sample count appears.

**Literature.** Ref. [15] infers Λ = 7.7(0.7) without and 3.2(0.3) with ground planes from gate periodicity, says one can question the validity of such estimates, and obtains Λ = 13.1 and 4.0 from fits [C-001]. It does not give 5.5 for these arrays.

**Alternatives.** Λ = 5.5 may come from unshown measurements on these chips; nothing in the paper allows a check.

**Standard practice.** P-11: a screening length used quantitatively is normally reported with its data and compared with the fitted value. Here the plotted curves need other values (C-08).

**Strongest reading.** A value of 5.5 was used to compute K0.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3.1.1; C-001
- **Would settle it:** Gate-periodicity traces and extracted Λ with spread, for Type-A and Type-B arrays.
- **Summary:** No gate data, uncertainty or per-family value is shown; the cited work reports 7.7 and 3.2, not 5.5.

## Group A summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05
- Registry changes made in this phase: none
