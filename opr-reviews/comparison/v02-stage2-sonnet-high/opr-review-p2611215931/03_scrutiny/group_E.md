# Group E: Electrostatic control of the phase excursion

### E-01: phase excursion versus back-gate voltage

**Claim (verbatim).** "The phase excursion is strongly suppressed, from δφ0 ≈ 2π at VBG = 10 V to ≲ π/2 at VBG = −7 V [Fig. 3(a)]." (p. 2-3; Fig. 3a)

**Internal evidence.** Fig. 3a: δφ0 reads about 0.52π (-7.5 V), 0.7π, 1.15π, 1.6π, 1.85π, 2.1π, 2.15π and 2.14π (10 V), with error bars of about 0.03-0.05π; the text's '≈ 2π at 10 V' and '≲ π/2 at -7 V' agree with the plot. Issues: (a) the 10 V value reads 2.14π in Fig. 3a,b but 2.55π-2.7π from Fig. 2c at the same stated gates (Q-1); (b) the -7 V inset annotation spans about 0.2 mT (about 0.9π) against 0.5π plotted (Q-9); (c) junction-gate compensation values are not given (A-06); (d) the cross-talk systematic cancels between gate settings (A-04).

**Literature.** C-003 and C-011 report gate-tunable φ0 in other systems.

**Alternatives.** Alternatives: changed junction transparency or ratio (compensation) and changed harmonic content; gating of the reference junction by the global back gate; none is excluded by a measurement, but the sinusoidal phase is insensitive to the ratio to leading order.

**Standard practice.** Error bars, a clear definition of δφ0 and several gate points are present (P-3, P-21); the compensation record and a repeat are absent.

**Strongest reading.** δφ0 in device 1 decreases from about 2.1π to about 0.5π as VBG goes from 10 to -7 V, with the junction gate adjusted along the way.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2-3; Fig. 3a
- **Summary:** Fig. 3a shows the stated factor-four suppression; absolute values differ from Fig. 2c.

### E-02: plunger-gate enhancement

**Claim (verbatim).** "we observe a weaker but systematic enhancement of the phase excursion [Fig. 3(b)]" (p. 3; Fig. 3b)

**Internal evidence.** Fig. 3b: δφ0 rises from about 2.13π (5 V) to about 2.35π (-5 V), about 10%, with error bars of about 0.03-0.08π; five points, monotonic. The y-axis spans 2π to 2.4π, which magnifies the trend. Device 2 shows the opposite sign (SM Fig. S2c). Compensation applies as in A-06.

**Literature.** No cited source.

**Alternatives.** The change is about 3 error bars; no repeat. Drift is a possible alternative.

**Standard practice.** Effect size with uncertainty is shown; a repeat sweep is not (P-21).

**Strongest reading.** In device 1, lowering VPG from 5 to -5 V raises δφ0 by about 0.2π (about 10%), with a monotonic trend over five points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3; Fig. 3b
- **Summary:** A small but monotonic trend over five points, device 1 only.

### E-03: sensitivity to the transverse electronic structure

**Claim (verbatim).** "revealing its sensitivity to the transverse electronic structure of the nanowire" (Abstract; p. 4)

**Internal evidence.** The data show that δφ0 depends on two gates, VBG and VPG, with opposite sign of dependence in device 1 (Fig. 3a,b) and the same sign in device 2 (SM Fig. S2b,c). Nothing in the experiment measures how states are distributed across the cross section; that rests on the simulation (Fig. 4, G-02 to G-05). The plunger gate acts on the leads; the back gate on leads and junction, so the data also differ in which longitudinal region is tuned. The paper's own toy model shows φ0 depending strongly on the lead versus junction chemical potentials (End Matter C: μS = μN reduces φ0 from -0.12π to -0.02π), a longitudinal band mismatch.

**Literature.** C-009 and C-010 provide methods for gate-dependent wavefunction redistribution; neither bears on the phase.

**Alternatives.** Alternatives: density and mode number in leads versus junction (longitudinal, not transverse); junction transparency and harmonic content; exchange coupling changes; none separated.

**Standard practice.** Careful practice separates carrier density from state distribution, for example by comparing devices or gate pairs at fixed density, or by a measured density (P-8, P-33).

**Authors' strongest reply (Phase 7).** The main text ties the 'sensitivity to the transverse electronic structure' to the toy model (p. 4: 'increases in magnitude with both spin-orbit coupling and nanowire width, highlighting its sensitivity to the transverse electronic structure'), and the abstract rests on Fig. 3 together with Fig. 4. Answer: the toy-model width dependence (Fig. 7c, G-07) is a computed dependence of a different quantity (|φ0| at fixed gate-independent parameters, with the mode count in the leads changing with W), not a measurement of how the gates move states across the section, and it is not connected to Figs. 3a-b by any calculation; so the Major severity stands.

**Strongest reading.** δφ0 depends on gates in a way not captured by one global density; assigning it to the transverse structure is a hypothesis resting on the simulation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; SM Fig. S2b,c; End Matter C (μS versus μN)
- **Would settle it:** A measurement or calculation separating transverse redistribution from longitudinal lead-junction mismatch, for example δφ0 against two gates at fixed total density, repeated on both devices.
- **Summary:** Gate dependence is shown; its attribution to transverse structure is inferred from a simulation.

### E-04: phase depends on more than carrier density

**Claim (verbatim).** "suggest that the anomalous phase depends not only on carrier density, but also on the spatial distribution of electronic states within the nanowire" (p. 3)

**Internal evidence.** Fig. 3a (VBG down: δφ0 down) and Fig. 3b (VPG down: δφ0 up) show opposite responses to two gates, which a dependence on one global carrier density would not give; the claim is worded as 'suggest'. The gates differ in where they act (leads versus junction) as well as in how they distribute charge across the cross section.

**Literature.** No cited source.

**Alternatives.** Opposite signs could also come from different effects on junction transparency, harmonic content or exchange coupling.

**Standard practice.** A hedged inference from two gate sweeps is adequate as hedged (P-8).

**Strongest reading.** δφ0 is not a function of a single density; the dependence on spatial distribution is suggested, not separated from other gate effects.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Summary:** Opposite responses to two gates rule out a single-density dependence; hedged as 'suggest'.

### E-05: electrostatic control in both devices

**Claim (verbatim).** "Thus, both devices exhibit electrostatic control of the anomalous phase, although their plunger-gate responses differ." (SM p. 10; Fig. S2b,c)

**Internal evidence.** SM Fig. S2b: δφ0 about 0.91π (-7 V) and 1.1π (10 V); Fig. S2c: about 0.78π (-5 V) and 0.98π (5 V). Two points each, no error bars, dashed guides. The caption of S2c gives VBG = 5 V whereas S2a uses 10 V. The VBG change in device 2 is about 20% against a factor of about 4 in device 1.

**Literature.** No cited source.

**Alternatives.** Two points cannot show a trend beyond a difference; reading uncertainty about 0.05π, so a 0.2π change is about 3-4 times the reading uncertainty.

**Standard practice.** Replication on a second device is the usual minimum (P-20); error bars would normally be added (P-21).

**Strongest reading.** Both devices show a gate-dependent δφ0 (changes of about 0.2π in device 2); the plunger-gate trend is opposite.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SM p. 10; Fig. S2b,c
- **Summary:** Both devices show gate-dependent δφ0, device 2 by about 20% from two points per gate.

### E-06: plunger-gate difference explained by shell orientation

**Claim (verbatim).** "The contrasting plunger-gate responses can be understood in terms of the different orientation of the shell-covered facets relative to the gates, despite the nominally identical lithographic design." (SM p. 10)

**Internal evidence.** SM p. 10 argues, from a shell orientation inferred from electron micrographs (Fig. S1b, S2a inset), that decreasing VPG favours the EuS-covered region in device 2 and so reverses the trend. The SM calls the device-2 orientation 'independently determined' (Fig. S2a caption and text) without saying how, whereas the device-1 orientation is explicitly inferred from micrographs; no simulation for the device-2 orientation is shown, no cross-section imaging is given, and the paper itself calls the account 'a qualitative explanation', and the opposite outcome in device 1 is explained by a different orientation in the same words.

**Literature.** C-010 supports the use of the electrostatic method but does not address device-to-device orientation.

**Alternatives.** Alternatives: junction-gate compensation, charge disorder and doping differences between devices (the SM itself notes sample-dependent doping and charge disorder); nothing excludes them.

**Standard practice.** A device-specific simulation with the inferred orientation, or an independent orientation determination, would normally accompany such an account (P-33).

**Strongest reading.** The orientation account is a possible qualitative reading; it is not shown to account for the opposite sign.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM p. 10, Fig. S1b, Fig. S2 (no device-2 simulation)
- **Would settle it:** A simulation of device 2's inferred orientation giving the measured plunger-gate sign, plus an independent measurement of the orientation.
- **Summary:** The orientation explanation is argued, not computed or measured; the contrary trend remains unexplained.
- **Severity note (Phase 7):** lowered from Major to Minor: the paper presents it as a qualitative explanation in the SM, and no headline claim depends on it beyond what G-05 already records.

## Group E summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-05, G-06, H-02
- Registry changes made in this phase: none
