# Scrutiny, group D: Interpretation

### D-01: Higher signal strength

**Claim (verbatim).** "We report higher signal strength achieved in a detector in comparison to another detector" (Abstract)

**Internal evidence.** Sec. 7 itself says the comparison is not an absolute improvement in collected energy or efficiency. The abstract, one sentence earlier, speaks of signal 'for a given energy', and does not carry that limit.

**Literature.** In a voltage-biased TES the energy is bias voltage times the integrated current drop [C-003], so current per unit energy depends on the bias.

**Alternatives.** Bias voltage, operating point, readout gain, pulse shape, position and trigger.

**Standard practice.** An energy calibration or a common reference pulse (P-3, P-6).

**Strongest reading.** One AJA-route device gave larger uncalibrated optimal-filter amplitudes than one SEGI-route device under its own bias setting.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 7; Fig. 7; C-003
- **Would settle it:** An energy-calibrated comparison (for example a collimated x-ray source on each detector).
- **Summary:** A larger uncalibrated readout amplitude is shown, not a larger signal for a given deposited energy.

### D-02: Consistent with better energy transfer

**Claim (verbatim).** "This observation is consistent with improved quasiparticle energy transfer to the tungsten TES." (Fig. 7 caption; Sec. 9)

**Internal evidence.** Calculation: for strong electrothermal feedback E = V_b x integral(dI dt) [C-003]. If V_b scales with the bias current (equal shunt, gain and resistance fraction), equal energy in the TES gives an AJA/SEGI current-integral ratio of 32/16.1 = 1.99. With the Fig. 6 template area ratio of 1.45, the expected peak-amplitude ratio is 1.99/1.45 = 1.37, with no change in collection. The observed amplitude ratio is near 2. So a large part of the shift, and possibly all of it in the integral, is expected from the bias. Check on Figs. 7 and 8: AJA/SEGI ratios at the median and upper percentiles (above a common low cut) are about 1.5-2.3 for integrals and 1.6-2.1 for amplitudes. So the integral ratio is within what the bias gives; the amplitude ratio is above 1.37. The estimate fails if the TESs sit at different resistance fractions or saturate; the sharp upper edge of the AJA amplitudes may be saturation.

**Literature.** The integral estimate is biased low for pulses spanning much of the transition [C-002].

**Alternatives.** Bias voltage, saturation, trigger selection, position-dependent flux. None is excluded.

**Standard practice.** Convert to absorbed energy before comparing (P-6).

**Strongest reading.** The data do not rule out better energy transfer; they also do not favour it until the sensor differences are removed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 5.1; Fig. 6; C-003; C-002
- **Would settle it:** Absorbed-energy spectra, using each TES's measured bias voltage and resistance.
- **Summary:** Compatible only in that it is not excluded: the unequal bias alone predicts a difference of similar kind.

### D-03: Fig. 7 shows transport and interface

**Claim (verbatim).** "It shows the combined effect of quasiparticle transport and the transmission of the quasiparticles across the Al/W interface." (Fig. 7 caption)

**Internal evidence.** Sec. 8 says the association does not establish either mechanism, and Sec. 6.1 lists TES electrothermal response as a possible cause; the caption attributes the figure to the two Al mechanisms.

**Literature.** TES response depends on bias and Tc [C-003].

**Alternatives.** As in D-02.

**Standard practice.** Separate sensor response from collection (P-6).

**Strongest reading.** The spectra include the effect of transport and interface among other things.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7; Sec. 5.1; Sec. 8
- **Would settle it:** As for D-02.
- **Summary:** The caption leaves out TES bias, Tc and trigger differences; Sec. 8 already states that neither mechanism is established.

### D-04: Longer diffusion length and lifetime

**Claim (verbatim).** "The QET structure with higher grained aluminum (and higher RRR) leads to longer inelastic diffusion lengths and extended recombination lifetimes within the superconducting fins." (Sec. 6.2; Sec. 9)

**Internal evidence.** Sec. 8 states that RRR does not directly measure quasiparticle lifetime or collection efficiency, and lists diffusion-length and lifetime measurements as future work. Sec. 6.2 nevertheless states the longer length and lifetime as fact, and Sec. 9 speaks of an 'inferred increase' in lifetime and of 'the higher quasiparticle lifetime'. The inference rests on the spectra and tails, which D-02 and D-05 show have other causes available.

**Literature.** RRR reflects normal-state elastic scattering. It bears on diffusivity [C-006]; it does not by itself fix a trapping or recombination time. The planned resonator method is how lifetimes are measured [C-005].

**Alternatives.** Lifetime unchanged, with a longer elastic mean free path only; or no transport change, with the signal difference from the sensor.

**Standard practice.** Position-resolved diffusion-length fit or resonator relaxation time for both films (P-7).

**Strongest reading.** Higher RRR means a longer normal-state mean free path, which is expected to raise the quasiparticle diffusivity.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. 6.2; Sec. 8; Sec. 9
- **Would settle it:** Diffusion length and lifetime measured on both films, as Sec. 8 proposes.
- **Summary:** Neither diffusion length nor lifetime was measured, and Sec. 8 says RRR does not measure lifetime.

### D-05: Slow tail from quasiparticles, not Tc

**Claim (verbatim).** "The slower pulse fall time is expected to be dominated by the continuous flow of quasiparticles ... due to the higher quasiparticle lifetime, rather than the small Tc difference between the two devices." (Sec. 9)

**Internal evidence.** Calculation: tau0 = C/G, with electronic C proportional to T and electron-phonon G = 5 Sigma V T^4 (n = 5 [C-002]), so tau0 scales as T^-3 and (37/29)^3 = 2.08. The feedback time is tau0/(1 + alpha/n) [C-002]. The observed times to one third of peak differ by about 1.5 (1.6 against 1.1 ms). So the Tc difference is large enough in the intrinsic time to give the whole effect, if alpha is similar; alpha and the bias points are unmeasured. Sec. 6.1 itself lists TES electrothermal response as a candidate. One might reply that W sensors are too fast to make millisecond tails: [1] reports about 100 us pulses, but at Tc near 80 mK [C-007], and T^-3 scaling to about 33 mK gives of order 1 ms (different device; rough). Quasiparticle transit is not an obvious source either: L^2/D for a 200 um collector radius with D = 22.5 cm2/s [C-006] is about 20 us (D not measured for these films).

**Literature.** [C-002] gives n = 5 for tungsten below 100 mK and the feedback time formula.

**Alternatives.** Lower Tc, different alpha or operating point, different phonon arrival (position, substrate), pile-up.

**Standard practice.** Measure the sensor time constant directly, for instance from the complex impedance or a square-wave response (P-6, P-7).

**Strongest reading.** The AJA tail is longer; its cause is not identified.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. 5.1; Fig. 6; Sec. 6.1; C-002; C-006; C-007
- **Would settle it:** TES time constants measured on each channel without phonons, or both detectors with matched Tc.
- **Summary:** The Tc difference is not small for a tungsten sensor: its intrinsic time constant is expected to differ by about two.

### D-06: Association without mechanism

**Check.** The paper states the limit itself. 'Consistent with' holds only in the sense of not excluded (D-02). [9] describes the transport and trapping process [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 8; C-001
- **Summary:** A correctly bounded statement; the alternatives in D-02 should be named with it.

### D-07: Expected gain from better film

**Check.** A longer mean free path raises the diffusivity [C-006], and collection depends on the diffusion length [C-001]. It is stated as an expectation and not as a result; whether thickness limits transport instead is open (A-09).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006; C-001
- **Summary:** A reasonable prior expectation, stated as one.

### D-08: Fin length set by diffusion length

**Check.** [9] states that the quasiparticle trapping length in CDMS Al films impacts detector energy performance and fits it for several film lengths [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Matches the trapping-length constraint reported in [9].

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04
- Registry changes made in this phase: none
