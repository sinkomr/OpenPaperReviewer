# Phase 3: Group C, Theory and closure

### C-01: Gradient expansion and fastest mode

**Check.** Repeating SI S1: odd kernel, moments nu = 2 int r^2 u, mu = (1/3) int r^4 u, growth rate maximum at k^2 = nu/(2 mu), so Lambda* = 2 pi sqrt2 sqrt(mu/nu). Dimensions agree.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SI S1
- **Summary:** The expansion and linear growth rate follow correctly.

### C-02: Structure-weighted interaction without Boltzmann closure

**Claim (verbatim).** "The effective interaction is therefore the measured bond depth weighted by the measured structure, u(r) = − Wtw g(r), [8] with no Boltzmann closure." (p. 6, Eq. 8; SI S3-S4)

**Internal evidence.** Being athermal says g(r) is not a Boltzmann weight; it does not say the potential is -W_tw g(r). Under Eq. 8 the interaction at a separation is strong because cells are found there, including every further shell, which is why the moment has to be cut at the first shell by hand. SI S4 obtains it from the hypernetted-chain expression with W_tw put in place of k_BT, an equilibrium closure that SI S3 argues does not apply, and only as a large-g limit (the two differ by a factor 0.72 on the data). In SI S3 the fitted energy scale follows W_tw (r = 0.99) partly by construction, since U(r) = W_tw s(r) with one shape s.

**Literature.** No outside source establishes this closure, and none is cited for it.

**Alternatives.** Counting bonds directly, n_c W_tw per cell, gives the same first-shell number without any potential.

**Standard practice.** A closure used for a quantitative prediction is normally tested on a case with a known answer. (P-4)

**Strongest reading.** The first-shell integral of Eq. 8 equals bond depth times neighbour count; as a pair potential it is an assumption.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 8; SI S3-S4
- **Would settle it:** Test the closure in particle simulations with a known short-range potential in the kinetically arrested regime.
- **Summary:** Athermality does not by itself give u = -W g; it is an ansatz, and the thermal-closure analogy does not derive it.

### C-03: Drive equals cohesive binding energy

**Claim (verbatim).** "This is the central link of the paper across scales: up to geometric factors, the destabilizing coefficient is the cohesive binding energy of a cell" (p. 6, Eqs. 9-10; Abstract)

**Internal evidence.** Given Eq. 8 restricted to the first shell, nu = -V n_c W_tw / (2 pi phi_s) follows from Eqs. 2, 9. The identification therefore rests on C-02 and A-06.

**Literature.** Noro and Frenkel use the second virial coefficient, an integral of the Mayer function, not of the potential [C-006]; the analogy on p. 6 does not support the form used.

**Alternatives.** A drive set by kinetics of aggregation (encounter rate, cluster drag) rather than by static cohesion would depend on volume fraction; see D-01.

**Standard practice.** Independent test of the link would vary n_c at fixed W_tw.

**Strongest reading.** For the assumed closure, the drive coefficient is proportional to n_c W_tw.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 6, 10, 11
- **Would settle it:** A measurement of the collective compressibility or growth rate of a uniform suspension against IPS.
- **Summary:** The algebra holds for the assumed closure, but the closure and the bond depth are not established.

### C-04: Density of the bonded phase

**Claim (verbatim).** "We take the density of the bonded phase as φgel = 0.30, the upper end of the range expected for a rouleau network, and treat the local value of 0.5 as an upper bound" (p. 7; SI S1)

**Internal evidence.** No source or measurement is given for the 20-30% range. The paper's own g(r) gives 0.55 at 8 um and 0.43 at 10 um. E_int scales with phi_gel: E_buoy = 19.6 aJ lies between the groups only for phi_gel from 0.21 to 0.36 (16.2 f/0.3 < 19.6 < 28.2 f/0.3). At 0.5 the unbanded maximum becomes 27 aJ, above E_buoy. SI S1 also states that using each sample's own density would lose the separation for some hematocrits.

**Literature.** None cited.

**Alternatives.** Evaluating at sample density, stated in SI S1.

**Standard practice.** A measured local density in a banded sample would fix it. (P-4, P-10)

**Strongest reading.** E_int is n_c W_tw scaled by a chosen density factor between 1.2 and 2; by SI S1(v) the simulations do not depend on it, but the E_buoy comparison of Eq. 14 does.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI S1; Table S1
- **Would settle it:** Measure the local volume fraction inside bands.
- **Summary:** E_int and the E_buoy comparison depend on this choice; the measured local value 0.43-0.55 would lose the separation in Eq. 14.

### C-05: Pair structure holds no information on l

**Claim (verbatim).** "The pair structure therefore fixes ν through its first shell, but it contains no information on ℓ beyond that of an uncorrelated suspension." (p. 7; SI S6)

**Internal evidence.** For g = 1, l^2 = (R^5/5)/(6 R^3/3) = R^2/10, as in Eq. S20; the measured curves lie within 15% of it.

**Literature.** Not needed.

**Alternatives.** Subtracting the background (using g - 1) gives a different estimator, limited by the noise and finite window.

**Standard practice.** Not needed.

**Strongest reading.** With u proportional to g, the confocal window does not give a converged l.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SI S6
- **Summary:** The r^4 moment over the window is dominated by the uniform background, as the g = 1 formula shows.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-04
- Registry changes made in this phase: none
