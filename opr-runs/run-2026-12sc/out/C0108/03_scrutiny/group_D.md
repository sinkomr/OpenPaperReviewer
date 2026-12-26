# Group D: Relaxation and loss

### D-01: T1 range across five devices

**Claim (verbatim).** "Across five gatemons distributed over three chips, the measured relaxation times range from approximately 0.2 µs to 1.0 µs" (Abstract, p. 1; Fig. 4)

**Internal evidence.** Read from the vector figure: 13 values, 0.20 to 0.99 µs, five devices (QB1 to QB3 on chip 1, one each on chips 2 and 3).

**Literature.** None needed.

**Alternatives.** Selection of bias points: the rule is not stated, so the range is that of the points shown.

**Standard practice.** Error bars are single-fit errors; Fig. 5 shows fluctuations of about 10 % over repeats, so they understate the uncertainty of each point. State the selection rule. (P-2, P-7)

**Strongest reading.** As written, for the points shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** The 13 points run from 0.20 to 0.99 µs.

### D-02: T1 falls with frequency

**Claim (verbatim).** "and decrease with increasing qubit frequency." (Abstract, p. 1; Fig. 4)

**Internal evidence.** Pooled 13 points: Pearson r = −0.63, Spearman −0.58 (permutation p ≈ 0.04, treating points as independent, which they are not). It is not monotonic: QB5 near 9 GHz (0.56 to 0.65 µs) lies above QB3 at 7.8 GHz (0.22 µs) and QB2 at 8.3 GHz (0.33 µs). QB3 alone, the only device spanning a wide range, falls from 0.76 to 0.99 µs at 5.5 GHz to 0.22 µs at 7.8 GHz.

**Literature.** None needed.

**Alternatives.** Device-to-device differences; with five devices they cannot be separated from a frequency law.

**Standard practice.** Several frequencies on each device would separate the two (optional for an overall trend). (P-7)

**Strongest reading.** An overall tendency, as the main text words it ('overall decrease'), not a per-device law.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** An overall, scattered decrease is present in the pooled points.

### D-03: Comparable to spontaneous-emission estimate

**Claim (verbatim).** "Their magnitude is comparable to a circuit estimate of spontaneous emission into the electromagnetic environment." (Abstract, p. 1; Fig. 4)

**Internal evidence.** The review reproduces the curve from T1 = Cq/(ω² Cc² Z0): at 5 GHz, 95e-15 F / ((3.14e10 s⁻¹)² × (1.5e-15 F)² × 50 Ω) = 0.86 µs, and 0.21 µs at 10 GHz. Measured/estimate is 0.63 to 2.4, median 1.4; 11 of 13 points lie above the curve.

**Literature.** Ref. 33 gives the rate ω² Z0 Cg²/C for a resistive 50 Ω environment [C-002].

**Alternatives.** Agreement in order of magnitude can be coincidental; it is judged under D-04.

**Standard practice.** The simulated Cc carries no uncertainty and the simulation is not shown. (P-2, P-9)

**Strongest reading.** As written: comparable in order of magnitude.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; p. 4; C-002
- **Summary:** Measured values are 0.6 to 2.4 times the estimate, the same order of magnitude.

### D-04: Environment coupling contributes to relaxation

**Claim (verbatim).** "The comparable spontaneous-emission estimate suggests that coupling to the electromagnetic environment contributes to relaxation in the present circuit design." (Conclusion, p. 4; also p. 4)

**Internal evidence.** Rates add, so if the computed channel acted at full strength no T1 could exceed the curve. Eleven of 13 points do (nine by more than their error bars), by up to 2.4 times (about 1/T1 = 1.6 µs⁻¹ measured against 3.7 µs⁻¹ estimated at 8.92 GHz). The estimate therefore overstates this rate for those points by an unknown factor, and the true share of the channel could be anything from most of the decay to very little. The caption says the curve is not a strict bound, which explains why points may lie above it but removes its use as a measure of the contribution. No device with a different Cc is measured (P-3).

**Literature.** Ref. 33 shows that control-line and resonator environments can set T1, when the full frequency-dependent admittance is used [C-002]. Ref. 35, by an overlapping group, co-fabricated InAs/Al gatemons and transmons and found junction-intrinsic loss dominant after Purcell, line emission and dielectric loss were budgeted [C-003].

**Alternatives.** Junction-intrinsic (subgap or quasiparticle) loss; dielectric loss of this stack; a mixture. Q = 2π fq T1 here is 1.1e4 to 3.6e4, well below the junction term of about 2.5e5 that Ref. 35 fitted in its InAs devices, so that value does not transfer; loss in these junctions is simply not measured.

**Standard practice.** A loss budget with Purcell and dielectric terms and a reference transmon or a second Cc (P-10). (P-3, P-9, P-10)

**Strongest reading.** Line emission is of an order that cannot be ignored and may contribute.

**Reply open to the authors.** The paper claims only that the channel 'may contribute' (p. 4) or that the estimate 'suggests' it does (Conclusion), and says in the Fig. 4 caption and on p. 4 that the curve is a simplified estimate, not a strict upper bound. That answers any reading of the claim as a measured share. It does not answer that an estimate exceeded by most points cannot show the channel is active, or that junction loss is not discussed. The limitation is stated and the conclusion keeps its hedge, so the finding is a caveat: Minor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-002; C-003
- **Would settle it:** Vary only Cc (or add a co-fabricated SIS transmon with the same line) and see whether T1 follows 1/Cc²; or compute T1 = C/Re Y(ω) from the simulated line and show it is a ceiling for every point.
- **Summary:** The estimate shows the channel could matter; it does not show how much, since most points exceed it.

### D-05: Measured T1 is not the junction limit

**Claim (verbatim).** "The measured T1 values therefore characterize the complete circuit architecture and should not be intepreted as the intrinsic coherence limit of the shadow-defined InAsSb/Al junction." (p. 4)

**Internal evidence.** The 'therefore' rests on the estimate judged in D-04.

**Literature.** Ref. 35 reports that junction-intrinsic dissipation limited its InAs gatemons even with a line limit above 30 µs [C-003].

**Alternatives.** The junction could set part or all of the observed T1.

**Standard practice.** Separation of circuit and junction loss needs a reference device or a varied circuit (P-3, P-10). (P-10)

**Strongest reading.** These T1 are properties of the whole device and have not been shown to be the junction's limit; they have not been shown not to be.

**Reply open to the authors.** The sentence is a caution against reading these T1 as the junction's limit, and the caption and p. 4 already call the estimate simplified. The caution stands; only the step 'therefore characterize the complete circuit architecture' goes further than the estimate allows. It calls for a caveat that junction loss may set part or all of T1: Minor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 4; C-003
- **Would settle it:** The same test as D-04.
- **Summary:** The values are not shown to be an intrinsic limit, but neither is the junction shown not to set them.

### D-06: Line emission is a circuit channel

**Check.** Emission into the control line depends on coupling and line admittance, not on the junction material [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** True by the definition of the channel.

### D-07: Suppression shown before

**Check.** Ref. 35 reduces Cc to 0.19 fF with a simulated line limit above 30 µs and measures gatemon T1 up to 9.1 µs [C-003]; Ref. 34 uses a design that limits gate coupling (Cc 0.155 fF for the grounded qubits) and reports T1 of 2.4 to 8 µs [C-005]. Both Ref. 35's limit and the coupling values come from simulation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003; C-005
- **Summary:** Ref. 35 designs a line limit above 30 µs and measures T1 of several µs.

### D-08: Large coupling from gate-line proximity

**Check.** Simulated Cc = 1.5 fF against 0.155 fF and 0.19 fF in Refs. 34 and 35 [C-005; C-003]. The simulation and layout dimensions are not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 caption; p. 4; C-003; C-005
- **Summary:** 1.5 fF is about eight to ten times the values in Refs. 34 and 35.

### D-09: Conclusion: around 1 µs

**Claim (verbatim).** "we measure relaxation times at around 1 µs" (Conclusion, p. 4)

**Internal evidence.** Fig. 4: median 0.63 µs, mean 0.58 µs, range 0.20 to 0.99 µs; Fig. 5 mean 0.60 µs.

**Literature.** None needed.

**Alternatives.** Rounding in the sense of order of magnitude.

**Standard practice.** Quote the range as the abstract does. (P-6)

**Strongest reading.** Sub-microsecond to about 1 µs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4; Fig. 5; Abstract
- **Would settle it:** Replace with the range 0.2 to 1.0 µs.
- **Summary:** The median is 0.63 µs and one of 13 points is near 1 µs.

## Group D summary

- Verdicts: 6 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
