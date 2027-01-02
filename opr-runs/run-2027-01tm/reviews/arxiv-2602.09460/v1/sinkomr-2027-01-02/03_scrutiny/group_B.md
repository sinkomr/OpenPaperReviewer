# Phase 3: Group B, Seebeck and Nernst measurements

### B-01: Seebeck sign and trend

**Claim (verbatim).** "the magnitude of 𝑆𝑥𝑥 increases monotonically with temperature, reaching approximately 5.63 V K-1 at room temperature" (Results, p.4)

**Internal evidence.** Fig. 1d reads -1.85 (50 K), -1.55 (75), -2.05 (125), -1.8 (140), -2.2 (150), -2.1 (160), -5.75 (275), -5.63 uV/K (300). The magnitude rises overall but falls in several steps larger than the plotted error bars (about 0.05).

**Literature.** None needed.

**Alternatives.** Gradient uncertainty at small grad T (Fig. S1d shows non-zero intercepts) may explain the steps; nothing in the paper tests it.

**Standard practice.** Thermometer calibration is not described (P-21).

**Strongest reading.** |S_xx| is negative throughout and grows from about 1.6 to 6.1 uV/K between 75 and 325 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Would settle it:** Gradient calibration uncertainty and repeat sweeps.
- **Summary:** Negative and 5.63 uV/K at 300 K, but not monotonic (dips at 75-140 and 300 K).

### B-02: No bipolar conduction

**Claim (verbatim).** "The continuous increase of 𝑆𝑥𝑥 with temperature clearly indicates the absence of bipolar conduction effects" (Results, p.4)

**Internal evidence.** |S_xx| of a few uV/K is what partial cancellation of electron and hole terms would give. The paper's own SI states the system "exhibits both electron- and hole-like charge carriers", and the trend is not monotonic (B-01).

**Literature.** No source for the inference is opened; ref. [5] is cited but reports Co2MnGa [C-006].

**Alternatives.** Two-band cancellation; phonon or magnon drag.

**Standard practice.** A two-carrier analysis or Hall-density estimate would be needed.

**Strongest reading.** The sign stays negative, so electron-like terms dominate S_xx.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d; paper: SI section 4, p.23
- **Would settle it:** A two-carrier fit of the field-dependent Hall and Seebeck data.
- **Summary:** A small, non-monotonic Seebeck coefficient does not exclude electron-hole compensation, which the DFT shows.

### B-03: Saturation field

**Check.** Figs. 1e and S2 saturate near 1 T; ref. [16] gives 1.3 T for out-of-plane magnetization and 0.2 T in plane, so the field direction is the hard one [C-001]. That fact matters for E-01 and E-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1e; paper: Fig. S2; C-001
- **Summary:** Nernst, Hall and out-of-plane magnetization all saturate near 1-1.3 T.

### B-04: Temperature trend of Nernst coefficient

**Claim (verbatim).** "the absolute value of the ANE coefficient increases monotonically and reaches a maximum value of 1.50 V K-1 at room temperature" (Results, p.5)

**Internal evidence.** Fig. 1f: 1.48 (225 K), 1.49 (250), 1.47 (275), 1.36 uV/K (300), error bars about 0.02. The coefficient is therefore not monotonic and its maximum is not at room temperature in that panel. E_y in Fig. 1e does rise monotonically, but its gradient is not stated and E_y is not the coefficient.

**Literature.** Not at issue.

**Alternatives.** Fig. 1f may come from a different analysis than Figs. S1, S2, which give 1.5 at 300 K; the paper does not say.

**Standard practice.** One value per quantity (P-12).

**Strongest reading.** The coefficient rises from 0.2 uV/K at 75 K to a broad maximum of about 1.5 uV/K at 225-275 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1f
- **Would settle it:** The numbers behind Fig. 1f and S2, with an explanation of the difference.
- **Summary:** Fig. 1f peaks near 250 K (1.49) and falls to 1.36 uV/K at 300 K.

### B-05: Room-temperature Nernst value

**Claim (verbatim).** "A pronounced transverse Nernst response exceeding ~1.50 µV K-1 is observed at room temperature" (Abstract, p.1)

**Internal evidence.** Fig. S1f: saturation 0.77 uV/mm at 0.50 K/mm and 1.0 at 0.67 K/mm, 1.5 uV/K. Fig. S2 saturates at 1.5. Fig. 1f gives 1.36 +/- 0.02 at 300 K. The 10 % difference is several times the plotted error bar. No value at 300 K is above about 1.5, and no uncertainty is quoted with the abstract value.

**Literature.** Comparable magnitudes occur in topological ferromagnets; not decisive here.

**Alternatives.** Spurious offsets: antisymmetrization is not described; the zero-gradient sweep in Fig. S1f is flat, which argues against a field-odd artefact. Out-of-plane gradient through the GaAs substrate is not discussed. Thermometer error scales S directly and its calibration is not given.

**Standard practice.** Gradient calibration and an uncertainty budget (P-19, P-21).

**Strongest reading.** A saturated anomalous Nernst coefficient of about 1.4-1.5 uV/K at 300 K in this film.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1f; paper: Figs. S1f, S2
- **Would settle it:** A single stated value with gradient-calibration uncertainty, from the raw V(H) of the devices.
- **Summary:** Values at 300 K are 1.36 (Fig. 1f) to 1.5 uV/K (Figs. S1, S2); none exceeds 1.5.

### B-06: Five times conventional ferromagnets

**Claim (verbatim).** "a pronounced Nernst coefficient of ~ 1.50 μV K-1 near room temperature, nearly five times greater than that of conventional ferromagnetic systems" (Introduction, p.3)

**Internal evidence.** Fig. 3b shows Fe about 0.3, Co 0.14, FePd 0.4, FePt 0.5, MnGe 0.6 uV/K. The ratio to 1.5 ranges from about 2.5 to 10. No references are given for these points.

**Literature.** Not checked against the original values.

**Alternatives.** Choice of comparison set.

**Standard practice.** Name the comparison material.

**Strongest reading.** The value is a few times that of the elemental and ordered-alloy ferromagnets plotted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** A referenced comparison table.
- **Summary:** Holds against Fe (0.3) but is only 2.5-3 times FePt or MnGe on the paper's own plot.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
