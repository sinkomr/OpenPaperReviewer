# Scrutiny, group C: Circuit-parameter targeting

### C-01: Simulated sensitivity to spacing

**Claim (verbatim).** "Simulations of a transmon design show that a 2 µm variation in inter-chip spacing can result in a 2 % deviation in CPW resonator frequency and a 6 % deviation in qubit capacitance. The latter corresponds to a 6.5 % variation in charging energy Ec and a 2.6 % variation in qubit frequency." (Sec. IV)

**Internal evidence.** 6 % less capacitance gives 6.4 % more Ec (1/0.94), as printed. With fq ≈ √(8EJEc) − Ec, dfq/fq = ½(1 − Ec/fq)·dEc/Ec; for Ec/fq below 0.1 this is about 3.0 %, not 2.6 %. The simulated values are not plotted.

**Alternatives.** A different EJ or an exact diagonalisation with large Ec/fq could give 2.6 %; Ec is not stated.

**Standard practice.** State Ec and EJ used.

**Strongest reading.** The sensitivities are of a few percent per 2 µm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, App. E
- **Would settle it:** The simulated Ec, fq versus spacing.
- **Summary:** The 2.6 % qubit-frequency figure does not follow from the paper's own formula.

### C-02: Tilt-limited parameter error

**Claim (verbatim).** "reducing the potential absolute deviation in circuit parameter attributed to tilt below 0.2 % for the resonator and qubit frequencies, and below 1.1 % for the charging energy." (Sec. IV)

**Internal evidence.** Scaling 2.6 % per 2 µm to 0.2 µm gives 0.26 %, above 0.2 %. A ±0.1 µm spread about a centred mean would give 0.13 %, but the paper counts spacing deviation from the 10 µm target (Sec. IV). For a capacitance falling as 1/h the local slope at 10 µm is steeper than the 10-12 µm average, giving about 0.3 %. The resonator (0.2 %) and Ec (0.65-0.8 %) bounds are at or within the stated limits.

**Alternatives.** Rounding, or a separate simulation at 0.2 µm that is not reported.

**Standard practice.** Report the simulation at the tilt quoted.

**Strongest reading.** Tilt-induced errors at 20 µrad are a few tenths of a percent for frequencies.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, the 2.6 % per 2 µm figure
- **Would settle it:** Simulated values at 10 and 10.2 µm.
- **Summary:** The paper's own 2.6 % per 2 µm gives about 0.26 % for the qubit frequency.

### C-03: Resonator offset from simulation

**Check.** Table A1(a) gives a mean of −3.92 % with a population standard deviation of 0.34; the planar −4.46 ± 0.54 also agrees. The ± is the divide-by-n spread over six qubits.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table A1
- **Summary:** Recomputed from Table A1.

### C-04: Change on assembly called not significant

**Claim (verbatim).** "The difference between the two configurations is within their respective standard deviations and is therefore not significant." (Sec. IV)

**Internal evidence.** Even on the paper's own criterion, the resonator difference of means (0.54) is not below the flip-chip spread (0.34). The data are paired (same qubits before and after). From Table A1(a) the resonator changes are +0.24, +0.05, +0.81, +0.74, +0.84, +0.55 %: mean 0.54, sample standard deviation 0.33, t = 4.0 with 5 degrees of freedom, two-sided p ≈ 0.01. Qubit-frequency changes are all positive too: mean 0.87 %, t = 5.8, p ≈ 0.002. Overlap of the across-qubit spreads mostly reflects qubit-to-qubit differences that cancel in the difference.

**Literature.** None needed.

**Alternatives.** The shift is between measured-minus-simulated errors in two geometries, so it can come from simulation model error, junction ageing between cooldowns or tilt; its cause is open, its existence is not.

**Standard practice.** Paired differences with their uncertainty (P-8).

**Strongest reading.** The mean errors before and after differ by under 1 %, which is small but resolved.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table A1
- **Would settle it:** A paired analysis, already possible from Table A1.
- **Summary:** The same six qubits all shift in one direction; a paired test gives p ≈ 0.01.

### C-05: Changes below the tilt-simulation limit

**Claim (verbatim).** "The qubit frequencies and charge energies exhibit similar behavior, with deviations at the few-percent level and changes after assembly remaining below the limit set by the simulation of a 20 µrad tilt." (Sec. IV)

**Internal evidence.** Limits quoted: 0.2 % for resonator and qubit frequencies, 1.1 % for Ec. Table A1(a) changes in error against simulation (percentage points): fq +1.57, +0.98, +0.72, +0.74, +0.56, +0.66 % (six of six above 0.2 %); fr, five of six above 0.2 %; Ec, one of six (Q1, 1.44 %) above 1.1 %. Mean changes: fr 0.54, fq 0.87, Ec 0.33 %.

**Literature.** None needed.

**Alternatives.** The limit could have been meant for something else, but no other 20 µrad limit appears in the paper.

**Standard practice.** Compare measured changes with the predicted ones.

**Strongest reading.** Changes are about 1 % or less for the niobium-facing device, and the mean Ec change is within 1.1 %.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table A1 and the 0.2 % / 1.1 % limits in Sec. IV
- **Would settle it:** Nothing further is needed to see the disagreement; its cause needs the simulations of both geometries with uncertainties.
- **Summary:** Every qubit-frequency change in Table A1 exceeds the 0.2 % limit.

### C-06: No unwanted parameter deviations

**Claim (verbatim).** "This indicates that the flip-chip architecture with multi-angle bonding does not lead to unwanted deviations in circuit parameters." (Sec. IV)

**Internal evidence.** Mean absolute errors do not grow. Assembly does shift the errors: +0.54 (fr) and +0.87 (fq) percentage points facing Nb, and +2.9 (fq, all six qubits) facing Si (Table A1b).

**Literature.** None needed.

**Alternatives.** Shifts could reflect different simulation accuracy in the two geometries.

**Standard practice.** Paired analysis; a tilt effect cannot be isolated at 0.2 % when the simulation convergence limit is stated as below 1 % (App. E).

**Strongest reading.** After multi-angle bonding, errors against the simulated targets are no larger than in the planar state, at the few-percent level, for one six-qubit device facing Nb.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table A1
- **Would settle it:** Several devices, and predicted shifts with simulation uncertainty.
- **Summary:** Errors stay at the few-percent level, but assembly shifts them systematically.

### C-07: Deviations come from before bonding

**Claim (verbatim).** "Instead, the observed deviations are likely dominated by fabrication-related effects already present before bonding, such as variations in niobium film thickness, etch depth, or Josephson junction fabrication." (Sec. IV)

**Internal evidence.** The planar errors (−4.5 % for fr) are already present, so most of the offset predates bonding.

**Alternatives.** The HFSS model treats metals as perfect conductors with a convergence limit below 1 % (App. E); neglected kinetic inductance or an inaccurate permittivity would lower fr equally in both states.

**Standard practice.** Measure film thickness and etch depth, or compare several wafers.

**Strongest reading.** Most of the deviation exists before bonding.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, App. E
- **Would settle it:** Simulation including measured geometry and kinetic inductance.
- **Summary:** Present before bonding: shown. Due to fabrication: not separated from model error.

### C-08: Etched window unnecessary

**Claim (verbatim).** "This suggests that, to first order, the multi-angle bonding procedure sufficiently mitigates the effects of residual tilt, rendering the possible benefit of an etched silicon window negligible in this regard." (App. G)

**Internal evidence.** The silicon-facing device's qubit-frequency errors shift by +2.5 to +3.1 percentage points on assembly (mean +2.9), against +0.87 facing Nb. "Comparable" holds for absolute errors, not for changes.

**Alternatives.** A test of tilt sensitivity needs tilted and untilted assemblies of each design; both devices here have low tilt by construction.

**Standard practice.** Compare the two designs at a known large tilt or spacing.

**Strongest reading.** Both designs show few-percent errors against simulation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table A1(b)
- **Would settle it:** Both designs bonded at two spacings.
- **Summary:** Comparable error sizes on one device each do not measure tilt sensitivity.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
