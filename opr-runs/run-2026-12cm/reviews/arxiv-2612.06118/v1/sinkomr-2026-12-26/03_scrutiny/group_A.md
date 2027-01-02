# Group A: General theory of multiple conditioning

### A-01: Thermal-velocity function

**Check.** Setting the correlation of Eq. 7 with v0 to zero gives Eq. 8 directly; the sign and limits are right.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 7-8
- **Summary:** Follows in one line from Eq. 7 and stationarity.

### A-02: Two-velocity conditioning gives a net force

**Claim (verbatim).** "conditioning on multiple velocities leads to an imbalance on the mean value of the thermal force and history force acting on the particle" (Sec. II, Eqs. 11-15)

**Internal evidence.** Re-derived: by stationarity <R(t)v(-t*)> is the integral of Eq. 8 up to -t*, so R+H has covariance -Phi with v(-t*) and zero with v(0); the 2x2 inverse gives Eq. 14.

**Literature.** The experiment of [C-002] finds that a single measurement cannot reveal the hidden bath state while two can, consistent in principle.

**Alternatives.** None for an algebraic identity, given a Gaussian force.

**Standard practice.** The Gaussian assumption is stated (p. 3). Eq. 13 has a stray comma in its denominator (cosmetic).

**Strongest reading.** The claim as written, for memory kernels that are not a delta function.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 11-15; C-002
- **Summary:** Gaussian conditioning re-derived; sign and form correct.

### A-03: Conditional covariance

**Claim (verbatim).** "the resulting expression for the fluctuations becomes" (Sec. II, Eq. 17; App. A)

**Internal evidence.** Eq. 17 is <RR> minus Phi V^-1 Phi. It needs the unconditioned effective force to have the covariance of R, which holds for equilibrium (checked for an exponential kernel with an auxiliary variable).

**Literature.** No outside source needed.

**Alternatives.** Not applicable.

**Standard practice.** The text calls sigma a standard deviation although it is used as a covariance (cosmetic).

**Strongest reading.** As written, for Gaussian forces and finite-variance kernels; for singular kernels only after integration, as in the experiment.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 17, A2-A6
- **Summary:** Standard Gaussian conditional covariance with the correct cross-covariances.

### A-04: Mutual information between history and future

**Claim (verbatim).** "We derive the necessary theoretical expressions to compute the mutual information between the history of a non-Markovian Langevin process and its future statistics." (Abstract; Eqs. 18-19)

**Internal evidence.** Eq. 18 gives the information between any Gaussian variable and a set of others. Eq. 19 applies it to the effective force at one time. Eqs. 16-17 and A1-A2 give the conditional moments from which the same formula applies to a future position, through convolution with the Green function. The history is a finite, arbitrarily large set of past velocities. Eq. 19 itself is singular for the hydrodynamic force, and no information value is computed for the data.

**Literature.** Eq. 18 is the standard Gaussian result.

**Alternatives.** Not applicable.

**Standard practice.** Writing out the expression for a future position would help the reader.

**Strongest reading.** The ingredients for the information about future statistics are given; only the single-time force case is written out.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. 16-19; paper: Eqs. A1-A2
- **Summary:** The general Gaussian formula and conditional moments suffice; only the single-time force case is written out and it is not evaluated for the data.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-04
- Registry changes made in this phase: none
