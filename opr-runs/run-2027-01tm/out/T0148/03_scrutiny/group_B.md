# Group B: polarization and switching kinetics

### B-01: polarization independent of temperature

**Claim (verbatim).** "the polarization magnitude remains temperatureindependent across 1.7-200 K" (Abstract)

**Internal evidence.** Fig. S7d: ΔVt0 = 0.22 V from 1.7 to 200 K, 0.24 ± 0.01 V at 100 K. The peak separations in Figs. S7b, c (read about 0.23 V) agree.

**Literature.** Parallel-stacked bilayer BN polarization is nearly temperature independent up to room temperature [C-001].

**Alternatives.** A trap-related hysteresis would normally change strongly over this range; its constancy counts against traps.

**Standard practice.** The way ΔVt0 was located on the broad high-temperature peaks is not described (P-4).

**Strongest reading.** Constant to about 10% over 1.7-200 K in this device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S7; C-001
- **Summary:** The hysteresis width is flat within about 10% and agrees with earlier bilayer BN work.

### B-02: value of P2D

**Claim (verbatim).** "𝑃2𝐷 is estimated to be about 2.96 × 10−12 C m−1" (p. 5)

**Internal evidence.** P2D = Ct ΔVt0 dt/2 = ε0 εr ΔVt0/2, units (F/m)(V) = C/m. With ΔVt0 = 0.22 V this needs εr = 2 × 2.96e-12/(8.854e-12 × 0.222) = 3.0, a usual hBN value, but εr, Ct and dt are not stated and there is no uncertainty (P-2). Fig. 1f, also at Vb = 0, shows peaks separated by about 0.35 ± 0.05 V, which would give about 4.7 pC/m (P-6). The two traces may differ in sweep range or cooldown; the paper does not say.

**Literature.** Same order as 2.25 ± 0.37 pC/m for bilayer BN [C-001].

**Alternatives.** Not applicable.

**Standard practice.** Value with uncertainty and the capacitance used.

**Strongest reading.** About 3 pC/m from the Fig. S7 hysteresis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S7d; Fig. 1f; p. 5
- **Would settle it:** State Ct, sweep ranges and history, and explain the 0.35 V separation in Fig. 1f.
- **Summary:** The value follows from Fig. S7 but not from Fig. 1f, and carries no uncertainty.

### B-03: size of the resistance jump

**Check.** In Fig. 2a the forward trace jumps from about 1.2e4 to 6e5 Ω, a factor of about 50 (1.7 decades); at Vt = 5.6 V the two branches differ by a factor of about 30. "Two orders of magnitude" is a rounding up.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** Quote the factor.
- **Summary:** The plotted jump is about fifty-fold.

### B-04: the fitted law for tc

**Claim (verbatim).** "𝑡𝑐 decreases exponentially with the increase of 𝑉𝐻 , and can be well fitted by the equation: … 𝑡𝑐 = 𝑡0 exp (− 𝑎/(𝑉𝐻 − 𝑉0))" (p. 4)

**Internal evidence.** As printed, with a > 0, -a/(VH - V0) rises toward zero as VH grows, so tc would increase. Every data set (Figs. 2c, S6) falls. The curves are reproduced by tc = t0 exp(+a/(VH - V0)) (refit of the vector-extracted points: at 1.7 K t0 = 6.8 ms, a = 0.42 V, V0 = 5.65 V, rms of ln tc 0.10), which is the Merz form. The values of a and V0 are not reported.

**Literature.** The Merz law has switching time falling exponentially with rising field [C-015, abstract].

**Alternatives.** A negative fitted a would rescue the formula; the paper does not say so.

**Standard practice.** Report all fit parameters with uncertainties (P-4).

**Strongest reading.** tc falls steeply with VH and a Merz-type law with a positive exponent describes it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4 equation; Fig. 2c
- **Would settle it:** Correct the sign and tabulate t0, a, V0.
- **Summary:** The printed exponent has the wrong sign for the plotted data.

### B-05: meaning of t0

**Claim (verbatim).** "The extracted parameter 𝑡0 characterizes the waiting time for domain nucleation, which is exponentially dependent on the energy barrier height" (p. 4)

**Internal evidence.** In a Merz fit t0 is the extrapolated time at infinite overdrive, a prefactor; the field and barrier dependence sits in the exponent a/(VH - V0). The pulses pass through 100 MΩ (Fig. S1), so the measured times include gate charging of unknown size (B-08).

**Literature.** The cited Merz-law study derives the field-dependent exponential from thermally activated nucleation with a field-dependent barrier [C-015, abstract].

**Alternatives.** A circuit time constant; an artefact of the three-parameter fit, in which t0, a and V0 are strongly correlated.

**Standard practice.** Parameter uncertainties and covariance (P-4, P-9).

**Strongest reading.** t0 is a fit parameter setting the time scale of the measured minimum pulse widths.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 4, 17; Fig. S1; C-015
- **Would settle it:** Remove the series resistance and report how t0, a and V0 change.
- **Summary:** Nothing ties a fit prefactor, measured through 100 MΩ with unknown line capacitance, to a nucleation waiting time.

### B-06: thermally activated nucleation

**Claim (verbatim).** "nucleation time exhibits thermally activated behavior" (Abstract)

**Internal evidence.** Four problems, from the paper's own data.

1. Circuit. The pulse source drives the top gate through 10 kΩ and 100 MΩ, and the oscilloscope records the node before the 100 MΩ (Fig. S1). The plotted Vt is therefore not the gate voltage. Calculation: τ = RC is 1 ms for C = 10 pF, 10 ms for 100 pF, 100 ms for 1 nF. Line capacitance is not stated. For a step from VL to VH, the gate reaches a threshold Vc at tc = τ ln[(VH - VL)/(VH - Vc)], which falls steeply with VH with no nucleation delay at all.
2. Fig. 2b can be matched to it. Levels 5.690, 6.090, 6.577 V; base 5.59-5.60 V; Rxx jumps at 60.5, 8.75, 4.55 ms. τ = 65-90 ms and Vc = 5.64-5.65 V (depending on the baseline used) reproduce them (C = 0.65-0.9 nF). Weak support: two parameters, three points, and the third jump coincides with the pulse's end (B-08).
3. Temperature. Nucleation-limited switching predicts tc = τa exp[Eb(V)/kB T] [C-015]. The fitted t0 (Fig. 2d) is about 6.3, 3.2, 2.7, 2.9, 1.4, 1.1, 1.0, 1.25, 1.4 ms from 1.7 to 100 K. The effective Eb/kB = Δln t0/Δ(1/T) is about 1.7 K between 1.7 and 5 K, about 34 K between 20 and 35 K, about zero from 5 to 20 K and negative from 65 to 100 K. There is no single activation energy. A refit of Figs. 2c and S6 gives a = 0.42, 0.97, 1.30, 1.77, 0.75, 0.88, 0.78, 0.96, 0.62 V, which does not fall as 1/T as a barrier term would.
4. Consistency. Fig. 2c and Fig. 2b disagree (B-08).

The authors' best reply: at equal VH, tc falls on warming and V0 moves from about 5.65 V to about 5.0 V (refit), as thermal assistance would give. But Fig. S6 baselines are not stated, the gate voltage is unknown, and DC hysteresis does not change (Fig. S7).

**Literature.** The Merz-law reference ties the law to thermally activated nucleation [C-015]; a simulation preprint of domain walls in bilayer hBN finds some walls speeding up on cooling [C-007], so a temperature trend alone does not identify the process.

**Alternatives.** RC charging with a temperature-dependent coercive voltage (not excluded). At most temperatures the RC form fits Figs. 2c and S6 as well as or better than the Merz form (05_methods.md, Topic 2), but for several temperatures its best τ is seconds, where the expression is only a hyperbola in VH; so Fig. S6 neither confirms nor excludes a single fixed τ. The drop of the high-voltage floor from 7-9 ms (5-20 K) to about 2 ms (35-100 K) is not explained by a fixed τ with a fixed baseline.

**Standard practice.** Measured gate waveform, series resistance small enough that RC is far below tc, then an Arrhenius analysis at fixed overdrive (P-8, P-9).

**Strongest reading.** The minimum source pulse needed to switch, through this circuit, falls with source amplitude, and its fitted threshold and prefactor vary with temperature.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 2c, 2d, S1, S6
- **Would settle it:** Repeat Figs. 2b-c with the series resistor at 1 kΩ and 100 MΩ and the gate node probed: an intrinsic tc does not move, an RC-limited tc scales with R.
- **Summary:** The times are measured through 100 MΩ without the gate voltage, and their temperature dependence is not that of activation.

### B-07: nucleation time decreases with temperature

**Claim (verbatim).** "decreasing with increasing temperature" (Abstract)

**Internal evidence.** t0 in Fig. 2d is lower at 35-100 K (1.0-1.4 ms) than at 1.7-20 K (2.7-6.3 ms). It is not monotonic (10 to 20 K, and 65 to 100 K, rise). Whether t0 is a nucleation time is B-05.

**Literature.** Not needed.

**Alternatives.** Temperature dependence of Vc, of the baseline or of the line capacitance; fit correlation.

**Standard practice.** tc at fixed overdrive against temperature (P-9).

**Strongest reading.** The fitted prefactor is smaller above 35 K than below 20 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: Fig. 2d
- **Would settle it:** Directly plot measured tc at equal overdrive against temperature with an RC-free drive.
- **Summary:** Only a non-monotonic fall of a fit prefactor is shown.

### B-08: the three processes in a pulse

**Claim (verbatim).** "When the pulse is short, the resistance shows no response to the pulse. However, for a sufficiently long pulse, it first remains unchanged … and then experiences a sudden jump (process II). … Process I corresponds to a nucleation time" (p. 4)

**Internal evidence.** Fig. 2b shows a delay then a jump, but the gate is behind 100 MΩ (Fig. S1). At 6.58 V the jump falls in the same 0.7 ms sample as the end of the pulse, so no delay is resolved. At 5.69 and 6.09 V, Rxx (about 135 and 127 kΩ) does not change when the source steps back to 5.59 V, although Fig. 2a's switched branch changes several-fold to about 40-fold between those voltages; the gate apparently does not follow the plotted Vt (inference, assuming Fig. 2a conditions). The traces also disagree with Fig. 2c. Fig. 2b's first pulse, at 5.694 V, switches after 60 ms, while Fig. 2c needs 450 ± 50 ms at a higher amplitude, 5.75 V, at 1.7 K. The Merz curve fitted to Fig. 2c extrapolates to tens of seconds at 5.694 V (calculation; very sensitive to V0, so only the direction is firm). The other two pulses (6.09 V, 8.75 ms; 6.58 V, at most 4.5 ms) are also about twice as fast as Fig. 2c (17.5 ms at 6.15 V; 9 ms at 6.65 V). The temperature and history of Fig. 2b are not stated.

**Literature.** Not needed.

**Alternatives.** RC charging (B-06); a different temperature, baseline or cooldown for Fig. 2b.

**Standard practice.** Gate waveform at the device (P-8).

**Strongest reading.** Switching shows up in Rxx a few to tens of milliseconds after the source steps.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 2c, S1
- **Would settle it:** State the conditions of Fig. 2b and measure the gate node.
- **Summary:** The delay is not separable from gate charging, and the example traces conflict with Fig. 2c.

### B-09: first direct measurement of nucleation time

**Claim (verbatim).** "To our best knowledge, direct measurement of the nucleation time in sliding ferroelectrics has not been reported." (p. 2)

**Internal evidence.** The sentence frames the present measurement as a direct one. tc is inferred from the shortest source pulse through an RC line and t0 from a three-parameter fit.

**Literature.** Pulse-width studies of switching exist for BN and MoS2 sliding devices [C-002, C-009, abstracts]; these abstracts do not mention a nucleation time. One web search found no earlier nucleation-time measurement; that is not proof of absence.

**Alternatives.** Not applicable.

**Standard practice.** A priority claim needs the quantity to have been measured (P-5).

**Strongest reading.** No earlier direct measurement was found, and this one is not direct either.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-08
- **Basis:** paper: Figs. 2b, S1; C-002
- **Would settle it:** An RC-free time-resolved measurement of the delay.
- **Summary:** The present data are not a direct measurement of nucleation time.

### B-10: interfacial locking mechanism

**Claim (verbatim).** "The decoupling between static polarization stability and dynamic switching parameters points to an interfacial locking mechanism unique to sliding ferroelectrics." (p. 2)

**Internal evidence.** No model, measurement or comparison with a non-sliding ferroelectric. The dynamic side rests on B-06.

**Literature.** Not needed for the verdict.

**Alternatives.** A remanent polarization set by crystal structure and a switching time set by kinetics are different quantities; one being flat far below any ordering temperature while the other varies is expected generally (inference, not checked against a source here).

**Standard practice.** A stated mechanism with a distinguishing prediction (P-3).

**Strongest reading.** In this device the hysteresis width is constant while fitted kinetic parameters vary.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2; Figs. 2d, S7d
- **Would settle it:** A model of the locking with a prediction that differs from ordinary ferroelectrics.
- **Summary:** The mechanism is asserted and rests on an unestablished kinetic result.

### B-11: why faster switching is reported elsewhere

**Claim (verbatim).** "This discrepancy arises from fundamental differences in measurement protocols and the corresponding physical processes being probed." (p. 4)

**Internal evidence.** No measurement at large overdrive with a fast driver. With 100 MΩ in series this set-up cannot apply a nanosecond voltage step to the gate: even 1 pF gives τ = 0.1 ms (calculation).

**Literature.** Nanosecond switching of a bilayer-BN transistor is reported at room temperature [C-002, abstract]. The paper also cites that work for millisecond pulses; its abstract does not settle whether the full text contains any.

**Alternatives.** The instrumental RC limit, which the paper does not discuss.

**Standard practice.** State the set-up's rise time (P-8).

**Strongest reading.** The protocols differ, including in the drive circuit.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S1; p. 4; C-002
- **Would settle it:** Large-overdrive pulses with a low-impedance gate drive on the same device.
- **Summary:** The millisecond floor may come from the circuit, which the explanation does not consider.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-06
- Registry changes made in this phase: none
