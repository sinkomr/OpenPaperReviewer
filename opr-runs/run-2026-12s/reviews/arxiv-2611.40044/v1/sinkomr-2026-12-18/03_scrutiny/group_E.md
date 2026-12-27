# Group E: Domain response and resonance (Sec. 3.5)

### E-01: Magnetic resonances monitored up to several GHz

**Claim (verbatim).** "We demonstrated the monitoring of … magnetic resonances, up to several GHz." (Abstract s.2; Sec. 3.5, pp. 17–18; Fig. 6)

**Internal evidence.** Sec. 3.5 describes a 135 nm wire without modulations driven at harmonics of f_RF up to the eleventh (printed as 3885.222 MHz; 11 × 352.202 MHz = 3874.222 MHz, so the printed value is 11 MHz, 0.3%, too high, a typing error that changes nothing here) at 2.2×10^10 A/m², with six delays per period. Fig. 6 shows two frequencies (704.404 and 2817.616 MHz). The text then says: "we could not track the phase of the excitations in this experiment, so that we cannot discuss this response in relation to the resonance frequency, expected to be around 3.7 GHz", the actual mode "may however be lower", and the current "decreased by about 30 % at 2 GHz … and could not be quantified at higher frequencies". The section is titled "towards ferromagnetic resonance". So the experiment images the driven response of a wire at several frequencies; no resonance (a peak in amplitude or a phase change through the mode frequency) is identified, measured or even located, and the drive amplitude at 2.8 GHz and above is unknown, so the responses at different frequencies cannot be compared. The paper's own closing sentence on the topic says the technique is limited to about 5 GHz and is "rather suited to the resonance of magnetization textures", which it did not image here.

**Literature.** The mode labelled (ℓ = 1, m = 0) and its field dependence come from the group's earlier Brillouin-scattering study [C-011, abstract read: modes labelled by radial and azimuthal indices ℓ and m]. The 3.7 GHz value is a simulation attributed to this paper (E-04), not a measurement.

**Alternatives.** A driven non-resonant response of a soft wire to an ac Œrsted field is expected at any frequency (the response is quasi-static at low frequency and weakens above resonance), so the observation at an arbitrary harmonic does not identify a resonance.

**Standard practice.** Demonstrating a resonance needs the response amplitude and phase against frequency (or field) at a known drive amplitude, showing a maximum and a phase change (P-5, P-13, P-27, P-6).

**Strongest reading.** The time-resolved XMCD response of a wire to an ac Œrsted field was imaged at harmonics of f_RF from 352 MHz to about 3.9 GHz (two shown: 0.7 and 2.8 GHz); the resonance is not monitored.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3.5 pp. 17–18; Fig. 6
- **Would settle it:** amplitude and phase of the XMCD response against frequency at a known current, resolving a peak near the simulated mode frequency, for example by an 8-bunch or single-bunch frequency comb.
- **Summary:** Driven response is imaged; no resonance is identified, and the paper says it cannot discuss it.

### E-02: Black–white contrast reverting every half period at each frequency

**Claim (verbatim).** "For each frequency the wire displays a black-white contrast across its width (Figure 6), reverting every half period or so, consistent with the expected response to the ac Œrsted field." (Sec. 3.5, pp. 17–18; Fig. 6)

**Internal evidence.** Only two of the eleven frequencies are shown. At 2817.616 MHz the contrast across the width reverses roughly every third frame, as stated. At 704.404 MHz the frames at T/6 to 4T/6 show non-uniform patterns along the wire (domain-like bands and diagonal features), not a uniform reversal; the paper says elsewhere that "inhomogeneities along the wire axis were often visible, especially at low frequency". Neither figure has a scale bar or a contrast scale, and no amplitude against frequency is given.

**Literature.** Not applicable. **Alternatives.** The low-frequency irregularity points to a state of the wire that changes (pinning, anisotropy variations) and not to a uniform driven mode.

**Standard practice.** All the frequencies, or a quantitative summary, would be shown (P-22).

**Strongest reading.** At 2.8 GHz the response is a contrast across the width with half-period reversal, as stated; at 0.7 GHz it is not uniform.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; Sec. 3.5 p. 18
- **Would settle it:** the remaining nine frequencies, or an amplitude of the transverse contrast against frequency.
- **Summary:** True for 2.8 GHz as shown; 0.7 GHz is irregular and nine frequencies are not shown.

### E-03: Œrsted field of 1 mT at 2.2×10^10 A/m²

**Check.** B = μ0 J r / 2 = (4π×10^-7 T m/A)(2.2×10^10 A/m²)(67.5×10^-9 m)/2 = 0.93 mT for a 135 nm wire, which rounds to the stated 1 mT (7% difference).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** μ0 J r/2 = 0.93 mT.

### E-04: Mode frequency of about 3.7 GHz from simulation

**Claim (verbatim).** "the resonance frequency, expected to be around 3.7 GHz for this mode, based on micromagnetic simulations using TetraX." (Sec. 3.5, p. 18)

**Internal evidence.** No simulation parameters or output are shown; the nearest data are the earlier Brillouin-scattering study (abstract opened: modes labelled by ℓ and m and their field dependence [C-011]; the abstract does not list frequencies). The paper adds that the real mode "may however be lower". The value affects whether the experimental range (up to 3.885 GHz) reaches the resonance, which the paper cannot test.

**Strongest reading.** Not determinable from the material available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.5 p. 18; C-011
- **Would settle it:** the simulated frequency with the parameters used.
- **Summary:** The simulated frequency is not shown, and the paper says the real mode may be lower.

### E-05: Frequencies above about 5 GHz are difficult

**Check.** A probe of Gaussian width σ attenuates the contrast of a sinusoid at f by exp[−(2π f σ)²/2]. For the 47 ps full-filling bunch (σ = 20 ps) this is 0.89 at 3.9 GHz and 0.82 at 5 GHz. For the 89 ps 8-bunch (σ = 37.8 ps) it is 0.78 at 3 GHz and 0.49 at 5 GHz. The stated limit of "about 5 GHz" is not unreasonable, and in full filling it is conservative on this effect alone; the paper's wording ("limited to 50 ps at most") applies only to full filling (A-02). It ignores the current attenuation in the cabling (30% at 2 GHz).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Contrast loss from the pulse width is 0.5 to 0.8 at 3–5 GHz, consistent with the stated limit.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
