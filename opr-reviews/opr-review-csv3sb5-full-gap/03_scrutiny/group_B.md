# Group B: Instrument and clean-sample spectra

### B-01: Energy resolution better than 20 µeV

**Claim (verbatim).** "scanning tunneling microscopy at a base temperature of 5 mK, with an instrumental energy resolution better than 20 µeV" (Abstract; End Matter)

**Internal evidence.** The End Matter repeats the number but gives no calibration: no spectrum of a reference superconductor, no fitted effective temperature, no description of filtering. The spectra use Vrms = 5 µV, which by itself would allow a resolution of order 10–20 µeV, but the electron temperature of the junction is not reported.

**Literature.** Other dilution-refrigerator STM studies of CsV3Sb5 report calibrated effective temperatures of 170 mK [C-001] and 520 mK [C-005]; 20 µeV corresponds to an effective temperature well below 100 mK. A value that far beyond common practice calls for its calibration to be shown (P-15).

**Alternatives.** The stated value could be the lock-in contribution only, or an estimate from the mixing-chamber temperature, which is not the junction's electron temperature (P-45, P-46).

**Standard practice.** A fit of a known gap (e.g. Al or Pb) or of the Fermi edge with a free effective temperature is usual (P-5, P-28, P-44). This matters little for the paper's conclusions: the features interpreted (0.29 meV peak, flat bottom over ≈ ±0.08 mV, 0.47 meV shoulder) would be resolved at 50–100 µeV.

**Strongest reading.** Spectra were measured at a 5 mK base temperature with a 5 µV modulation; the resolution is unquantified.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Abstract; End Matter p. 7; C-001; C-005
- **Would settle it:** a spectrum of a reference superconductor (or of CsV3Sb5 itself) fitted with a free effective temperature in the same instrument.

### B-02: U-shaped gap with ZBC 4.5% of the −1 mV value

**Claim (verbatim).** "At 5 mK, the representative high-RRR spectrum in Fig. 2(d) exhibits a flat, U-shaped gap with a zero-bias conductance of only 4.5% of its value at −1 mV" (p. 2)

**Internal evidence.** Fig. 2(d) at 300 dpi shows a flat bottom from about −0.08 to +0.08 mV at a normalized value of ≈ 0.05, rising steeply to peaks at ±0.29 mV. The 4.5% reads correctly. Fig. 2(f), an independent set of 11 spectra in a high-RRR sample, shows the same shape with ZBC ≈ 4–5% of the −1 mV value (e.g. bottom trace ≈ 4 nS against ≈ 107 nS). The two figures show different traces (noise and fine detail differ), so they are separate measurements (P-19).

**Literature.** [C-001] reports a U-shaped gap with gap depth ≈ 90% at 170 mK effective temperature; the deeper gap here is consistent with lower temperature or cleaner material.

**Alternatives.** Normalization at −1 mV is close to the gap (≈ 3.4Δ) and the high-RRR spectrum is still sloped there (Fig. 2(d)); against a normal-state spectrum the percentage would be somewhat different. This changes the number, not the shape.

**Standard practice.** Representative spectrum; selection rule and spread over positions not given (P-22, P-47); no normal-state reference spectrum (P-6); single setpoint (P-27). These limit how far the 4.5% generalizes, not the observation.

**Strongest reading.** The claim as written for the spectrum shown, corroborated by Fig. 2(f).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(d), Fig. 2(f)

### B-03: "demonstrating a fully open gap"

**Claim (verbatim).** "demonstrating a fully open gap" (p. 2)

**Internal evidence.** A flat conductance bottom over ≈ ±0.08 mV followed by a steep rise is the signature of a finite minimum gap of order 0.1 meV on the states that dominate tunneling. A nodal gap would give conductance rising linearly from zero bias; a nodal gap with impurity scattering gives a residual plateau whose width scales with the residual DOS, so a 4.5% residual would give a plateau far narrower than ±0.08 mV. The shape in Fig. 2(d) is therefore not that of a dirty nodal gap on the tunneling-dominant states. No model fit is shown to make this quantitative (P-29).

**Literature.** Bulk probes find a full but anisotropic gap with minima ≈ 0.2–0.3 Tc [C-003], consistent with a finite minimum.

**Alternatives.** (1) Orbital/surface selectivity: the paper itself argues that tunneling on the Sb surface is dominated by Sb pz states (p. 2), and ARPES finds an isotropic gap on the Sb 5p sheet but > 80% anisotropy on a V 3d sheet [C-008]; a deep minimum or node on a weakly tunneling sheet could hide in the 4.5% residual. (2) The 4.5% itself shows the gap is not empty; "fully open" must be read as "no nodes on the probed states".

**Standard practice.** A comparison of fits (isotropic, anisotropic, nodal, with Dynes broadening) is usual (P-29); evidence on the bulk relevance of surface spectra is needed for bulk claims (P-26).

**Strongest reading.** On the states that dominate tunneling at the Sb surface, the gap has no nodes and a minimum of order 0.1 meV. That is what "fully open gap" means in this sentence, which describes the spectrum.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d); C-003; C-008

### B-04: Coherence peak at 0.29 meV and shoulder near 0.47 meV

**Check.** Fig. 2(d) shows peaks at ±0.29 mV and shoulders near ±0.45–0.48 mV. The source cited for the shoulder reports a V-shaped gap with a coherence peak at 0.48 meV on the Sb surface [C-001], a feature at the same energy. Energies are given without uncertainty (P-3); routine.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-05: Shoulder excess ≈ 3%

**Check.** The extraction (straight-line background between |V| = 0.40 and 0.65 mV, excess divided by dI/dV at −1 mV) is described in the End Matter; reading Fig. 2(d), the shoulder rises ≈ 0.03 above a line joining 0.40 and 0.65 mV. The smoothing used to locate the shoulder is not specified (P-9), but the value does not depend on it materially.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-06: Reproduced in every high-RRR sample and region; shoulder absent in every lower-RRR sample

**Claim (verbatim).** "The U-shaped gap and shoulder were reproduced in every high-RRR sample and measured region, whereas the shoulder was absent from every lower-RRR sample." (p. 2)

**Internal evidence.** Two high-RRR and three lower-RRR samples were studied, with "multiple regions" per sample (p. 1). Shown are one representative high-RRR spectrum (Fig. 2(d)), one line of 11 spectra in a high-RRR sample (Fig. 2(f)) and one lower-RRR spectrum (Fig. 2(e)). Which sample each comes from, how many regions and spectra were taken, how many tips were used, and the spread of the ZBC are not given.

**Literature.** [C-001] found U- and V-shaped spectra on one crystal in regions of similar topography, so region-to-region and tip-to-tip variation is a known issue in this material.

**Alternatives.** Selection of representative spectra; tip-dependent line shapes (the paper used "multiple tungsten tips" but does not say whether each batch was measured with more than one tip).

**Standard practice.** Number of independent samples, regions and tips behind each result, and a distribution of ZBC values (P-20, P-25, P-47). This is a reporting gap that the headline claims lean on for representativeness.

**Strongest reading.** The U-shaped gap with shoulder is shown in at least one high-RRR sample at two locations (Fig. 2(d), Fig. 2(f)), and the shoulderless broader gap in one lower-RRR spectrum; reproduction across all samples and regions is stated but not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 1, p. 2, Fig. 2(d–f); C-001
- **Would settle it:** the ZBC (and shoulder amplitude) for every sample, region and tip, e.g. as histograms per batch, with the sample of each figure panel identified.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03 (D-05, D-10), B-06 (D-03)
- Registry changes made in this phase: none
