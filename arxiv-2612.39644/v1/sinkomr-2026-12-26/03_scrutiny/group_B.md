# Phase 3: Group B

### B-01: Stable and reproducible CV over the range

**Claim (verbatim).** "This reference electrode demonstrated stable and reproducible performance during cyclic voltammetry" (Abstract)

**Internal evidence.** Table S3: within each temperature E1/2 changes by at most 0.08 mV between cycle 5 and cycle 500 (about 2.8-3.1 h at 100 mV/s), and Fig. 2 overlays the cycles. Across temperatures E1/2 moves from 427.5 mV (80 °C) to 497.2 mV (−40 °C). No repeat run, second electrode or return to a starting temperature is shown.

**Literature.** No cited source bears on the electrode's own reproducibility.

**Alternatives.** Cycle-to-cycle repeatability shows that reference plus couple did not drift over a few hours. A constant offset between electrodes, or a slow drift below the stated resolution, would look the same. The 70 mV shift with temperature mixes the couple's and the reference's temperature dependence; the paper does not separate them.

**Standard practice.** Reproducibility of a reference electrode normally means agreement between electrodes and between runs (P-12, P-14). Peak potentials are quoted to 0.01 mV with no statement of how they were located (P-6, P-13).

**Strongest reading.** Peak positions were repeatable over 500 cycles in one run at each of eight temperatures.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table S3, Fig. 2
- **Would settle it:** Repeat runs with several independently built electrodes, with return to 25 °C.
- **Summary:** Shows short-term repeatability within a run, not reproducibility of the electrode

### B-02: Peak currents rise with temperature

**Check.** Fig. 2 and the text give 230.6 to 1532.7 µA/cm2 (anodic) and 281.6 to 1850 µA/cm2 (cathodic) from −40 to 80 °C, ratios 6.6 and 6.6; the figure agrees.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 2

### B-03: Current rise from faster diffusion

**Check.** Peak current of a diffusion-controlled wave scales with (D/T)^0.5 and D rises as viscosity falls, so the direction is expected. No D or viscosity was measured, and quasi-reversible kinetics at low temperature (Table S3) also lower the peaks.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ordinary transport explanation, consistent with the data

### B-04: Reaction remains reversible at −40 °C

**Check.** Table S3 gives Epa − Epc = 571.5 − 422.8 = 148.7 mV at 233 K. The paper gives no criterion value; from recalled, unverified theory a reversible one-electron couple would give about 2.22RT/F = 45 mV there [C-013]. The separation grows from 80 mV (80 °C) to 149 mV (−40 °C), 1.2 to 3.3 times the reversible value. Uncompensated resistance could explain part; no iR correction is reported. The process is repeatable and may be chemically reversible, but the paper defines reversibility by peak separation (p8).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S3, p8
- **Would settle it:** iR-compensated CVs at several scan rates.
- **Summary:** Separation grows to 149 mV at −40 °C; nothing shown establishes reversibility

### B-05: Peak separation constant over cycles

**Check.** Table S3 shows Epa and Epc constant to 0.1 mV or better from cycle 5 to 500 at each temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Table S3

### B-06: Six-month drift of 9 to 112 mV

**Claim (verbatim).** "ranged from 9 mV to 112 mV after 6 months across the investigated temperature range" (p8)

**Internal evidence.** Table S3 gives the drifts; the method of extrapolation is not given. Six months hold about 7.2e5 to 7.9e5 cycles, about 1450 to 1600 times the 495 observed. Linear scaling of the tabulated E1/2 difference gives, at −20 °C, 0.08 mV × 1450 = 116 mV (table: 112.76) and at −40 °C 43 mV (44.86), so the large values appear to be such a scaling. At −10 °C the tabulated difference is 0.00 mV yet the drift is 9.18 mV. One unit in the last digit (0.01 mV) scales to about 15 mV.

**Literature.** None cited.

**Alternatives.** Differences of 0.01-0.08 mV in 3 h can come from temperature (chamber ±1 °C), peak-picking noise or the couple, not a monotonic reference drift.

**Standard practice.** Drift is normally measured over times comparable with the claim; a 1450-fold extrapolation from one 3 h run has no tested functional form (P-6).

**Strongest reading.** Over about 3 h per temperature, no drift larger than 0.08 mV is seen. No six-month value is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table S3, p8
- **Would settle it:** Long-duration potential record of several electrodes against a maintained standard.
- **Summary:** Extrapolation about 1500-fold beyond the data, method unstated

### B-07: As stable as conventional Ag/AgCl

**Claim (verbatim).** "This low predicted long-term change in measured E1/2 shows that this new RE is as stable as conventional Ag/AgCl systems." (p8)

**Internal evidence.** No conventional electrode was run in the same test. The support is the predicted drift of B-06, which reaches 112 mV. The text calls this low.

**Literature.** No benchmark drift for conventional Ag/AgCl electrodes is given or cited.

**Alternatives.** Short-term repeatability would be seen with any reference that is quiet over 3 h.

**Standard practice.** A stability comparison needs both electrodes under the same protocol (P-4). A 112 mV shift would exceed the pH 0 to pH 1 signal measured in Fig. 5 (80 mV).

**Strongest reading.** Neither equality nor inferiority with conventional electrodes is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-06
- **Basis:** paper: p8, Table S3
- **Would settle it:** Side-by-side drift measurement against a saturated-KCl Ag/AgCl electrode.
- **Summary:** No comparison data; predicted drift up to 112 mV is not small

### B-08: Recalibrate or rebuild every six months

**Check.** The interval follows from no measurement: the drift it rests on is the extrapolation of B-06, which itself would call for recalibration far sooner at −20 °C.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: p8
- **Would settle it:** A measured long-term drift record.
- **Summary:** Interval not derived from any long-term data

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-06
- Registry changes made in this phase: none
