# Group E: Mechanism

### E-01: Resonantly enhanced propagating phonon transport demonstrated

**Claim (verbatim).** "we have experimentally demonstrated resonantly enhanced propagating phonon transport in a hybrid Co/LiNbO₃ ferromagnetic/piezoelectric bilayer driven by surface acoustic wave (SAW)-induced ferromagnetic resonance" (Conclusion, p. 9)

**Internal evidence.** What is shown: in one Co/LiNbO3 device, at the 11th harmonic, the gated S21 rises by 3.8 dB in a window about 10 Oe wide at 221 Oe, the film's FMR field at 3.52 GHz, and a bare delay line shows no such feature (C-03, C-05, C-06, D-03). The claim adds three things to that observation, and each lacks support in the paper.

1. *That the signal is propagating phonons.* The gate is at 145 ± 22.5 ns; a surface wave needs about 1.07 μs to cross the 4.2 mm line (A-06). The fundamental of 0.32 GHz does not match the stated 16 μm wavelength at the Rayleigh velocity (A-03). No time-domain trace is shown.
2. *That the enhancement is driven by FMR.* The test offered is the harmonic comparison, and by the paper's own Kittel fit the 7th and 9th harmonics are on resonance at 92 and 150 Oe inside their sweeps without any feature (D-04, D-06). The feature is about 13 times narrower than the FMR line (D-03).
3. *That transport is enhanced.* A rise of 3.8 dB is a factor 10^0.38 = 2.4 in power relative to the bare delay line, since the two have equal height off resonance (Fig. 3a, 3b). The film is passive and, in the paper's account, driven only by the SAW. Energy the magnetization returns to the wave is energy it first took from the wave, so this route cannot raise the transmitted power above the value with no magnetic interaction, unless a loss present off resonance is removed. The paper gives no energy balance (E-04).

**Literature.** SAW-driven FMR appears in transmission as absorption: "In resonance, the SAW transmission is attenuated" [C-001]; theory gives "acoustic wave phase shift and attenuation" [C-002, C-003]. Transmission peaks near the FMR field have been reported next to dips in Ni/LiNbO3 and modelled as attenuation plus generation [C-004], so a peak is not without precedent; that work used the angle dependence and several harmonics.

**Alternatives.** Electromagnetic coupling to the film's FMR, interfering with whatever else falls in the gate (C-07, C-09); nothing excludes it.

**Standard practice.** Time-domain data, angular dependence, tracking over harmonics, phase of S21, a non-magnetic film control, more than one device (P-8, P-11, P-12, P-22, P-24, P-25, P-27). For a tier-3 claim these are needed, not optional.

**Strongest reading.** A field-localized 3.8 dB increase of the gated S21 of one Co-coated device at 3.52 GHz, at the Co FMR field, absent on a bare substrate. This is an observation of a transmission feature; it is not yet a statement about phonon transport or about its cause.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 3 (gate, delay line, wavelength); Fig. 1(b); Fig. 2(a); Fig. 4; p. 5 (Kittel parameters); C-001; C-004
- **Would settle it:** Time-domain S21 showing the feature in the acoustic echo at about 1 μs, with its dependence on field angle and its presence at each harmonic's Kittel field.
- **Summary:** A 3.8 dB transmission feature is shown, but not that it is acoustic, FMR-driven or a net gain: the gate misses the acoustic delay and the harmonic test fails.

### E-02: SAWs resonantly excite magnetization dynamics by magnetoelastic coupling

**Claim (verbatim).** "Surface acoustic waves (SAWs) generated in a 128° Y-cut LiNbO3 delay-line device resonantly excite magnetization dynamics in an adjacent Co film through magnetoelastic coupling." (Abstract, sentence 2)

**Internal evidence.** No measurement in the paper detects magnetization dynamics under SAW drive. The inference is from the transmission feature at the Kittel field (D-05). The observations that identify elastic drive are absent: there is no absorption at resonance, no dependence on the field angle (θ is not even stated, A-05), and no feature at the 7th and 9th harmonics where the same drive should act (D-04). The acoustic origin of the signal is itself not shown (A-06).

**Literature.** The effect is established in Ni films on LiNbO3 [C-001, C-002], identified there by absorption that follows the FMR field with frequency and by its angle dependence; Zhao et al. see it at 60° and not at 90° [C-004]. Whether it occurs with useful strength in this Co film is not something those papers show.

**Alternatives.** Direct electromagnetic excitation of the film's FMR by the radio-frequency fields of the transducers.

**Standard practice.** P-12, P-24, P-25, P-27.

**Strongest reading.** Something in the measurement couples to the Co film at its FMR field at 3.52 GHz. That it is a surface acoustic wave acting through magnetoelastic coupling is the paper's hypothesis, plausible from earlier work on Ni, and not tested here.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** A-06
- **Basis:** paper: p. 3; Fig. 1(a); Fig. 4; C-001; C-004
- **Would settle it:** The angular dependence of the feature, and a direct probe of the magnetization (for example spin pumping into an adjacent Pt layer) under SAW drive.
- **Summary:** No measurement detects SAW-driven magnetization dynamics; the angle dependence that identifies magnetoelastic drive is absent and the field angle is not stated.

### E-03: Efficient magnon-to-phonon energy transfer established

**Claim (verbatim).** "These findings establish an efficient mechanism for transferring energy from magnons to propagating phonons" (Abstract, sentence 6)

**Internal evidence.** No efficiency is defined or measured: no input power, no absorbed power, no magnon population, no ratio. The direction of transfer is inferred only from the sign of the transmission change. In the experiment as described the magnons have no source other than the SAW, so there is no independent magnon reservoir from which energy could be seen to flow to phonons; no microwave or other pump of the magnetization is applied. The claim depends on E-01 and E-02, which are not established.

**Literature.** The theory of the back-action gives damping of the SAW under the film [C-003]. Phonon "generation" in SAW-driven FMR is discussed in [C-004] as part of a lineshape model.

**Alternatives.** As E-01.

**Standard practice.** A stated efficiency with uncertainty, and an energy balance (P-3, P-14).

**Strongest reading.** None that keeps "efficient" or the direction of transfer: the evidence is a transmission increase whose cause is open.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-01, E-02
- **Basis:** paper: p. 6 to 7 (no power or efficiency values); Fig. 4; C-003
- **Would settle it:** Transmission with the magnetization pumped independently (a microwave antenna on the film), compared with the SAW-only case, with calibrated powers.
- **Summary:** No efficiency or energy balance is given and no magnon source other than the SAW exists in the experiment, so a magnon-to-phonon transfer is not shown.

### E-04: Energy returned to the acoustic wave

**Claim (verbatim).** "The precessing magnetization subsequently transfers energy back to the propagating acoustic wave, producing a measurable enhancement of the transmitted phonon intensity." (p. 7)

**Internal evidence.** Asserted, with no model, equation or estimate. The size to be explained is a factor 2.4 in power over the bare line (10^0.38). For a passive film driven by the wave, returned energy is bounded by absorbed energy, so re-emission in phase can at most restore what was taken; it does not by itself give more than the transmission without the interaction. A net rise needs either an off-resonance loss that resonance removes or another energy source; the paper names neither. Off resonance the bilayer and the bare line have the same height in Fig. 3, so no such loss is visible.

**Literature.** The back-action "dampens the SAW" [C-003]; measured SAW-FMR is attenuation [C-001]. Peaks beside dips are reported and modelled in [C-004].

**Alternatives.** Interference of a field-dependent electromagnetic signal with the gated signal.

**Standard practice.** A quantitative model compared with the lineshape (P-25).

**Strongest reading.** The transmission rises at resonance; why is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01, E-02
- **Basis:** paper: p. 7; Fig. 3(a), 3(b); Fig. 4; C-003
- **Would settle it:** A model of the coupled wave and magnetization that reproduces a 3.8 dB rise, with the energy balance written out.
- **Summary:** The energy-return mechanism is asserted without a model; a passive film driven only by the wave cannot by re-emission alone exceed the uncoupled transmission.

### E-05: Localization excludes electromagnetic coupling

**Claim (verbatim).** "Such localization is a characteristic signature of resonant energy transfer and would not be expected from purely electromagnetic coupling or instrumental artifacts." (p. 7 to 8)

**Internal evidence.** An argument, not a measurement. The localization is in field and frequency around the film's FMR. Electromagnetic coupling to the same film has the same resonance: conventional FMR, as in the paper's own Fig. 2(a), is an electromagnetic measurement localized at exactly this field. Localization at the FMR field therefore does not separate acoustic from electromagnetic drive.

**Literature.** Angle dependence is what separates the two [C-001, C-002].

**Alternatives.** Stated above.

**Standard practice.** Alternatives tested by measurement (P-8).

**Strongest reading.** The localization shows the feature is tied to a resonance of the film, not to a smooth field dependence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(a); p. 7 to 8; C-001
- **Would settle it:** A non-magnetic-film control and the angular dependence.
- **Summary:** Electromagnetic excitation of the film's FMR is localized at the same field, as the paper's own Fig. 2(a) shows, so localization does not exclude it.

### E-06: Resonant magnon pumping identified as the mechanism

**Claim (verbatim).** "thereby identifying resonant magnon pumping as the physical mechanism responsible for the observed increase in phonon transmission" (Conclusion, p. 9)

**Internal evidence.** The identification is the sum of E-01 to E-05. "Magnon pumping" is not defined in the paper, and nothing pumps magnons apart from the SAW. No alternative mechanism is tested by a measurement.

**Literature.** As E-01.

**Alternatives.** As C-07 and E-01.

**Standard practice.** P-8, P-11.

**Strongest reading.** A resonance of the Co film is involved in the transmission feature at 3.52 GHz.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01, E-03
- **Basis:** paper: p. 9; Fig. 4
- **Would settle it:** The controls listed under E-01.
- **Summary:** The mechanism is inferred from one coincidence in field; no alternative is excluded by measurement and the term is not defined.

## Group E summary

- Verdicts: 0 Supported, 0 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03 (F-05, F-06)
- Registry changes made in this phase: none
