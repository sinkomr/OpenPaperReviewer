# Phase 3: Group C, Joule heating and the thermal argument

### C-01: Angle sweep and heating

**Claim (verbatim).** "The transition therefore does not result from a progressive increase of heating, but is triggered by the field angle under essentially constant thermal conditions" (p. 3)

**Internal evidence.** At 33.6 kA/cm² ρ is flat (≈17 µΩ·cm) from 80° to 55° (Fig. 2a), so power is constant there; the jump then raises ρ, and power, more than tenfold.

**Literature.** Gurevich–Mints review of thermal bistability (ref. 19) not opened.

**Alternatives.** A self-heating instability also occurs abruptly at constant prior power when the threshold current, which depends on θ through ρ(θ,T) and cooling, crosses the applied current. Fig. 1c shows ρ(T) steepening towards the metamagnetic angle, which would lower a thermal threshold there, as Fig. 4a does.

**Standard practice.** A thermometer on or near the device (P-15).

**Strongest reading.** Heating does not build up gradually along the sweep. This does not tell a thermal from a non-thermal switching.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Fig. 1c, Fig. 4a
- **Would settle it:** On-device thermometry through the angle-driven switch.
- **Summary:** Constant prior power does not exclude a thermal instability triggered by angle.

### C-02: Pulsed E–J

**Check.** 200 ms spacing removes build-up between pulses. It does not remove heating within a pulse: an estimate (methods Topic 2) puts the device thermal time far below 1 ms.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Summary:** True of cumulative heating; a 1 ms pulse is still quasi-static.

### C-03: Jc increases with temperature

**Claim (verbatim).** "The critical current density increases with temperature" (Abstract)

**Internal evidence.** S2 at 12°: ≈27 (0.3 K), ≈47 (1.0), ≈50 (1.4), ≈42 kA/cm² (1.8, 2.3 K). S3 (Fig. 4a) at 0°: 27.5, 30, 31.5, 28 at 0.35, 0.8, 1.6, 4 K; near 31° the 4 K value (≈7) is about 60% of the 0.35 K value (≈12.5). The paper states the reversal itself: 'initially increases' and a lower onset above 1.75 K (p. 4), and Supp. Sec. I.

**Literature.** Not applicable.

**Alternatives.** Not a matter of cause here.

**Standard practice.** Jc(T) plotted with several temperatures per device (P-3).

**Strongest reading.** Read with p. 4: Jc rises on warming from 0.3 K to about 1.4–1.6 K and falls above; the rise ranges from about 15% (S3) to about 90% (S2).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a; Fig. 4a; p. 4; Supp. Sec. I
- **Summary:** Rises up to about 1.4–1.6 K, then falls, as the body states.

### C-04: Thermal origin ruled out

**Claim (verbatim).** "The critical current density increases with temperature, opposite to the trend expected from Joule heating, ruling out a thermal origin" (Abstract)

**Internal evidence.** The argument (p. 3, Supp. Sec. II) assumes that the bath temperature T0 enters only as a boundary temperature: every heat-leak channel is q = ∫ du/r(u) from T0 to the local temperature (Eq. 4). Under that assumption the conclusion follows (see C-05). The devices are immersed in liquid ³He (p. 3), and no temperature or bath-pressure record is given.

**Literature.** The critical heat flux at which nucleate boiling gives way to an insulating vapour film depends on vapour density, hence on saturation temperature (Zuber form, Eq. 1 of [C-013], a study of another fluid). No ³He data could be opened.

**Alternatives.** Boiling crisis in the ³He bath: film formation at a heat flux that rises with bath temperature would give a threshold current that rises on warming, then changes behaviour at higher temperature. Scale: at threshold S2 dissipates ≈0.3–0.5 µW, about 1 W/cm² of its bar surface (methods Topic 2). Nothing in the paper excludes this. It is a hypothesis of this review, not a demonstrated cause.

**Standard practice.** Vary the cooling (vacuum against liquid, bath pressure at fixed T), pulse width, and device cross-section; measure temperature (P-6, P-7, P-15, P-16).

**Strongest reading.** Self-heating through cooling paths that depend on temperature alone cannot make Jc rise with bath temperature. Thermal switching in general is not ruled out.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3; Supp. Sec. II, Eq. 4; C-013
- **Would settle it:** Measure the threshold at fixed temperature with different bath pressure or in vacuum.
- **Summary:** The argument omits bath-dependent cooling such as a ³He boiling crisis.

### C-05: Thermal-runaway model

**Claim (verbatim).** "the thermal-runaway critical current is a non-increasing function of the bath temperature" (Supp. Sec. II, Eq. 17)

**Internal evidence.** Eq. 2 defines Ic² as the maximum over all T > T0 of Qtot/R. That is the largest current with any steady state, including hot states, not the current at which the cold state is lost; with R saturating and Qtot growing it need not be finite. The result can be repaired: the smallest T with Qtot(T;T0) ≥ I²R(T) cannot decrease when T0 rises, since Qtot(T;T0) falls with T0. So a threshold defined by a resistivity level, on rising ρ(T), cannot increase with T0.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Define the switching current as the loss of the cold branch.

**Strongest reading.** Within Eq. 4's assumptions and for a resistivity-threshold definition, the conclusion holds; the derivation given does not establish it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supp. Sec. II, Eqs. 2, 4, 16
- **Would settle it:** Restate the proof on the lowest steady-state temperature.
- **Summary:** Conclusion holds under its assumptions; Eq. 2 is not the switching current.

### C-06: No thermal-runaway scenario

**Claim (verbatim).** "an increase in the critical current with increasing bath temperature cannot be explained by any thermal-runaway scenario" (Supp. Sec. II)

**Internal evidence.** 'Any' is wider than the model: Eq. 4 requires ri > 0 and a leak fixed by local temperature and T0, which excludes non-monotonic boiling curves and pressure-dependent cooling.

**Literature.** Vapour-film transition depends on saturation conditions [C-013].

**Alternatives.** As C-04.

**Standard practice.** As C-04.

**Strongest reading.** No thermal runaway with temperature-only, monotonic cooling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Supp. Sec. II, Eq. 4; C-013
- **Would settle it:** As C-04.
- **Summary:** The model excludes boiling, which occurs in the stated coolant.

### C-07: Intrinsic current-driven instability

**Claim (verbatim).** "We therefore identify the high-resistance state as an intrinsic, current-driven instability of the high-field paramagnetic phase" (p. 4)

**Internal evidence.** Rests on the temperature argument of C-04. No independent probe (thermometry, pulse-width or cooling variation, magnetization under drive).

**Literature.** None.

**Alternatives.** Cooling-limited self-heating (C-04). The strong device-to-device difference in Jc(T) (B-10) is expected if the thermal surroundings matter, though intrinsic scenarios with inhomogeneity could also give it.

**Standard practice.** A test that separates current density from dissipated power (P-19).

**Strongest reading.** A current-driven resistive switching exists; whether it is intrinsic or thermal is open.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: p. 3–4; Supp. Sec. II
- **Would settle it:** Scaling of threshold with cross-section and cooling at fixed bath temperature.
- **Summary:** Rests on an exclusion of heating that is incomplete.

### C-08: Slope at 31° not thermal

**Claim (verbatim).** "A thermal origin of this slope change appears unlikely, given that no obvious nonlinear behavior is observed at 22◦ at similar resistivity and current" (p. 4)

**Internal evidence.** At 22° (FP) ρ(T) is weak at 44 T, while at 31° (SC3) ρ depends strongly on T near the superconducting state (Fig. 1c). Equal power then need not give equal resistance change.

**Literature.** Not applicable.

**Alternatives.** Heating or flux flow with a temperature-dependent normal fraction.

**Standard practice.** Thermometry (P-15).

**Strongest reading.** The nonlinearity is specific to the SC3 angle.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, Fig. 3b,c
- **Would settle it:** Same pulse measurement with varied width or cooling at 31°.
- **Summary:** The comparison angle has a different temperature dependence.

## Group C summary

- Verdicts: 2 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
