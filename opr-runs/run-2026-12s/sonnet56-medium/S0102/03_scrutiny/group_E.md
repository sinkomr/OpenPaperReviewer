# Group E: Muon-site and dipolar-field calculations

### E-01: Calculated muon sites

**Claim (verbatim).** "the algorithm identifies two stable muon stopping sites: the first at fractional coordinates (0.269, 0.356, 0.275) corresponding to the Wyckoff 24l position" (Sec. III, Fig. 9)

**Internal evidence.** Coordinates are given. No site energies, distances to oxygen or relative occupation are given. In Fig. 9 the stars sit on the upper part of a surface labelled 'Stability', and the sign convention is not stated, so the caption's 'potential minima' cannot be read from the plot.

**Literature.** Ref. 35 (same group, preprint) describes the code and lists these same coordinates; its comparison for these compounds cites the present paper [C-003].

**Alternatives.** Other minima, or different occupation.

**Standard practice.** Sites are validated against DFT+µ or against measured precession frequencies (P-28).

**Strongest reading.** The code returns the two listed positions.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9; C-003
- **Would settle it:** DFT+µ relaxation with energies for both sites.
- **Summary:** Stability is not shown in a checkable form.

### E-02: Moments used as inputs for the Ho compound

**Claim (verbatim).** "we calculated the dipolar fields for both scenarios using their respective saturation effective magnetic moments" (Sec. III)

**Internal evidence.** K1: Ho 4.952, Ru 0.524; K2: Ho 4.127, Ru 1.105 µB.

**Literature.** Ref. 18 Table-1 gives these values at 8.1 K; at 1.5 K they are 5.856, 0.574 (K1) and 4.920, 0.995 (K2). Its text calls the total Ho moment at 8.1 K nearly saturated [C-001].

**Alternatives.** None.

**Standard practice.** Inputs match the source and their temperature is stated (P-29).

**Strongest reading.** The fields are computed from the 8.1 K neutron moments, about 15 % below the 1.5 K values per structure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** State the temperature, or recompute with the 1.5 K moments.
- **Summary:** The inputs are 8.1 K moments, below the 1.5 K values of the cited work.

### E-07: Moment used as input for the Gd compound

**Claim (verbatim).** "utilizing the saturation moments of Gd = 7.94 µB and Ru = 1.7 µB" (Sec. III)

**Internal evidence.** 7.94 µB is g√(J(J+1)) for Gd3+ (g = 2, J = 7/2), the paramagnetic effective moment. The largest ordered moment is gJ = 7.0 µB. No Gd magnetic structure or propagation vector is stated.

**Literature.** Ref. 35 lists the same moments with k = (0.5 0 0) for Gd [C-003].

**Alternatives.** None.

**Standard practice.** Inputs are ordered moments and the structure is stated (P-29).

**Strongest reading.** The Gd fields are computed with a moment 13 % too large in an assumed structure.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III; C-003
- **Would settle it:** Recompute with a moment of at most 7 µB, stating the assumed structure.
- **Summary:** 7.94 µB is the paramagnetic effective moment, above the 7 µB ordered maximum.

### E-03: Gd fields agree with Gaussian relaxation

**Claim (verbatim).** "This larger and more discrete field scale aligns perfectly with the homogenous, quasi-static Gaussian relaxation observed experimentally in the Gd system." (Sec. III)

**Internal evidence.** 3248 and 5095 G correspond to precession at 44 and 69 MHz. The measured σ of 0.135 per µs corresponds to 1.6 G. Two fields differing by 1.8 kG are not a narrow distribution.

**Literature.** [C-009].

**Alternatives.** None rescues the comparison.

**Standard practice.** P-25.

**Strongest reading.** The calculated fields are large enough to explain the lost asymmetry.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Fig. 3d; paper: Sec. III; C-009
- **Would settle it:** Compare calculated frequencies with continuous-source spectra.
- **Summary:** Measured width is about 2000 times smaller than the calculated fields.

### E-04: Two multiplicities explain two components

**Claim (verbatim).** "The identification of multiple stopping sites with structural multiplicities 24l and 12j in the Ho compound naturally explains the baseline origin of the two-component exponential relaxation." (Sec. III)

**Internal evidence.** No calculated relaxation rate, occupation or field fluctuation links either site to A1 or A2. The fitted amplitude ratio does not track 2:1 (B-07).

**Literature.** Two sites generally give two components [C-007].

**Alternatives.** Two sites is a plausible source; so is a continuous rate distribution.

**Standard practice.** Assignment uses amplitudes or coupling strengths (P-28).

**Strongest reading.** Two candidate sites make two relaxation components plausible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 4; C-007
- **Would settle it:** Show that calculated couplings give the ratio of λ1 to λ2.
- **Summary:** Plausible, but no quantitative link to the fit.

### E-05: Calculated fields agree with Redfield

**Claim (verbatim).** "providing excellent quantitative agreement with the dynamic root-mean-square local field (Hloc ∼ 1412–1488 G) extracted from our Redfield LF decoupling analysis" (Sec. III)

**Internal evidence.** Table I values fail (D-03; plotted curves imply tens of gauss). Also, static dipolar fields of ordered moments and the fluctuating amplitude in Eq. (4) are different quantities, and a range of 777-1678 G agreeing with 1412-1488 G is loose.

**Literature.** [C-009].

**Alternatives.** Coincidence of scale.

**Standard practice.** P-25, P-26.

**Strongest reading.** No agreement is established.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Eq. (4), Table I, Fig. 7
- **Would settle it:** Redo the comparison with corrected fit values and static frequencies.
- **Summary:** The figure implies 55-75 G, not about 1.4 kG.

### E-06: Calculations explain the broad distribution

**Claim (verbatim).** "machine-learning-assisted muon site and dipolar field calculations confirm that this broad field distribution naturally emerges from muons sensing distinct, coexisting magnetic domains across different structural sites" (Abstract)

**Internal evidence.** The calculation returns four discrete static values (1678, 1448, 1273, 777 G), not a distribution. The coexisting domains are an input taken from Ref. 18, not a result. The experimental width it is compared with is Table I (fails) and no other distribution is measured. Two components persist where no domains exist. Taken as static, fields of this size would leave 60 to 90 % of the asymmetry under 2000 G, against about 30 % seen at 2 K (D-08); the paper does not compare them.

**Literature.** Ref. 18 supplies K1 and K2 [C-001]; Ref. 35 cites this paper as its experimental comparison for these compounds, so it is not independent validation [C-003].

**Alternatives.** Two sites in one state; continuous distributions from disorder or dynamics.

**Standard practice.** A simulated polarization from the calculated fields is compared with the spectra (P-28).

**Strongest reading.** Given the neutron-reported structures and the two candidate sites, a spread of static fields of roughly 0.8 to 1.7 kG is expected.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 9; C-001; C-003
- **Would settle it:** Simulate A(t) from the calculated fields and fractions and compare with data.
- **Summary:** Gives an expected spread; does not confirm a measured distribution or domains.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
