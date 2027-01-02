# Group B: Magnetoresistance and its origin

### B-01: Transverse MR value

**Check.** Fig. 2a: the 5 K curve ends near 112% and the curves fall monotonically with temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Fig. 2a shows about 112 percent at 5 K and 14 T, falling on warming.

### B-02: Longitudinal MR value

**Claim (verbatim).** "whereas 75% for B ∥ I configuration (Fig. 3)." (Sec. II, p. 2; Fig. 3)

**Internal evidence.** Rendered at 300 dpi, the 5 K curve of Fig. 3 ends at 81 ± 1% at 14 T (the 10 K curve at about 78%).

**Literature.** Not a literature question.

**Alternatives.** A different data set or temperature behind the number.

**Standard practice.** One value per quantity (P-5).

**Strongest reading.** The longitudinal MR at 14 T is large and positive, of order 75 to 80%.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** The numerical data behind Fig. 3.
- **Summary:** Fig. 3 reads about 81 percent at 5 K and 14 T, not 75.

### B-03: Quadratic-to-linear crossover

**Claim (verbatim).** "A crossover from quadratic MR at low fields to LMR at high magnetic fields (up to 14 T) is observed for both longitudinal (B ∥ I) and transverse (B ⊥ I) configurations." (Introduction, p. 2; abstract)

**Internal evidence.** Fig. 2b: dMR/dB rises linearly to about 2 T and then is nearly flat (a slow rise of order 10% to 14 T). Fig. 3: the inset B^2 fit holds below about 1.9 T and the 5 K curve is close to linear at high field. No derivative is shown for B parallel to I.

**Literature.** Such crossovers are common in multiband and disordered semimetals [C-005].

**Alternatives.** Not needed for the observation.

**Standard practice.** Derivative analysis is the usual demonstration (P-9).

**Strongest reading.** As written, with 'linear' meaning approximately linear.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 3
- **Summary:** The derivative saturates for B perpendicular and the parallel curve departs from B squared above 2 T into a near-linear rise.

### B-04: Kohler violation

**Claim (verbatim).** "the MR curves do not collapse onto a single curve, indicating a deviation from Kohler’s scaling." (Sec. II, p. 3; Fig. S1(b))

**Internal evidence.** Fig. S1(b) is not in the arXiv version; the paper says it is available from the author.

**Literature.** Not checked.

**Alternatives.** Not assessable.

**Standard practice.** The Kohler plot should be in the paper or a deposited supplement (P-1).

**Strongest reading.** Nothing can be said.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supporting Information statement
- **Would settle it:** Fig. S1(b) and its data.
- **Summary:** The evidence is in supporting information that was not available.

### B-05: Quantum-limit field

**Claim (verbatim).** "the magnetic field required to reach the quantum limit is estimated to be approximately 2.49 kT." (Sec. II, p. 3)

**Internal evidence.** hbar/2e = 3.291e-16 T m^2; (3π² × 0.9e27 m^-3)^(2/3) = 8.92e18 m^-2; product 2.94e3 T. The quoted 2.49 kT corresponds to n ≈ 0.70e21 cm^-3.

**Literature.** Quantum oscillations give small pockets with F = 56 T [C-001] and 65 T [C-004], so the relevant quantum-limit scale is tens of tesla, not kilotesla. The conclusion that 14 T is below it still holds.

**Alternatives.** Arithmetic slip; use of a total rather than per-pocket density.

**Standard practice.** Use per-pocket frequencies (P-6).

**Strongest reading.** The quantum limit of every reported pocket lies above 14 T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; C-001; C-004
- **Would settle it:** Quote the smallest measured oscillation frequency.
- **Summary:** The stated formula and density give 2.94 kT, and the small pockets of PdTe have far lower quantum-limit fields.

### B-06: Absence of Landau quantization

**Claim (verbatim).** "we did not observe the quantum oscillations in the MR data up to 14 T at the lowest measured temperature, indicating the absence of Landau quantization." (Sec. II, p. 4)

**Internal evidence.** No oscillation is visible in Figs. 2 and 3.

**Literature.** de Haas-van Alphen oscillations, that is Landau quantization, are reported in PdTe below 14 T, including in [42] [C-001, C-004].

**Alternatives.** Shubnikov-de Haas amplitude below the noise.

**Standard practice.** A null in one probe does not show absence (P-9).

**Strongest reading.** No Shubnikov-de Haas oscillations are resolved in these MR data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2-3; C-001; C-004
- **Would settle it:** Torque or magnetization on the same crystal.
- **Summary:** Oscillations are absent from the MR shown, but magnetization studies of PdTe see them in this field range.

### B-07: Abrikosov mechanism excluded

**Claim (verbatim).** "the observed LMR in PdTe cannot be explained by the Abrikosov quantum-limit mechanism." (Sec. II, p. 4)

**Internal evidence.** Linear behaviour starts near 2 T at 5 K.

**Literature.** The smallest reported pocket has F ≈ 56 to 65 T [C-001, C-004], so the lowest-Landau-level condition is not met at 2 to 14 T for reported pockets. This replaces the paper's kilotesla estimate (B-05).

**Alternatives.** An undetected pocket with F of a few tesla would reopen the question; none is reported.

**Standard practice.** Per-pocket comparison.

**Strongest reading.** As written, for the reported Fermi surface.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2-3; C-001; C-004
- **Summary:** Linear MR from about 2 T is far below the quantum limit of even the smallest reported pocket.

### B-08: Crossover field versus inverse mobility

**Claim (verbatim).** "The crossover field scales with inverse Hall mobility" (Abstract; Sec. II, p. 4; Fig. 2e)

**Internal evidence.** Points read from Fig. 2e (Bc in T, 1/mu_eff in 1e-3 Vs/cm^2): (2.0, 0.50), (2.3, 0.60), (3.1, 1.17), (4.2, 1.75), (5.6, 2.72), (7.0, 3.87), (10.1, 4.6). A straight-line fit gives Bc = (1.8 ± 0.15) × [1/mu] + (1.0 ± 0.4) T; without the highest-temperature point the intercept is 1.4 ± 0.1 T. The product Bc × mu_eff falls from 4000 to 1800 (T cm^2/Vs), a factor of about 2. The relation the paper writes, Bc proportional to 1/mu_eff, needs a zero intercept. Mobilities also carry the scale problem of A-05; a common factor would not change the linearity.

**Literature.** The mobility-fluctuation prediction quoted is a proportionality [C-005].

**Alternatives.** Any two quantities that change monotonically with temperature will correlate; Bc from two hand-drawn lines has unstated uncertainty.

**Standard practice.** Fit with intercept, uncertainties on Bc and mu (P-12).

**Strongest reading.** Bc increases monotonically, roughly linearly, with 1/mu_eff as defined from the two-band fit.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2e
- **Would settle it:** Bc and an independently constrained mobility with uncertainties, fitted with a free intercept.
- **Summary:** Bc is roughly linear in 1/mu_eff with a large offset, not proportional to it.

### B-09: Parish-Littlewood origin

**Claim (verbatim).** "we conclude that LMR in PdTe is most likely attributed to the classical Parish–Littlewood model." (Sec. II, p. 4; abstract; conclusions)

**Internal evidence.** Support: the high-field slope follows mu_eff with temperature (Fig. 2d) and Bc rises as mu_eff falls (Fig. 2e). No measurement of the mobility spread, of inhomogeneity, or of a sample with different disorder is given. The conclusions say the behaviour 'strongly supports' this origin.

**Literature.** [57] predicts MR scaling with <mu> and a crossover near 1/<mu> when the spread is small [C-005]. Here 1/mu_eff corresponds to about 5.6 T at 5 K against Bc ≈ 2.3 T, and Bc is not proportional to it (B-08). Definitions of a crossover field carry factors of order one, so this is a tension, not an exclusion.

**Alternatives.** Multicarrier transport (the paper itself invokes it for Kohler violation), open or anisotropic Fermi-surface orbits, or contact and current-path inhomogeneity would also give a quadratic-to-near-linear MR whose slope tracks mobility. None is tested.

**Standard practice.** Compare samples of different disorder, or model the MR with measured multiband parameters (P-4).

**Strongest reading.** The LMR is compatible with a classical, mobility-controlled origin, and not with the quantum limit.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d,e; C-005
- **Would settle it:** LMR and Bc across crystals of different residual resistivity, with a mobility from rho(0) and Hall data.
- **Summary:** The data are compatible with mobility fluctuations but do not single them out.

### B-10: Weak-disorder regime

**Claim (verbatim).** "system obeys (Bc ∝ µ−1 ef f ), suggesting that PdTe lies in the weak-disorder regime." (Sec. II, p. 4)

**Internal evidence.** Bc is not proportional to 1/mu_eff (B-08).

**Literature.** In [57] the crossover sits at 1/<mu> for spread smaller than the mean and at 1/(spread) when larger [C-005]. Bc below 1/mu_eff would, taken at face value, point toward the larger-spread case rather than away from it.

**Alternatives.** The order-one ambiguity in defining Bc.

**Standard practice.** Estimate the spread independently (P-14).

**Strongest reading.** Not established either way. The abstract and conclusions (p. 11) rest the mobility-fluctuation reading on the Bc relation and do not use the disorder regime, and the mechanism allows either regime [C-005], so dropping this assignment leaves them as judged under B-08 and B-09.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-08
- **Basis:** paper: Fig. 2e; C-005
- **Would settle it:** A network or effective-medium fit giving the spread over mean mobility.
- **Summary:** The proportionality it rests on is not what Fig. 2e shows.

### B-11: Slope tracks mobility

**Check.** Fig. 2d: mu_eff and the high-field slope fall together from 5 to 75 K; their ratio stays within about a factor of two except at 75 K where the slope is near zero.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Summary:** Both fall monotonically together on warming.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
