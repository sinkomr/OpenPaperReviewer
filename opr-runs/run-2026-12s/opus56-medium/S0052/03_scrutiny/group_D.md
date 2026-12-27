# Phase 3: Group D, Interpretation and mechanism

### D-01: Enhancement solely from the phonon–magnetization interaction

**Claim (verbatim).** "the observed transmission enhancement originates solely from the dynamic interaction between propagating phonons and coherent magnetization precession" (Abstract, p. 1; pp. 6-7)

**Internal evidence.** With Co the transmission depends on field; without Co it does not (Figs. 3(a), 3(b)). So the film is necessary, and the peak lies at its FMR field at 3.52 GHz (C-04). Nothing tests the coupling path.

**Literature.** In [12] the resonant features vanish when the field is at 90° to k, which ties them to the Rayleigh strain [C-001]. That test is absent here.

**Alternatives.** (1) Electromagnetic pickup between the IDTs, altered by FMR in the Co film: absent without Co and peaked at FMR, exactly as seen. Only the gate could exclude it, and the gate does not match the SAW arrival (A-03). (2) Interference between the SAW and residual crosstalk, which turns a phase shift at resonance into a gain. (3) Differences between two separately made devices, for the level though not the field dependence.

**Standard practice.** An angle dependence (P-25), reversal of field or direction, and a non-magnetic metal film as control. The angle test is needed; the others are optional.

**Strongest reading.** The enhancement needs the Co film and is linked to its magnetization at 3.52 GHz.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(a) and 3(b), p. 7; paper: p. 3, θ and gate; C-001
- **Would settle it:** ΔS21 at 220 Oe against θ from 0° to 90°, with a gate shown to hold the SAW.
- **Summary:** The comparison shows that the Co film is needed; it does not show that the film acts through magnetoelastic coupling to the SAW.

### D-02: Magnetization returns energy to the wave

**Claim (verbatim).** "The precessing magnetization subsequently transfers energy back to the propagating acoustic wave, producing a measurable enhancement of the transmitted phonon intensity." (p. 7)

**Internal evidence.** The paper describes FMR excited by the SAW itself (pp. 3, 7) and no other microwave source during the SAW measurement. All energy in the precession then came from the SAW. In steady state the film returns at most what it absorbed, less its damping loss, so this exchange can only lower the transmitted power or leave it unchanged. Fig. 4 reports +3.8 dB, a power ratio of 10^0.38 = 2.4 over a device without Co. Off resonance the two devices agree within 0.1 dB, so there is no visible film loss for resonance to remove. No energy balance or model is given.

**Literature.** SAW-driven FMR is modelled and measured as absorbed power and attenuation of the SAW [C-002, C-005], and in Co on this substrate as attenuation [C-004]. Phonon pumping that adds SAW power uses an external microwave drive [C-008]. Transmission peaks near FMR have been reported in Ni/LiNbO3, normalized, and ascribed to phonon generation [C-001]; that shows the observation is possible, but not that a passive film gives net gain.

**Alternatives.** Interference with crosstalk or triple transit, an altered reference level, or a field-dependent IDT match would each raise S21 without energy from magnons. None is excluded.

**Standard practice.** For a claim of gain: input power, S11 and S22, absolute S21, and dependence on power (P-26).

**Strongest reading.** S21 rises near FMR. Why is not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: pp. 3 and 7, SAW is the only drive; paper: Fig. 4, p. 9; C-002; C-005
- **Would settle it:** Absolute S21 with S11 and S22 on and off resonance, from which the acoustic power balance follows.
- **Summary:** The SAW is the only energy source, so energy returned by the magnetization cannot exceed what it took; a 2.4-fold net gain needs another explanation.

### D-03: Artifacts and crosstalk excluded

**Claim (verbatim).** "The comparison between Figs. 3(a) and 3(b) therefore demonstrates that the observed transmission enhancement cannot be attributed to instrumental artifacts, electromagnetic crosstalk, or intrinsic properties of the LiNbO₃ substrate." (p. 7)

**Internal evidence.** The flat response of the bare device (C-01) excludes a field dependence of the substrate, cables and IDTs. Crosstalk that passes through or near the Co film changes at FMR only when Co is present, so the bare device says nothing about it.

**Literature.** Time gating is used to separate the SAW from crosstalk in such devices [C-001, C-002].

**Alternatives.** FMR of the Co film driven by stray microwave field from the IDT.

**Standard practice.** A gate that holds the SAW arrival, or a sweep of the gate position (P-10, P-23).

**Strongest reading.** The effect is not a property of the substrate or of the empty set-up.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(b), p. 7; paper: p. 3, gate
- **Would settle it:** The field dependence of the signal gated at 0 to 100 ns and at the calculated SAW arrival.
- **Summary:** The bare device excludes field effects of the substrate and the set-up; it cannot exclude crosstalk that the Co film itself alters.

### D-04: Efficient magnon-to-phonon conversion

**Claim (verbatim).** "provides direct experimental evidence of an efficient magnon-to-phonon energy conversion process in hybrid magnetoelastic systems" (p. 10; Abstract, p. 1)

**Internal evidence.** The word "efficient" has no number behind it anywhere in the paper. The abstract states the same conclusion as "an efficient mechanism for transferring energy from magnons to propagating phonons". The magnon population or absorbed power was not measured, so neither side of a ratio is known.

**Literature.** In earlier work the absorbed power was obtained from S21 and S11 [C-002]; that route was open here.

**Alternatives.** As for D-02.

**Standard practice.** Conversion efficiency as acoustic power out over power in the magnon system, with its uncertainty (P-3).

**Strongest reading.** None beyond the observation in C-03.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: p. 10, no efficiency reported; paper: p. 7
- **Would settle it:** A measured power taken up by and returned from the magnetization.
- **Summary:** No efficiency, magnon population or energy balance is reported, and the conversion itself rests on D-02.

### D-05: Both conditions are required

**Claim (verbatim).** "efficient phonon transport enhancement requires simultaneous fulfillment of both the acoustic excitation condition and the ferromagnetic resonance condition" (p. 9)

**Internal evidence.** The paper draws the rule from the contrast between the 11th and the lower harmonics. Since the 7th and 9th also met both conditions (C-08), that contrast does not test it. The 11th harmonic does test it by field: in Fig. 4 the enhancement is absent below 211 and above 228 Oe, away from the FMR field, and in Fig. 3(a) it is confined to the acoustic pass band near 3.52 GHz.

**Literature.** That coupling needs frequency matching is established for SAW-driven FMR in general [C-002]; here it is claimed for enhancement.

**Alternatives.** A third, unidentified condition separates the 11th harmonic from the others.

**Standard practice.** The same field dependence at two or more harmonics that show an enhancement.

**Strongest reading.** At 3.52 GHz both conditions are needed. At two other harmonics they were met and no enhancement followed, so they are not sufficient, and the general rule is untested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, p. 9; paper: Fig. 3(a), p. 7; paper: Kittel fit, p. 5
- **Would settle it:** The same sweep on a film whose magnetization moves the Kittel field out of range at 3.52 GHz.
- **Summary:** At 3.52 GHz the enhancement vanishes away from the FMR field; the two other harmonics met both conditions without enhancement, so the general rule is not shown.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
