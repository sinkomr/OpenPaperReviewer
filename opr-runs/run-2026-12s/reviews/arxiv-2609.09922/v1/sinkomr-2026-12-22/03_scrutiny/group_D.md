# Group D: Corrugation simulations

### D-01: Scattered amplitude grows with corrugation width

**Check.** Within the simulation, Fig. 4g rises from 0 to 0.11 to 0.41 at 0, 1 and 4 %. The definition of the amplitude, and the number of random arrangements, are not given; the claim is only the trend.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4g
- **Summary:** Trend shown in three simulated points.

### D-02: Why narrow corrugations scatter less

**Check.** Less current in a narrower patch is consistent with the stated equal current density. The role of inefficient coupling at high k is not analysed, and the two effects are not separated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** the corrugation field spectrum against width.
- **Summary:** Plausible, only the current argument follows directly.

### D-03: Sub-100 nm imperfections

**Claim (verbatim).** "even sub-100 nm geometric imperfections act as coherent secondary sources, significantly shifting the power distribution toward scattered modes" (Fig. 4 caption)

**Internal evidence.** The smallest non-zero width simulated is 1 % of 10 µm = 100 nm, with 1 µm length. Nothing below 100 nm is computed. The Fig. 3b caption uses the same "sub-100 nm" wording for an experiment with no roughness measurement. "Significantly" refers to an amplitude ratio of 0.11.

**Alternatives.** Extrapolation toward zero width would give a smaller effect; its size is not shown.

**Strongest reading.** Simulated 100 nm × 1 µm patches produce scattered amplitude about a tenth of the main wave at one wave vector.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4 caption; p. 5
- **Would settle it:** simulations at widths below 100 nm.
- **Summary:** No sub-100 nm case was simulated.

### D-04: 1 % corrugations suffice

**Claim (verbatim).** "edge corrugations as small as 1% of the transducer width suffice to generate observable spin-wave interference patterns" (Conclusion)

**Internal evidence.** Figs. 4b, e show patterns in a noiseless simulation with normalized colour scales. "Observable" needs a noise floor or a contrast estimate, and none is given. The model adds 1 µm-long patches of full current density at random positions (supplement p. 4); one arrangement is shown. The real antenna's edge roughness is not measured. The experiment therefore does not test this.

**Literature.** No cited work was found in the paper that gives the roughness of such antennas.

**Alternatives.** Scattering in the experiment may come from film defects (B-11).

**Standard practice.** Roughness measured on the device and a simulated signal compared with the measurement noise (P-10, P-19).

**Strongest reading.** In the model, 100 nm × 1 µm edge patches produce a visible interference pattern, with scattered/main amplitude 0.11.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4; supplement p. 4
- **Would settle it:** measured contrast from antennas with controlled edge roughness.
- **Summary:** Simulation result only, with no detectability threshold.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
