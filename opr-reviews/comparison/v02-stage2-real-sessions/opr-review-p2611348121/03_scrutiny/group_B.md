# Group B: Search procedure and uncertainty treatment

### B-01: Interval-overlap consistency criterion

**Claim (verbatim).** "A candidate fluctuator configuration was deemed consistent with experiment only if, for every measured observable, the simulation interval defined by the estimated numerical uncertainty overlapped the corresponding experimental confidence interval." (p. 3)

**Check.** The criterion is stated plainly and Fig. 8 shows its output (which dipole and orientation cells survive as observables are added), so the description is consistent with the results shown. The criterion is a reasonable constraint-satisfaction rule. Overlap of two intervals is more permissive than requiring the simulated value to lie inside the experimental interval; the consequence for the stated confidence of the final region is dealt with under D-01 (P-22). Whether the code applies the rule as described cannot be checked: no code or data are available (P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the rule is stated clearly and Fig. 8 is consistent with it; its code cannot be inspected

### B-02: Consistency "within 95 % confidence"

**Claim (verbatim).** "We varied the location, orientation and magnitude of displacement of the monopole and determined the configurations consistent with each dataset within 95 % confidence." (p. 4)

**Internal evidence.** The five lever arms are given as 95 % intervals (p. 3, from [15]). For the sixth observable, the gate-referred voltage shift (200 µV, App. A), no uncertainty is given anywhere in the paper. The synthetic cases assume 50 µV and 20 µV, so for the real data the interval used is unknown (Q-1). No confidence level is stated for the final region, which is an intersection of six separate tests. If each test contained the true configuration with probability 0.95 and the tests were independent, the joint probability would be 0.95^6 = 0.735 (calculation); the overlap rule and the model-uncertainty inflation both make acceptance more generous, so the real coverage is higher, but the paper does not say by how much.

**Strongest reading.** Each lever-arm dataset was tested at its published 95 % interval, widened by the model uncertainty; the final region has no stated confidence level, and the interval applied to the 200 µV shift is not reported.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3 (intervals), p. 4, App. A (200 µV with no uncertainty)
- **Would settle it:** state the interval used for the gate-referred shift and the joint coverage of the final region (for example by Monte Carlo on the synthetic set)
- **Summary:** 95 % holds per lever arm; the shift's interval and the combined confidence are not given

### B-03: Which modelling inputs are imprecise

**Claim (verbatim).** "On the modeling side, two inputs are not precisely known: the dielectric constant of the ALD aluminum oxide and the number of electrons in the sensing dot." (App. B, p. 7)

**Internal evidence.** Fig. 6 shows the effect of εr = 8 versus 10 and of 16, 18 or 20 electrons, along one linecut through the sensing-dot centre, for a dipole whose orientation and size are not stated. The maximum relative deviation on that linecut is used as the uncertainty at every candidate position (App. B). The text elsewhere describes a model with other inputs of the same kind, none varied: the gate geometry (source and tolerance not stated; "the exact device"), layer thicknesses (8, 50, 2, 15 nm), the silicon cap and SiGe permittivities, the occupancy chosen for "consistency with experiment" under P3 and P4, the Thomas-Fermi treatment of a sensing dot with 18 electrons, and the interface and gate-metal boundary conditions. The oxide εr = 10 has no source (Q-17); whether 8 to 10 is a reasonable range for ALD alumina was not checked against the P-25 benchmark (C-015, not opened, unverified), and the test spans only 8 to 10.

**Literature.** None cited for this passage.

**Alternatives.** That only these two inputs matter, because the others are known to nm precision: nothing in the paper says so.

**Standard practice.** A global sensitivity analysis over the uncertain inputs, over the search volume (P-24). Not done.

**Strongest reading.** εr and sensing-dot occupancy were varied over narrow ranges at one linecut and propagated as relative errors; the uncertainty budget does not cover other model inputs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: App. B, Fig. 6; p. 2 (stack parameters, "exact device"), p. 3
- **Would settle it:** a sensitivity table of the final region's position to gate-edge placement (±2 to 5 nm), layer thicknesses, εr (7 to 10) and Ge content, over the search volume
- **Summary:** two inputs were varied, at one linecut; others, notably geometry, were not, and the claim that only two are imprecise is not shown

### B-04: Search restricted near the P gate

**Check.** The restriction to x from −200 to −10 nm and y from 160 to 300 nm, around the P gate, follows from |λ_P| = 5.6 µeV/mV being the largest of the five lever arms (p. 3), and the box contains the neighbouring gates T1, T2, S and SS2 (Fig. 2d). The result lies inside the box, away from its edges (x = −157 against the edge at −200; y 230 to 261 against 300). Locations outside the box were not tested, which matters little given the coupling pattern.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the largest lever arm is P's and the box covers the neighbouring gates, with the result interior to it

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03 (D-01)
- Registry changes made in this phase: none
