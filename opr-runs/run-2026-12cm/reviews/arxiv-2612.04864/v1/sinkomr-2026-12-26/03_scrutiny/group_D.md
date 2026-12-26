# Phase 3: Group D, Exclusion of circuit, heating and other origins

### D-01: loop not set by amplifier gain

**Claim (verbatim).** "Loops recorded at the same sweep rate with different amplifier gains coincide wherever the amplifier is not saturated (Fig. S4), so the effect is not set by the gain." (SI Note 1, p3)

**Internal evidence.** Loops 2 and 5 coincide where unsaturated. Fig S4a draws loops 1, 5 and 10 between about 0 and 0.002 mA; Fig S4b draws them between about -0.007 and +0.007 mA; the table says +-1 uA. Table S1 gives an averaging time of 1.36 s for loops of 0.98 s duration, a condition the caption says disqualifies a trace. Gain labels also differ between legend and table for loop 6. All are at 24 K, where the signal is millivolts.

**Literature.** Not applicable.

**Alternatives.** None needed.

**Standard practice.** Self-consistent protocol (P-9).

**Strongest reading.** Two gain settings give the same loop at 24 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig S4a,b, Table S1
- **Would settle it:** Correct Fig S4 and Table S1 and give the sweep definitions.
- **Summary:** Loops 2 and 5 overlap, but panels a and b plot the same loops on different current ranges and the protocol table is not self-consistent.

### D-02: circuit capacitance bounded and too small

**Claim (verbatim).** "A purely resistive response, irrespective of its magnitude, nonlinearity, or history dependence, cannot sustain a finite voltage at zero current. Explaining this voltage through the measurement circuit would require a shunt capacitance of ∼ 0.4 µF" (SI Note 1, p2-3)

**Internal evidence.** Note 1: phase below 0.25 degrees at 16 kOhm and 1 Hz bounds C to tan(0.25 deg)/(2 pi 1 Hz 16 kOhm) = 43 nF. tau/R = 0.2 s / 500 kOhm = 0.4 uF. The bound is for a fixed capacitance seen through the sample resistance; contacts are treated in D-03.

**Literature.** Not applicable.

**Alternatives.** Contact resistance (D-03).

**Standard practice.** A dummy load of the same resistance run through the same wiring would test this directly (P-4).

**Strongest reading.** As written, for a shunt capacitance that does not involve contact resistance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The high-temperature phase bounds a fixed shunt across the sample to tens of nF, about ten times less than needed.

### D-03: slow response resides within the crystal

**Claim (verbatim).** "All voltages are measured four-terminal, so the voltage leads carry no current and a capacitance at the current contacts cannot generate the signal" (Results, p4)

**Internal evidence.** A capacitance from a current lead to ground shares the source current with the path through the contact and sample. Its time constant involves C (R_contact + R_sample), and contact resistances on a semiconducting crystal can depend strongly on T and exceed the sample resistance. The paper's equal-resistance test (80 K against 95 K at 4.5 GPa) holds only the sample resistance fixed. With C at the 40 nF bound, the -17 degree phase at 80 K needs about 1 MOhm total series resistance, and contact values are not given (P-11). Against this: at 24 K and 6 GPa the sample resistance is a few kOhm while the phase is still tens of degrees (Fig S1c), which a small fixed capacitance does not give unless contact resistance far exceeds the sample resistance.

**Literature.** Not applicable.

**Alternatives.** Contact resistance with lead capacitance; common-mode error at unbalanced contacts; sample-side dielectric response of an inhomogeneous conductor (within the crystal but not a memory state). None measured.

**Standard practice.** Contact resistances and a permuted or dummy-load control are normal for phase measurements on high-resistance samples (P-11, P-4).

**Strongest reading.** A fixed capacitance across the sample voltage cannot explain the data; where the delay resides is not fully established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods p9, SI Note 1; circuit reasoning
- **Would settle it:** Report two-terminal resistances of all four contacts against T at each pressure; repeat loops with a dummy resistor network and with permuted contacts.
- **Summary:** Four-terminal sensing does not by itself exclude a shunt on the current leads combined with contact resistance, and no contact resistance is reported.

### D-04: a fixed delay can only make loops grow with frequency

**Claim (verbatim).** "whereas any fixed measurement delay can only make loops grow with frequency" (SI Note 1, p5)

**Internal evidence.** For I = I0 sin wt into R parallel C (tau = RC), V has amplitude R I0/sqrt(1 + (w tau)^2) and phase -arctan(w tau), so the loop area is pi R I0^2 w tau/(1 + (w tau)^2): it peaks at w tau = 1 and falls as 1/f above. A tau of 0.1-0.3 s peaks near 0.5-1.6 Hz, the observed range. Fig 3d (amplitude collapse at 97.6 Hz) is what such a low-pass does. The non-monotonic area therefore does not discriminate against a fixed capacitance; only its required size does (D-02). The statement is true only when the delay is much shorter than the period.

The paper's exclusion of a fixed circuit capacitance also rests on its required size (about 0.4 uF against a bound of tens of nF; SI Note 1; Results p4), which does not use the frequency argument, so removing that sentence leaves the conclusion where it was. Contact effects are judged under D-03.

**Literature.** Not needed: linear circuit theory.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** A delay short compared with the period gives loops that grow with f.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Note 1; linear RC response derived here
- **Would settle it:** Replace the argument by the measured dummy-load response, or by the capacitance-magnitude bound alone.
- **Summary:** A fixed RC lag gives a loop area proportional to w tau/(1 + (w tau)^2), which falls at high frequency.

### D-05: self-heating too small to make the loops

**Claim (verbatim).** "Joule heating alone cannot account for the hysteretic response at low current" (SI Note 1, p4)

**Internal evidence.** At 35 K, R falls about 11% at 16 uA (227 to 202 kOhm, 51 uW). Loops reach 3-4 V at 5-10 uA, 15-40 uW; the paper quotes 15 uW for 1-5 uA, and its 10 uA loops dissipate up to about 40 uW, which does not change the conclusion. The loop-area ratio 9-23 between 5 and 1 uA is below the 625 expected from weak heating with lag.

**Literature.** Not applicable.

**Alternatives.** Heating concentrated in a narrow current path cannot be bounded from these data.

**Standard practice.** A thermometric or thermal-time-constant estimate would strengthen it; optional.

**Strongest reading.** As written for uniform heating.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Dissipation at loop currents is tens of microwatts, where the measured current dependence of R allows only a few percent change.

### D-06: loop area grows slower than current squared

**Check.** Ratios read from Fig S8 are 23, 11.4, 9.4, 10.1, 11.5, 12.7. Fig S2b (2.2 uW maximum at 1 uA) against Fig 5c (about 22 uW at 5 uA) gives the same order. Sub-quadratic growth follows from any nonlinear R(I) that falls with current, so this argues against weak heating, not for a particular alternative.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig S8 gives ratios of 9.4-23 for a five-fold current step, below 25 and far below 625.

### D-07: thermoelectric origin excluded by size

**Claim (verbatim).** "generating a thermovoltage of 2.7 V would require a temperature difference of approximately 675 K for an effective Seebeck coefficient of 4 mV K −1" (SI Note 1, p3)

**Internal evidence.** The arithmetic is correct.

**Literature.** [31] reports values exceeding 3 mV/K with two sign changes near 10-20 K at ambient pressure, suppressed by 0.5 T [C-001]. A pressure-enhanced value would have to be about a hundred times larger to matter. The same 0.5 T field scale means the field suppression of the loops does not by itself separate thermal from electronic origins.

**Alternatives.** Peltier-driven voltage: excluded by the same size argument.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 2.7 V / 4 mV per K is 675 K, and the cited thermopower is of that scale.

### D-08: phase beyond -90 degrees reflects the sample

**Claim (verbatim).** "Several observations indicate that these excursions reflect the sample response rather than a measurement artifact." (SI Note 4, p9)

**Internal evidence.** At 5.1 GPa the phase jumps point to point between about -30 and -155 degrees, which is also how an unstable lock-in or contact looks. Dependence on temperature and pressure follows from dependence on sample and contact impedance.

**Literature.** Not applicable.

**Alternatives.** Impedance-dependent instrumental error with multiple time constants; intermittent contact.

**Standard practice.** Dummy-load and permutation checks (P-11, P-4).

**Strongest reading.** The excursions change systematically with temperature and pressure; their origin is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig S1d, SI Note 4
- **Would settle it:** Repeat at the same R(T) with a dummy load and with contacts permuted; report harmonics and contact resistances.
- **Summary:** Temperature localization and pressure dependence occur for artefacts that depend on sample or contact impedance too.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
