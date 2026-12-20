# Group A: Device and SAW measurement

Values read from figures carry the reading uncertainties given in `00_extraction.md`. Velocity used for checks: 3912 m/s, the Rayleigh-wave velocity that the paper's reference [12] measured on 127.86° Y-X LiNbO3 [C-003].

### A-01: Substrate choice

**Check.** The cut is a standard one for Rayleigh-wave delay lines; the paper's reference [12] uses the same cut ("127.86° Y-X cut LiNbO3") for a delay line driven up to the 13th harmonic [C-003]. The coupling and attenuation figures behind "high" and "low" are not given in the paper and were not checked against a source here, which is why the confidence is not High.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A standard substrate for Rayleigh-wave delay lines, used in the same way in the paper's reference [12].

### A-02: Benefit of deposition at 600 K

**Claim (verbatim).** "These improvements result in narrower ferromagnetic resonance linewidths and more reproducible magnetization dynamics, which are essential for obtaining efficient magnetoelastic coupling during the SAW-driven experiments." (p. 3)

**Internal evidence.** Asserted. The paper shows no structural characterization (diffraction, roughness, grain size), no film grown at another temperature, and no linewidth value for any film. One FMR spectrum is shown (Fig. 2(a)); read from it, the full width at half depth is 120 ± 15 Oe at 3.52 GHz.

**Literature.** None cited for it.

**Alternatives.** Not applicable: there is no observation to explain, only a stated expectation.

**Standard practice.** A statement that a growth condition narrows the line is normally backed by a comparison of linewidths between films (P-3, P-12). The claim needs that comparison; the rest of the paper does not depend on it.

**Strongest reading.** The film was deposited at 600 K with the intention of improving it. Whether it did is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3, no comparison film and no structural data; Fig. 2(a)
- **Would settle it:** FMR linewidths, with uncertainties, of films deposited at room temperature and at 600 K, with a structural measurement of each.
- **Summary:** No comparison film, structural data or linewidth value is given, so the stated improvement is an expectation, not a result.

### A-03: Acoustic wavelength of 16 μm

**Claim (verbatim).** "The complete IDT periodicity defines the acoustic wavelength according to the electrode pitch, resulting in an effective surface acoustic wavelength of λSAW = 16 μm, determined by λ SAW = 2(w+g)." (p. 3)

**Internal evidence.** The arithmetic is right: 2 × (4 μm + 4 μm) = 16 μm. The spectrum does not agree with it. Fig. 1(b) has its fundamental at 0.320 ± 0.015 GHz and harmonics at n × 0.320 GHz (11th at 3.526 GHz, the "3.52 GHz" used throughout). A wave with λ = 16 μm and f = 0.320 GHz travels at v = f λ = 0.320 × 10⁹ Hz × 16 × 10⁻⁶ m = 5120 ± 240 m/s.

**Literature.** On the same cut, the paper's reference [12] reports 3 μm fingers and spaces, λ = 12 μm, f0 = 325 MHz and 3912 m/s, "typical for the velocity of a Rayleigh SAW" [C-003]. With 3912 m/s, λ = 16 μm gives f0 = 3912 m/s ÷ 16 μm = 244.5 MHz and an 11th harmonic at 2.69 GHz, not 3.52 GHz; 0.320 GHz corresponds to λ = 12.2 μm. The mismatch is 31%; the reading uncertainty is 5%.

**Alternatives.** The fingers are 3 μm, not 4 μm (Fig. 1(a) has no scale bar); the peaks belong to a faster mode (the paper names only a Rayleigh wave); or the spectrum belongs to another device (the paper does not say which device Fig. 1(b) shows). Nothing in the paper decides.

**Standard practice.** Period, velocity and fundamental stated consistently, f0 = v/λ (P-15, P-16, P-22).

**Strongest reading.** The spectrum shown has a fundamental at 0.320 GHz, which matches a 12 μm period on this cut, not 16 μm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 and Fig. 1(b); C-003
- **Would settle it:** A micrograph of the IDT with a scale bar, and the measured acoustic delay across the line, from which the velocity follows.
- **Summary:** The fundamental in Fig. 1(b), 0.320 GHz, needs 5120 m/s at λ = 16 μm; the Rayleigh velocity on this cut is about 3900 m/s, which gives 0.245 GHz.

### A-04: Delay-line length and film position

**Claim (verbatim).** "The delay line length was 4.2 mm, with the Co film positioned at its center and separated from the nearest IDTs by approximately 1 mm" (p. 3)

**Internal evidence.** The same paragraph gives the film as 4 × 4 mm². A 4 mm film with about 1 mm on each side needs about 6 mm between the IDTs, not 4.2 mm. A 4 mm film centred in 4.2 mm leaves (4.2 − 4.0) ÷ 2 = 0.1 mm on each side. Fig. 1(a) labels the region between the IDTs "4.2 mm", and in the micrograph the film fills nearly all of it, which fits 0.1 mm and not 1 mm.

**Literature.** Not needed.

**Alternatives.** One of the three lengths is misstated; the figure suggests it is the 1 mm separation.

**Standard practice.** One consistent set of device dimensions (P-15).

**Strongest reading.** The line is 4.2 mm long and the film nearly fills it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 (film 4 × 4 mm², line 4.2 mm, separation about 1 mm); Fig. 1(a)
- **Would settle it:** A dimensioned drawing or a micrograph with a scale bar.
- **Summary:** A 4 mm film cannot sit 1 mm from each IDT in a 4.2 mm line; the three stated lengths do not fit together.

### A-05: Time gate at 145 ns

**Claim (verbatim).** "A temporal gate centered at 145 ns with a width of 45 ns was employed to suppress unwanted electromagnetic crosstalk and isolate the acoustic signal propagating through the delay line." (p. 3)

**Internal evidence.** Asserted; no time-domain trace is shown. The gate runs from 122.5 to 167.5 ns. The acoustic signal must cross the 4.2 mm delay line first. With the velocity implied by the paper's own numbers (A-03: 5120 m/s) the transit takes 4.2 × 10⁻³ m ÷ 5120 m/s = 820 ns; in 167.5 ns such a wave covers 0.86 mm.

**Literature.** With the Rayleigh velocity measured on this cut, 3912 m/s [C-003], the transit takes 4.2 × 10⁻³ m ÷ 3912 m/s = 1074 ns, and the gate spans paths of 0.48 to 0.66 mm. The paper's reference [12] reports the same gate, "centered at 145 ns and spanning over 45 ns", for a 438 μm delay line [C-003], where 438 × 10⁻⁶ m ÷ 3912 m/s = 112 ns. In a millimetre-scale line the cited work finds the acoustic pulse near a microsecond: "At tSAW = 0.7 µs a Gaussian pulse of smaller magnitude is recorded" [C-004]. The gate's purpose is as the paper says [C-001].

**Alternatives.** The gate values are misstated (then the gate used is unknown), or the line is about 0.6 mm long (which conflicts with the 4 mm film and the "4.2 mm" label). Either way the stated gate closes 650 to 900 ns before the first acoustic arrival in the stated device.

**Standard practice.** The gate sits on the first acoustic transit, t = L/v, and the time-domain response is shown (P-8, P-10, P-23). The exclusion of crosstalk (C-07) needs this.

**Strongest reading.** Some gate was applied; the one described cannot isolate the acoustic signal of the device described.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3 (gate 145 ns ± 22.5 ns; line 4.2 mm; λ = 16 μm) and Fig. 1(b) (f0 = 0.320 GHz); C-003
- **Would settle it:** The time-domain response of S21 for both devices with the gate marked, and the ungated spectra.
- **Summary:** A 4.2 mm line has an acoustic transit of 0.8 to 1.1 μs; a gate at 122 to 168 ns closes before the acoustic signal arrives, so it cannot isolate it.

### A-06: Odd harmonics in the spectrum

**Claim (verbatim).** "The spectrum exhibits well-defined odd-order acoustic harmonics corresponding to the resonant modes supported by the IDTs." (p. 3; Fig. 1(b))

**Internal evidence.** Fig. 1(b) shows six clear peaks at 0.317, 0.958, 1.598, 2.245, 2.885 and 3.526 GHz (± 0.015 GHz), which are the odd multiples 1 to 11 of 0.320 GHz, with heights falling from about 16 dB to about 8 dB. That part is shown. Three things limit it. The frequencies are not those of the IDT as described (A-03). The vertical scale runs from 0 to 24 dB with the baseline at 0 dB and peaks up to +16 dB; a passive delay line cannot transmit more than it receives, so the plotted quantity is not the raw S21, and the normalization is not stated. The paper does not say which device or field the spectrum belongs to.

**Literature.** Odd-harmonic pass bands of this kind are standard for such transducers [C-001], [C-003].

**Alternatives.** None needed for the observation itself.

**Standard practice.** A stated reference level for S21 and the device it was measured on (P-5, P-14, P-17). These call for a clarification, not a change of conclusion.

**Strongest reading.** A spectrum with pass bands at odd multiples of 0.320 GHz is shown, on a normalized scale.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(b); p. 3
- **Would settle it:** The raw S21 in dB with its reference, the device and field it was taken at, and the measured IDT period.
- **Summary:** Peaks at odd multiples of 0.320 GHz are shown, but on an unexplained positive-dB scale and at frequencies the stated 16 μm period does not give.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04, A-05
- Registry changes made in this phase: none
