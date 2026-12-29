# Group A: Samples, setup and data

### A-01: amplifier calibration

**Claim (verbatim).** "From a linear fit to these data, we extract 𝐴 = 7.768 × 10" (p. 10, Fig. 2)

**Check.** Fig. 2 shows the linear dependence on T·R. A fit of the nine deposited calibration means with R = 100 Ω gives A = 8.0e8 and S_bg = 1.09e-11 V²/Hz [C-005]; the 3% and 8% differences can come from the measured R(T), which is not given. No uncertainty is quoted on A, which scales every noise value (P-18, P-19). The zero-bias subtraction removes S_bg from the excess noise.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-005
- **Summary:** Linear calibration is shown and reproduced to a few percent; no uncertainty on A.

### A-02: bias resistors

**Claim (verbatim).** "A heavily filtered National Instruments DAQ is used to supply a dc voltage across symmetrically arranged large resistors (each 220 kΩ)" (p. 8)

**Check.** The current axes reach 172 µA. With 2 × 220 kΩ this needs 76 V. The deposited code uses a total series resistance of 44.4 kΩ, the data files are named 44.4kohm, and the DAQ voltages run to 7.6-8 V, so 7.6 V / 44.4 kΩ = 171 µA [C-005]. The resistors are therefore 22.2 kΩ each. The current axes are consistent; the stated value is not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 5-9 current axes; C-005
- **Would settle it:** Correct the value in the text.
- **Summary:** The stated 220 kΩ cannot give 172 µA; code and file names give 22 kΩ per side.

### A-03: contact resistance small

**Claim (verbatim).** "This is further evidence that the contact resistances must be small compared to the total two-terminal resistance." (p. 13)

**Internal evidence.** Table 1 itself argues the other way. For the co-deposited pair 1-4 and 1-12 (same width), (54.99 − 28.24) Ω / (16.07 − 4.45) squares = 2.30 Ω per square and a length-independent remainder of 28.24 − 4.45 × 2.30 = 18.0 Ω. For 3-8 and 3-11: 38.97 / (32.00 − 9.72) = 1.75 Ω per square and 13.5 Ω. The long wire gives 635/298 = 2.13 Ω per square.

**Deposited data.** The rise of zero-bias resistance from 3 to 40 K is a measure of the amount of metal in series. The long wire gives 30.3 Ω / 298 squares = 0.102 Ω per square. The short wires then behave like 10.4, 23.6, 13.0 and 33.8 squares against geometric 4.4, 16.1, 9.7 and 32.0 (1-4, 1-12, 3-8, 3-11) [C-005]. So about 2-8 extra squares of metal-like resistance are in series.

**Limit of the estimate.** It assumes one sheet resistance per deposition. The 3-8/3-11 pair differs in width (79, 86 nm); with the long wire's 2.13 Ω per square their remainders would be 9.8 and 1.2 Ω. The 1-4/1-12 pair has equal widths: even if all of 1-12 is wire (3.42 Ω per square), 1-4 keeps at least 13 Ω unexplained.

**Alternatives.** A higher resistivity in one deposition (B-07) scales with length and cannot make an intercept. A wider-than-SEM or width-dependent resistivity would change the split, but not by the factor needed for 1-4 (62.9 Ω/µm against 22.8 Ω/µm for the added length). Pad-film spreading, thin lead sections or contact interfaces can; nothing in the paper separates them.

**Standard practice.** A four-probe or length-series measurement, and reservoir design (P-20); Henny et al. show that reservoirs change the measured Fano factor [C-003].

**Strongest reading.** The contact interfaces alone may be small, but a large part of the measured resistance of the shortest wires is not the imaged wire.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1; C-005
- **Would settle it:** A length series or four-probe structure from one deposition, giving series resistance and its location.
- **Summary:** Table 1 and R(T) imply at least 13 Ω, probably 18 Ω, of unexplained series resistance in the 28 Ω shortest wire.

### A-04: flat spectrum

**Claim (verbatim).** "Over this bandwidth, the measured voltage noise is frequency independent, as expected." (p. 13)

**Deposited data.** For the SiO2 long wire, the excess noise (7.6 V minus 0 V, median per band) in 80-130, 130-200 and 200-300 kHz is 4.94, 4.75, 4.30e-19 V²/Hz at 3.5 K and 1.21, 1.10, 1.00e-19 at 30 K [C-005]: a 13-17% fall across the band, the same shape at both temperatures. This is what an RC corner near 0.6 MHz would give; a 1/f source would fall by more than a factor of two. The 100 Ω calibration would not see it. Effect on long-wire values: of order 10% low. The paper also says RC filtering is irrelevant (p. 9); for the 635 Ω wire it is not quite.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** Show spectra and apply an RC correction.
- **Summary:** Roughly flat, but the 635 Ω wire rolls off by about 15% across 80-300 kHz.

### A-05: zero-bias temperature

**Claim (verbatim).** "Here 𝑇 is the zero-bias electronic temperature, which is expected to be 𝑇" (p. 12, below Eq. (7))

**Deposited data.** For the SiO2 long wire the zero-bias noise, (median S − S_bg)/A/4k_B R, gives 8.4 K at 3.5 K, 9.8 K at 5.1 K, 11.3 K at 7 K, 13.8 K at 10 K, 18.2 K at 15 K, 22.4 K at 20 K, 30.9 K at 30 K and 40.0 K at 40 K [C-005] (3-5 spectra per point). The 30-70 Ω wires 3-8 and 3-11 agree with the bath within about 2 K at 3-30 K, and wire 1-4 within about 2.5 K at 5-20 K. The same zero-bias level is what reproduces the plotted Fig. 8 points (4.6e-19 against 4.75e-19 at 3.5 K), so it is in the authors' data too.

**Alternatives.** Electrons hot at zero bias (external noise or leakage), a background that grows with resistance, such as preamplifier current noise [C-003] (but the excess falls to zero by 40 K), or an acquisition problem. At 3-10 K and maximum bias, resistance thermometry gives 18.5-19.5 K, closer to bath plus excess (17.0-18.6 K) than to the absolute noise temperature (about 22 K), which argues against real zero-bias heating, though R(T) is nearly flat there.

**Effect.** A constant additive background cancels in the excess noise. If the electrons really are at 8 K, the low-T Γ fits for this wire shift. The paper's conclusions rest on the high-bias, high-temperature limit (abstract; p. 19-20), where zero-bias noise reads 30.9 K at 30 K, so they stand with a caveat.

**Standard practice.** Show S_V(0) against 4k_B T R for every device (P-19).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; paper: p. 12
- **Would settle it:** Plot zero-bias noise against temperature for every wire, and explain or remove the excess.
- **Summary:** The SiO2 long wire reads 8.4 K at zero bias in a 3.5 K bath; unexplained, but high-temperature conclusions stand.

### A-06: film parameters

**Claim (verbatim).** "From this, we can infer for the 18 nm thick Au films 𝜌 = 3.83 μΩ-cm." (p. 12)

**Check.** 635 Ω × 100 nm × 18 nm / 29.8 µm = 3.84 µΩ cm. The Einstein relation then gives D = 0.0102 m²/s and ℓ = 14-22 nm, as stated. The value assumes the 1 nm Ti layer does not conduct.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** Recomputes from Table 1.

### A-07: flicker noise negligible

**Claim (verbatim).** "While some amount of flicker noise can be seen in Au nanostructures below a few Hz[35,36], this is negligible in the present experiments at the bandwidths employed here." (p. 10)

**Check.** The paper gives no test. The deposited spectra of the long wire do not fall as 1/f (A-04), and the temperature from the resistance rise agrees with the noise temperature at high bias (C-03) [C-005], which leaves little room for a flicker term there. The short wires were not tested by this review.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005
- **Summary:** Spectral shape and resistance thermometry argue against a large 1/f term in the long wire.

### A-08: data deposit

**Claim (verbatim).** "The data for this study are available via public archive." (p. 24)

**Check.** The record exists and holds code, calibration, dV/dI and many raw spectra [C-005]. It says it holds all raw data, but the archive for wire 1-12 has 22 raw spectra (the grid used for the other wires implies well over 1000) and 6 processed files, so Figs. 4(b) and 6 cannot be rebuilt for that wire. Wire 1-4 has 815 raw spectra and 75 processed files. The deposited notebooks carry one run's settings (amplitude window, 140-200 kHz sub-band, various offsets), so the processing per figure cannot be reconstructed. SiO2 wire data at 40 K are deposited but not plotted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-005
- **Would settle it:** Upload the missing wire 1-12 files and a script per figure with its settings.
- **Summary:** Data are largely deposited, but wire 1-12 is nearly empty and per-figure processing is not recorded.

### A-09: temperature range

**Claim (verbatim).** "with lengths ranging from sub-μm to 30 μm and temperatures from 3 K to 50 K" (abstract)

**Check.** No noise data above 40 K are plotted in Figs. 4-10; the SiO2 long wire stops at 30 K. The deposit holds 50 K spectra for several wires [C-005].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 4-9; C-005
- **Would settle it:** Show the 50 K data or state 40 K.
- **Summary:** Noise results are shown only to 40 K.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-05
- Registry changes made in this phase: none
