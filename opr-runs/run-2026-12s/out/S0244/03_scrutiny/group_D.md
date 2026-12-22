# Group D: Octahedral distortion analysis

### D-01: Bond lengths converge at 300 °C

**Claim (verbatim).** "the different Co–O and Nb–O bond distances progressively converge upon heating and become nearly identical around TOD ≈ 300◦ C, indicating a substantial reduction in the radial distortion" (Sec. IV, Fig. 10(a,b))

**Internal evidence.** Table I reproduces the 25 °C values (reviewer recomputation: Co-O 2.019, 2.021, 2.112; Nb-O 1.996, 2.028, 2.049 Å). At 300 °C a = b = 5.661 Å, c/√2 = 5.659 Å and β = 89.95°: the cell is cubic within reading error, where powder data constrain the three oxygen sites worst.

**Literature.** Barnes et al. report that pseudo-cubic cell dimensions complicate structure determination in related A2MTaO6 and A2MNbO6 perovskites [C-003]. An earlier XRD refinement of this composition gives mean Co-O 2.00 and Nb-O 2.07 Å at room temperature [C-001], against 2.05 and 2.02 here. Co K-edge EXAFS at 300 K gives four Co-O near 2.025 and two axial near 2.14 Å [C-002]; here the apical Co-O3 is the shortest, 2.02 Å.

**Alternatives.** Parameter correlation at high pseudosymmetry would drive the sites toward similar lengths. The smooth trends and small error bars do not exclude it: least-squares esds describe the minimum found, not false minima, model error or starting-value dependence.

**Standard practice.** Neutron or total-scattering data, or restraints and a correlation analysis, would be expected (P-15). The paper notes that neutrons 'would be desirable'.

**Strongest reading.** The refined values converge near 300 °C.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 9, 10(a,b); C-001; C-002; C-003
- **Would settle it:** Neutron powder diffraction at 25, 300 and 500 °C.
- **Summary:** The distances come from powder XRD at a near-cubic metric and disagree with earlier published measurements on this compound.

### D-02: Inversion of in-plane bond hierarchy

**Claim (verbatim).** "before reversing upon further heating due to an inversion of the in-plane Co–O and Nb–O bond-length hierarchy." (Abstract; p. 14)

**Internal evidence.** Fig. 10 shows Co-O1 > Co-O2 below and < above about 300 °C, and the opposite for Nb. The same P21/n refinement can be tested above 750 °C, where the paper assigns I2/m. In I2/m all four in-plane Co-O bonds are one distance (site 8j), as are the four Nb-O bonds. Fig. 10 gives Co-O 2.006 and 2.077 Å and Nb-O 2.133 and 2.007 Å at 900 °C. Table I's own I2/m model gives 1.995 (four) and 2.123 (four). So the procedure returns in-plane differences of 0.07-0.13 Å that the assigned symmetry forbids. These are as large as or larger than the hierarchy being inverted (0.09 Å for Co and 0.05 Å for Nb at 25 °C).

**Literature.** EXAFS on this compound treats the four equatorial Co-O bonds as equal because their differences are below its resolution, and finds the axial pair long [C-002].

**Alternatives.** The crossover lies where the metric is cubic, so it is unlikely to be better constrained than the 900 °C refinement (a − b = 0.017 Å). Correlation among O1 and O2 coordinates at a near-cubic or I-centred metric produces such splittings. Refining above T_PT in P21/n, chosen to avoid discontinuities, is itself singular. A reply that P21/n is used only for comparability does not help: the output there is demonstrably not determined by the data.

**Standard practice.** The split would be shown to be stable to starting values and to restraints, or measured with neutrons (P-3, P-15).

**Strongest reading.** The refined O1 and O2 lengths cross near 300 °C; a physical inversion is not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Table I, Fig. 10(a,b); C-002
- **Would settle it:** Neutron refinement on both sides of 300 °C, with restraint and starting-value tests.
- **Summary:** The same refinement gives unequal in-plane bonds above 750 °C where I2/m requires them equal.

### D-03: Distortion minimum at T_OD

**Claim (verbatim).** "At TOD , the radial and angular distortion parameters of the CoO6 and NbO6 octahedra decrease to near-zero values before reversing upon further heating" (Abstract; Figs. 10(c,d))

**Internal evidence.** Δ recomputed from Table I is 4.5e-4 (Co) and 1.2e-4 (Nb) at 25 °C, matching Fig. 10. So the arithmetic is right; the inputs are the problem. The minimum coincides with a = b ≈ c/√2 (cubic metric, though the Co-O-Nb angles stay at 156-160°, so the octahedra are still tilted). The esds on the bond lengths (±0.003-0.006 Å) do not cover false minima or model error. Angular distortion is in Fig. S14, not obtained.

**Literature.** Δ at room temperature disagrees with other data on the compound: earlier XRD gives a different Co/Nb size ordering [C-001] and EXAFS an elongated axial pair [C-002]. Pseudo-cubic metrics are a known obstacle [C-003].

**Alternatives.** (1) Refinement pseudosymmetry: least-squares settles near the higher-symmetry solution where reflections coincide. Nothing excludes it, and the in-plane splitting forbidden by I2/m above 750 °C (D-02) shows the method's systematic error is large enough. (2) A real reduction of distortion: possible, not demonstrated.

**Standard practice.** Neutron data, correlation matrices or restrained refinements would be expected before reporting Δ of order 1e-5 to 1e-4 (P-3, P-15).

**Strongest reading.** Refined Δ has a minimum near 300 °C, where the metric is cubic. That the octahedra become nearly regular is not shown. The paper's caveat that neutrons would be desirable (p. 11) is not carried into the abstract or conclusion.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-01, D-02
- **Basis:** paper: Figs. 9, 10, 11(b), Table I; C-001; C-002; C-003
- **Would settle it:** Neutron powder diffraction through 300 °C.
- **Summary:** The near-zero values come from oxygen positions that powder XRD does not fix at this cell metric.

### D-04: Step changes at T_PT

**Claim (verbatim).** "Co– O1 and Co–O3 bond distances exhibit noticeable steplike changes at TPT ∼ 750◦ C [Fig. 10(a)]. This reflects a substantial reorganization of the octahedral framework" (Sec. IV, Fig. 10(a))

**Internal evidence.** Reviewer recomputation of Table I at 900 °C: Co-O = 1.995 Å (four) and 2.038 Å (two), Nb-O = 2.123 (four) and 1.990 (two); apical Co-O-Nb 176°. Figs. 10 and 11 at 900 °C show Co-O 2.006, 2.077, 2.063, Nb-O 2.133, 2.007, 1.993 and apical angle near 166°. The two descriptions of one pattern differ by up to 0.12 Å (Nb-O2) and 10°. The I2/m apical Co-O (2.038 Å) equals the P21/n Co-O3 at 750 °C (2.039 Å), so it shows no Co-O3 step. In the I2/m model Nb-O averages 0.07 Å longer than Co-O, the reverse of Fig. 10's room-temperature order.

**Literature.** No outside source is needed.

**Alternatives.** The steps are what an ill-conditioned P21/n refinement of an I-centred structure would give.

**Standard practice.** Bond lengths should be quoted from the model in the assigned space group (P-16).

**Strongest reading.** The refinement output changes at 750 °C; a physical reorganisation of this size is not established. No abstract or conclusion statement rests on these steps: the transition stands on Figs. 5 and 7.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 10(a,b), Fig. 11(b)
- **Would settle it:** Report I2/m-derived distances above T_PT and check them with neutrons.
- **Summary:** The plotted P21/n values are incompatible with the paper's own I2/m refinement.

### D-05: Bond inversion explains Raman turnover

**Check.** The Raman minima are at about 350 °C, the bond-length crossing near 300 °C. An exchange of which in-plane bond is longer does not by itself change the sign of dω/dT, and no estimate is given. The cited work assigns modes; it does not address this [C-007].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Figs. 2(b-d), 10; C-007
- **Would settle it:** Lattice-dynamics calculation using confirmed structures.
- **Summary:** The inversion is not established and no calculation links it to the frequencies.

### D-06: Tilt angles straighten steadily

**Check.** Δθ in Fig. 11(c) decreases monotonically (recomputed 16.4e-3 at 25 °C, 12.5e-3 at 900 °C). Fig. 11(b) shows the O1 angle falling from about 156° to 151.5° between 300 and 750 °C, so not every bond straightens. All angles depend on the oxygen positions of D-01.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 11(b,c)
- **Would settle it:** Neutron angles.
- **Summary:** The mean-square deviation falls steadily but the O1 angle bends further from 180° above 300 °C.

### D-07: Angular distortion tracks radial

**Check.** The data are only in the supplement. They would share the inputs questioned in D-01.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 14
- **Would settle it:** Fig. S14 and its definition of the angle.
- **Summary:** Fig. S14 was not obtained.

### D-08: Low-energy modes couple to tilts and A cations

**Check.** Coupling of low modes to A-cation translation and librations is reported for related tungstates [C-009]. Absence of an anomaly in two monotonic quantities is not evidence of coupling. The paper words it as a suggestion and asks for calculations.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 15; C-009
- **Would settle it:** Lattice-dynamics calculation.
- **Summary:** The general assignment has literature support; the temperature argument adds little.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 4 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-03, D-06
- Registry changes made in this phase: none
