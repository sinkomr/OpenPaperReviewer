# Phase 3: Group B, NaZnAlP2 electronic structure and defects

### B-01: selects the lead compound

**Claim (verbatim).** "NaZnAlP2 stands out as it combines a large bandgap with earth-abundant elements and favorable intrinsic defect properties." (Abstract)

**Internal evidence.** Computed gap and element abundance hold. Defects: cation–anion antisites are costly near the pinned Fermi level. But ZnAl and AlZn cross at about 0.13 eV in both chemical-potential limits (read from Fig. 3d,e, ±0.05 eV), with levels 0.24 eV above the VBM and 0.29 eV below the 1.86 eV CBM (Table S4). At 750 °C (kT = 0.088 eV), exp(−0.13/0.088) ≈ 0.23 per site (estimate, no vibrational entropy): not dilute. The paper says disorder is likely and needs 'more advanced theoretical treatment'; the abstract drops that caveat.

**Literature.** No outside source is needed for this claim.

**Defence.** Cation–anion antisites are costly, as in the ternaries, and p. 10 flags disorder. But the abstract and conclusion state favorable properties without that caveat.

**Alternatives.** Band tails and potential fluctuations from 50:50 Zn/Al mixing could limit carriers in a way an isolated-defect calculation cannot show.

**Standard practice.** The standard formalism treats isolated defects in the dilute limit [C-011]; in this review's judgement it does not describe a solid with this much antisite disorder (P-16).

**Strongest reading.** In the ordered P3m1 model, the deepest candidate antisites (cation–anion) are unlikely to form in quantity.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d,e; Table S4; Sec. 2 p. 10; C-011
- **Would settle it:** Electronic structure of representative disordered cells (SQS or Monte Carlo) with defect levels, and a sub-gap absorption or photoluminescence measurement.
- **Summary:** The gap and elements hold; the defect statement rests on an ordered P3m1 cell whose Zn/Al antisites cost about 0.13 eV.

### B-02: HSE value

**Check.** P2/m: 2.17 (Γ–X), 2.18 (Γ–Γ).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a; Table S3
- **Summary:** Table S3 gives 2.18 eV direct, with an indirect transition only 0.01 eV lower.

### B-03: orbital analysis

**Claim (verbatim).** "the conduction-band minimum (CBM) in P 3m1 is primarily derived from mixed Al-s and Zn-s states, whereas the CBM of the ground-state structure is dominated by Zn-s" (Sec. 2, p. 9)

**Internal evidence.** In Fig. 3c the projections near the conduction edge lie on the baseline in both panels; only the total DOS can be read.

**Literature.** No outside source is needed for this claim.

**Alternatives.** None that changes the reading.

**Standard practice.** Checklist items P-5.

**Strongest reading.** The total DOS shows a lower, more separated conduction edge in P3m1.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** Fig. 3c rescaled near the CBM, or a table of orbital weights at the CBM.
- **Summary:** The orbital-projected curves at the band edge are not resolvable at the plotted scale.

### B-04: computed values

**Check.** Read from Fig. 3d,e.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d,e
- **Summary:** Holds where the Fermi level would pin; PAl drops below 1 eV only near the conduction edge under P-rich conditions.

### B-05: hedged comparison

**Claim (verbatim).** "our defect calculations indicate that NaZnAlP2 preserves some of the favorable defect behavior observed in the ternary AM2 P2 (M = Cd, Zn) phosphides." (Sec. 2, p. 10)

**Internal evidence.** The hedged statement holds for cation–anion antisites.

**Literature.** The BaCd2P2 work reports high formation energies for deep defects [C-001].

**Alternatives.** None that changes the reading.

**Standard practice.** Checklist items P-16.

**Strongest reading.** The hedged statement holds for cation–anion antisites.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d,e; C-001
- **Summary:** The hedged statement holds for cation–anion antisites.

### B-06: functional check

**Check.** α = 21 % moves the NaZnAlP2 gap from 2.18 to 2.05 eV. The Koopmans-condition procedure is as described in the abstract of [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S10; C-005
- **Summary:** α = 21 % moves the NaZnAlP2 gap from 2.18 to 2.05 eV.

### B-07: states the functional used

**Claim (verbatim).** "This value was therefore used as the exact-exchange fraction for the subsequent hybrid-functional calculations." (Fig. S10 caption, p. S20)

**Internal evidence.** Same compound and structure: 2.05 eV at 21 % (Fig. S10b), 2.17–2.18 eV in Fig. 3a and Table S3. Methods name HSE06, whose standard fraction is 25 %.

**Literature.** No outside source is needed for this claim.

**Alternatives.** 'Subsequent' could mean a set of calculations not shown; the paper identifies none.

**Standard practice.** Checklist items P-3.

**Strongest reading.** The main-text values are HSE06 at 25 %.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S10b (2.06/2.05 eV at α = 21 %) against Fig. 3a and Table S3 (2.18/2.17 eV)
- **Would settle it:** A statement of α for each table and figure.
- **Summary:** The reported NaZnAlP2 gap is not the α = 21 % value, so the headline numbers were not computed with it.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
