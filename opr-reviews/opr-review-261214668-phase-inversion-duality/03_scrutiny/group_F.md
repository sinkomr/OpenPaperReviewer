# Group F: Resistor-network simulations

Re-read: pp. 3-4, Fig. 4 (a)-(c), End Matter simulations and Fig. EM2, SM III (Figs. S4-S8).

### F-01: Uncorrelated network does not match except at p = 0.5

**Check.** Fig. 4(a) shows the 40 x 40 Bernoulli network (10^4 runs) passing through (0.5, sqrt(h)) but rising far more steeply than the 1 K/min data; the mismatch is large compared with the error bars. Supported as shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-02: Hence correlated clusters

**Claim (verbatim).** "The random resistance network cannot explain any of the results [12, 32]. Even under deep supersaturation the phase nucleation and growth evidently proceeds via correlated clusters." (p. 3)

**Internal evidence.** Fig. 4(a) rules out an uncorrelated square bond lattice with this contrast. "Cannot explain any of the results" overstates it: the paper notes the Bernoulli network reproduces the self-dual point. The step from "not Bernoulli" to "correlated clusters" is supported qualitatively by Fig. EM2, where correlated patches broaden the curves and produce hysteresis.

**Literature.** [12], [32] not opened.

**Alternatives.** A broader curve than the Bernoulli lattice also results from a distribution of local transition temperatures combined with a nonlinear reflectivity-to-p scale (A-03), from continuum rather than lattice geometry ([70], [90]), or from temperature-dependent sigma_I (A-04). These are not tested.

**Standard practice.** Compare with at least one alternative non-Bernoulli model, or measure spatial correlations directly.

**Strongest reading.** The data are inconsistent with uncorrelated bond percolation on a square lattice; correlated growth is a plausible explanation that the simulations can mimic.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a), Fig. EM2
- **Would settle it:** direct imaging of the domain correlation length in the film across the transition.

### F-03: Experiments reproduced by correlated-network simulations

**Claim (verbatim).** "The experiments are reproduced with simulations of a square lattice resistor network with correlated disorder." (Abstract)

**Internal evidence.** Figs. 4(b) and S6 match by construction: patches of radius 1.5 are added at random and a configuration is kept only if its resistance stays within 3-5% of the measured curve, "by trial and error, cherry-picking the location of the metallic bonds" (p. 3, SM III). Most runs "hit a dead end". The systematic correlated model (Fig. EM2) "does not yield a quantitative match" (p. 4). No test of the inverse procedure on synthetic data of known microstructure is shown (P-46), and there is no prediction outside what was fitted except the cluster counts (F-04).

**Literature.** None.

**Alternatives.** Any monotone curve within the reachable range could be matched this way; the match does not show that the model captures the film's physics, which the authors acknowledge (p. 4).

**Standard practice.** Test on synthetic data; predict an observable not used for selection (T-MONTE-CARLO-INFERENCE 2, 8).

**Strongest reading.** Correlated-patch configurations exist whose conductivity follows each measured curve; a systematic correlated model reproduces hysteresis and the phase-inversion symmetry qualitatively but not quantitatively.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4(b), S6, EM2; p. 3-4; SM III
- **Would settle it:** a correlated model with a few physical parameters, fitted to one rate and predicting the others.

### F-04: Cluster-count symmetry

**Check.** Fig. 4(c) shows mean metallic-cluster count on heating peaking near p ~ 0.27 (~28) and insulating-cluster count on cooling peaking near p ~ 0.72 (~24); Fig. S8 shows the same at 7 and 15 K/min. The stated similarity under p -> 1 - p holds roughly, as the paper's "rough visualization" says. It is not independent of D-01, since the configurations were selected to follow curves that obey Eq. 2.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-05: Systematic correlated model reproduces hysteresis and symmetry qualitatively

**Check.** Fig. EM2(a) shows hysteresis growing with patch radius r and a flat product curve (purple). Heating flips insulating bonds inside random circles and cooling does the converse on a self-dual square lattice, so the symmetry follows from the construction; as a qualitative demonstration the claim holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-06: Lattice size 40 adequate

**Check.** Fig. S7 tests only uncorrelated (Bernoulli) networks; the trial-and-error correlated networks with radius-1.5 patches on 40 x 40, whose correlation length is a sizeable fraction of the lattice, are not tested for size effects. In Fig. S7(b) the N = 30-40 points sit visibly above the large-N value.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S7, SM III
- **Would settle it:** the correlated simulations repeated at larger N.

### F-07: Simulation code validated against Kirkpatrick

**Check.** Fig. S5 shows the 40 x 40 four-contact results lying on Kirkpatrick's points for three conductance ratios. [86] was not opened; the comparison is shown in the paper.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-08: Similarity to V2O3 cluster counts

**Check.** Lin et al. [C-010], read in full (arXiv version), report minority-domain counts in V2O3 that rise, peak at ~20% minority fraction and fall, the same shape as Fig. 4(c). They also find more nucleation sites on warming than cooling.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-09: Mendelson found correlated bond placement gives matching lattices

**Check.** Mendelson 1997 [C-008] (abstract) studies correlated **site** percolation built from smoothed white noise and reports shifted thresholds and pc(L) + pc(L*) = 1 for 2D matching lattices. The shift and the Sykes-Essam relation are as stated; "the corresponding bond percolation problem" and "such correlated placement of bonds" do not describe the source.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008
- **Would settle it:** a citation for correlated bond percolation, or rewording to site percolation.

### F-10: Explains McLachlan's hysteresis

**Claim (verbatim).** "These results demonstrate how incorporating even basic spatial correlations can qualitatively alter the effective transport behavior of a composite medium and explain the unexpected hysteresis observed in McLachlan's experiments [58, 59]." (End Matter)

**Internal evidence.** No comparison with McLachlan's printed-image data is shown; note [58] says the simulation "suggests" finite feature size as the cause. The first half (correlations alter transport) is shown by Fig. EM2.

**Literature.** The correct McLachlan dual-media paper (J. Phys. C 21, 1521 (1988); [59] is misattributed) reports dual media obeying the duality relation and the GEM [C-011]; hysteresis was not visible at abstract level.

**Alternatives.** The printed-media difference between an image and its negative could stem from printing (ink spread, contact resistance), not only feature size.

**Strongest reading.** Correlated patches produce hysteresis in a model network; whether this is the origin of the hysteresis in McLachlan's experiments is not tested.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: End Matter, note [58]; C-011
- **Would settle it:** a simulation with McLachlan's measured feature sizes compared with his data.

## Group F summary

- Verdicts: 5 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02 (G-02)
- Registry changes made in this phase: none
