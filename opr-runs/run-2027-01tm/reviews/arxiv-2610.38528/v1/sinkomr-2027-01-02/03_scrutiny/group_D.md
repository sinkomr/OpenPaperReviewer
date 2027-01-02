# Group D: Differential coefficient and comparisons

### D-01: Differential coefficient of about 5000 ppm/T

**Claim (verbatim).** "This transition produces a giant differential piezomagnetic coefficient of approximately 5000 ppm T-1" (Abstract; p. 8)

**Internal evidence.** The derivative plotted in Fig. 3d is about ten times the slope of the curves in Fig. 3a. At 290 K, λ goes from 5 ppm at 5.5 kOe to 55 ppm at 6.5 kOe: 50 ppm / 1 kOe = 50 ppm / 0.1 T = 500 ppm/T; Fig. 3d shows 4900 ppm/T at 6.0 kOe. Same estimate at 300, 280, 270, 260, 250, 240 K gives 460, 460, 370, 350, 380, 400 ppm/T, against plotted 4500, 4600, 3700, 3600, 3800, 3950. Independently, the area under each peak should equal the strain step: ∫(dλ/dH)dH at 290 K is about 650 ppm, but the step is 70 ppm; the ratio is 9.0-9.7 from 250 to 300 K. The text figure "exceeding 5000" is also not in Fig. 3d, whose highest point is about 4900.

**Literature.** Comparison values are in D-02 to D-07.

**Alternatives.** A finer field grid in the derivative cannot explain it: the integral test does not depend on resolution, and Fig. 3a points are spaced 0.5 kOe. A conversion of ppm/kOe to ppm/T with a factor 100 in place of 10 would reproduce the plotted values exactly; the paper describes no procedure.

**Standard practice.** The derivative method should be stated (P-2, P-13).

**Strongest reading.** The strain data in Fig. 3a support a peak dλ/dH of about 500 ppm/T (range 350-500 over 240-300 K, about ±15 % from reading).

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 3d
- **Would settle it:** Replot dλ/dH from the raw data with the unit conversion shown
- **Summary:** Slopes and integrals of Fig. 3a give about 500 ppm/T, ten times less than claimed

### D-02: Exceeds commercial FeGa alloys

**Check.** With the corrected value of about 500 ppm/T (D-01), TbMn6Sn6 is below the 0.17 ppm/Oe = 1700 ppm/T that the paper itself quotes from [29], confirmed in the source [C-004]. The [29] material is a Pt-doped directionally solidified laboratory alloy, not a commercial one; no commercial value is given in the paper. The undoped Fe-Ga samples in Fig. 4b of [29] peak near 0.05-0.08 ppm/Oe (about 500-800 ppm/T, read from the plot), so the corrected value does not "far exceed" those either.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Fig. 3a; p. 8; C-004
- **Would settle it:** Correct the derivative and redo the comparison with stated conditions
- **Summary:** Corrected value is about 3 times below the FeGa figure the paper cites

### D-03: Exceeds other topological materials

**Claim (verbatim).** "far exceeding the values reported for other topological magnetic materials" (Abstract)

**Internal evidence.** Only Mn3Sn is compared (10 and 15 ppm/T). At about 500 ppm/T the ratio is about 20-50 (350-500 over 11-15), not about 330-500.

**Literature.** [C-003] reports longitudinal and transverse coefficients near 15 and 11 ppm/T. A later study reports Mn3Sn magnetostriction above 400 ppm, nearly linear in field [C-010] (abstract); its slope was not obtained.

**Alternatives.** A peak derivative at a first-order step and a linear coefficient are different quantities.

**Standard practice.** A comparison set of more than one material with field conditions.

**Strongest reading.** The peak differential response exceeds the linear coefficient reported for Mn3Sn in [17] by more than an order of magnitude.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-003; C-010
- **Would settle it:** A table of differential coefficients for topological magnets with field and temperature
- **Summary:** Holds against Mn3Sn linear coefficient only, by about 20-50 rather than the implied factor

### D-04: Among the most field-sensitive materials

**Check.** With about 500 ppm/T, the value is below the FeGa figure the paper quotes (1700 ppm/T [C-004]) and far below its Terfenol-D figure (13000 ppm/T, not verified). The response also needs a bias of 0.3-3.8 T and exists only in a narrow window around the step. No other evidence for the ranking is offered.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Figs. 3a, 3d; p. 8; C-004
- **Would settle it:** Corrected values compared with established magnetostrictive materials at matched bias field
- **Summary:** Ranking rests on a derivative that is ten times too large

### D-05: Terfenol-D 13000 ppm/T

**Check.** The cited work is on polymer-bonded Terfenol-D composites (published 1999; cited as 1994). Only the record could be read [C-005], so the number cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-005; paper: p. 8, ref. [28]
- **Would settle it:** The page of [28] giving the value, or a primary d33 measurement
- **Summary:** Source not accessible; its year is misprinted

### D-06: Galfenol 1700 ppm/T

**Check.** [29] reports a maximum dλ/dH of 0.17 ppm/Oe for a directionally solidified Fe-Ga-Pt sample; 0.17 × 10^4 = 1700 ppm/T [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Source gives 0.17 ppm/Oe

### D-07: Mn3Sn 10 and 15 ppm/T

**Check.** [17] reports about -1.5 × 10^-5 and +1.1 × 10^-5 T^-1 [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Source gives about 15 and 11 ppm/T

### D-08: Maxwell relation

**Check.** With H in A/m the relation is (∂λ/∂H)σ = μ0 (∂M/∂σ)H; with B = μ0H it is (∂λ/∂B)σ = (∂M/∂σ)H. It holds for reversible equilibrium states, which is not shown for a first-order step. No stress-dependent magnetization is measured, so the "piezomagnetic coefficient" of the title is inferred, not measured. [C-011] (abstract) treats piezomagnetism and linear magnetostriction in antiferromagnets.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-011
- **Would settle it:** M(H) under known uniaxial stress
- **Summary:** Valid for reversible states with consistent units; reversibility at the step is not shown

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
