# Group B: Transport-reflectivity observations

Re-read: Fig. 1 (all panels, zoomed render at 250 dpi), Fig. 2(a)-(b), p. 2 text, Ref. note [71].

### B-01: Phase coexistence with continuously increasing metallic fraction

**Check.** Fig. 1(b) shows the reflectivity changing continuously over ~20 K on each branch, and two-phase coexistence across the VO2 transition is well established in the imaging literature the paper cites ([8]-[11]; not opened here). The observation holds qualitatively even if the reflectivity-to-p scale (A-03) is not exactly linear.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Rate-dependent hysteresis in sigma~(p)

**Check.** Fig. 2(a) (zoomed) shows heating and cooling branches separating more as the rate rises from 1 to 15 K/min; Fig. 2(b) shows pc1 and pc2 moving apart monotonically (about 0.49/0.52 at 1 K/min to 0.41/0.58 at 15 K/min). The raw R(T) and reflectivity are shown only for 3 of the 7 rates (P-15). The observation as plotted is clear.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: Rate dependence reflects the nucleation pathway

**Claim (verbatim).** "The nucleation pathways are sensitive to the temperature sweep rate with hysteresis in the conductivity versus the phase fraction plots measured during heating and cooling." (Abstract; p. 2)

**Internal evidence.** The only evidence is the rate-dependent loop of B-02. No microstructural measurement (imaging of nucleation) is presented; the order in which sweeps were taken and any sample evolution ([71]: loops "do not return onto the same point due to a slow evolution of the sample") are not described (P-50, P-63).

**Literature.** Rozen et al. [C-012] report an offset between optical and electrical switching temperatures in VO2 films, showing that the two probes can register the transition at different temperatures for reasons other than kinetics.

**Alternatives.** (i) A dynamic temperature difference between the region seen by the optical spot and the region carrying current (or between either and the thermometer), proportional to sweep rate and opposite in sign on heating and cooling. (ii) Different lock-in time constants on the electrical and optical channels, which produce a relative lag in temperature proportional to rate. Either shifts the two branches of sigma~(p) in opposite directions by an amount growing with rate and closing at zero rate, which is what Figs. 2(a)-(b) show. The paper reports "±10 mK" control but no estimate of thermal gradients during ramps, no time constants, and no test such as reversing the sweep at fixed temperature (P-24, P-51, P-58). Nothing in the paper excludes these.

**Standard practice.** For rate-dependent hysteresis, show that it belongs to the sample: hold-and-relax measurements at fixed T, matched filter settings, or measurement of the probe offset (CL-PHASE-TRANSITIONS 4; T-SAMPLE-ENVIRONMENT 3; P-24, P-51). Needed here.

**Strongest reading.** The narrower statement that stands: the measured sigma~(p) relation shows hysteresis between heating and cooling that depends on the sweep rate (B-02). That this reflects a change in the sample's nucleation pathway is one possible interpretation, not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1-2, p. 2, End Matter, note [71]; C-012
- **Would settle it:** quasistatic (step-and-hold) measurements of resistance and reflectivity at fixed temperatures on both branches, compared with the swept data, with the filter time constants stated.

### B-04: Loop closes in the quasistatic limit

**Check.** Fig. 2(b) shows pc1 and pc2 converging toward 0.5 as the rate decreases (gap ~0.03 at 1 K/min), consistent with "appear to coincide". The claim is hedged and matches the figure; note [71] reports sample evolution at low rates, which limits how far the extrapolation can be pushed.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02 (D-01), B-03 (G-02), B-04 (D-03)
- Registry changes made in this phase: none
