# Group E: First-principles calculations

### E-01: Ms agreement

**Check.** Distorted cells give 264-269 emu/cm3, inside the measured 194-367; the cubic value of 150 is outside. The claim holds for the distorted cells only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(f), Fig. 4(b)
- **Would settle it:** Restrict the statement to distorted cells.
- **Summary:** True for distorted cells, not the cubic one.

### E-02: Ms discrepancy cause

**Check.** No disorder measurement or disordered-cell calculation is shown; dead layers or interdiffusion at the GaAs interface would also lower Ms at 3 nm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.9
- **Would settle it:** Ms of disordered cells and order measurement.
- **Summary:** Speculative; other causes are open.

### E-03: KU agreement

**Check.** At c = 6.05 Å the calculation gives 1.06e6 against 2.2e6 measured at 3 nm (factor 2); at 6.21 Å 3.13 against 3.9; at 6.13 Å about 2.5 against 1.8 at 40 nm. Both rise with c from 3 to 10 nm: order of magnitude and that trend agree.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(f), Fig. 4(b)
- **Would settle it:** State the level of agreement.
- **Summary:** Agreement is within a factor of about two, not uniformly in trend.

### E-04: SHC enhancement, constant sign

**Claim (verbatim).** "which is enhanced by the tetragonal distortion without changing sign" (Abstract; p.9, Fig. 4(b))

**Internal evidence.** Fig. 4(b) shows 238, 492, about 509 and 656 Ω-1 cm-1 for c = 5.77, 6.05, 6.15, 6.21 Å, positive and increasing. The model is Mn1.5Co1.5Ga with a fixed at 5.77 Å (volume grows up to 7.6%), so tetragonality and volume change together. Disorder treatment (fractional sites in Fig. 4a), k-mesh, convergence, tensor component and units convention are not given (S6 missing).

**Literature.** Large spin Hall response in Co2MnGa is reported experimentally [C-010].

**Alternatives.** Numerical convergence; different site ordering.

**Standard practice.** Convergence and disorder details (P-15).

**Strongest reading.** Within this model the SHC is a few hundred Ω-1 cm-1, rises with c and keeps sign.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); C-010
- **Summary:** The calculated values are shown; the model's details are in missing S6.

### E-05: Topological origin

**Check.** Weyl points and Berry curvature analysis are said to be in S7, not available; no decomposition of SHC is shown. Marked non-headline because the paper's argument uses only the sign and trend of SHC.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.9
- **Would settle it:** Berry-curvature decomposition (S7).
- **Summary:** Evidence is in missing S7.

### E-06: Band shifts

**Check.** The circled features move from about +0.2 eV at 5.77 Å to near E_F at 6.05-6.21 Å, so the shift is visible. The plot has one colour scale, so t2g and eg cannot be told apart, and no orbital-resolved panel is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c)-(f)
- **Would settle it:** Separate t2g and eg projections.
- **Summary:** The band shift is visible; orbital character is not.

### E-07: Cited design rule

**Claim (verbatim).** "Previous studies have shown that positioning the Fermi level within the t2g and eg manifolds in Heusler compounds favors a large SHC [38]." (p.9)

**Internal evidence.** The sole support is [38].

**Literature.** [38] is a study of 5d transition-metal oxides and antiperovskites [C-003]; it does list Fermi-level positioning as a factor in SHC, but its arXiv full text does not contain the word Heusler.

**Alternatives.** Another reference may have been intended.

**Standard practice.** Cite a Heusler study.

**Strongest reading.** Fermi-level position relative to the d manifolds affects SHC, shown for oxides.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.9; C-003
- **Would settle it:** A Heusler source for the rule.
- **Summary:** The source gives a Fermi-level rule for oxides; it says nothing about Heusler compounds.

### E-08: Co2MnGa citations

**Check.** [26]-[28] study the spin gapless semiconductors Mn2CoAl and Mn2CoGa [C-004, C-005, C-006], not Co2MnGa's spin Hall effect. The statement itself is supported by [22] [C-010].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.2; C-004; C-005; C-006
- **Would settle it:** Replace with sources on Co2MnGa.
- **Summary:** The cited works are on other compounds; the fact is supported elsewhere.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
