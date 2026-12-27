# Group D: Conductance maps and correlation analysis

Re-read for this group: pp. 7, 9–10, Fig. 3 rendered at 100 and 250 dpi.

Acquisition: Fig. 3(a) topography at 25 mV, 5 nA (junction conductance 5 nA / 25 mV = 0.2 µS, consistent with the 0.08–0.28 µS map scale). The grid setpoint is not stated separately; if the grid was taken with per-pixel stabilization at 25 mV and 5 nA, as the matching conductance scale suggests, every pixel has the same integrated current ∫ dI/dV dV from 0 to 25 mV.

### D-01: Low-bias weight localized at defects

**Claim (verbatim).** "At biases below approximately 6 mV, the conductance is strongly suppressed over most of the surface, with the remaining spectral weight predominantly localized near defects [Figure 3(b)]." (p. 7)

**Internal evidence.** In Fig. 3(b) the ±0.5 and ±3.5 mV maps are dark (below the 0.08 µS floor) except at a few ring-like spots that coincide with features in Fig. 3(a). At ±6 mV the conductance is already spread over the field. The colour scale is common and given.

**Literature.** Defect-bound in-gap states in ML FeSe at ±4.4 meV and below are reported in ref. [22] [C-007].

**Alternatives.** A set-point effect redistributes conductance but cannot create weight inside a hard gap away from defects; the observation stands.

**Standard practice.** Setpoint stated per map (P-31): partly.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: Extended conductance at higher bias

**Check.** Fig. 3(b) maps at ±6 to ±17 mV show spatially extended conductance with weaker contrast, as stated. Reading this as delocalized quasiparticle states above the gap edge is the ordinary interpretation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-03: 6 meV as a possible minimum gap scale from the maps

**Claim (verbatim).** "This behavior supports the interpretation of the 6 meV thresholds as a possible minimum gap scale" (p. 7)

**Internal evidence.** Maps are shown at ±3.5 and ±6 mV with nothing in between. The change from localized to extended therefore happens somewhere between 3.5 and 6 mV; the maps cannot place it at 6 rather than at 4.5 mV, where the spectra show the first peak (C-05).

**Literature.** Refs. [22], [43] support the generic picture of in-gap states at defects [C-007].

**Alternatives.** None beyond the sampling limit.

**Standard practice.** Maps at finer bias steps, or the fraction of the field above a threshold versus bias.

**Strongest reading.** The maps place the onset of extended conductance between 3.5 and 6 mV, consistent with C-07's narrower form.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(b)
- **Would settle it:** the full map stack between 3.5 and 6 mV (the grid evidently contains it, since Fig. 3(d) is continuous in bias).

### D-04: Negative correlation between <6 meV and 6–13 meV

**Claim (verbatim).** "A pronounced negative correlation occurs between conductance below approximately 6 meV and within the 6–13 meV gap-edge region." (p. 9)

**Internal evidence.** Fig. 3(d) shows blue regions (about −0.3 to −0.5) where one bias has |V| < 6 mV and the other |V| ≈ 6–20 mV; the +5 vs −10 mV scatter in Fig. 3(c) slopes downward. The blue extends beyond 13 mV to about 20 mV. The pixel count is not stated; the scatter plots show several hundred points. No significance or uncertainty is given, and neighbouring pixels are not independent (P-21).

**Literature.** Not needed for the observation.

**Alternatives.** Interpretation is D-05.

**Standard practice.** State N and the effective number of independent pixels.

**Strongest reading.** As written, with the anticorrelated region extending to about 20 meV.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-05: Anticorrelation reflects spectral-weight redistribution by in-gap states

**Claim (verbatim).** "This anticorrelation indicates that regions with enhanced low-energy conductance, particularly near defects, tend to exhibit suppressed conductance at higher energies, consistent with a redistribution of spectral weight associated with defect-induced in-gap states." (p. 9)

**Internal evidence.** The first part restates D-04. The second part attributes it to intrinsic redistribution. The paper does not state the map acquisition mode or show maps at another stabilization bias, in constant-height mode, or as ratios (P-31).

**Literature.** With per-pixel feedback, "that constant current condition depends on the integrated density of states, convolved with the transmission function of the tunnel junction" [C-009]. At a pixel where defect states add conductance below 6 mV, the feedback withdraws the tip until the integral to 25 mV matches the setpoint, which lowers the measured conductance at all other biases in the window. This produces a negative correlation between low-bias and higher-bias maps whether or not the sample's spectral weight is redistributed. The STM checklist card treats this as a standard check (T-STM-STS item 4). Intrinsic redistribution near impurities [C-007] is also plausible; the two predict the same sign.

**Alternatives.** (i) Set-point normalization (above): not excluded. (ii) Intrinsic redistribution: the paper's reading. A constant-height grid, a grid with stabilization far outside the gap (for example 100 mV), or normalized ratio maps would distinguish them.

**Standard practice.** Setpoint and mode reported; features shown to persist at a different stabilization bias (P-31).

**Strongest reading.** Pixels with more low-energy conductance have less measured conductance at 6–20 mV, under a measurement that imposes a fixed integrated conductance per pixel if it used per-pixel feedback.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), 3(d), Methods; C-009
- **Would settle it:** the same correlation analysis on a constant-height grid, or on a grid stabilized at a bias well outside ±25 mV.

### D-06: Positive correlation within the gap-edge region

**Check.** In Fig. 3(d), pairs of biases both in 6–13 mV and of the same sign are red near the diagonal and pale red further from it; the −8 vs −10 mV scatter in Fig. 3(c) is clearly positive. The strong anti-diagonal (C(V, −V)) is also positive. Positive correlation between nearby biases partly reflects spectral smoothness, but the statement is a plain reading of the figure.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-07: Correlations link in-gap states to gap-edge features

**Claim (verbatim).** "These correlations further support a relationship between defect-induced in-gap states and the spectral features of the SC gap-edge region." (p. 9)

**Internal evidence.** Rests on D-05's reading of the anticorrelation. The set-point alternative of D-05 links any low-bias feature to every higher-bias map in the stabilization window, so a negative correlation does not by itself show a physical relationship between the in-gap states and specific gap-edge features.

**Literature.** As D-05 [C-009].

**Alternatives.** As D-05.

**Standard practice.** As D-05.

**Strongest reading.** Not established beyond what D-05 establishes.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: Fig. 3(d); C-009
- **Would settle it:** as for D-05.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-03 (E-02, E-03); D-05 (E-03)
- Registry changes made in this phase: none
