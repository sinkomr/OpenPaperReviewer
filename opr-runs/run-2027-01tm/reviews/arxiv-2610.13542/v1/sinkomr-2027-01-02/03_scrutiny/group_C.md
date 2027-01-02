# Group C

### C-01: Transverse second harmonic, quadratic

**Claim (verbatim).** "Pronounced transverse second harmonic responses, Uxyy and Uyxx, are observed for both applied current directions, with the nonlinear signal exhibiting a clear quadratic dependence on the sourced current" (p. 4)

**Internal evidence.** Fig. 2e,f at 30 K: dense data following I² fits; U_xyy = 5.1 µV (59 mA), U_yxx = 1.41 µV (60 mA).

**Literature.** A quadratic 2ω voltage is the standard signature used in [C-001].

**Alternatives.** Joule-heating thermovoltage and contact rectification also scale as I²; this affects the interpretation (C-07, E-01), not the observation.

**Standard practice.** Frequency, phase and lead-reversal checks are not shown (P-16).

**Strongest reading.** A 2ω transverse voltage quadratic in current is measured on this slab at 30 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e,f
- **Summary:** Quadratic transverse 2ω voltages are shown directly.

### C-02: Any in-plane direction

**Claim (verbatim).** "it enables nonlinear transport in any in-plane direction." (p. 2)

**Internal evidence.** Only two orthogonal drive directions are measured, and one longitudinal channel (U_xxx) is barely above noise.

**Literature.** None.

**Alternatives.** A few local sources (contacts, hot spots) also give signals in two directions.

**Standard practice.** Angular dependence of the drive (P-8).

**Strongest reading.** Signals appear for the two drive directions tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2e,f
- **Would settle it:** Angular scan on a disc or multi-contact geometry.
- **Summary:** Two directions do not establish every direction.

### C-03: Rectified DC is quadratic

**Check.** Fig. 3: U_yyy, U_xyy and U_yxx DC voltages follow I² fits; U_xxx is null (see C-05). Scatter is about ±1 µV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Three DC channels grow quadratically with current.

### C-04: DC agrees with second harmonic

**Claim (verbatim).** "In agreement with the second-harmonic transport characteristics, the rectified DC signal scales quadratically with the applied AC current." (p. 5)

**Internal evidence.** For V = R2 I² with I = I0 sin ωt, V = (R2 I0²/2)(1 - cos 2ωt): the DC shift and the 2ω amplitude are equal. The Methods say amplitudes are reported for DC and harmonics. Values read at about 59 mA: yyy DC 13.9 µV vs 2ω 2.4 µV (ratio 5.8); xyy 12.7 vs 5.1 (2.5); yxx 6.3 vs 1.41 (4.5). An rms-versus-peak convention gives at most √2 and the same ratio in all channels. Only the functional form agrees, not the size. Under an rms convention the ratios would be about 4.1, 1.8 and 3.2, still unequal to one.

**Literature.** The same second-order relation, V2ω = ½R(2)I² sin(2ωt - π/2), is written in [C-001].

**Alternatives.** (The simulated ΔT gives only about 1-2 µV at 59 mA, see C-07, short of the 4-11 µV excess, so this needs contact heating beyond the model.) A DC thermovoltage from the time-averaged temperature gradient, with the 30 ms-period oscillating part damped by the slab and substrate heat capacity, would give DC larger than 2ω (hypothesis; see C-07). DC offsets that scale with I² in the instrument are a second possibility, checked only on an SMD circuit in an unavailable figure. Both would be falsified if DC and 2ω became equal at all frequencies.

**Standard practice.** DC and 2ω should be compared quantitatively (P-14).

**Strongest reply for the authors.** The sentence claims agreement in scaling only, and Fig. 3 shows that (C-03). That holds. The opening words "In agreement with the second-harmonic transport characteristics" go further only if read as agreement of the two responses, which their sizes and channel pattern (yyy/xyy about 0.5 at 2ω, 1.1 at DC) do not show.

**Strongest reading.** Both DC and 2ω voltages grow as I²; their magnitudes are inconsistent with a single second-order response.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2e,f and 3; Methods, Harmonic transport measurements; C-001
- **Would settle it:** DC and 2ω against drive frequency (about 1 Hz to 1 kHz), with current-lead reversal.
- **Summary:** Quadratic scaling agrees, but DC is 2.5 to 6 times the 2ω amplitude, where one second-order response requires equality.

### C-05: Longitudinal Uxxx rectification

**Claim (verbatim).** "we detect a strong longitudinal URDC_yyy signal and a slightly weaker URDC_xxx response" (p. 5)

**Internal evidence.** Fig. 3b: U_xxx DC scatters between about -1.5 and +1 µV around zero; its fit reaches about 0.3 µV at 56 mA. U_yyy reaches about 14 µV.

**Literature.** None.

**Alternatives.** None needed.

**Standard practice.** Fit coefficient with uncertainty (P-3).

**Strongest reading.** A strong U_yyy DC signal and no resolved U_xxx signal.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b
- **Would settle it:** Longer averaging on U_xxx and quoted fit coefficients.
- **Summary:** Uxxx is consistent with zero, not slightly weaker than a 14 µV Uyyy.

### C-06: Efficient AC-to-DC conversion

**Claim (verbatim).** "The technological potential of these macroscopic Bi2Se3 slabs is further demonstrated by their efficient AC-to-DC conversion capability" (p. 5)

**Internal evidence.** A DC voltage of up to about 14 µV appears at 59 mA, 16.67 Hz, 30 K. No efficiency is given. Estimate: R ≈ U_yy/I = 16 mΩ; input I0²R/2 = 27 µW; maximum DC power into a matched load V²/4R = 3 nW if the DC output had 16 mΩ source resistance; efficiency about 1e-4, falling in proportion to input power. The DC origin is unresolved (C-04).

**Literature.** None.

**Alternatives.** Thermoelectric DC (C-07).

**Standard practice.** A measured conversion efficiency with load, and a frequency range relevant to harvesting (P-8).

**Strongest reading.** A µV-level DC voltage quadratic in AC current is produced at low frequency and 30 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3, Fig. 2c
- **Would settle it:** Measured DC power into a load against input power and frequency.
- **Summary:** A DC voltage is shown; efficiency is not, and a simple estimate puts it near 1e-4 or below.

### C-07: Joule heating excluded

**Claim (verbatim).** "we exclude the Joule heating as a potential source of the nonlinear transport signal." (p. 8)

**Internal evidence.** The only evidence is a COMSOL temperature estimate: rise up to 0.3 K, difference 0.15 K across the surface at 75 mA, with assumed heat-transfer coefficients. No thermoelectric voltage is computed and no contact heating (silver paint) is measured.

**Literature.** Low-temperature Seebeck coefficients of Bi2Se3 give S/T from -0.4 µV/K² (n ~ 1e19 cm^-3) to -6.5 µV/K² (1e17) [C-006]; linear extrapolation to 30 K (assumption) gives about -12 to -200 µV/K. Which of these applies is limited by the slab's σ = 2.9e5 S/m (Fig. 2g): with µ ≤ 0.45 m²/Vs, as in [C-006], n is at least about 4e18 cm^-3, so S/T is about -0.4 to -0.8 µV/K² (interpolation, assumption) and S(30 K) about 12 to 25 µV/K. Times the simulated 0.15 K (75 mA) this is 2 to 4 µV, or about 1 to 2 µV at 59 mA: comparable to the 2ω signals (1.4 to 5.1 µV) and a tenth to a third of the DC signals (6 to 14 µV). Only a much lower-density slab, or a larger ΔT than simulated (contact heating is not modelled), would reach tens of µV. Contact Joule heating has produced apparent second-harmonic transport in bulk FeSe [C-007].

**Alternatives.** This claim is itself the dismissal of the main ordinary alternative. The estimate scales with the actual ΔT between voltage contacts (smaller than the surface maximum for symmetric positions) and with the unknown carrier density; at 59 mA ΔT is about (59/75)² = 0.6 of the quoted value. The authors' best reply is that a metallic crystal has a small thermopower; it is small, but not small against µV signals.

**Standard practice.** Frequency dependence, reversal of current leads, contact resistances, or a heater calibration (P-15, P-16).

**Strongest reading.** The simulated temperature rise is small; that does not make the thermovoltage negligible compared with µV signals.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods; C-006; C-007
- **Would settle it:** Measure 2ω and DC against frequency, and the thermovoltage per applied ΔT on the same contacts.
- **Summary:** The simulated gradient with Bi2Se3 thermopower can give about 1-4 µV, comparable to the second-harmonic signals.

### C-08: Setup linearity control

**Check.** A reference on SMD resistor and resistor-diode circuits is cited (Supplementary Fig. 13, not supplied). Whether the reference resistor was near the sample resistance of tens of mΩ is unknown (P-4, P-5).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9
- **Would settle it:** The reference data at matched resistance and current.
- **Summary:** The control is only in an unavailable figure.

### C-09: Replication across samples

**Claim (verbatim).** "Several samples subjected to different cleavage procedures were studied giving qualitatively similar results" (p. 4)

**Internal evidence.** Main text data come from one slab. The others are in Supplementary Figs. 12 and 14; Methods mention "another" sample. No number of samples or values are given.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Number of slabs, and responsivity for each with its cleavage history (P-12).

**Strongest reply for the authors.** Further samples are reported as similar (p. 4, Supplementary Figs. 12 and 14; p. 9, a sample with a different strain state). The gap is what the review could not see, plus the missing sample count.

**Strongest reading.** One slab is documented in the material available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 4, 9
- **Would settle it:** A table of all slabs with contact spacings, strain maps and responsivities.
- **Summary:** Only one slab is shown; the replication evidence was not supplied.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-03, C-07
- Registry changes made in this phase: none
