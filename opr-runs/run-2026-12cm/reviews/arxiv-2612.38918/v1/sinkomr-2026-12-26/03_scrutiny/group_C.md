# Group C: calorimetric quantities

### C-01: Uncertainties from two independent runs

**Claim (verbatim).** "The data are averages over two sets of independent measurements, and the reported uncertainties correspond to standard deviation calculated from independent measurements." (§3.2, p. 6)

**Internal evidence.** Table 3 uncertainties on ΔH and ΔS are identical, row by row, to those of Table 2, so they are not a standard deviation of the 298 K values (see C-03). Two runs give a very weak estimate: CaCl2 in D2O is ±0.4 kJ/mol and ±0.001 kJ/(mol·K), other rows are up to ±20 and ±0.07. In Table 2, D2O + CaCl2 ΔS = 1.387 but ΔH/Tm = 489.6/352 = 1.391; the difference is four times the quoted ±0.001.

**Standard practice.** P-2, P-7.

**Strongest reading.** The Table 2 spreads are differences between two runs and indicate scatter only roughly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables 2, 3
- **Would settle it:** Report n ≥ 3 and both individual values.
- **Summary:** Two runs; Table 3 errors are copied from Table 2 and one ΔS is inconsistent.

### C-02: Tm about 2 K higher in D2O

**Claim (verbatim).** "the melting temperatures of HEWL with salts are consistently about 2 degrees higher in D2O than in H2O." (§3.2, p. 6)

**Internal evidence.** D2O minus H2O: NaCl 3±2.2; NaBr 2.5±2.1; CaCl2 1.5±1.1; Na2CO3 1.1±0.4 K (solvent 2.4±0.6). All are positive; 'consistently about 2' covers a range of 1.1–3 K, and three salt cases are under 1.4 combined uncertainties.

**Alternatives.** pD differs from pH by 0.4–0.6 units.

**Standard practice.** P-7.

**Strongest reading.** Tm is higher in D2O in every pair, by 1–3 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2
- **Would settle it:** More replicates.
- **Summary:** Positive in all cases; values range from 1.1 to 3 K with large errors.

### C-03: Thermodynamic functions at 298 K

**Claim (verbatim).** "from which we have calculated the ΔH, ΔS, and ΔG of unfolding at 298 K (table 3)" (§3.2, p. 7)

**Internal evidence.** The arithmetic reproduces (for example H2O: 430 − 2.5×52.45 = 299 kJ/mol). The uncertainties do not: ΔCp error alone gives 0.3×52 = 16 kJ/mol. Propagating ΔH, ΔCp and Tm in quadrature, treated as independent, gives ΔH(298) errors of ±17 to ±40 kJ/mol against ±0.4 to ±20 quoted; D2O + CaCl2 is 226±17, not 225.7±0.4. The values also rest entirely on ΔCp: with literature ΔCp of 6.4–9.5 kJ/(mol·K) [C-012] the same ΔH(Tm) give H2O ΔG(298) of 25–38 instead of 54 kJ/mol.

**Alternatives.** Correlation between fitted parameters could change the propagated errors; the paper gives no covariance.

**Standard practice.** P-2: main contribution omitted.

**Strongest reading.** Table 3 is a correct evaluation of Eqs. 2.2–2.4 for the fitted ΔCp, with uncertainties that do not include that of ΔCp.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Tables 2, 3; C-012
- **Would settle it:** ΔCp from a pH-variation Kirchhoff plot (ΔH vs Tm), then propagate.
- **Summary:** Errors omit ΔCp's uncertainty; values depend on a poorly determined ΔCp.

### C-04: ΔCp from the General model

**Claim (verbatim).** "we have used the general thermodynamic two-state model of unfolding to obtain ΔCp of unfolding (listed in table 2)" (§3.2, p. 7)

**Internal evidence.** Fitted ΔCp ranges from 1.1±0.4 (H2O NaCl) to 4.9±0.3 kJ/(mol·K) (D2O CaCl2), a factor above four, with H2O vs D2O differing by about two at equal salt. No pre/post baseline, fit or residual is shown.

**Literature.** A lysozyme DSC analysis [C-012] gives 2.27 kcal/(mol·K) = 9.5 kJ/(mol·K) at pH 2.5 and quotes a literature range of 1.54–2.27 kcal = 6.4–9.5 kJ/(mol·K). All eight fitted values are below it.

**Alternatives.** Baseline slope and ΔCp are degenerate in a single scan; residual heat-capacity drift or aggregation can bias it.

**Standard practice.** P-4, P-9.

**Strongest reading.** The fits returned these numbers; they are not shown to be the heat-capacity change of HEWL.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 2; C-012
- **Would settle it:** Show the fits; determine ΔCp from ΔH(Tm) versus Tm across pH values.
- **Summary:** Values scatter fourfold and lie below published lysozyme values.

### C-05: ΔG positive at 298 K

**Check.** All entries 50–60 kJ/mol. The sign is secure because 298 K is 50 K below every Tm in Table 3, even with literature ΔCp (22–47 kJ/mol).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 3
- **Summary:** Sign is robust to the ΔCp uncertainty.

### C-06: ΔH and ΔS positive on unfolding

**Check.** Endothermic peaks (Figs. 3, 4) and positive entries in every row; digitised Fig. 3 areas (411 and 424 kJ/mol) agree with the NaBr values of 420.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 2
- **Summary:** Endothermic transitions throughout.

### C-07: Cause of the D2O shift; agreement with [4,6,7]

**Claim (verbatim).** "This is most probably due to the fact that the hydrogen bonds are stronger in D2O, resulting in a stronger hydrophobic effect. This is consistent with previous observations [4, 6, 7]" (§3.2, p. 6–7)

**Internal evidence.** The Tm increase agrees with earlier work; the mechanism is not tested here.

**Literature.** [4] [C-001] (abstract) reports higher transition temperatures in D2O, but lower unfolding enthalpy and nearly unchanged stability; it is not support for greater stability from stronger H-bonds. [6] [C-014] (abstract) proposes a hydrophobic origin for tubulin's resistance to inactivation, a different protein and quantity. [7] was not read.

**Alternatives.** Flexibility, hydration and entropy compensation.

**Standard practice.** P-5.

**Effect on conclusions.** The sentence is hedged ("most probably"), and the abstract states only consistency (E-03).

**Strongest reading.** The higher Tm in D2O agrees with earlier observations; the stated cause is one hypothesis among several.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-014; paper: Table 3
- **Would settle it:** As for B-06.
- **Summary:** Tm agrees with earlier work; the mechanism and part of the agreement do not follow.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-04
- Registry changes made in this phase: none
