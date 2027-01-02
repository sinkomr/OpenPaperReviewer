# Group B: Domain preparation and SNP

### B-01: Pressure and field select one domain

**Claim (verbatim).** "compressive uniaxial pressure along the nearest-neighbor Mn-Mn bond direction selects one pair of timereversed domains38 , and field cooling... selects one member" (p. 3)

**Internal evidence.** After FC, Pyy = 1.001(3), which excludes a measurable population of the two other orientational pairs (they would lower Pyy), and Pxy, Pzy reverse with field sign (Fig. 2c).

**Literature.** Liu et al. report single-domain detwinning under compression along the nearest-neighbour bond [C-003].

**Alternatives.** A field-odd instrumental effect is not expected to scale with domain preparation; the ZFC state gives a small signal in the same setup.

**Standard practice.** A pressure-free comparison would be useful but is optional. (P-14)

**Strongest reading.** The preparation produces a predominantly single domain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1; C-003
- **Summary:** FC matrix shows no other orientational domains and the sign reverses with field.

### B-02: 97% d4 after +c field cooling

**Claim (verbatim).** "Comparison with the calculated single-domain matrices gives a d4 population of 97(1)%." (p. 4; Abstract (95-97%))

**Internal evidence.** Eq. (8) requires Pxx = Pzz for any d1/d4 mixture. Table 1 gives 0.789(5) and 0.843(5), a difference of 0.054, about 8 sigma. The calculated value 0.849 rests on an ordered moment of 1.47 muB with no source. Recomputed from Pxy = 0.499: taking the calculated |M/N| = 0.286 gives eta = 0.97; fitting |M/N| from Pzz (0.292) gives 0.96; from Pxx (0.343) gives 0.91. The quoted 1% is the statistical part only.

**Literature.** No outside source bears on this number.

**Alternatives.** Depolarization, flipping-ratio correction error or misalignment would each affect the diagonals; the paper discusses none.

**Standard practice.** The unequal diagonals need an explanation or a systematic error bar. (P-3, P-11)

**Strongest reading.** The crystal is predominantly single-domain after FC (at least about 90%). Not treated as headline: no conclusion about phase or nodes depends on the exact fraction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1, Eq. (8)
- **Would settle it:** Refine all nine elements jointly, with |M/N| free, polarization efficiencies stated and a systematic uncertainty quoted.
- **Summary:** Diagonal elements disagree by 8 sigma, so the population is model dependent, about 90-97%.

### B-03: Sign reverses with cooling field

**Check.** Fig. 2c shows positive Pxy, Pzy for +c and negative for -c, as required for interference proportional to the Néel vector.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the measured matrices of Fig. 2c.

### B-04: 95% d1 after -c field cooling

**Claim (verbatim).** "and gives 95(1)% d1." (p. 4; Fig. 2c)

**Internal evidence.** Table 1 covers only the +c sequence. Fig. 2c gives the -c matrices as colour circles, from which no value to 1% can be read. The HPND sample was prepared in this state.

**Literature.** None.

**Alternatives.** The same systematic as in B-02 would apply.

**Standard practice.** Values with uncertainties are needed. (P-1, P-3)

**Strongest reading.** The -c state is strongly d1 weighted (sign and colour in Fig. 2c).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c, Table 1
- **Would settle it:** Print the -c FC and ZFC matrices with uncertainties.
- **Summary:** The matrix elements for the -c state are not printed.

### B-05: Zero-field-cooled imbalance

**Claim (verbatim).** "Zero-field cooling from 315 K under the same uniaxial pressure leaves a partial imbalance, 60(1)% d4 and 58(1)% d1 in the two sequences." (p. 4)

**Internal evidence.** Any mixture of d1 and d4 has Pyy = 1 and unchanged diagonals (Eq. 8). ZFC gives Pyy = 0.946(3), 18 sigma below 1, and Pzz rises from 0.843 to 0.868. Calculation: adding the 120-degree domains (moments out of the (h0l) plane) with total fraction f, |M/N| fixed at the paper's d1 value, gives Pyy = 0.946 at f = 0.11, and then predicts Pzz = 0.864 (measured 0.868) and Pxx = 0.810 (measured 0.787, with an offset like that seen after FC). Solving Pxy = 0.091 with those domains time-reversal balanced gives about 53% d4, 36% d1 and 11% others, not 60/40. The -c value cannot be checked.

**Literature.** Z. Liu et al. treat six domain fractions in unpressured MnTe [C-004].

**Alternatives.** Depolarization could lower Pyy, but FC in the same setup gives 1.001(3).

**Standard practice.** A two-domain fit needs the other domains shown to be absent. (P-11, P-14)

**Strongest reading.** A partial time-reversal imbalance remains after ZFC. The numbers 60% and 58% are not fractions of the sample. No conclusion rests on them.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1 (Pyy = 0.946(3)), Eq. (8)
- **Would settle it:** Fit all six domain fractions to the full ZFC matrix, or measure a second non-equivalent reflection.
- **Summary:** Pyy below 1 shows other orientational domains that the two-domain fractions ignore.

### B-06: SNP gives population and NMI together

**Claim (verbatim).** "As η approaches 1, the measured matrix approaches the single-domain matrix, and SNP determines the population and the complex NMI from the same data." (p. 3)

**Internal evidence.** The elements carry (2 eta - 1) times a function of |M/N|; the diagonals can fix |M/N| independently of eta. The paper instead uses a calculated |M/N| (1.47 muB), and the measured diagonals disagree with each other (B-02).

**Literature.** None.

**Alternatives.** Using the diagonals gives different eta values (B-02).

**Standard practice.** A joint fit is needed for the statement to hold quantitatively. (P-3, P-11)

**Strongest reading.** For a nearly single-domain crystal SNP gives the phase of the NMI and, given a known or consistently fitted |M/N|, the population.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (8), Table 1 footnote
- **Would settle it:** Show a fit that determines |M/N| and eta from the matrix itself with acceptable residuals.
- **Summary:** Separation relies on an assumed moment and a self-consistency the data do not show.

### B-07: Bound on the imaginary part

**Claim (verbatim).** "In the field-cooled state the near-vanishing of Pxz and Pzx bounds |Im(NM ∗ )/Re(NM ∗ )| ≲ 0.05 at (101)." (p. 4)

**Internal evidence.** From Table 1, (Pzx - Pxz)/(Pxy + Pzy) = -0.036(9). This is about 4 sigma from zero statistically but inside 0.05, and of the same size as the unexplained 0.05 difference between Pxx and Pzz (B-02), so it is not evidence for an imaginary part.

**Literature.** None.

**Alternatives.** Misalignment or field leakage can rotate polarization at this level.

**Standard practice.** A systematic uncertainty would be good to have. (P-3)

**Strongest reading.** |Im/Re| is at or below about 0.05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1
- **Summary:** Data give a ratio magnitude of 0.036(9), inside the bound.

### B-08: Complex NMI of MnTe is real

**Claim (verbatim).** "The complete complex NMI of α-MnTe is therefore purely real within experimental accuracy, as required for a centrosymmetric altermagnet and excluded for tT - and PT -symmetric AFMs." (p. 4; Abstract)

**Internal evidence.** Pxy and Pzy are about 0.50 and Pxz, Pzx below 0.025 at (101), 300 K. The sign follows the cooling field.

**Literature.** The real-part criterion matches McClarty et al. [C-001].

**Alternatives.** A PT antiferromagnet would rotate, not create, polarization; it is excluded by the measured pattern. Flipping-ratio errors are far smaller than 0.5.

**Standard practice.** One reflection and one temperature; for a centrosymmetric structure the reality of N M* holds at every G by symmetry, so this suffices for the claim. (P-6, P-8)

**Strongest reading.** Supported as written, at (101).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1, Eq. (8); C-001
- **Summary:** Large Re and near-zero Im elements at (101); field reversal behaves as expected.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
