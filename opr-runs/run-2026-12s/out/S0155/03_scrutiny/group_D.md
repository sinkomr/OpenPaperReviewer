# Group D: Lattice and bonds

### D-01: c nearly unchanged

**Check.** Fig. 5a shows (004) at a constant position near 10.64°, and (200) moves by about 0.17°.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The diffraction peaks shown support a change mainly in a.

### D-02: a changes by 0.04 A, about 1 %

**Claim (verbatim).** "the valence transition in EPS strongly affects the a-axis lattice parameter, with an overall change of 0.04 Å, a relative change of the order of 1%." (Introduction, p. 3)

**Internal evidence.** Fig. 6b: 4.242 A at 298 K to 4.172 A at 20 K, a change of 0.070 A or 1.7 %.

**Literature.** Peters et al. give about 1.8 % [C-001]; Song et al. quote 4.24 to 4.16 A [C-005].

**Alternatives.** A narrower temperature window could give 0.04 A, but none is stated.

**Standard practice.** Recompute from data (P-11).

**Strongest reading.** a changes by about 0.07 A.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6b; C-001
- **Would settle it:** Statement of the temperature window used.
- **Summary:** The paper's own data give 0.07 A, 1.7 %.

### D-03: Contraction comes from phase fractions

**Claim (verbatim).** "revealing that the apparent lattice contraction originates from the evolution of their relative phase fractions." (p. 11)

**Internal evidence.** The lattice parameter of each component also moves: aHT 4.226 (150 K), 4.220 (120), 4.208 (87); aLT 4.200 (120), 4.181 (87). And the lab average at 87 K equals aLT (4.181) although the fit puts 47 % of the sample in the high-temperature phase; the weighted mean would be 0.47*4.208 + 0.53*4.181 = 4.194 A.

**Literature.** Mossbauer work on bulk samples saw the valence change continuously [C-003].

**Alternatives.** Continuous valence change within a distributed sample explains both the shifts and the broadening.

**Standard practice.** Decompose the contraction quantitatively (P-6).

**Strongest reading.** A changing fraction contributes, along with continuous contraction of both components beyond that expected of a fixed-valence phase.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6b, 8b
- **Would settle it:** A quantitative decomposition with uncertainties at more temperatures.
- **Summary:** Both components contract strongly themselves, so fraction transfer alone does not produce the contraction.

### D-04: Averaged analysis masks structure

**Claim (verbatim).** "average lattice parameter analysis can mask this structural complexity" (Conclusion, p. 16-17)

**Internal evidence.** Fig. 6b lab values deviate from aHT between about 100 and 180 K. The lab and synchrotron series are different instruments with no cross-calibration shown.

**Literature.** Kliemt et al. resolve shifts with lab data on single crystals [C-002].

**Alternatives.** Lab temperature offset or resolution.

**Standard practice.** Fit the synchrotron data with one phase too (P-9).

**Strongest reading.** A single-cell fit of low-resolution data cannot report two components.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b
- **Would settle it:** A one-phase fit of the same synchrotron patterns.
- **Summary:** True as a general point; the comparison shown mixes two instruments.

### D-05: Thermal expansion coefficients

**Claim (verbatim).** "The values of αHT and αLT are 2.8904*10-5 and 3.0309*10-5 per Kelvin respectively." (p. 10)

**Internal evidence.** Fig. 6b gives, approximately, (4.2415-4.2285)/(4.235*115) = 2.7e-5 /K and (4.176-4.1715)/(4.174*40) = 2.7e-5 /K, consistent with 2.9 and 3.0e-5 within reading error (about 20 % for the low range). Two points per range, five digits, no uncertainty; they are linear coefficients of a.

**Literature.** Not needed.

**Alternatives.** Temperature offsets in the cryostat.

**Standard practice.** Fit several points and give uncertainties (P-3).

**Strongest reading.** Both coefficients are near 3e-5 /K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b, p. 10
- **Would settle it:** Least-squares slopes with uncertainties.
- **Summary:** Magnitude agrees; the quoted precision is not supported by two points per range.

### D-06: No phonon expansion below 50 K

**Claim (verbatim).** "A Debye equation of state indicates that below 50 K, no thermal expansion should occur. In contrast, the changes in the lattice parameter a at these temperatures is clearly due to the valence instability" (Conclusion, p. 17)

**Internal evidence.** With Theta_D = 215 K, the Debye heat capacity at 50 K is 0.46 of 3R, so phonon expansion is not negligible there. No equation of state is computed. Over 20-60 K the Debye C/3R runs from 0.06 to 0.57, against about 0.95 at 175-290 K, yet alpha is as large as at high T.

**Literature.** The source of Theta_D is a merged reference [37] that could not be checked.

**Alternatives.** Phonon expansion, plus electronic terms. The excess over the Debye expectation is consistent with continuing valence change.

**Standard practice.** Calculate the Gruneisen prediction and compare (P-11).

**Strongest reading.** Expansion at 20-60 K exceeds a simple Debye estimate by roughly a factor of two to three, which suggests an extra contribution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 10, 17; Debye function
- **Would settle it:** A Debye-Gruneisen fit to a(T) with a non-transforming reference compound.
- **Summary:** Phonon expansion does not vanish below 50 K; only an excess over it could point to valence change.

### D-07: Pressure estimate 300 MPa

**Claim (verbatim).** "the thermally induced pressure change is estimated to be of order ∼300 MPa for a temperature variation of 100 K." (p. 11)

**Internal evidence.** B*alpha*dT = 100 GPa * 3e-5 * 100 K = 0.3 GPa. The alpha used is the linear coefficient of a; equation (2) needs the volume coefficient, about 2*alpha_a if c is constant, giving about 0.6 GPa.

**Literature.** Bulk-modulus range is quoted without a source.

**Alternatives.** Not applicable.

**Standard practice.** Use the volume coefficient (P-11).

**Strongest reading.** The thermal-pressure scale is a few hundred MPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: eq. 2, p. 11
- **Would settle it:** Recompute with volume expansion.
- **Summary:** Arithmetic is right but the linear coefficient was used where the volume one is needed.

### D-08: z increases on cooling in all samples

**Claim (verbatim).** "A clear trend is observed across all samples: the z-value increases as the temperature decreases" (p. 14; conclusion)

**Internal evidence.** Fig. 9d: Ge2.5% and Ge5% rise on cooling; EPS is non-monotonic (0.3789 at 87 K, 0.3794 at 120, 0.3786 at 150, 0.3789 at 200, 0.3784 at 298). No error bars. At 298 K Fig. 9d gives 0.3784, 0.3771, 0.3777, against Table 1's 0.3779, 0.3780, 0.3744; the Ge5% mismatch, 0.0033, exceeds every temperature variation plotted.

**Literature.** Single-crystal z values at 295 K are 0.3774-0.3778 [C-001].

**Alternatives.** Refinement correlations or a different refinement for the figure than for the table.

**Standard practice.** One set of values with uncertainties (P-10, P-14).

**Strongest reading.** z rises on cooling in the two Ge samples in the Fig. 9 refinements.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 9d, Table 1
- **Would settle it:** Reconciled z values with uncertainties.
- **Summary:** EPS shows no clear trend, and Fig. 9d disagrees with Table 1 at room temperature.

### D-09: EPS bond contraction below Tv

**Claim (verbatim).** "A distinct decrease in Eu–Pd, Eu–Si, and Pd–Pd bond lengths is observed below Tv for EPS" (p. 14)

**Internal evidence.** Fig. 9a-c show steeper drops below 150 K for EPS. The distances recomputed from a, c and z match panels (a) Eu-Pd, (b) Eu-Si, (c) Pd-Pd, though all three axes are labelled 'Eu-Pd'.

**Literature.** Consistent with the known change in a [C-001].

**Alternatives.** None needed.

**Standard practice.** Label axes (P-12).

**Strongest reading.** Distances contract through the transition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9a-c
- **Summary:** The contraction is visible and follows from the change in a.

### D-10: Similar trend in Ge2.5%

**Claim (verbatim).** "In the Ge-substituted compounds, a similar decreasing trend is evident for EPS-Ge2.5%" (p. 14)

**Internal evidence.** Tv is 87 K, the lowest synchrotron temperature, so there are no bond data below Tv. The small drop plotted is comparable to that of Ge5% above its transition.

**Literature.** Not needed.

**Alternatives.** Ordinary thermal contraction.

**Standard practice.** Data below Tv (P-9).

**Strongest reading.** Distances decrease on cooling to 87 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9a-c, p. 6
- **Would settle it:** Refinements below 87 K.
- **Summary:** No data exist below this sample's Tv.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
