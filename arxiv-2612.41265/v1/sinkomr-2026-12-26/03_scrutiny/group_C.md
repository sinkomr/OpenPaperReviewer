# Group C: Coherent oscillation

### C-01: Long-lived oscillation at 0.61 THz

**Claim (verbatim).** "we observe strong, long-lived coherent oscillations at ∼ 0.61 THz" (Abstract; p. 9, Fig. 3a)

**Internal evidence.** Fig. 3a shows about ten periods in raw data at 1.96 eV, well above the point scatter; the FT has one peak; Fig. 3c,d shows the same frequency across the spectrum. The 1.64 ps period agrees with 0.61 THz.

**Literature.** [46] reports large coherent interlayer oscillations in MoSe2/WS2 (abstract) [C-006].

**Alternatives.** Setup artefacts would not follow the sample's resonances; a substrate or hBN acoustic mode would still be a sample oscillation and bears on C-07, not on this.

**Standard practice.** Raw trace shown (P-9). One device, one fluence (P-19).

**Strongest reading.** A coherent, damped 0.61 THz modulation of the hybridised B-exciton reflectivity in the 1.8° device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a,c,d
- **Summary:** Visible in the raw trace and across the spectrum.

### C-02: No oscillation at 12°

**Check.** Fig. 2b and 2f show none; 2f is sampled at about 0.5 ps to 12.5 ps, enough to resolve a large 1.64 ps oscillation. No upper limit on the amplitude is given and Fig. S3 was not available (P-6). The sentence reports a non-observation and stands as that.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,f
- **Summary:** None visible; no quantitative upper limit is given.

### C-03: Modulation up to about 25 %

**Claim (verbatim).** "modulating the hybridized interlayer exciton signal by up to ∼ 25%" (Abstract)

**Internal evidence.** In Fig. 3a the first-cycle peak-to-peak of the fitted oscillation is about 0.40 % against a signal of about 1.6 % at 1.6 ps (25 %); near 4.8 ps the data reach about 0.39 % peak-to-peak on about 0.9 % (about 40 %).

**Literature.** [46] quotes oscillations approaching 25 % of the peak signal in MoSe2/WS2 (abstract) [C-006].

**Alternatives.** The ratio depends on the reference chosen; see C-04.

**Standard practice.** A definition of the denominator (P-16).

**Strongest reading.** Relative to the signal at the same delay the modulation is at least a quarter.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** Holds relative to the signal at the same delay.

### C-04: 25 % of the maximum incoherent signal

**Claim (verbatim).** "which corresponds to a strong peak-to-peak modulation of ∼ 25% of the maximum incoherent signal" (Results, p. 9)

**Internal evidence.** Fig. 3a: incoherent maximum about 2.2 % (±0.1). Fitted initial amplitude about 0.22 % (±0.01), so peak-to-peak about 0.42–0.44 % at most: 19–20 % of the maximum. The text's own "≈ 10−3" amplitude would give 9 %.

**Literature.** Not a literature question.

**Alternatives.** 25 % is obtained only if the denominator is the signal at a later delay (C-03).

**Standard practice.** Recomputation from the plotted values (P-16).

**Strongest reading.** About 19 % of the maximum signal.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Would settle it:** Quote the ratio with its denominator.
- **Summary:** The plotted trace gives about 19 % of the maximum, not 25 %. Not headline: the abstract's wording (C-03) does not say "maximum".

### C-05: Frequency and damping time

**Check.** The fit in Fig. 3a gives these; the period and FT agree on the frequency. Uncertainties are presumably fit errors. Residuals between 4.8 and 8.3 ps exceed the fitted envelope, so τ may carry more uncertainty than ±0.9 ps (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fit values consistent with the trace.

### C-06: Agreement with earlier LBM observations

**Claim (verbatim).** "consistent with previous observations of the LBM in MoSe2 -WSe2 HS [34] and WSe2 homobilayers" (Results, p. 10)

**Internal evidence.** 0.61 THz = 20.3 cm^−1.

**Literature.** [34], full text: MoSe2/WSe2 breathing mode at 0.8 ± 0.03 THz [C-005], 30 % higher. Raman: bilayer MoSe2 30.5 cm^−1 and bilayer WSe2 29.5 cm^−1 (0.88 THz), heterobilayers 30–35 cm^−1 [C-007]. [30] was read as abstract only; it says the breathing mode of multilayer WSe2 depends on layer number and states no value [C-003]. In a nearest-layer chain model the lowest breathing frequency scales as sin(π/2N), so 29.5 cm^−1 for two layers gives 20.9 cm^−1 for three: 20 cm^−1 resembles a trilayer, not the WSe2 homobilayer.

**Alternatives.** Differences of mass between these materials are too small to explain the gap: with the out-of-plane force constant of about 8.6×10^19 N/m^3 [C-008], a MoSe2/WS2 pair (areal reduced mass 2.3×10^−6 kg/m^2) gives ω = (K/μ)^0.5 = 6.1×10^12 rad/s, 0.97 THz.

**Standard practice.** A frequency comparison states the values compared (P-22).

**Strongest reading.** The frequency lies in the general range of low-frequency interlayer modes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-005; C-007; paper: p. 10
- **Would settle it:** Low-frequency Raman on the device, compared with monolayers and with bilayer references.
- **Summary:** The cited MoSe2/WSe2 value is 0.8 THz and bilayer Raman values are near 30 cm^−1, against 20 cm^−1 here.

### C-07: Identification as the layer breathing mode

**Claim (verbatim).** "which we identify as the layer breathing mode (LBM)" (Abstract)

**Internal evidence.** The main text offers the frequency, a single FT peak, comparison with other systems (C-06) and Raman data in the supplement. The frequency is the point against it: see C-06.

**Literature.** Breathing modes of comparable bilayers lie near 30 cm^−1 [C-007] and 0.8 THz [C-005]. [46] studies the same material pair; its abstract states no frequency [C-006].

**Alternatives.** A mode of a thicker stack (for example a region with an extra layer), a mode in which the bilayer moves against the encapsulating hBN, or a heterobilayer LBM softened by weak interfacial contact or strong photo-excitation. Nothing in the main text separates these. Encapsulation was not used in the MoSe2/WSe2 comparison, which used suspended bilayers.

**Standard practice.** A mode assignment is confirmed by Raman or by thickness or device dependence (P-12, P-22).

**Strongest reading.** A coherent low-frequency out-of-plane acoustic-type mode that couples to the hybridised excitons; an interlayer breathing mode is a reasonable candidate.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-005; C-007; paper: p. 11
- **Would settle it:** The supplementary Raman spectra, with monolayer and hBN reference spots, and a second device.
- **Summary:** The confirming Raman data are not available, and the frequency is well below the expected bilayer breathing mode without explanation.

### C-08: Raman confirmation

**Check.** The only evidence is in the Supplementary Information, which was not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 11
- **Would settle it:** The Raman spectra.
- **Summary:** Raman data not available, and the mode identity leans on them.

### C-09: Intralayer modes at 50 cm^-1 or more

**Check.** [30] was available as abstract only; it mentions the A1g and LA(M) phonons and an interlayer breathing mode, and states no such lower bound [C-003]. The publisher copy was not reachable and no open copy was found.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** The full text of [30].
- **Summary:** The cited value could not be checked.

### C-10: Distinct from moiré phonons

**Check.** The argument takes twist-independence from other material pairs; this work has one twist angle that shows the mode, so it was not tested here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11
- **Would settle it:** Twist dependence of the frequency in this system.
- **Summary:** Rests on other systems; no twist series here.

### C-11: Oscillation in the A-exciton region

**Check.** Only Fig. S5 supports it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 11
- **Would settle it:** Fig. S5.
- **Summary:** Supplementary figure not available.

### C-12: Cosine phase and displacive excitation

**Check.** Fig. 3a: the oscillation has an extremum at t = 0, with t = 0 set at the half-rise. No phase uncertainty or time-zero uncertainty is given; a 0.1 ps error is 22° at 0.61 THz. "Consistent with" is as far as this goes, and it is worded so.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Near-zero phase is visible; worded as consistency.

## Group C summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 4 Cannot Evaluate
- Claims that other groups depend on: C-07, C-12
- Registry changes made in this phase: none
