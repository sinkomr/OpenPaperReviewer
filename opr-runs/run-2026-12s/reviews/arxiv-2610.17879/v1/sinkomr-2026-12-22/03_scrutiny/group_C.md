# Group C: Superconductivity

### C-01: Resistive transition

**Check.** Fig. 3(a) shows onset near 2.7 K and zero near 2.25 K (midpoint about 2.45 K). Ref. [18] reports Tc = 2.75 K for this compound [C-003]; the abstract of ref. [17] does not give a Tc [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a); C-003
- **Summary:** Values read from the figure agree with the text and ref. [18].

### C-02: Nearly identical gaps on both terminations

**Claim (verbatim).** "tunnelling spectroscopy at 2 K reveals nearly identical superconducting gaps on both terminations" (Abstract)

**Internal evidence.** Fig. 3(b),(c): both spectra have zero-bias conductance ≈0.80, maxima ≈1.03 near ±0.85 mV, and differ only within the scatter. Fitting both digitised panels with one model gives the same best gap. The two panels have different noise, so they are distinct data.

**Literature.** Gaps of similar size on both layers are reported for (SnS)1.15TaS2 and (PbS)1.13TaS2 [C-002].

**Alternatives.** A non-superconducting zero-bias anomaly or a tip feature is not excluded by a temperature or field dependence (P-7). The energy scale and the bulk Tc make superconductivity the likely origin.

**Standard practice.** Field or temperature suppression and several locations per termination (P-7, P-9). The paper says temperature dependence is beyond its instrument. The number of spectra is not stated.

**Strongest reading.** At the locations shown, both terminations give nearly the same broadened gap-like spectrum.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b),(c)
- **Summary:** The two spectra coincide within noise; superconducting origin is likely though untested by field or temperature.

### C-03: Fitted gap values and uncertainties

**Claim (verbatim).** "yields Δ = 0.334 ± 0.012 meV on the SnS termination and Δ = 0.331 ± 0.014 meV on the NbS2 termination." (p. 4)

**Internal evidence.** Γ, the fit temperature, background and the meaning of ± are not given. I digitised Fig. 3(b),(c) and fitted Dynes spectra thermally broadened at 2.0 K with 0.042 mV rms modulation broadening (my assumptions):
- At Γ = 0, Δ = 0.33 meV gives zero-bias 0.57; the data show 0.80. So Γ of 0.13–0.29 meV is needed (by model), comparable to Δ.
- Pure Dynes: rms residual is lowest near Δ = 0.30 (SnS: 0.0050 at 0.30, 0.0087 at 0.33, with Γ = 0.23 and 0.29 meV).
- With a flat non-superconducting background of free, non-negative weight: Δ from 0.30 to 0.41 meV gives SnS residuals 0.0046–0.0061, with background weight 0.09–0.55 and Γ from 0.20 to 0.13 meV.
3.5 k_B T = 0.60 meV at 2 K exceeds Δ. The absolute Δ is therefore set by the model choice, far more than by ±0.012 meV. Comparison between terminations under one model is much more robust.

**Literature.** The Dynes form is ref. [21] (record only; not opened).

**Alternatives.** A different Γ, background or effective temperature reproduces the spectra with other Δ.

**Standard practice.** Report Δ, Γ, T and their covariance (P-19, P-4, P-5).

**Strongest reading.** For an unstated model, Δ is about 0.3 meV and equal on both terminations; the absolute value is model dependent. The authors could reply that equality is their point and that 0.33 meV lies in the allowed range; both hold, but not the ±0.012 meV as an uncertainty on Δ.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b),(c), p. 4
- **Would settle it:** The raw spectra, the fit code with all parameters, and a lower-temperature or superconducting-tip measurement.
- **Summary:** Strong broadening and unreported fit parameters leave the absolute gap far less certain than ±0.012 meV.

### C-04: BCS estimate

**Claim (verbatim).** "a simple weak-coupling estimate based on the Bardeen–Cooper–Schrieffer (BCS) theory is consistent with the observed gap magnitude" (p. 4)

**Internal evidence.** Δ0 = 1.764 × 0.08617 meV/K × 2.7 K = 0.41 meV; with Δ(t)/Δ0 ≈ tanh(1.74 √(1/t − 1)) and t = 2.0/2.7, Δ = 0.32 meV, as stated. The result depends strongly on which Tc is used: 2.45 K (midpoint) gives 0.25 meV; 2.25 K (zero resistance) gives 0.19 meV.

**Literature.** Textbook weak-coupling relations.

**Alternatives.** Not applicable.

**Standard practice.** State the Tc choice and the local Tc uncertainty.

**Strongest reading.** Consistent if the onset temperature is the relevant Tc.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 3(a)
- **Would settle it:** A temperature dependence of the tunnelling gap giving the local Tc.
- **Summary:** Agreement holds for the onset Tc and weakens for midpoint or zero-resistance Tc.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
