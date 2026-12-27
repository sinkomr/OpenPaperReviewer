# Scrutiny: Group D, Mechanism and interpretation

### D-01: Energy returned to SAW

**Claim (verbatim).** "The precessing magnetization subsequently transfers energy back to the propagating acoustic wave, producing a measurable enhancement of the transmitted phonon intensity." (p.7)

**Internal evidence.** No pump other than the SAW is described. Fig. 4 shows 0 dB off resonance (bilayer equals bare substrate) and +3.8 dB on resonance, i.e. 2.4 times the bare-substrate power. Magnetization excited by the SAW can only return energy it has taken from the wave, so in a passive linear system the transmitted power should not exceed the lossless case. A 4 mm metal film would also be expected to add loss off resonance, yet none is seen.

**Literature.** Resonant SAW absorption and phase shift is the established result [C-002, C-003]. [12] reports small transmission peaks near the FMR field and interprets them as phonon generation [C-001], so enhancement relative to an off-resonance baseline has been proposed; that is not the same as gain over a bare substrate, and it is not tested here.

**Alternatives.** Reduced damping loss relative to an off-resonance baseline; interference between acoustic and electromagnetic paths; electromagnetic coupling through the film's permeability; processing (A-08).

**Standard practice.** P-12: power budget, absorption and phase, input-power dependence.

**Strongest reading.** The plotted bilayer transmission is higher near 220 Oe than off resonance.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, 4; C-001; C-002; C-003
- **Would settle it:** A calibrated power balance: |S11|, |S21| and phase of bilayer and bare devices against field, with time-domain data.
- **Summary:** No energy source is identified: magnons excited by the SAW cannot by themselves raise transmission above the bare line.

### D-02: Sole origin is precession

**Claim (verbatim).** "demonstrates that the observed transmission enhancement originates solely from the dynamic interaction between propagating phonons and coherent magnetization precession." (Abstract)

**Internal evidence.** The comparison is bilayer against bare substrate. It does not separate phonon-mediated effects from microwave effects of the film itself: a conducting ferromagnetic film between the IDTs changes electromagnetic feedthrough and its permeability peaks at FMR. The reference device is not described beyond 'identical experimental conditions'.

**Alternatives.** Electromagnetic (not acoustic) coupling through the film near FMR; substrate-to-substrate differences; processing.

**Standard practice.** P-8: angle dependence; a film-covered device with the acoustic path broken, or a non-magnetic metal film; gating shown.

**Strongest reading.** The feature is absent on a bare substrate, so it is tied to the film-bearing device.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; paper: p.3, p.6
- **Would settle it:** A θ sweep and a non-magnetic metal-film control, with time-domain traces.
- **Summary:** The bare-substrate control shows only that the feature needs the film, not that phonon-precession interaction is its sole cause.

### D-03: Frequency selectivity

**Claim (verbatim).** "measurements performed at different SAW harmonics reveal that only the harmonic satisfying the FMR condition produces a measurable enhancement, confirming the frequency-selective nature of the phenomenon." (Abstract)

**Internal evidence.** See C-07 and C-08. The data show a peak at one harmonic only; they do not show that the others miss resonance.

**Alternatives.** Coupling strength may depend on frequency, but the paper gives no estimate. That only the 11th of three traces shows a peak is kept as an observation (C-05, C-06); it is not a narrower form of 'FMR-selected', which is what the sentence asserts.

**Standard practice.** P-17.

**Strongest reading.** A peak is plotted at the 11th and not at the 7th and 9th.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4; paper: p.5 Kittel equation
- **Would settle it:** Measure all harmonics at their resonance fields with stated coupling estimates.
- **Summary:** The 7th and 9th also satisfy the Kittel condition inside their sweeps and show nothing, contrary to this statement.

### D-04: Fingerprint of coupling

**Claim (verbatim).** "providing a direct experimental fingerprint of resonant magnon–phonon coupling." (Abstract)

**Internal evidence.** One harmonic, one device, one unstated angle; the gate (A-05) and the null 7th and 9th (C-07) undercut the reading.

**Literature.** The fingerprint used in [C-002] is the field-angle dependence.

**Alternatives.** As in D-01 and D-02.

**Standard practice.** P-25, P-13.

**Strongest reading.** A field-specific feature at one frequency.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p.3 gate; paper: Fig. 4; C-002
- **Would settle it:** θ dependence and phase data at several harmonics.
- **Summary:** The usual fingerprint, angle-dependent resonant change in SAW transmission and phase, is not shown, and the acoustic origin is unestablished.

## Group D summary

- Verdicts: 0 Supported, 0 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
