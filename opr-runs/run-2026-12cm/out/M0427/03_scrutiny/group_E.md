# Group E: DFT transport

### E-01: calculated HOMO shift

**Check.** Table 3 gives cis minus trans of -0.14 (AZ1) and -0.20 eV (AZ2), the same sense and similar size as the fitted shifts (0.08 and 0.19 eV from pristine). Absolute calculated values (0.45-0.87 eV) are mostly lower than fitted ones.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Calculated and fitted shifts agree in sense and rough size for AZ1 and AZ2.

### E-02: DFT qualitatively consistent

**Claim (verbatim).** "Theoretical studies by Density Functional Theory and Non Equilibrium Green's Functions are qualitatively consistent with the experiments." (abstract)

**Internal evidence.** DFT gives cis/trans of 5, 3 and 18 (AZ1-AZ3), all above 1 as measured. The order AZ3>AZ1>AZ2 matches batch #1 (G: 119, 20.5, 8.7) but not batch #2 cis/trans (AZ2 486, AZ3 425, AZ1 100). The paper's narrower point, that AZ2 is lowest, holds in both batches under the Fig. 3b measure (the larger of the two ratios). Magnitudes differ by one to two orders against batch #2. AZ4 is calculated near or below 1 against measured 8.6 to 1000, which the paper states.

**Literature.** [28] shows GGA-level transport can miss conductance by an order of magnitude and even give wrong trends [C-005].

**Alternatives.** Three spacers give only six possible orders, so one matching order is weak evidence.

**Standard practice.** Compare one defined ratio per batch, with its spread (P-2, P-16).

**Strongest reading.** DFT agrees that cis conducts more than trans for AZ1-AZ3. The paper itself limits the agreement to AZ1-AZ3 (p. 3), states that calculated ratios are lower than measured ones and that AZ4 disagrees (p. 14), and calls AZ4 unpredictable in the abstract, so the abstract sentence, read with those limits, holds as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 2, Table 3, Fig. 3b; C-005
- **Would settle it:** Calculations over several geometries compared with replicated cis/trans values.
- **Summary:** DFT agrees in sign for AZ1-AZ3, the limit the paper itself sets; its ratios are far lower than measured and AZ4 disagrees, both of which the paper states.

### E-03: cooperative effects offered as cause

**Check.** The sentence reports a usual attribution; [25] discusses superposition of conductance for parallel molecules and was confirmed at abstract level [C-011]. It is offered as an explanation, not tested here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The attribution is hedged and has literature behind it.

### E-05: GGA trends correct

**Claim (verbatim).** "common approximations made in DFT-GGA give imprecise conductance values, although the trends are correctly predicted" (p. 14)

**Internal evidence.** The sentence is the paper's ground for treating a gap of up to two orders as qualitative agreement.

**Literature.** The cited [28] says the opposite of the second half: GGA and hybrid functionals lead to overestimated conductance 'and even incorrect trends' relative to experiment (arXiv v1; published version not opened) [C-005].

**Alternatives.** Trends may still hold for particular families; the paper gives no test.

**Standard practice.** A benchmark for this family, or DFT+Σ (P-16).

**Strongest reading.** GGA transport values are imprecise. The agreement the paper claims rests on its own comparison of signs (pp. 13-14) and its statement that calculated ratios are lower than measured, so removing the reassurance leaves every conclusion as it was.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; paper: p. 14
- **Would settle it:** A source showing GGA trends hold for cis/trans ratios, or a level-corrected calculation.
- **Summary:** The cited source warns that GGA can give incorrect trends.

### E-04: AZ4 calculated ratio about 1

**Claim (verbatim).** "for the AZ4 MJ … yield calculated T(ε) curves almost similar for the two isomers … and consequently a cis/trans ratio ≈ 1 (or slightly <1), in contrast to the experimental results" (p. 14)

**Internal evidence.** Fig. S12 at E_F reads about 1.5×10⁻³ (trans) and 6×10⁻⁴ (cis), a ratio near 0.4, read to about ±0.1. The trans curve has a narrow spike at E_F.

**Literature.** No source needed.

**Alternatives.** Reading error, or a ratio evaluated beside a spike.

**Standard practice.** Give AZ4 in Table 3 (P-3).

**Strongest reading.** The calculation does not reproduce the large measured cis enhancement for AZ4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S12
- **Would settle it:** The numerical T(E_F) values for AZ4.
- **Summary:** The figure shows cis transmitting less than half as much as trans, lower than 'about 1'.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: E-05 split from E-03
