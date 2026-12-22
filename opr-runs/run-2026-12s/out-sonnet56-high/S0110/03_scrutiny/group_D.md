# Group D: Electrothermal interpretation

### D-01: Environment dependence attributed to Joule heating

**Claim (verbatim).** "We attribute this strong dependence on the measurement environment to electrothermal effects arising from current-induced Joule heating and finite thermal relaxation." (Abstract)

**Internal evidence.** The dependence observed is a narrower hysteresis loop in the 14 T run (C-01). The attribution rests on the 14 T sample being better thermalized, which is not shown (C-02). No temperature, sweep-rate, power or pulsed-current measurement is reported. The simulation has no heat source (E-04). The loop closes mainly because the switching current is three times lower, and self-heating in the resistive state does not set the current at which a film first leaves zero voltage.

**Literature.** Self-heating does explain hysteresis in microbridges [C-003] and weak links [C-002]. It does not show that cooling differences explain these two runs.

**Alternatives.** (i) A higher actual temperature in the 14 T run; (ii) different contacts, voltage taps or piece (resistive slopes 2.7 and 7.3 Ω); (iii) residual field in a 14 T magnet, which would have to be large given that 0.5 T lowers I_s only from 17 to 12 mA; (iv) damage or ageing between runs. None of (i), (ii) or (iv) is addressed.

**Standard practice.** Vary the thermal link or power deliberately on one mounted sample and measure the temperature (P-4, P-5, P-13).

**Strongest reading.** Hysteresis in the CCR is plausibly thermal; why the 14 T data differ is unknown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Figs. 4a,b, 5, 6; C-002
- **Would settle it:** Same mounted sample, same cryostat, with and without exchange gas, with on-chip thermometry and both sweep rates.
- **Summary:** Better cooling is not demonstrated, and the data differ in ways self-heating does not predict.

### D-02: Heating as resistance appears

**Claim (verbatim).** "the emergence of a resistive component leads to a rapid increase in Joule heating, raising the sample temperature and modifying the switching condition." (Abstract)

**Internal evidence.** Argued from P = I²R. From the traced values the power just above switching in the CCR is about 1 mW ((12 mA)² × 7.3 Ω). No temperature is measured.

**Literature.** Standard electrothermal bistability in films [C-003]; the review cited as [32] treats hysteresis from Joule self-heating (abstract) [C-004].

**Alternatives.** Flux-flow instability or phase-slip lines produce the resistance in the first place; the claim does not exclude them.

**Standard practice.** P-13.

**Strongest reading.** Once a film turns resistive it heats, which affects what happens next (including retrapping). It does not heat itself while at zero voltage.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.2.4; C-003
- **Would settle it:** Thermometry during the sweep.
- **Summary:** Heating after the resistive transition is expected; its effect on the initial switching point is not shown.

### D-03: Residual heating lowers the return current

**Claim (verbatim).** "during the resistive-to-superconducting transition, residual heating and finite thermal relaxation reduce the switching current." (Abstract)

**Internal evidence.** Retrapping is far below switching (B-01). No measurement of temperature or time constant; no sweep-rate dependence, so "finite thermal relaxation time" as distinct from steady-state heating is untested. "Switching current" here means the retrapping current.

**Literature.** Self-heating is the usual explanation: the hotspot model [C-003], direct electron thermometry in a weak link [C-002], and the attribution of low retrapping currents in films [C-001].

**Alternatives.** Junction capacitance or other dynamics (considered unlikely for lateral junctions in [C-002]).

**Standard practice.** A heat-balance estimate or thermometry (P-13).

**Strongest reading.** The low retrapping current is consistent with steady self-heating, the established mechanism; this paper does not test it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 4; C-002; C-003
- **Would settle it:** Retrapping current against bath temperature and sweep rate, or direct thermometry.
- **Summary:** Self-heating hysteresis is well established and fits, but neither it nor a relaxation time is measured here.

### D-04: Asymmetry from thermal relaxation, sweep history and boundary conditions

**Claim (verbatim).** "the observed asymmetry is not associated with polarity-dependent Joule heating but with the interplay of thermal relaxation, sweep history, and thermal boundary conditions." (Abstract)

**Internal evidence.** The first half is right: I²R is even in I. The observed difference between traces is entirely sweep history, in the sense that the two traces are point reflections (B-02). Relaxation time and boundary conditions are not measured.

**Literature.** [C-001] separates I_c from I_r.

**Alternatives.** Hysteresis with no timescale at all (static bistability).

**Standard practice.** Sweeps from zero in each polarity and at several rates (P-5, P-12).

**Strongest reading.** The difference between up and down traces comes from sweep history, and is not a polarity effect.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1b, 4a; C-001
- **Would settle it:** Rate dependence and zero-start sweeps.
- **Summary:** Sweep history alone accounts for the difference; a role for relaxation time or boundary conditions is not shown.

### D-05: Thermalization-controlled diode-like transport

**Claim (verbatim).** "the observed current-direction asymmetry is more appropriately described as thermalization-controlled, diode-like transport rather than as direct evidence that the intrinsic critical current differs between the two current polarities." (§3.2.4)

**Internal evidence.** The data give no evidence that any critical current differs between polarities (B-02), so the second part holds. "Diode-like" transport would mean that a current of given magnitude is carried without voltage in one direction only for the same preparation; the point-symmetric curves show the opposite. Thermalization control is not shown (C-02).

**Literature.** [C-001].

**Alternatives.** Plain hysteresis.

**Standard practice.** P-8, P-12.

**Strongest reading.** These data are not evidence of intrinsic nonreciprocity.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-02
- **Basis:** paper: Figs. 1b, 4a; C-001
- **Would settle it:** A rectification test: alternating ±I between retrapping and switching values from a zero-current start.
- **Summary:** Not intrinsic nonreciprocity is right; "diode-like" and "thermalization-controlled" are not established.

### D-06: Electrothermal feedback is known to cause hysteresis

**Check.** Established: the hotspot analysis of thin-film microbridges [C-003] and thermometry of a weak link [C-002] show it. Of the paper's own references, the abstract of [32] covers thermal bistability and hysteresis in superconductors and normal metals [C-004]; the abstract of [33] reports abrupt self-heating transitions in YBCO microbridges and does not mention hysteresis [C-005]. Neither body was read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; C-003; C-004
- **Summary:** Well established in the literature; the two cited works were read as abstracts and are consistent with it.

### D-07: Not solely weak-link or intrinsic diode

**Claim (verbatim).** "the observed diode-like response cannot be attributed solely to an intrinsic weak-link or superconducting-diode mechanism." (Conclusion)

**Internal evidence.** The statement holds, on firmer ground than the one given: the curves show no polarity asymmetry (B-02), so there is nothing to attribute to a superconducting diode mechanism. Weak links remain possible as the seat of the hysteresis.

**Literature.** [C-001].

**Alternatives.** None that would restore a diode mechanism from these data.

**Standard practice.** P-8.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a,b
- **Summary:** True, because the data contain no polarity asymmetry to attribute.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
