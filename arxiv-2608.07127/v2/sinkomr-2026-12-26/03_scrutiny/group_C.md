# Scrutiny, group C: Elastic modulus and thermal expansion

### C-01: Young's modulus at room temperature

**Claim (verbatim).** "we extract an average Young’s modulus of E = (188 ± 18) GPa at room temperature by averaging the mean values of all sufficiently large ∆ ≥ 5" (p. 3, Fig. 2c)

**Internal evidence.** Recomputed from the archived pairs: 187.9 ± 17.8 GPa. Means per string at Δ ≥ 5 (seven strings) are 187.5 ± 4.0 GPa (standard deviation). Eq. (3) follows from Eq. (2).

**Literature.** The method is that of Ref. 60 [C-005], which also carries the uncertainties of length, thickness and density into δE; this paper does not.

**Alternatives.** E scales as l⁴/h²; a 1 % length error gives 4 %, and lengths are nominal. In quadrature with the quoted 18 GPa this changes little.

**Standard practice.** List the geometric terms (P-16); optional at this precision.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; Zenodo data; C-005
- **Summary:** Recomputed 187.9 ± 17.8 GPa; strings agree with each other to a few per cent.

### C-02: Temperature-independent E = 181 GPa

**Claim (verbatim).** "the Young’s modulus is effectively temperature independent within the error bars. The average value over all temperatures is E = (181 ± 23) GPa" (p. 3, Fig. 3b; abstract, conclusion)

**Internal evidence.** Archived values: 181.6, 175.3, 178.4, 182.0, 183.1, 187.9 GPa; mean 181; errors 13 to 34 GPa.

**Literature.** Method of Ref. 60 [C-005].

**Alternatives.** A real change of a few per cent, usual for solids between 13 and 300 K, would be invisible here.

**Standard practice.** The abstract should carry the uncertainty and read as no resolvable dependence; the body does.

**Strongest reading.** As written in the body: independent of temperature within roughly 10 to 20 %.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; Zenodo data
- **Summary:** Values span 175-188 GPa, inside errors of 13-34 GPa; no dependence is resolved.

### C-03: Thermal expansion coefficient

**Claim (verbatim).** "At the highest Tmean = 257 K, we find a thermal expansion coefficient of 14 × 10−6 K−1 ." (p. 4, Fig. 3c; abstract, conclusion)

**Internal evidence.** Fig. 3c: 13.7 ± 3.0 ×10⁻⁶/K from Δσ = 0.158 GPa between 293 and 220 K. The Δσ of the individual lengths is 0.104 to 0.135 GPa, which through Eq. (4) with the same Si term gives 12.0, 11.7, 11.1, 11.3 and 9.6 ×10⁻⁶/K for 20 to 70 µm. The sign convention of Eq. (4) is right for a clamped string. The abstract quotes no uncertainty.

**Literature.** The αSi values are from Ref. 69, which could not be opened.

**Alternatives.** The per-length values lie 0.6 to 1.4 quoted error bars below 14 (the multi-mode 70 µm value is the furthest), so 14 is not excluded; it is one of two analyses and the one that does not follow Eq. (2). The ±3.0 appears only in Fig. 3c, not where the value is quoted.

**Standard practice.** P-10: show the dependence on the stress analysis.

**Strongest reading.** α is about 1×10⁻⁵/K near 260 K, with roughly ±3×10⁻⁶/K statistical error plus a comparable analysis-choice spread.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, Fig. S2b; Zenodo data
- **Would settle it:** α computed from per-length Δσ (or a direct measurement), quoted with its uncertainty.
- **Summary:** Per-length stresses give about 10-12 ×10⁻⁶/K; 14 rests on the free-intercept stress.

### C-04: Typical metal; comparison with Nb, Ti-Nb

**Check.** 14 or 11 ×10⁻⁶/K is within a factor of two of the quoted 7.1 and 9.0 ×10⁻⁶/K. Refs. 70 and 71 are books and were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: p. 4
- **Summary:** Same order as metals; the reference values were not checked.

### C-05: Low temperature agreement with Ref. 54

**Claim (verbatim).** "Within these, our data agree with Ref. 54, which inferred αNbTiN = (5.5 – 7.0) × 10−9 K−1 at 14.2 K." (p. 4)

**Internal evidence.** The lowest point is (5.7 ± 9.9)×10⁻⁶/K at 26.5 K.

**Literature.** Ref. 54 [C-001] gives fits α = AT + BT³ whose values at 14.2 K are 5.5 and 7.0 ×10⁻⁹/K, assuming E = 375 GPa.

**Alternatives.** Any value from about −4×10⁻⁶ to 1.6×10⁻⁵/K would agree equally.

**Standard practice.** A comparison needs comparable precision.

**Strongest reading.** The data are not in conflict with Ref. 54, and cannot distinguish it from zero or from values 1000 times larger.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c; C-001
- **Would settle it:** A low-temperature dilatometry or frequency-sweep measurement with resolution near 10⁻⁸/K.
- **Summary:** The error bar is about a thousand times the compared value, so the agreement tests nothing.

### C-06: Silicon term is small

**Check.** Archived values: the two analyses differ by 1.7×10⁻⁶/K at 256.5 K (error 3.0) and by 1.0 at 180 K (error 2.7), and by less than 0.4 below.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S3; Zenodo data
- **Summary:** Dropping αSi moves α by at most 1.7×10⁻⁶/K, inside the errors.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
