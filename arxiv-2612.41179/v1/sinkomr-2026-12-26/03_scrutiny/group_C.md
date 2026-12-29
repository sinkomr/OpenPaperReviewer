# Group C: Experimental validation of sample pressure

### C-01: Both data sets fall on nearly the same line

**Check.** Both data sets fall on nearly the same line.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S4
- **Summary:** Both data sets fall on nearly the same line.

### C-02: Flow to supply-pressure equivalence from the chamber gauge

**Claim (verbatim).** "a flow rate of 1 sccm produces the same P¥ as a gas supply pressure at 10 kPa." (Results, p. 11; Fig. 3a)

**Internal evidence.** Fig. 3a: 1 sccm at about 28 Pa; the supply-pressure fit there is 10-11 kPa. The supply points scatter (25 Pa at 6 kPa, 26 Pa at 10 kPa), so the equivalence is perhaps ±30%.

**Literature.** None.

**Alternatives.** Equal chamber pressure means equal throughput, so this equates flow with supply pressure only.

**Standard practice.** Uncertainty on the fit (P-2).

**Strongest reading.** 1 sccm corresponds to a supply pressure of order 10 kPa.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** The two fits give about 10 kPa at 1 sccm; only four supply points, with scatter and no uncertainty.

### C-03: 9 kPa is the cell inlet, not the sample

**Claim (verbatim).** "the simulations suggest that the sample-surface pressure is ~10% lower than Psupply under these conditions (Supporting Information), the sample-surface pressure at 1sccm is estimated to be ~9 kPa" (Results, p. 12)

**Internal evidence.** The SI says the delivery-line drop is under 10% and "the local pressure at the entrance to the cell can be approximated by the applied inlet pressure". That is a statement about the entrance. The paper’s simulations show a further large drop between entrance and sample: Fig. 2b has about 9 kPa at the inlet and 2 kPa under the orifice at 1 sccm; Fig. S12 has P_inlet about 9 kPa and P_substrate 1.5-2.5 kPa for H = 25 µm and orifices of 80-100 µm. So the experimental 10 kPa × 0.9 = 9 kPa reproduces the simulated inlet pressure and says nothing new about the sample. The choked-orifice estimate (B-02) gives 1-2 kPa at 1 sccm, but as a lower bound it does not by itself exclude more. The paper does state the mismatch and offers channel height as a cause (p. 12); it does not notice that the two numbers refer to different places.

**Literature.** None needed.

**Alternatives.** A real cell with a much taller channel than 25 µm would bring the sample pressure closer to the inlet pressure (Fig. S12b); neither measurement shows that, and the claim attributes the 10% to the simulations, which do not give it.

**Standard practice.** A sample-position measurement, or a simulation-based inlet-to-sample correction (P-8).

**Strongest reading.** The supply-side data agree with the simulated inlet pressure; the simulated sample pressure is about 2 kPa at 1 sccm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI text p. 2 (line drop), Fig. 2b, Fig. S12
- **Would settle it:** Apply the simulated inlet-to-sample ratio to Psupply, or measure pressure under the orifice.
- **Summary:** The 10% figure is the line loss to the cell entrance; the paper’s simulation puts the sample near 2 kPa when the entrance is near 9 kPa.

### C-04: Heater method gives a supply pressure, not a sample pressure

**Claim (verbatim).** "this comparison gives an equivalent Psupply of 13 kPa, corresponding to an estimated sample-surface pressure of ~11 kPa" (Results, p. 12; Fig. 3b)

**Internal evidence.** Fig. 3b matches dP/dT between flow control and pressure control, both with gas flowing, so it yields the supply pressure that gives the same flow state at the chip. The static calibration cannot convert dP/dT to pressure here: it saturates at 0.075 above a few kPa (Fig. S9c), while the flow values reach 0.12 at 1 sccm (Fig. S9f). The step from 13 kPa supply to 11 kPa at the sample again uses the entrance approximation (C-03); the simulation puts about 2 kPa at the sample for roughly 9 kPa at the inlet, and about 2-3 kPa for 13 kPa if scaled linearly.

**Literature.** None.

**Alternatives.** Convective cooling depends on throughput, which the two modes share at matched supply; this explains the overlap of the curves without any knowledge of local pressure.

**Standard practice.** A pressure observable that is monotonic and calibrated in the flowing geometry (P-8).

**Strongest reading.** 1 sccm corresponds to about 10-13 kPa of supply pressure by two methods.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b, Fig. S12, Fig. S9c, Fig. S9f
- **Would settle it:** As for C-03.
- **Summary:** The heater method again equates flow with supply pressure; converting to the sample uses the same entrance-only 10%.

### C-05: Five orders of magnitude rests on simulation only

**Claim (verbatim).** "we achieve an enhancement in pressure estimated at five orders of magnitude at the sample position compared to the far-field pressure in the microscope column, assessed through a combination of simulations and gas flow measurements." (Abstract)

**Internal evidence.** Simulated sample pressure over column pressure is 0.76-0.87e5 (Fig. 2a) and 0.7-0.9e5 at 1 sccm (Figs. S7, 2b, S4). The abstract says "estimated", and the flow measurements do supply the simulation’s boundary values (SI text), so the wording is literally true of the method. The measurements (column or chamber pressure, supply pressure, heater response) fix throughput and supply pressure, not the pressure under the orifice (C-03, C-04). The chamber used a scroll pump with 17 Pa at zero flow, so its P∞ is not the column’s.

**Literature.** A choked-orifice estimate (B-02), a lower bound, gives the same order as the simulation.

**Alternatives.** Error in channel height (set by O-ring compression, p. 12) changes the sample pressure; Fig. S12b shows about a factor of four between 15 and 25 µm for an 80 µm orifice (0.6 to 2.5 kPa), and Fig. S12a gives a similar factor near 90 µm.

**Standard practice.** Uncertainty on the channel height and the ratio (P-2).

**Strongest reading.** The simulation, for an assumed 25 µm channel, gives a ratio a little under 1e5.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Fig. 2b, Fig. S4, pp. 11-12
- **Would settle it:** Measure the assembled channel height and propagate it, and validate the sample pressure directly.
- **Summary:** Simulation gives nearly 1e5; the gas-flow measurements do not measure or bound the sample pressure.

### C-06: The factor-of-five discrepancy is inlet versus sample

**Claim (verbatim).** "Both methods indicate a sample-surface pressure ~5 times higher than the values predicated by the simulations." (Results, p. 12)

**Internal evidence.** 9-11 kPa is obtained from supply pressure with only the line loss removed; 2 kPa is the simulated pressure under the orifice. The simulation’s own inlet pressure at 1 sccm is about 9 kPa (Fig. 2b, Fig. S12). Comparing like with like, experiment and simulation agree at the inlet and there is no factor of five to explain.

**Literature.** None.

**Alternatives.** Channel-height uncertainty, offered by the paper as a cause, is not needed to explain the numbers.

**Standard practice.** Compare quantities at the same location.

**Strongest reading.** Experiment and simulation are compatible at the cell entrance.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b, Fig. S12a, Fig. S12b, SI text p. 2
- **Would settle it:** Tabulate simulated inlet and sample pressures beside the measured supply pressure.
- **Summary:** The factor of five is inlet pressure compared with sample pressure.

### C-07: The only sample-position values are simulated and lie just b

**Check.** The only sample-position values are simulated and lie just below 1e5, so "at least" is not shown. The paper’s own p. 10 wording, "nearly five orders of magnitude", is the narrower form that holds; with that one word changed the conclusion stands, so the finding is Minor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Fig. S7, Fig. S4, p. 10
- **Would settle it:** A direct measurement of pressure under the orifice.
- **Summary:** The simulation gives 0.7-0.9 × 10^5, "nearly" five orders as p. 10 says; "at least" is not shown.

### C-08: Consistency holds for the inlet pressure; no measurement tes

**Check.** Consistency holds for the inlet pressure; no measurement tests the sample pressure. The paper states the factor-of-five mismatch itself (p. 12), but presents the measurements as support for the sample-position prediction, which they do not test.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Fig. 3, p. 12
- **Would settle it:** A direct measurement of pressure under the orifice.
- **Summary:** Consistency holds for the inlet pressure; no measurement tests the sample pressure.

### C-09: The static data level off near 0.075 above a few kPa

**Check.** The static data level off near 0.075 above a few kPa.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S9c
- **Summary:** The static data level off near 0.075 above a few kPa.

### C-10: The distribution is simulated; the measurements constrain bo

**Check.** The distribution is simulated; the measurements constrain boundary values only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2, Fig. 3
- **Would settle it:** A direct measurement of pressure under the orifice.
- **Summary:** The distribution is simulated; the measurements constrain boundary values only.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
