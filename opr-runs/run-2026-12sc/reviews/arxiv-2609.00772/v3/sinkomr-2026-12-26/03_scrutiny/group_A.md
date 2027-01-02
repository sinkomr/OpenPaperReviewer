# Group A: Design and operating principles

### A-01

**Check.** Internal: Fig. 7 shows a transmon held off its sweet spot by the SJJ cell. Literature: on-chip flux DACs of this kind are reported in [C-001] and [C-002]. No alternative needed for a design statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7; C-001
- **Summary:** Persistent-current flux biasing is established and the SJJ cell is shown biasing a transmon.

### A-02

**Check.** A dc supercurrent produces no voltage, so shunt resistors carry none; [C-001] describes zero static dissipation for this circuit class. The statement is about the holding state. Cells left with a bias current applied would differ only at the room-temperature source and its resistive wiring, which the sentence does not cover.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b; C-001
- **Summary:** A persistent supercurrent with sources and heater off dissipates nothing; no power measurement is shown.

### A-03

**Claim (verbatim).** "provide DC flux to another superconducting device with steady bias for hours or longer" (Design and Methods, p.2)

**Internal evidence.** The sentence says 'Each of the flux memory designs'. The only time-resolved data are Fig. 7b, one SJJ cell, one run, stable for about 22.7 h (read from the figure, ±0.5 h). Figs. 8 and 9 are parameter sweeps with no holding-time axis.

**Literature.** Non-volatile storage in flux DACs is established [C-001], and htron kinetic-inductive memory cells are reported [C-003, abstract only]. That supports expectation, not these devices.

**Alternatives.** A htron or flux-lock cell could lose state by a route the SJJ does not have (heater leakage, retrapping, weak links in the trace). Nothing in the paper tests this. The obvious reply, that a persistent supercurrent in a closed loop is expected to last, makes retention likely; it does not supply the observation for each design that the sentence and the conclusion (F-09) present.

**Standard practice.** Retention of each design with sources off (P-9, P-15).

**Strongest reading.** One SJJ cell held a bias for about a day; the other two designs are expected to hold flux but were not timed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b; paper: Figs. 8-9
- **Would settle it:** A Fig. 7b-type time series with sources off for a flux-lock and an htron cell.
- **Summary:** Hours-long retention is shown for one SJJ cell; no time series exists for flux lock or htron.

### A-04

**Check.** From LI = NΦ0 and I < Ic, N < L·Ic/Φ0, which equals β/2π with β = 2πL·Ic/Φ0. The text writes L_JJ with cos φ; β must be taken at φ = 0. The relation is standard and repeated on p.10.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.4
- **Summary:** N < β/2π = L·Ic/Φ0 follows from the critical-current limit.

### A-05

**Claim (verbatim).** "A tradeoff in storing more flux quanta is the depth of potential energy minima which get shallower in response to larger N approximated by the expression" (p.4, barrier expression)

**Internal evidence.** Printed: ΔE_N ≈ (2Φ0·Ic/2π)(1 − NΦ0/Ic)^(3/2). NΦ0/Ic has units Wb/A = H, so it cannot be subtracted from 1. The dimensionless ratio is NΦ0/(L·Ic). The prefactor 2Φ0Ic/2π = 2E_J is close to the textbook washboard value (4√2/3)E_J ≈ 1.89 E_J (from recollection, not checked against a source).

**Literature.** The source is given as '[Tinkham]' with no entry in the reference list; not checked.

**Alternatives.** A typesetting slip that dropped L. The qualitative trend (barrier falls as N approaches L·Ic/Φ0) is unaffected.

**Standard practice.** Units check (P-13).

**Strongest reading.** The barrier falls roughly as (1 − NΦ0/(L·Ic))^(3/2); the printed formula needs L.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.4
- **Would settle it:** Correct the expression and add the Tinkham reference.
- **Summary:** The printed barrier expression is dimensionally wrong: NΦ0/Ic has units of inductance.

### A-06

**Check.** A loop current of Φ0/L_load per quantum couples M_c·Φ0/L_load into the device, giving N·M_c·Φ0/L_load. It neglects other series inductance (including the junction and kinetic terms), which the Table 1 caption partly acknowledges.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1)
- **Summary:** Eq. (1) follows from flux quantization in the load loop and the mutual inductance.

### A-07

**Claim (verbatim).** "Bunyk et al [11] pioneered the concept of flux memory (Fig. 1a) by developing a flux digital-to-analog converter (DAC) to control flux qubits with zero static power dissipation." (Introduction, p.1)

**Internal evidence.** Imported by citation.

**Literature.** [11] [C-001] does describe flux DACs with zero static dissipation. It presents them as part of a later processor generation and cites Johnson et al. (2010) for the control system. That paper [C-002] reports programmable on-chip flux DACs and predates [11] by four years.

**Alternatives.** None.

**Standard practice.** Priority statements cite the first report.

**Strongest reading.** Flux DACs for annealing processors are described in [11]; priority belongs to earlier work.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002
- **Would settle it:** Cite Johnson et al. 2010 for the first flux DAC system.
- **Summary:** Bunyk 2014 describes a second-generation flux DAC; earlier D-Wave work already reported flux DACs.

### A-08

**Claim (verbatim).** "digital control with a clear one-to-one correspondence between an input pulse and a single flux quantum loading event" (p.2-3, flux lock description)

**Internal evidence.** The claim concerns loading. Fig. 8a-b load by a swept Δ current, not counted pulses. Fig. 8c counts α pulses during unloading. Reading the lower trace, the change per pulse falls from about 37 mΦ0 to about 10 mΦ0 (±8 mΦ0 pixel reading). The mean over 12 pulses is about 21 mΦ0, matching Table 1, but single steps do not.

**Literature.** [C-001] makes exactly-one-quantum-per-pulse a margin condition to be tested.

**Alternatives.** Unequal steps could come from two quanta on early pulses and fractions on late ones, from injector margins, or from the detector response; nothing separates these.

**Standard practice.** Histogram of step heights over repeated load and unload cycles (P-10).

**Strongest reading.** Successive pulses give distinct, monotonic states with a mean step near the Table 1 value.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8c
- **Would settle it:** Counted-pulse load and unload staircases, repeated, showing equal step heights.
- **Summary:** No loading-by-pulse data are shown, and the unloading steps in Fig. 8c are unequal.

### A-09

**Check.** No α current, mutual inductance or layout area is given for both cells; Figs. 5 and 8c use different abscissae (current versus pulse count). Plausible from the circuit, not shown. Giving the design M and α thresholds would settle it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.3
- **Would settle it:** Tabulate α thresholds, mutual inductances and areas for both cells.
- **Summary:** No drive-flux, mutual-inductance or footprint numbers compare the two cells.

### A-10

**Check.** No coarse/fine pair is measured and no margin analysis is given. Two-stage DACs are established [C-001], so the design option is credible; the lower sensitivity of this flux lock is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.2
- **Would settle it:** Operating margins of both cell types against Ic and L variation.
- **Summary:** No two-stage device or parameter-margin data are shown.

### A-11

**Claim (verbatim).** "current compliance is limited by the superconducting loop, not the critical current of a Josephson junction, so all possible trapped flux states are accessible" (p.3, htron description)

**Internal evidence.** Fig. 9b spans 50-100 µA with a measured 6.95 µA per step, so up to about 14 quanta of one sign are reached from zero. No saturation or loop critical current is shown.

**Literature.** Htron-written persistent-current cells are reported [C-003, abstract only].

**Alternatives.** Constriction or heater geometry could limit trapping before the loop critical current does.

**Standard practice.** Sweep to saturation in both polarities (P-10).

**Strongest reading.** The loop is not JJ-limited by construction; states up to about 14 quanta are shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9
- **Would settle it:** Sweep I_Δ until saturation and report the trapped-current limit.
- **Summary:** The compliance argument is sound; access to all states is not shown beyond about 14 quanta.

### A-12

**Check.** Writing needs current through a resistive heater. No pulse energy is reported (noted under Methods).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.3
- **Summary:** A resistive heater pulse dissipates energy at base temperature.

## Group A summary

- Verdicts: 5 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
