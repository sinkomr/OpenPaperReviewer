# Group B: specific heat

### B-01: temperature range of the dependence

**Check.** Fig. 1 shows curves spreading by about two decades at 2.5 K and merging above roughly 50-100 K on a log scale. The 310 nm, 400 C film stays slightly low near 50-100 K, within what the plot can resolve (P-12).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1 shows the stated behaviour.

### B-02: heat capacity of thin versus thick film

**Check.** The Fig. 1 inset shows the 24 nm film above the 35 nm film below about 8 K and below it above 10 K. Since the thinner film has less material, a larger low-temperature heat capacity implies more low-energy states per atom. The inset shows raw capacities without stating the two samples' areas; equal nanocalorimeter sample areas are assumed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The inset crossover supports the statement.

### B-03: soft-potential and T^5 fits

**Claim (verbatim).** "alternative descriptions of CP that include a T 5 term, such as the soft-potential model, do not satisfactorily describe the specific-heat data of a-Si" (Introduction, p. 2; supplement D)

**Internal evidence.** Supplement D says the soft-potential model fails and that unconstrained fits give c5 = 0 within errors. No fit or residual is shown. Table SM2 c5 uncertainties are large: for sample 6, +-4.6e-7 J/mol/K^6 is 4.6e-2 J/mol/K at 10 K against c3 T^3 = 5.4e-2, so a T^5 term as large as most of the cubic term is not excluded; for sample 2 it is about 14%. The supplement also says both that the c1 T + c3 T^3 form was used and that the tabulated c1, cex and c5 came from the fit including c5 T^5 (p. 27).

**Literature.** Ref. [10] [C-007] was read as abstract only; it reports linear and excess cubic terms.

**Alternatives.** A small T^5 term correlated with c3 would shift cex, which enters Fig. 2.

**Standard practice.** Show the two fits and their residuals for representative films (P-6, P-7).

**Strongest reading.** The data are consistent with c1 T + c3 T^3 and do not require a T^5 term.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table SM2, supplement D
- **Would settle it:** Fits with and without c5, with residuals and the covariance of c3 and c5.
- **Summary:** A T^5 term is not required, but the large c5 errors do not exclude it in several films; fit description is inconsistent.

### B-04: TLS density spans three decades

**Claim (verbatim).** "The TLS density n0 of amorphous silicon varies by more than three orders of magnitude with atomic density" (Conclusions, p. 17; Abstract)

**Internal evidence.** Table SM2: c1 runs from 0.10e-4 to 157e-4 J/mol/K^2; with Eq. 1, n0 runs from about 2.6e45 to 3.4e48 J^-1 m^-3, 3.1 decades (recomputed). The low end rests on one film (sample 8, previously published). Fig. 2 and Fig. 4a draw an error bar on that point of several hundred percent, against 10% in Table SM2; even at the top of the drawn bar (about 9e45) the span is 2.6 decades. Five of the eight films are previous data (samples 4-8).

**Literature.** Ref. [49] [C-001] already reports variation of n0 by over three orders of magnitude in evaporated a-Si, and ref. [10] [C-007] the density dependence.

**Alternatives.** A non-TLS contribution to the linear term (electronic states) would be field dependent; refs. cited and [C-001] report insensitivity to field.

**Standard practice.** Uncertainties are given on c1; the discrepancy with the figure bars should be explained (P-2, P-10).

**Strongest reading.** The linear specific-heat coefficient, read as n0 by Eq. 1, spans about three decades across these films.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table SM2, Fig. 4a; C-001
- **Summary:** Recomputed from Table SM2: 3.1 decades; largely previously published data.

### B-05: quadratic n0-c_ex relation

**Check.** A free power-law fit to the Table SM2 values gives exponent 1.97 +- 0.23 (all eight) or 1.84 +- 0.15 without the 24 nm film, consistent with 2. The exclusion of that film is disclosed, and reduced chi-square 3.7 is reported (P-7, P-11). The units printed for a (mol K^4 J^-2 m^-3) are wrong; n0/c_ex^2 has units mol^2 K^8 J^-3 m^-3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The data are consistent with exponent 2; the prefactor units are misprinted.

### B-06: proportionality versus square law

**Check.** The same paragraph calls the relation a proportionality 'further confirmed' and then fits n0 proportional to c_ex squared. A free fit of the tabulated values gives exponent 1.97 +- 0.23, about four standard errors from 1 (P-10, P-11). Ref. [10] [C-007, abstract] speaks of a correlation. The new data show a correlation, not a proportionality.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2, p. 9, Table SM2
- **Would settle it:** Replace "proportionality" with the fitted power law.
- **Summary:** The data give n0 ~ c_ex^2, not proportionality.

### B-07: common defect

**Check.** A correlation between two quantities across films whose density changes does not isolate a shared defect; both vary with density. No nanovoid measurement is made here, and ref. [46] [C-002] supports the link only qualitatively (P-5).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-002
- **Would settle it:** A test in which void content and growth temperature vary independently.
- **Summary:** Correlation suggests, but does not show, a common nanovoid origin.

### B-08: field independence

**Check.** The 8 T statement is attributed to ref. [10], of which only the abstract was reached [C-007]; it does not mention field. Ref. [49] [C-001] states that the specific heat is insensitive to magnetic field, which supports the substance, not the 8 T figure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Field insensitivity is stated in ref. [49]; the 8 T value was not checked.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05
- Registry changes made in this phase: none
