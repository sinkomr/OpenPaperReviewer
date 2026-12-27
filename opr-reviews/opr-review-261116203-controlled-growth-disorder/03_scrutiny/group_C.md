# Group C: Magnetoconductance oscillations

Re-read before this group: pp. 13–15, Fig. 5, Figs. S10, S11; Refs. 15 [C-006] (full text) and 16 [C-004] (abstract).

Two numbers recur below. The field range of Fig. 5 is ±1.796 T (3.59 T), so the FFT bin width is about 1/3.59 ≈ 0.28 T⁻¹; for device C (±2.176 T) it is about 0.23 T⁻¹. The background is obtained by "smoothing the data over a 0.4-T window" (0.5 T for device C); the smoothing method is not stated. If it is a moving average of width W, subtracting it is a high-pass filter with response 1 − sinc(πfW): it passes about 0.23 of the signal at 1 T⁻¹, 0.77 at 2 T⁻¹, 1.0 at exactly 1/W (2.5 T⁻¹), and up to about 1.22 near 1.43/W (≈ 3.6 T⁻¹). The reported dominant peaks lie at 1/W in both devices (2.5 T⁻¹ for W = 0.4 T; 2.0 T⁻¹ for W = 0.5 T).

### C-01: Quasi-periodic oscillations with an FFT peak at 2.5 T⁻¹

**Claim (verbatim).** "Quasi-periodic oscillations are observed. … The FFT of Δ𝐺 (Fig. 5c) shows a dominant peak near (0.4 𝑇)−1 = 2.5 T-1" (pp. 13–14)

**Internal evidence.** The raw trace (Fig. 5a, VBG = 33.5 V) shows oscillations of about 0.1 × 2e²/h on a ~2.55 × 2e²/h background, with several minima falling close to the 0.4-T grid lines; Fig. S10a shows the raw traces at the other gate voltages. The FFT of the background-subtracted trace (Fig. 5c) has its maximum at 2.5 T⁻¹ with a second maximum near 4 T⁻¹. Both statements describe what is shown.

**Literature.** Not needed for the observation.

**Alternatives.** Concern the interpretation (C-03).

**Standard practice.** Raw data are shown (P-10); the smoothing method is not stated (P-9); robustness to the window is not shown (P-11).

**Strongest reading.** As written, for the processed trace of device A.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a–c, Fig. S10a

### C-02: Interference area and radius

**Claim (verbatim).** "a field period of 0.4 T in Δ𝐵 corresponds to an Aharonov-Bohm interference area 𝐴 = 10340 nm2. … This area corresponds to a hexagonal cross-section with a radius of 63 nm. … this radius is close to the outer radius of InAs shell (65.2 nm) measured using TEM." (p. 14)

**Internal evidence.** Recomputed: h/e = 4.136 × 10⁻¹⁵ T m²; divided by 0.4 T gives 1.034 × 10⁻¹⁴ m² = 10 340 nm²; a regular hexagon of that area has circumradius √(10 340/2.598) = 63.1 nm. All agree. No uncertainty is given; one FFT bin (±0.28 T⁻¹) corresponds to periods 0.36–0.45 T and radii of about 59.5–66.5 nm, which still includes 65.2 nm and excludes the core radius (39.5 nm, period ≈ 1.0 T). The "radius" of device A is the circumradius in Table S1; how it was measured (TEM after transport, per SI p. 2) is not shown for device A.

**Literature.** Ref. 15 [C-006] uses the same hexagonal-area relation and finds loop radii within the shell.

**Alternatives.** None for the arithmetic.

**Standard practice.** Area with an uncertainty (P-3, P-33).

**Strongest reading.** As written; the period corresponds to a radius of about 63 ± 3.5 nm (one FFT bin).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 14, Fig. 4a, Table S1

### C-03: Aharonov-Bohm-like oscillations suggest a phase-coherent tubular shell

**Claim (verbatim).** "Magneto-conductance measurements reveal Aharonov-Bohm-like oscillations, suggesting a phase-coherent tubular InAs shell." (Abstract; p. 14; Summary)

**Internal evidence.** The dominant period matches the flux quantum through approximately the outer cross-section (C-02), the peak persists over 12 gate voltages (C-04), and a second device shows a period matching its own (smaller) cross-section within resolution (C-07). Against this: (1) the spectrum is broad and quasi-periodic, with about nine periods in the field range; (2) in both devices the dominant peak sits exactly at the inverse smoothing window, and if the smoothing is a moving average the subtraction suppresses frequencies below about 1/W and boosts those between 1/W and 2/W, so a broad spectrum would acquire an apparent maximum near 1/W; no analysis with another window or a polynomial background is shown (P-11); (3) with B perpendicular to the substrate (Fig. S10b–c, same window) oscillations of larger FFT amplitude appear at ~3.2 T⁻¹, so oscillations in this frequency band are not specific to axial flux; (4) in an axial field, aperiodic conductance fluctuations of a tubular conductor have a correlation field set by the same cross-section, so a characteristic scale near Φ0/A does not by itself separate AB from fluctuations; averaging FFT amplitudes over gate voltage (Fig. 5e) does not cancel fluctuations, since amplitudes are positive; (5) no temperature dependence or phase-rigidity analysis is shown. Raw traces are shown, and the oscillations are visible before processing.

**Literature.** Refs. 16 [C-004] and 15 [C-006] establish h/e AB oscillations from closed-loop states in GaAs/InAs core/shell wires; Ref. 15 shows regular h/e and h/2e peaks with higher harmonics and studies phase rigidity against gate voltage. AB-like oscillations are therefore expected in this geometry, and they occur in the 7%-mismatch GaAs/InAs system, so their presence here says nothing specific about reduced disorder. The surface-accumulation statement attributed to Ref. 16 was not found in its abstract.

**Alternatives.** Universal conductance fluctuations with a correlation field near Φ0/A: not excluded beyond gate averaging. Filter-shaped spectral peak: not excluded. Misalignment of the field (device C "nearly parallel"): would add a perpendicular component; not quantified (P-40).

**Standard practice.** A careful AB demonstration in core-shell wires shows the h/e and h/2e components distinguished, the period stable across gate voltage and temperature, phase behaviour against gate voltage, and robustness to the background method (P-33, as done in C-006). Here only the period-area match and gate-averaged spectra are given.

**Strongest reading.** In axial field, two x = 0.35 devices show quasi-periodic magnetoconductance oscillations whose dominant FFT component corresponds, within one FFT bin, to one flux quantum through roughly the outer cross-section of the wire; this is consistent with phase-coherent interference around a tubular shell but has not been separated from aperiodic fluctuations or from the effect of the background subtraction.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Fig. S10b–c, Fig. S11, p. 14 and Fig. 5 caption (0.4-T window), Fig. S11 caption (0.5-T window); C-004; C-006
- **Would settle it:** the FFT of the same data with several background windows or a low-order polynomial background, plus the temperature dependence of the 2.5 T⁻¹ component.

### C-04: Peak persists across gate voltage

**Check.** Fig. 5d–e: the 2.5 T⁻¹ peak appears in the mean FFT amplitude of 12 traces from 31.75 to 38 V, with a standard-deviation band narrower than the peak height. The tested range is narrow (6.25 V, in the conducting regime at ~2.5–3 × 2e²/h), and the same background window was used throughout; within that range the claim holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-05: Tentative h/2e peak near 4 T⁻¹

**Check.** The conditional arithmetic is correct: h/2e = 2.068 × 10⁻¹⁵ T m² at 0.25 T gives 8 270 nm², circumradius 56.4 nm, between the stated core (39.5 nm) and outer (65.2 nm) radii. The attribution is labelled tentative and the paper notes the 1.6 ratio. An h/e component at 4 T⁻¹ would need an area larger than the wire, so if periodic it can only be an h/2e-type term; with a moving-average background the filter response is largest near 3.6 T⁻¹, which would also emphasise this band. As a tentative, conditional estimate it stands.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-06: Perpendicular-field loops lie in planes containing the axis

**Claim (verbatim).** "The loop areas inferred from the oscillation periods differ from the cross-section area of device A, indicating that the relevant interference loops likely lie in planes containing the nanowire axis rather than in the cross-sectional plane." (p. 15)

**Internal evidence.** Fig. S10c shows a dominant peak near 3.2 T⁻¹ (period ≈ 0.31 T, area ≈ 13 200 nm²) for perpendicular field, different from 2.5 T⁻¹. No area or loop geometry is computed in the text, and only one gate voltage is shown, so gate-averaged behaviour is unknown.

**Literature.** No source is cited for this statement.

**Alternatives.** Aperiodic conductance fluctuations, which give a characteristic field scale in any orientation, would produce the same observation; not excluded.

**Standard practice.** Gate-averaged spectra and angle dependence (P-33).

**Strongest reading.** In perpendicular field the dominant FFT frequency differs from the axial one; where the loops lie is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S10b–c, p. 15
- **Would settle it:** gate-averaged perpendicular-field spectra and the dependence of the dominant frequency on field angle.

### C-07: Oscillations in device C

**Claim (verbatim).** "Aharonov-Bohm-like oscillations are also observed in another x = 0.35 device (device C), as shown in Fig. S11." (p. 15)

**Internal evidence.** Fig. S11 shows oscillations over ±2.176 T with a dominant FFT peak at 2 T⁻¹ (period 0.5 T) and a gate-averaged peak near 2 T⁻¹ over ten gate voltages (25–40 V). For device C's radius of 59.5 nm (Table S1), one flux quantum through a hexagon of that circumradius gives 2.22 T⁻¹, within one bin (0.23 T⁻¹) of the peak. The background window is 0.5 T, again equal to the reported period, and the field is "nearly parallel" with no angle given.

**Literature.** As for C-03.

**Alternatives.** As for C-03.

**Standard practice.** As for C-03; the replication is useful but shares the processing.

**Strongest reading.** Device C shows quasi-periodic oscillations with a dominant period consistent with flux through its cross-section, processed in the same way as device A.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S11, Table S1
- **Would settle it:** the same spectra computed with a background window different from the reported period.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
