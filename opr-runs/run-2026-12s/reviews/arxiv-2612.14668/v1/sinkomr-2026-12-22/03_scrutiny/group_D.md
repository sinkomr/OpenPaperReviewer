# Group D: Network simulations

### D-01: Uncorrelated network mismatch

**Check.** Fig. 4a shows differences of up to about an order of magnitude on both sides of the centre, conditional on the p calibration (A-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The uncorrelated network differs from the data by large factors away from p = 0.5.

### D-02: Correlations as cause

**Claim (verbatim).** "departure from this symmetry is a result of spatial correlations during the phase transformation." (p. 3)

**Internal evidence.** EM2 shows that patch-wise filling gives hysteresis in a model.

**Literature.** VO2 imaging reports correlated, critical clusters [C-004].

**Alternatives.** Nonlinear reflectivity (A-02) and channel delay (A-05).

**Standard practice.** Exclude measurement causes first.

**Strongest reading.** Spatial correlation is a plausible contributor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, Fig. EM2
- **Would settle it:** The tests of A-02 and A-05.
- **Summary:** Correlations can produce hysteresis, but calibration and delay alternatives are not excluded.

### D-03: 'Cannot explain any'

**Check.** The uncorrelated network gives (0.5, sqrt h) and both end points, as the paper says just before; the accurate statement is that it does not reproduce the curves or hysteresis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 3, Fig. 4a
- **Would settle it:** Reword.
- **Summary:** The same paragraph says the uncorrelated network does reproduce the central point.

### D-04: Simulation reproduces experiment

**Claim (verbatim).** "The experiments are reproduced with simulations of a square lattice resistor network with correlated disorder." (Abstract)

**Internal evidence.** SM III: patches are added and discarded until the resistance follows the data within 3-5%. End Matter: the systematic correlated model does 'not quantitatively replicate experimental results'. The main text says the placement is chosen by trial and error.

**Literature.** Not needed.

**Alternatives.** The same rejection procedure could follow many monotonic target curves; no such null was run.

**Standard practice.** A forward model with few parameters, or a null target (P-3).

**Strongest reading.** Network configurations exist that give the measured curves; a correlated model gives qualitative hysteresis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3, SM Sec. III, End Matter
- **Would settle it:** Predict the curves from a correlation rule with one or two parameters; run the acceptance procedure on a deliberately asymmetric target.
- **Summary:** Agreement is imposed by accepting only patches that keep the network on the measured curve; the unfitted model does not match quantitatively.

### D-05: Snapshots as support for Eq. 2

**Claim (verbatim).** "The pictures do seem to (qualitatively) vindicate Eq. 2." (p. 4)

**Internal evidence.** Fig. 4c: heating peak about 27 near p = 0.28, cooling about 23 near p = 0.70. The growth rule is mirrored between branches and the targets are dual curves.

**Literature.** [20] was not reached.

**Alternatives.** Mirroring from the algorithm itself.

**Standard practice.** Independent observation of domains.

**Strongest reading.** The model can realize mirrored microstructures consistent with the data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM Sec. III, Fig. 4b,c
- **Would settle it:** Domain imaging on both branches.
- **Summary:** The configurations were fitted to data that already obey Eq. 2 with mirrored growth rules, so they are not a test of it.

### D-06: Patch model

**Check.** EM2 shows hysteresis growing with patch radius and a flat product. Because cooling is the negative of heating by construction, the symmetry is expected; the paper claims recovery, which it shows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The model shows both; the symmetry is built into its mirrored construction.

### D-07: Solver benchmark

**Check.** Fig. S5 shows agreement. Ref. 86 was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Lines and symbols agree in the figure; the source data were not checked.

### D-08: Finite size

**Check.** Fig. S7 supports this for mean Bernoulli conductivity; the spread at N = 40 near p = 0.5 is large and correlated configurations were not tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Mean curves overlap for N = 30-140 in the uncorrelated network.

### D-09: Mendelson 1997

**Check.** The paper (End Matter) cites it for correlated placement in bond percolation. Only the bibliographic record could be confirmed [C-008].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-008
- **Would settle it:** Read Phys. Rev. E 56, 6586.
- **Summary:** The cited article could not be opened.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
