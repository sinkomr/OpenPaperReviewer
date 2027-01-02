# Phase 3: Group D, Differential conductance features

### D-01: Zero-bias peak

**Claim (verbatim).** "A prominent zero-bias conductance (ZBC) peak is observed" (p. 3; abstract "pronounced")

**Internal evidence.** Digitized Fig. 4: the excess over the chord between ±2 mV is 0.05–0.09 mS on 2.2–2.8 mS (2.3–3.6 %), spread over about ±2 mV. The tallest finite-bias peaks are more than ten times higher.

**Literature.** Andreev reflection at a transparent contact can raise subgap conductance by up to a factor of two [C-009].

**Alternatives.** See D-02.

**Standard practice.** Give the height relative to the normal-state conductance.

**Strongest reading.** A weak, broad zero-bias maximum is present at 1.7 K at all seven gate voltages.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4, Fig. 5
- **Would settle it:** Normalized dI/dV against a normal-state reference at the same temperature.
- **Summary:** A zero-bias maximum exists at all gates, but it is a broad 2–4 % hump, not a prominent peak.

### D-02: Hump assigned to Andreev reflection

**Claim (verbatim).** "suggesting enhanced Andreev reflection at the interface between the TI and the superconducting islands within InO layer." (p. 3; Fig. 4 caption)

**Internal evidence.** The hump spans about ±2 mV, while 2Δ of disordered InO is about 1 meV [C-003], unless several junctions share the bias, which the paper does not discuss. At 5 and 7.5 K it is about as large (1.9–2.1 %) as the low-temperature values, although all sharp features are gone (Fig. 5). The further sentence that a pronounced peak indicates strong coupling has no quantitative support: in the BTK model a transparent interface gives a flat enhanced plateau rather than a narrow peak [C-009].

**Literature.** No fit to an Andreev model.

**Alternatives.** Normal-state zero-bias anomalies (weak antilocalization, interaction or heating corrections) in the flake or InO.

**Standard practice.** Field dependence and a BTK-type fit (P-4).

**Strongest reading.** A weak zero-bias anomaly of undetermined origin.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5; C-003; C-009
- **Would settle it:** Temperature and field dependence of the hump on the bilayer and on the bare flake.
- **Summary:** The hump is wider than the InO gap and survives to 7.5 K after the other features vanish; no test identifies it as Andreev reflection.

### D-03: Sharp finite-bias peaks

**Check.** Peaks at |V| = 2.7–4.7 mV are present on all seven traces. The flat-region noise of the traces is mutually uncorrelated (|r| ≤ 0.12), consistent with separate measurements.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4, 5
- **Summary:** Sharp, bias-symmetric peaks are plainly present at every gate voltage.

### D-04: Near periodicity

**Claim (verbatim).** "Differential conductance spectra reveal nearly periodic oscillations at higher bias" (Abstract sentence 3; p. 1)

**Internal evidence.** Digitized Fig. 4, including the weak peaks near 3.7 mV. From about 3.0 to 4.4 mV a ladder of six peaks is spaced by 0.22–0.36 mV (Vg = −135 V: 3.03, 3.36, 3.66, 3.90, 4.12, 4.41 mV; −110 to 0 V alike), with very unequal heights. Further peaks sit 0.1–0.2 mV from their neighbours (for example 4.56 mV at −135 V), more of them at 35 and 70 V, and in the 0 V inset the peaks above 4.5 mV are irregular. No index plot or Fourier analysis is given. Eq. (1) predicts spacings that increase smoothly towards a constant, and the MR formula a constant spacing.

**Literature.** Not needed.

**Alternatives.** Sharp features from current-driven transitions in several series elements, or contact effects [C-010], need not be periodic.

**Standard practice.** A peak-position against index plot or a Fourier transform (P-2, P-5).

**Strongest reading.** Sharp peaks reproducible between gate voltages, with a roughly regular spacing of 0.2–0.35 mV between about 3.0 and 4.4 mV; periodicity over the whole range is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Peak position against index for each trace, with the fit residuals.
- **Summary:** A roughly regular ladder (0.22–0.36 mV) exists from 3.0 to 4.4 mV, but extra peaks break it and no analysis establishes periodicity.

### D-05: No subharmonic structure at low bias

**Check.** The traces are smooth within ±2.7 mV. Δ is never stated; if it is about 0.5 meV [C-003], the whole MAR range |V| ≤ 1 mV is featureless. This does not by itself exclude multi-junction MAR at larger total bias.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** No sharp structure appears below about 2.7 mV at 1.7 K.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03, D-04
- Registry changes made in this phase: none
