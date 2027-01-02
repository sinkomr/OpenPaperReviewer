# Group B: Gap modulation from PtIr-tip spectroscopy

### B-01: Both gaps modulate with the moiré

**Claim (verbatim).** "which spatially modulates the two superconducting gaps of the 1 QL Sb2Te3/6 UC FeTe bilayer." (Abstract; Fig. 2)

**Internal evidence.** Checked in the deposited data [C-013]. Both gap maps have peaks at the two moiré wavevectors with cosine amplitudes 0.026-0.031 meV against a median background near 0.002 meV. Along the Fig. 2c linecut the raw outer-peak position (half the peak separation) oscillates by about 0.024 meV and correlates with the fitted Δ2 (r = 0.90), so the Δ2 shift does not depend on the fit model. Amplitudes are about 1% of the gaps and vary by about a factor of four between map quadrants. No fit uncertainties are given.

**Literature.** Gap modulation at a moiré period in the related FeTe/Bi2Te3 system is reported by a later study [C-011].

**Alternatives.** Setpoint and topographic effects change peak heights and background more than peak energy. Cross-talk in a two-gap fit could move Δ1 with peak weight; nothing excludes that for Δ1. The Nb-tip linecut does not show the Δ2 shift (C-03).

**Standard practice.** Uncertainties on Δ and a second bias setpoint would be normal (P-2, P-5).

**Strongest reading.** The claim as written for the PtIr data: a modulation of order 1% of each gap.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b-n; C-013
- **Summary:** Fitted gaps and raw coherence-peak positions from the PtIr tip both oscillate at the moiré wavevectors.

### B-02: Minima at Te sites, two maxima

**Claim (verbatim).** "Both Δ1 and Δ2 show a local minimum at Te atom sites (Fig. 2e), while exhibiting two local maxima" (p. 5)

**Internal evidence.** In the Fig. 2e data, Δ1 is 2.41-2.44 meV at the five marked height maxima and Δ2 dips at each. Δ2 has broad, split tops. Δ1 mostly shows one sharp maximum per period with point-to-point scatter of ~0.1 meV, comparable to the modulation.

**Literature.** None needed.

**Alternatives.** Single-pixel fit noise can produce apparent double maxima.

**Standard practice.** Period-averaged profiles with error bars (P-2).

**Strongest reading.** Both gaps are lowest near the height maxima; Δ2 shows a broad, possibly double, maximum between them.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e; C-013
- **Would settle it:** A period-folded average of Δ1 and Δ2 with standard errors.
- **Summary:** Minima at height maxima hold; a consistent two-maximum structure is visible for Δ2 but not for Δ1.

### B-03: Major-diagonal modulation

**Claim (verbatim).** "The spectral linecut along the major diagonal direction (red arrow, Fig. 2a) also exhibits clear modulation of Δ1,2" (p. 5; Extended Data Fig. 2c-g)

**Internal evidence.** Both gaps vary strongly (Δ1 2.32-2.88, Δ2 3.22-3.82 meV). After removing a cubic background, Δ1 is best described by a 5.0 nm period (4.7 nm gives amplitude ~0.05 meV). Δ2's best single period is 8-9 nm. No short-period signal appears.

**Literature.** None needed.

**Alternatives.** Inhomogeneity unrelated to the moiré produces the larger, slow variation.

**Standard practice.** A Fourier transform of these traces (P-7).

**Strongest reading.** The gaps vary along the major diagonal; Δ1 has a component near the moiré long period.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Extended Data Fig. 2f,g; C-013
- **Would settle it:** Longer or repeated linecuts with their Fourier transforms.
- **Summary:** Δ1 has a component near the 4.7 nm period on a large drift; Δ2 variation does not follow that period.

### B-04: Mean gap values

**Check.** Deposited maps average 2.58 and 3.61 meV with standard deviations of 0.16 and 0.15 meV [C-013].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2j; C-013
- **Summary:** Reproduced from the deposited histograms and maps.

### B-05: Gap-map peaks at moiré vectors

**Claim (verbatim).** "The FT images of Δ1,2 maps show 4 CPDM peaks at ±Q1 and ±Q2 (Fig. 2k,l), which coincide with the moiré superlattice wavevectors Qmoiré." (p. 5-6)

**Internal evidence.** FFT of the deposited Δ maps and of the simultaneous topograph (Extended Data Fig. 4a) gives the same two wavevectors.

**Literature.** None needed.

**Alternatives.** Topographic cross-talk through the setpoint also sits at these vectors; the raw peak-position shift (B-01) argues it is not the whole signal.

**Standard practice.** Met (P-4, P-7).

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2k,l; Extended Data Fig. 4; C-013
- **Summary:** Reproduced: both maps peak at the topographic moiré wavevectors, far above background.

### B-06: Te lattice negligible

**Claim (verbatim).** "Therefore, the Te lattice of Sb2Te3 has a negligible contribution to the Δ1,2 modulation." (p. 6)

**Internal evidence.** The two moiré vectors sum exactly to one Bragg vector, so a second harmonic and a lattice signal fall on the same pixel and cannot be separated by position. In the deposited maps [C-013] that pixel has amplitude 0.021 meV (Δ1) and 0.040 meV (Δ2), against 0.026-0.031 meV for each moiré vector and 0.006-0.011 meV at the other two Bragg pairs. Its phase relative to the topograph is about 1.9π (Δ1) and 0.0π (Δ2): in step with the lattice, whereas the moiré components are shifted by 1.1-1.4π.

The authors could reply that a lattice signal should appear at all three Bragg pairs. The deposited topograph itself is strongest at this same vector (2.7 and 10 times the other two pairs), so equal pairs cannot be assumed.

**Literature.** None needed; this is arithmetic on the deposited maps.

**Alternatives.** (i) An anisotropic lattice-periodic modulation along the Bragg direction locked to the moiré; (ii) setpoint or topographic coupling at that vector; (iii) a strongly non-sinusoidal moiré waveform. The weakness of the other four Bragg peaks does not choose among them. For Δ2, a harmonic larger than either fundamental would be unusual.

**Standard practice.** Harmonic content should be established independently of the lattice, for example by phase relations or a setpoint series (P-7, P-5).

**Effect.** The moiré peaks at ±Q1 and ±Q2 (Fig. 2k,l) lie off the Bragg vectors, so B-01 and B-05 stand whatever the Q1+Q2 component is. Only the reading of the 2q peak as a harmonic is affected.

**Strongest reading.** Two of the three Bragg pairs contribute little; the third coincides with Q1+Q2 and its origin is undetermined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f,k,l; C-013
- **Would settle it:** A setpoint-dependent map, or a sample/twist where Q1+Q2 does not coincide with a Bragg vector.
- **Summary:** The Bragg-vector component is as large as or larger than the moiré ones and differs in phase; calling it a harmonic is not shown.

### B-07: 1D phase near π

**Claim (verbatim).** "we quantify a phase shift close to π between the Δ1,2 map and the moiré superlattice (Fig. 2g)." (p. 5; Fig. 2g)

**Internal evidence.** Histograms centre at 1.00π and 1.03π. A refit of the Fig. 2e data with a single period (0.763 nm) and polynomial background gives 1.08π (Δ1) and 1.29π (Δ2); the height and gap waveforms are asymmetric, so the value depends on method. The spread in Fig. 2g is the lock-in window, not an uncertainty.

**Literature.** None needed.

**Alternatives.** Linecut registry error; excluded by simultaneous height.

**Standard practice.** Phase uncertainty not given (P-2).

**Strongest reading.** The gaps are roughly in antiphase with the height along this cut.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e,g; C-013
- **Summary:** Gap minima visibly sit at height maxima; a first-harmonic refit gives about 1.1π for Δ1 and 1.3π for Δ2.

### B-08: 2D phase near π

**Claim (verbatim).** "A phase shift close to π between the gap modulations and the moiré superlattice is observed (Fig. 2o-p)" (p. 6)

**Internal evidence.** Means from the deposited histograms: Q1: Δ1 1.37π, Δ2 1.23π; Q2: Δ1 1.20π, Δ2 1.15π. An independent FFT phase from the maps and topograph gives 1.39, 1.30, 1.16, 1.11π.

**Literature.** None needed.

**Alternatives.** Drift or registry offsets would shift Δ1 and Δ2 equally, so they do not explain the Δ1-Δ2 difference.

**Standard practice.** State the values and uncertainties (P-2, P-8).

**Strongest reading.** Gap and lattice modulations are shifted by 1.1-1.4π.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2o,p; C-013
- **Would settle it:** Quoting the fitted phases with uncertainties from repeated fields of view.
- **Summary:** The plotted means are 1.15π to 1.37π, up to 66° from π, and differ between the two gaps.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-07
- Registry changes made in this phase: none
