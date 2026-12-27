# Group B: Quasiparticle diode

### B-01: Biharmonic drive makes QP transport non-reciprocal

**Claim (verbatim).** "Irradiating the junction at a Fraunhofer minimum (B = 17 mT) with a biharmonic drive … and relative phase difference θ = π/2 transforms quasiparticle transport into a non-reciprocal diode state as the microwave amplitude increases (Fig. 2a)." (p. 5)

**Internal evidence.** Fig. 2a shows, at Vac = 0.03 Δ/e, a symmetric I–V with gap edges at about ±380 µV; at 1.05 Δ/e the edges move asymmetrically; at 2.10 Δ/e the junction conducts for V < 0 from near zero bias and is flat to about +150 µV. Fig. 2b mirrors this. The non-reciprocity is large and unambiguous at the plotted scale. The single-tone control (Ext. Fig. 6, B-08) is reciprocal. The same behaviour is shown on a second device (Ext. Fig. 8c) and at B = 0 (Supp. Fig. 9).

**Literature.** Predicted qualitatively by the symmetry argument of [22] [C-004] for supercurrents; the QP case follows from Tien-Gordon with an asymmetric waveform.

**Alternatives.** (1) Offsets in the voltage amplifier: would shift both branches equally, not flip with θ; excluded by Fig. 2a vs 2b. (2) Thermoelectric or rectified pickup independent of the junction: would not depend on θ in this way, and the single-tone control is reciprocal. (3) Heating: symmetric in bias, cannot produce polarity. Ordinary instrumental explanations are excluded by the phase reversal.

**Standard practice.** Bias configuration (voltage bias) is implied by the figure and the AC configuration but not stated for Fig. 2 (P-24). Single traces only (P-19). These are notes.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Ideal QP diode over a finite window

**Claim (verbatim).** "ideal diode efficiency is achieved with forward current flowing freely while the reverse current is suppressed over a finite voltage window." (p. 5)

**Internal evidence.** Fig. 2c,d at θ = −π/2 give ηQP ≈ 1 from ~15 µV up to ~110 µV (Fig. 2d inset), with η falling to ~0 above ~150 µV, so "finite voltage window" is accurate. Reverse current stays at a few nA over that window (Fig. 2c). The same behaviour appears at B = 0 (Supp. Fig. 9) and on Device 2 (Ext. Fig. 8c, less sharply). The efficiency is computed from the measured I(V) and I(−V) by Eq. 2, which is the definition used in [C-002]. Recomputing from the plot: at +50 µV, I ≈ +0.15 µA and at −50 µV, |I| ≲ 0.01 µA, so η ≳ 0.87; reading accuracy of the figure limits this check, consistent with η ≈ 1 near the plateau.

**Literature.** [C-002] reports a QP tunnel diode with rectification up to ~40% using the same metric; an efficiency near 1 is a clear step beyond it.

**Alternatives.** Residual supercurrent at B = 0 would add a zero-voltage branch; excluded at B = 17 mT and shown to be small at B = 0. Gaussian voltage noise (σ ≈ 3 µV per the model) only smooths the onset. A voltage offset in the amplifier would shift the zero of η; the forward onset at V ≈ 0 for both phases (Figs. 2a,b) argues against a significant offset.

**Standard practice.** Single traces, no uncertainty on η and no statement of the noise floor of the current measurement (P-18, P-21). These are notes; the effect is far larger than plausible noise.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: Phase reverses QP polarity

**Check.** Fig. 2a vs 2b, Supp. Fig. 9 and Ext. Fig. 8c each show mirrored I–V curves for θ = ±π/2 under otherwise identical conditions. This is the central control against ordinary artefacts and is clearly shown. The attribution to waveform asymmetry follows from the symmetry argument (E-01, [C-004]).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-04: Exponential forward branch matching a Schottky form

**Check.** Fig. 2c shows the Schottky expression with n = 3.1, IS = 14.2 nA at T = 80 mK overlaying the forward branch from 0 to ~50 µV. With nkBT = 3.1 × 6.9 µeV ≈ 21 µeV, the exponential scale is ~21 µV, which matches the visible rise. The fit is a two-parameter descriptive fit on a short range, without residuals (P-29), and its parameters carry no physical meaning for an SIS junction; the claim is only that the shape matches, which it does over the plotted range.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-05: Reverse suppression and breakdown at ≈100 µV

**Claim (verbatim).** "Under reverse bias, the quasiparticle diode exhibits stronger current suppression than semiconductor diodes, saturating at nearly zero reverse current and limited only by residual subgap leakage until breakdown occurs at VBD = 2∆/e + min[Vdrive (t)] ≈ 100 µV, similar to a Zener diode." (p. 5)

**Internal evidence.** Fig. 2c shows the reverse current at a few nA (red Schottky curve saturates at −IS = −14 nA; the data sit closer to zero) between 0 and ~−100 µV, then a sharp onset beyond ~−120 µV. So suppression relative to the fitted Schottky curve and a Zener-like breakdown near 100 µV are seen. "Stronger … than semiconductor diodes" is a comparison with the Schottky expression fitted to this device, not with a measured semiconductor diode. The formula VBD = 2Δ/e + min[Vdrive] with the stated settings (Vac = 2.10 Δ/e, V1 = 2V2, θ = −π/2, min = −0.75V1) gives 2 − 1.575 = 0.43 Δ/e ≈ 80 µV, close to the stated ≈100 µV; but SI Eq. 46 gives Δ/e ≈ 190 µV for the "ideal" condition (E-05).

**Literature.** None needed for the observation.

**Alternatives.** Residual supercurrent is excluded by working at the Fraunhofer minimum.

**Standard practice.** The reverse current level and noise floor are not quantified (P-21).

**Strongest reading.** Reverse current near zero (below the fitted IS) up to a breakdown near 100 µV is observed; the semiconductor comparison is to a model curve.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-06: ηQP ≈ 1 at lower voltage than p–n, "superior low-temperature performance"

**Claim (verbatim).** "shows that ηQP ≈ 1 is reached at lower voltages than the semiconductor counterparts (ηpn = tanh[eV /(2nkB T )]), confirming the superior low-temperature performance (Fig. 2d)." (p. 6)

**Internal evidence.** Fig. 2d compares ηQP with tanh[eV/(2nkBT)] using n = 3.1 and T = 80 mK, i.e. the ideal-diode law with the ideality factor fitted to this junction's own forward branch (B-04). Recomputed: this ηpn reaches 0.95 at eV = 2nkBT × 1.83 ≈ 78 µV; ηQP reaches ~0.95 near 12 µV. Even for an ideal n = 1 diode at 80 mK, 0.95 is reached at ≈25 µV, so the plotted ordering holds. But the comparison curve is a hypothetical thermionic diode at 80 mK; real semiconductor diodes do not follow this law at sub-kelvin temperatures (the paper's own premise, F-07, and [C-007]: "semiconductors cease to work"). In addition, ηQP collapses above ~120 µV (Fig. 2d inset) whereas the model ηpn stays at 1 up to its breakdown, so "superior" holds only in the low-voltage window.

**Literature.** [C-002] uses R = P·tanh[eV/(2kBT)] for its QP diode, i.e. the same benchmark form; consistent usage.

**Alternatives.** None for the plotted comparison.

**Standard practice.** A comparison of performance with semiconductor devices would use measured devices or literature values at the same temperature (P-33).

**Strongest reading.** Within ~10–110 µV the SIS diode's efficiency rises faster with voltage than the ideal-diode law at 80 mK would for any n ≥ 1; superiority over actual semiconductor diodes is not measured.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c,d and inset; C-007
- **Would settle it:** a comparison with measured characteristics of a cryogenic semiconductor (e.g. Schottky) diode at the same temperature, or literature values, over the same voltage window.

### B-07: QP diode at zero field

**Check.** Supp. Fig. 9 (B = 0, Vac = 2.10 Δ/e) shows mirrored QP diode curves for θ = ±π/2, with an ideal window comparable to Fig. 2 (flat from 0 to about −130 µV for θ = −π/2). The claimed "steps-like features" from Cooper-pair processes are visible as small structures. The field value at "B = 0" relies on the magnet setting; the Fraunhofer maximum at nominal 0 mT (Ext. Fig. 5b) shows any remanent field is small compared with the 17 mT period (P-37).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-08: Single-tone drive is reciprocal

**Check.** Ext. Fig. 6 (single tone at 2.81 GHz, four amplitudes up to 1.21 Δ/e) shows I–V curves symmetric under (V, I) → (−V, −I) within what the plot resolves. Single-tone at f = 1.405 GHz is not shown separately, but Supp. Fig. 10a (1.405 GHz) shows a symmetric closing of the subgap window. This serves as the null control.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-09: Amplitude condition for the ideal diode

**Claim (verbatim).** "At drive amplitudes that match the gap scale (max[|Vdrive (t)|] = 2∆/e), ideal diode efficiency is achieved" (p. 5)

**Internal evidence.** Every figure labels the ideal trace Vac = 2.10 Δ/e with V1 = Vac = 2V2 (Fig. 2 caption; Supp. Fig. 9; Ext. Fig. 8c). By the paper's own SI Sec. 4–6, the waveform peak is then 1.5 × 2.10 = 3.15 Δ/e, not 2Δ/e. Max|Vdrive| = 2Δ/e would need V1 = 4Δ/3e ≈ 1.33 Δ/e (SI Eq. 45). The model fit to the same trace uses a third value, V1 ≈ 291 µV ≈ 1.54 Δ/e with V2/V1 = 0.2 (Supp. Fig. 12). So the paper's stated settings do not agree with the condition the text gives.

**Literature.** None needed.

**Alternatives.** The amplitude calibration (A-06, A-08) may be off by a factor ~1.5, in which case the condition could hold for the true amplitudes; the paper does not say so.

**Standard practice.** Quote the condition with calibrated amplitudes of both tones and their uncertainty (P-22, P-41).

**Strongest reading.** An ideal diode appears when the drive peak is of the order of the gap scale; the specific condition max|Vdrive| = 2Δ/e is not consistent with the paper's stated drive values.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; Fig. 2 caption; SI Sec. 4 and Eq. 45; Supp. Fig. 12 parameters
- **Would settle it:** the calibrated V1 and V2 at the junction for the ideal trace, with uncertainties.

## Group B summary

- Verdicts: 7 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02 (D-01, F-02), B-06 (F-04), B-07 (F-03)
- Registry changes made in this phase: B-02 split into B-02 (ideal diode observation, headline) and B-09 (amplitude condition)
