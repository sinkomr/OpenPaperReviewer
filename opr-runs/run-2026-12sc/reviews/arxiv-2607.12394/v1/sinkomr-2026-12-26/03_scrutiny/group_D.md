# Phase 3: Group D

### D-01: Ic plateau under 1.5 THz

**Claim (verbatim).** "critical current Ic(T) remaining nearly constant up to 60 K and reaching 468.2 μA under 1.5 THz excitation" (Abstract; Sec. 2.6, p. 25, Fig. 4f)

**Internal evidence.** Fig. 4f plots the plateau. Fig. 5 (10-90 K, 1.5 THz) has zero current from 0 to 3.1 mV. Zero-field data disagree with the I-V curves (C-02, C-03). No I-V curve under THz from which 468 µA was taken is shown.

**Literature.** None.

**Alternatives.** Heating would lower Ic; rectification or pickup in the leads could shift apparent thresholds. The source is femtosecond-laser based: if pulses are ~1 ps at a ~1 kHz rate (the rate is not stated) the duty cycle is ~10⁻⁹, so a dc Ic measurement would see the field-off junction apart from heating or slowly relaxing effects. The 1.3 mJ, 800 nm pump pulses (p. 44) point to an amplified laser, usually in the kHz range.

**Standard practice.** THz-on I-V curves, power dependence and an off-resonance heating control (P-5, P-6).

**Strongest reading.** A plotted curve, not reconciled with any I-V data.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: Fig. 4f, Fig. 5, p. 44
- **Would settle it:** Raw I-V under each THz condition, with repetition rate and field at the device.
- **Summary:** Fig. 5 shows no current at zero voltage under 1.5 THz at the same temperatures where Fig. 4f reports Ic ≈ 468 µA.

### D-02: Josephson plasma resonance

**Claim (verbatim).** "At 1.5 THz, close to the Josephson plasma resonance" (Abstract)

**Internal evidence.** f = (1/2π)√(2e Jc d / (ħ ε0 εr)) with Jc = 468 µA / 80 µm² = 5.9×10⁶ A/m², d = 40 nm: 101 GHz (εr = 200), 45 GHz (εr = 1000), 32 GHz (εr = 2000). With the zero-field 98 µA: 46, 21, 15 GHz.

**Literature.** Standard parallel-plate Josephson junction relation; no source opened.

**Alternatives.** A much higher Jc in filaments would raise it, but then the junction is not the assumed one.

**Standard practice.** Measure or compute ωp (P-8).

**Strongest reading.** 1.5 THz is the frequency where some plotted curves peak.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 1; Fig. 4f
- **Would settle it:** An independent measurement of the plasma mode.
- **Summary:** No plasma frequency is measured or calculated, and an estimate from the paper's own numbers is at most about 0.1 THz.

### D-03: Response at 2 THz

**Claim (verbatim).** "Beyond 1.5 THz, specifically at 2 THz, no further significant increases in Ic were observed" (Sec. 2.6, p. 25)

**Internal evidence.** It is true that Ic did not increase. But "no further significant increases" and the following "slight suppression" do not describe a fall from ≈468 µA (1.5 THz) and from ≈90-100 µA (no field) to ≈20 µA.

**Literature.** None.

**Alternatives.** Heating at 2 THz; not tested.

**Standard practice.** Text matching the figure (P-9).

**Strongest reading.** Ic is strongly suppressed at 2 THz in the plotted data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4f
- **Would settle it:** The raw data and THz power at each frequency.
- **Summary:** Ic indeed does not rise at 2 THz, but it falls to about 20 µA, a fifth of the zero-field value, which the text calls slight suppression.

### D-04: Polarization-driven barrier mechanism

**Claim (verbatim).** "Resonant THz stimulation enhances BNT polarization, leading to a dynamic reduction of the tunneling barrier height, thereby increasing the Cooper pair tunneling probability and critical current" (Sec. 2.6, p. 25)

**Internal evidence.** Figs. 3b and 4f peak at 1.5 THz. Ic at 0.5 THz nearly doubles while Fig. 3b polarization there is below its zero-field value. Table S1 puts the resonance at 0.35-0.45 THz (E-02). The "barrier height" data were taken without THz and are not a valid barrier measurement (E-04).

**Literature.** None.

**Alternatives.** Source spectral power or filter transmission peaking at 1.5 THz would make both curves peak together; no THz-power normalisation is given.

**Standard practice.** Control junction without ferroelectric barrier and power-normalised spectra (P-5).

**Strongest reading.** A coincidence of peak positions.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-05, D-01
- **Basis:** paper: Figs. 3b, 4f, 5
- **Would settle it:** Same protocol on a non-ferroelectric barrier, normalised to incident field.
- **Summary:** The mechanism rests on two curves peaking at 1.5 THz, neither established, with no measurement of the barrier under THz.

### D-05: Step voltage value

**Claim (verbatim).** "These features show harmonic quantization near hf/2e (approximately 3.1 µV at 1.5 THz)" (Sec. 2.7, p. 26, Fig. 5)

**Internal evidence.** h × 1.5 THz / 2e = 3.10 mV; the Fig. 5 rises are at multiples of 3.1 mV.

**Literature.** Josephson relation.

**Alternatives.** Unit typo.

**Standard practice.** Correct units (P-8).

**Strongest reading.** Rises sit at multiples of hf/2e in mV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 5; p. 26
- **Would settle it:** Correct the unit.
- **Summary:** hf/2e at 1.5 THz is 3.1 mV, not 3.1 µV.

### D-06: Shapiro-like steps

**Claim (verbatim).** "The persistence of field-induced modulations resembling Shapiro-like effects across varying frequencies and temperatures supports microwave-induced Josephson effects" (Sec. 2.7, p. 26, Fig. 5)

**Internal evidence.** Rises sit at n × hf/2e. But current is zero from V = 0 to the first rise, plateaus are flat in current, and the pattern persists with scaled height at 90 K (the stated Tc). At 1 mV Fig. 4b would give about 150 µA at 10 K; Fig. 5 gives near zero. Steps extend to 26 mV, far above 2Δ ≈ 2.6-3.5 mV from the paper's gaps.

**Literature.** The cited [76], [77] were not opened.

**Alternatives.** A simulated or idealised staircase, or instrumental quantization; not addressed.

**Standard practice.** Raw I-V, power dependence of step widths following Bessel functions (P-16).

**Strongest reading.** Features are plotted at the expected voltages.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4b, 5
- **Would settle it:** Raw I-V against THz power for each step index.
- **Summary:** The staircases have no supercurrent at zero voltage, persist at 90 K and conflict with the junction I-V curves.

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04
- Registry changes made in this phase: none
