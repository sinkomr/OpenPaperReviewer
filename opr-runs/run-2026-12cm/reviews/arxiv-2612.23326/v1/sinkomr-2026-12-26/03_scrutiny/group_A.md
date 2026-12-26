# Group A: Sample and pump parameters

### A-01: Néel temperature

**Claim (verbatim).** "The Néel temperature was evaluated as TN = 230 K by static MOKE measurements [17]." (Method, p. 2)

**Internal evidence.** No static MOKE trace of this sample is shown. Fig. 2d is near zero from about 220 K, and the curve drawn in Fig. 2e reaches zero at 224-225 K (vector coordinates).

**Literature.** [17] was not opened for this sample's measurement.

**Alternatives.** A film or crystal with TN a few K below 230 K.

**Standard practice.** A measured TN is normally shown with the curve it came from.

**Strongest reading.** The sample orders somewhere near 225-230 K.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Method; Fig. 2e
- **Would settle it:** The static MOKE curve of this sample.
- **Summary:** No static data shown; the paper's own fit curve ends near 224 K.

### A-02: THz fluence

**Claim (verbatim).** "In our THz-pump experiments, the maximum fluence is estimated as 176 μJ/cm2 for 1 MV/cm." (Results, p. 3)

**Internal evidence.** Calculation: F = ε0·c·∫E(t)²dt. From the Fig. 1c drawing coordinates (55 points, 0-1.10 ps, peak 1.17 MV/cm), ∫E²dt = 0.2313 (MV/cm)²·ps = 2313 (V/m)²·s (1 (MV/cm)²·ps = 1e16 (V/m)² × 1e-12 s = 1e4 (V/m)²·s), so F = 8.854e-12 F/m × 2.998e8 m/s × 2313 (V/m)²·s = 6.14 J/m² = 614 µJ/cm² for the plotted trace, and 614/1.17² = 448 µJ/cm² at 1 MV/cm. At the 1.3 MV/cm maximum this is about 760 µJ/cm². The stated value refers to 1 MV/cm although it is called the maximum fluence.

**Literature.** No outside source needed.

**Alternatives.** The plotted waveform may not be the one used for the estimate, or the estimate may use a measured pulse energy and spot size; neither is described. A longer pulse than plotted would only raise the integral.

**Standard practice.** The method, pulse energy and spot size should be given (P-2).

**Strongest reading.** The incident fluence at 1 MV/cm, by the paper's own waveform, is near 0.45 mJ/cm². It remains below the 920 µJ/cm² of the mid-IR comparison at the 1.17 MV/cm of Fig. 1 (about 0.61 mJ/cm²), so the efficiency comparison survives with a smaller margin.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Would settle it:** Pulse energy, spot size and the calculation used.
- **Summary:** Integrating the plotted waveform gives about 450 µJ/cm² at 1 MV/cm, 2.5 times the stated value.

## Group A summary

- Verdicts: 0 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
