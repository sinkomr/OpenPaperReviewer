# Group C: Mechanism

### C-01: Origin of p-type transport

**Claim (verbatim).** "The p-type behaviour observed in our MoS2 /HZO FeFETs can be attributed to two complementary mechanisms." (Results, p15)

**Internal evidence.** XPS shows Mo(VI). No device without oxygen, with another contact metal, or with a non-ferroelectric gate is measured.

**Literature.** Neal et al. [C-004] report oxygen as a p-type dopant in PVD MoS2, and Nan et al. [C-007] p doping by oxygen adsorption. Shen et al. [C-005] report suppression of donor states and less n-type doping, not p-type conduction, although p7 cites it among three works for p-type behaviour.

**Alternatives.** Transfer residues, ambient adsorbates (measurements are in air), Al2O3 surface charge, or high-work-function Au contacts could give hole conduction. None is tested (P-3, P-4).

**Standard practice.** Attribution needs at least one variation of each proposed cause.

**Strongest reading.** The devices conduct holes under negative gate bias; oxygen incorporation is a reasonable candidate cause. The paper words the attribution cautiously ('can be attributed', p15; Mo-O bonds 'may originate', p7; reduced n-type doping does 'not necessarily result in p-type devices', p15), and neither abstract nor conclusion rests on the oxygen mechanism, so a caveat is enough.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p7, p15; C-004; C-005
- **Would settle it:** Matched devices with oxygen-free MoS2 and with a dielectric-only gate.
- **Summary:** Both factors are plausible; neither is isolated by a control.

### C-02: Schottky-width modulation controls transport and memory

**Claim (verbatim).** "We demonstrate that the polarization charge-induced modification of Schottky barrier width strongly affects the hole transport and memory properties of MoS2 -HZO FeFETs." (Abstract; p11-13; Fig. 3; Conclusion)

**Internal evidence.** The evidence is that annealing and wake-up change hysteresis and current, plus Fig. 3 (drawings) and Eq. 1. No barrier height or width, contact resistance, channel-length series, temperature dependence or local probe is reported. Eq. 1 is a bulk three-dimensional depletion width, is never evaluated, and does not describe a 2 nm film with in-plane contact band bending. The large loop in Fig. 2 appears only when VDS passes about +1.8 V, which Fig. 3 does not explain.

**Literature.** Yap et al. [C-006] show that MoS2 ferroelectric transistors can give trap-dominated or polarization-dominated hysteresis depending on voltage, so sense of hysteresis alone does not fix the mechanism.

**Alternatives.** Channel carrier modulation without any contact effect; drain-field-assisted switching or charge injection near one contact; trapping in Al2O3/HZO; contact changes on annealing. Nothing shown separates these from barrier-width modulation (P-4).

**Standard practice.** A mechanism at tier 3 needs a measurement of the barrier against polarization state (P-6).

**Strongest reading.** Hysteresis and ON current respond to gate-stack wake-up and annealing, consistent with ferroelectric polarization playing a part in hole injection.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Eq. 1, Fig. 2; C-006
- **Would settle it:** Temperature-dependent barrier extraction, or a four-probe/channel-length series, in both programmed states.
- **Summary:** Polarization state evidently matters; barrier-width modulation is proposed, not demonstrated.

### C-03: Hysteresis is ferroelectric-dominated; drain bias screens depolarization

**Claim (verbatim).** "The change in the p-type branch hysteresis direction from anticlockwise to clockwise at VDS = 2 V indicates shift from trap-related to ferroelectric-dominated hysteresis." (Results, p13; Fig. 4a,b,d,e)

**Internal evidence.** Headline because the title and abstract present the window as ferroelectric memory, and this sentence is the argument for it. Growth of the window with wake-up (Fig. 5e) supports a polarization contribution. But at VDS 1.5 V and below the hysteresis nearly vanishes, in ±4 V sweeps before annealing (Fig. 4a,b) and ±3 V sweeps after (Fig. 4d,e), while at 2 V a large loop appears at the same ranges. Lower VDS is not shown at ±3.8 V. Pulse-written states do differ by orders of magnitude when read at VDS = 0.5 V (Fig. 7b,f), which the authors could cite; the drain bias during writing is not stated, and this contrast is not reconciled with Fig. 4e. Polarization is set mainly by the gate field, which barely changes over most of the channel between these biases. The ferroelectric-only window is about 2·Ec·t = 2Vc ≈ 4.0-4.1 V from the woken loops of Fig. 1e,f [C-001]; Fig. 5e reaches 4.55 ± 0.05 V and Fig. 6d about 4.3-4.4 V with writes of ±3.8 V, so the window is at or slightly above that limit. The hole-screening explanation is asserted. Under VDS = +2 V the gate-to-contact voltage at one end spans about -5.8 to +1.8 V if the other terminal is grounded (terminal assignment not stated).

**Literature.** Toprasertpong et al. [C-001] derive that the window tends to 2·Ec·t without interface charge, so a larger value implies further contributions. Yap et al. [C-006] observe trap- and polarization-type senses in MoS2/HfO2 devices.

**Alternatives.** Drain-field-driven switching near one contact, drain-bias-dependent charge injection or trapping, contact resistive switching, and constant-current threshold shifts from drain bias in a barrier-limited device. None is excluded. Scan-rate data are only in S4, not supplied.

**Standard practice.** Needs drain-bias, sweep-rate and non-ferroelectric controls (P-3, P-10, P-11).

**Strongest reading.** At VDS = 2 V there is a large gate hysteresis whose sense matches polarization switching and which responds to wake-up, so polarization contributes; that it dominates is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e,f; Fig. 4d,e; Fig. 5e; C-001
- **Would settle it:** Window versus VDS, sweep rate and temperature, with a dielectric-only control and pulsed (trap-suppressing) threshold readout.
- **Summary:** Polarization plausibly contributes, but a window shown only at VDS = 2 V, at or slightly above the ferroelectric limit, is not shown to be ferroelectric-dominated.

### C-04: Trapping contributes little

**Claim (verbatim).** "No significant changes are observed under either condition, indicating a minor contribution from charge trapping." (Results, p14; Supp. Fig. S4)

**Internal evidence.** Only S4 (and S5) carry this evidence.

**Literature.** None.

**Alternatives.** Even if unchanged over the tested rates, traps faster or slower than the window would not show.

**Standard practice.** Rates and durations are not stated in the main text (P-12).

**Strongest reading.** Nothing can be judged from the material available. The paper reports negligible change with scan rate and stress time both before and after wake-up (p14, p16-17; Figs S4, S5), and the open question about ferroelectric dominance is already counted under C-03, so this sentence calls for a caveat here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p14
- **Would settle it:** Fig. S4 with the scan rates and stress durations over several decades.
- **Summary:** The scan-rate and stress-time data are in an unsupplied supplement.

## Group C summary

- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
