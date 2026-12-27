# Scrutiny, group B: Susceptibility and magnetization data

### B-01: Néel cusp

**Claim (verbatim).** "DC magnetic susceptibility measured along B ∥ [100] reveals a sharp cusp at the Néel temperature TN ≈ 46 K, confirming long-range antiferromagnetic order." (Abstract; Fig. 3)

**Internal evidence.** Cusp in Fig. 3a and λ peak in Fig. 6a at about 46 K.

**Literature.** Resonant X-ray diffraction finds the antiferromagnetic structure, with bulk TN about 44 K [C-001].

**Alternatives.** None material to this statement.

**Standard practice.** No further control is needed for the verdict.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, Fig. 6a; C-001
- **Summary:** Cusp and heat-capacity peak coincide; order is also known from diffraction.

### B-02: Curie–Weiss parameters

**Claim (verbatim).** "Curie–Weiss analysis yields µeff ≈ 7.99 µB per Gd3+ ion, and a negative Weiss temperature θCW = −105.16 K, confirming dominant antiferromagnetic exchange." (Abstract; §III.C, Fig. 3b)

**Internal evidence.** Recomputed: C = µeff²/8 = 7.98 emu K/mol; C/(300+105.16) = 0.0197 emu/mol, matching χ(300 K) in Fig. 3b. Fit range, χ0 and uncertainties are not given. The absolute scale would change if the Fig. 4 magnetization (about 1.19 times higher at 60 K) were the correct one (B-05); the negative sign of θ would not.

**Literature.** No outside source is needed; the judgement rests on the paper.

**Alternatives.** None material to this statement.

**Standard practice.** Fit range and uncertainty (P-3): optional for the sign, needed for two-decimal precision.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** Fit to Fig. 3b reproduces; scale conflict with Fig. 4 is judged in B-05.

### B-03: degree of frustration

**Claim (verbatim).** "The ratio |θCW |/TN ≈ 2.29 indicates a considerably high frustration generated due to the competing exchange interactions beyond nearest-neighbor RKKY coupling [29]." (§III.C, p.4; title)

**Internal evidence.** 105.16/46 = 2.29 is correct. The paper's own two-neighbour mean-field model gives θ = −3TN, i.e. f = 3, for any J1, J2 that order C-type, so 2.29 is below that reference.

**Literature.** Strong geometrical frustration is conventionally f ≳ 10 [C-006]. In molecular-field theory an unfrustrated two-sublattice antiferromagnet has θ/TN = −1 and f above 1 reflects competing interactions [C-007]. Ref. 29 was not opened.

**Alternatives.** Competing RKKY exchange of modest size; θ from a fit with no χ0.

**Standard practice.** Compare with the accepted scale (P-9).

**Strongest reading.** Exchange interactions compete (f ≈ 2.3); frustration is modest.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §III.C; C-006; C-007
- **Would settle it:** Exchange constants from inelastic scattering or total-energy calculations.
- **Summary:** f ≈ 2.3 indicates at most moderate competition, well below the usual f ≳ 10 for strong frustration.

### B-04: high-field plateau

**Check.** At 2 K χ rises from 0.032 (≤0.2 T) to 0.047 (1 T) and 0.051 emu/mol (5 T).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** Plainly visible.

### B-05: susceptibility scale

**Claim (verbatim).** "χ(TN ) = 0.0527 emu mol−1 ≈ 9 × 10−6 Oe−1 Gd−1 is the susceptibility evaluated at the Néel temperature." (§III.C, p.4)

**Internal evidence.** Peak χ: Fig. 3b ≈0.050; Fig. 3a ≈0.052. From Fig. 4a, M(7 T, 45 K) = 0.755 µB/Gd gives 0.755×5585/70000 = 0.060 emu/mol. The mismatch is general. At 5 T, 2 K: Fig. 4a M ≈0.545 µB gives 0.0609 emu/mol, Fig. 3a gives 0.0508 (ratio 1.20). At 60 K: 0.0575 against ≈0.048 (1.19). At 0.1 T, 2 K, Fig. 3b shows ≈0.037 while Fig. 3a shows ≈0.032 (1.17). Reading errors are about 2 %.

**Literature.** No outside source is needed; the judgement rests on the paper.

**Alternatives.** A mass, unit or background difference between data sets, or a second sample or orientation; the paper states none.

**Standard practice.** One normalisation for all magnetometry, with mass and corrections stated (P-4, P-12).

**Strongest reading.** The quoted value agrees with the Fig. 3a peak (about 0.052) to within about 2 %. Narrower statement established: χ(TN) is 0.050–0.060 emu/mol depending on which figure is used; which is right cannot be told from the paper.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a, Fig. 3b, Fig. 4a
- **Would settle it:** Raw moment, mass and field for the runs in Figs. 3a, 3b and 4, replotted on one scale.
- **Summary:** The value matches Fig. 3a, but Figs. 3b and 4a give 0.050 and about 0.060 emu/mol, so it is fixed only to about 20 %.

### B-06: slope softening

**Claim (verbatim).** "A systematic softening of the slope dM/dB with increasing temperature reflects the weakening of the antiferromagnetic order parameter as TN is approached from below." (§III.C, p.6, Fig. 4a)

**Internal evidence.** Fig. 4b: low-field slope increases from 2 K to 45–50 K. Fig. 4a at 7 T: 0.761 (2 K), 0.755 (45 K), 0.720 µB (60 K). The decrease is at T > TN, the paramagnetic Curie–Weiss fall. Weakening antiferromagnetic order raises the parallel susceptibility.

**Literature.** No outside source is needed; the judgement rests on the paper.

**Alternatives.** None material to this statement.

**Standard practice.** No further control is needed for the verdict.

**Strongest reading.** M/B at high field is nearly T-independent below TN and decreases above it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a, Fig. 4b, Fig. 3a
- **Would settle it:** dM/dB against T at fixed field.
- **Summary:** Below TN the slope rises or stays flat with temperature; it falls only above TN.

### B-07: linear magnetization

**Check.** M(7 T) ≈ 0.76 µB, far below 7 µB.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Linear apart from the small low-field kink the paper reports next.

### B-08: saturation field estimate

**Claim (verbatim).** "This yields an estimated saturation field of Bc′ ≈ 78 T, indicating that full polarization of the Gd3+ sublattice requires fields far exceeding those accessible in conventional laboratory measurements." (§III.C, Eq. 1)

**Internal evidence.** MS = 7×5585 = 39 095 emu/mol; divided by 0.0527 emu mol⁻¹ Oe⁻¹ this is 7.42×10⁵ Oe = 74 T. 78 T follows from rounding 9.4×10⁻⁶ to 9×10⁻⁶. With the Fig. 4a slope (0.108 µB/T) it is 65 T.

**Literature.** No outside source is needed; the judgement rests on the paper.

**Alternatives.** None material to this statement.

**Standard practice.** No further control is needed for the verdict.

**Strongest reading.** Saturation needs roughly 65–80 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 1; Fig. 4a
- **Would settle it:** Correct the arithmetic and resolve B-05.
- **Summary:** Eq. 1 with the quoted inputs gives 74 T, and the input χ is uncertain by about 20 %.

### B-09: previous high-field result

**Claim (verbatim).** "a previous high-field study on GdIn3 [15] reported an additional metamagnetic transition near 32 T, at which the magnetization reaches only ∼ 3.5 µB /Gd3+" (§III.C, p.4)

**Internal evidence.** See basis.

**Literature.** A later dHvA study states the metamagnetic transition is at 30 T [C-002]. The record of ref. 15 matches [C-003]; its text was not reached, so 32 T and 3.5 µB are not verified.

**Alternatives.** None material to this statement.

**Standard practice.** No further control is needed for the verdict.

**Strongest reading.** A metamagnetic transition near 30 T has been reported [C-002]; what ref. 15 itself reports could not be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §III.C; C-002
- **Would settle it:** Quote the value and temperature from ref. 15.
- **Summary:** Ref. 15 was not opened; a later study by Kletowski puts the transition at 30 T.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
