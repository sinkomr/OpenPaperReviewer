# Phase 3: Group B

### B-01: Film dielectric peak

**Claim (verbatim).** "peak is significantly higher in the thin film compared to the bulk" (Sec. 2.3, p. 11, Fig. 2a)

**Internal evidence.** Film ≈2100 at the maximum, target ≈1370. No electrode geometry, frequency or field is given.

**Literature.** None opened.

**Alternatives.** Parasitic capacitance, leakage or interface polarization.

**Standard practice.** Measurement frequency and loss tangent (P-4).

**Strongest reading.** The plotted film data exceed the plotted target data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Would settle it:** ε and tan δ at stated frequencies with electrode geometry.
- **Summary:** Fig. 2a shows a higher film than target ε with a broad maximum near 38 K, but how ε was measured is not described.

### B-02: STO substrate permittivity

**Claim (verbatim).** "The STO substrate exhibits a relatively flat, low-dielectric response across the measured temperature range" (Sec. 2.3, p. 12, Fig. 2a)

**Internal evidence.** Fig. 2a shows STO at about 50-100, flat.

**Literature.** Müller and Burkard report a "very high dielectric constant" for SrTiO3 below 4 K from quantum stabilization [C-003]; the paper itself calls STO a quantum paraelectric (p. 3, citing [19-21]) and lists that work as [22], cited for a different point. Only the abstract was read.

**Alternatives.** A measurement dominated by a series or stray capacitance would give a flat low value, and would also question the film values.

**Standard practice.** A known substrate is a calibration check (P-4).

**Strongest reading.** The plotted substrate curve cannot serve as a reference.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-003
- **Would settle it:** Re-measure STO with the same fixture and state the method.
- **Summary:** SrTiO3 is a quantum paraelectric with a very high low-temperature dielectric constant; a flat value near 100 from 0 to 90 K is inconsistent with that.

### B-03: THz permittivity resonance

**Claim (verbatim).** "The dielectric constant demonstrates a clear peak around 1.5 THz, which diminishes as the frequency increases towards 2.5 THz" (Sec. 2.3, p. 12, Fig. 2b)

**Internal evidence.** Fig. 2b plots one curve against "THz (freqyency)" with temperature on the left axis and ε on the right; the text says several temperatures are shown. ε ≈ 0 from 2.0 to 2.5 THz, below the vacuum value of 1.

**Literature.** None cited.

**Alternatives.** An artefact of spectral coverage of the source or filters.

**Standard practice.** THz-TDS extraction with loss and reference (P-4).

**Strongest reading.** A curve peaking at 1.5 THz is drawn.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** Complex ε(ω) at each temperature with the extraction procedure and raw waveforms.
- **Summary:** The single curve has no stated temperature, a second inverted temperature axis, no measurement method, and ε near zero above 2 THz.

### B-04: Zero-field polarization values

**Claim (verbatim).** "At 30 K, the polarization was 33.43 µC/cm², slightly decreasing to 29.76 µC/cm² at 50 K" (Sec. 2.3, p. 14, Fig. 3a)

**Internal evidence.** Extreme polarization read from Fig. 3a (±1.5 µC/cm²): 10 K 34, 30 K 29, 50 K 14. Remanent values are smaller still. The field axis is in V/mm (±5), the caption says 4.5 kV/mm and the text 0-6 V/mm.

**Literature.** None.

**Alternatives.** The quoted numbers could come from other loops not shown.

**Standard practice.** Stated definition (remanent or maximum) and field units (P-7).

**Strongest reading.** Polarization falls with temperature in the plotted loops.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Would settle it:** Loop data files with field calibration.
- **Summary:** The loops in Fig. 3a reach about 29 µC/cm² at 30 K and 14 µC/cm² at 50 K, not 33.43 and 29.76; 33-34 is the 10 K loop.

### B-05: THz-enhanced polarization

**Claim (verbatim).** "At 1.5 THz, close to the Josephson plasma resonance, the BNT polarization increased from 33.4 to 46.4 μC/cm² at 30 K" (Abstract; Sec. 2.3, p. 14, Fig. 3b)

**Internal evidence.** Fig. 3b reaches 46.4 at 1.5 THz, 30 K. The baseline 33.4 is not the 30 K loop (≈29, B-04). Away from the peaks Fig. 3b lies far below the zero-field value (≈10 at 0.5 THz), which the text does not explain. The THz field strength, pulse timing and readout are not described.

**Literature.** None.

**Alternatives.** Heating, rectification or photocurrent in the measurement circuit; different quantity (dynamic against remanent).

**Standard practice.** A time-resolved probe (for example second-harmonic generation) with field calibration (P-4, P-5).

**Strongest reading.** A curve labelled polarization peaks at 1.5 THz.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-04
- **Basis:** paper: Fig. 3a, Fig. 3b
- **Would settle it:** A described, calibrated measurement with THz off and on for the same capacitor.
- **Summary:** The claimed increase compares a THz-on value with a baseline the loops do not show, and no method for measuring polarization under THz is given.

## Group B summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05
- Registry changes made in this phase: none
