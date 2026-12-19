# Group C: Loss-induced configuration (λ = 10 with grounding resistors)

### C-01: Grounding resistance R = 6.61 mΩ

**Claim (verbatim).** "we connect resistors with measured mean resistance R = 6.61 mΩ to sublattices b, c, f, and g, leaving the reactive couplings unchanged." (p. 3–4)

**Internal evidence.** The value is stated to three digits. The paper gives no instrument or method for a mean resistance at this scale, no spread across the 64 grounded nodes, no uncertainty, and no account of trace, via and solder resistance in series with each resistor. The same page says the loss values are "component-based estimates rather than direct loss measurements", which is in tension with "measured mean resistance". For scale, the LTspice model gives each capacitor and inductor a 10 mΩ series resistance, larger than R (P-3, P-5, P-27). The number matters little for the phase assignment: calculation, R_c = 1/(ωc C1 γ̄c) = 0.78 Ω, so a value 100 times larger than 6.61 mΩ would still be in the predicted quadrupole regime.

**Literature.** None needed.

**Alternatives.** The effective grounding resistance per node could be several mΩ above the nominal value from parasitics. Calculation (sensitivity): if 5 mΩ is added to both settings, the loss ratio between them falls from 100/6.61 = 15.1 to 105/11.6 = 9.1; the direction of the Fig. 4 comparison is unchanged.

**Standard practice.** A four-terminal measurement with a stated uncertainty and spread (checklist P-27, unverified judgement).

**Strongest reading.** The grounding resistors are of order 10 mΩ or less, far below R_c. The three-digit mean is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3–4, Fig. 3 caption
- **Would settle it:** a four-terminal measurement of each grounded node's total resistance to ground, with the instrument, spread and uncertainty.
- **Summary:** Value is given with no method, spread or uncertainty; phase assignment is insensitive to it because R_c = 0.78 Ω.

### C-02: Bulk, edge and corner maps at three frequencies

**Check.** Fig. 3(a)–(c): (a), at 0.88 MHz, the largest values (about 20–30 Ω, colour scale 0–30) lie on interior nodes at x = 4, 8, 12; (b), at 0.96 MHz, the largest (about 20–23 Ω, scale 0–25) are on boundary nodes; (c), at 1.04 MHz (ω/ωc = 1.012), the four corners read about 58, 55, 52 and 42 Ω (± 6 Ω) while most other lossless nodes read about 5–20 Ω (scale 0–60). Scales are independent, and no numerical corner/edge/bulk ratio is printed for these maps. The corner map is at 1.04 MHz, not at fc = 1.027 MHz, while the Fig. 4 maps are at ωc; whether 1.04 MHz was chosen as the best frequency is not stated (P-7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The three maps show the described bulk, edge and corner patterns; classification is by eye with independent colour scales.

### C-03: Consistency of Fig. 3(c) with the predicted loss-induced phase

**Claim (verbatim).** "The corner enhancement in Fig. 3(c) is consistent with the predicted loss-induced quadrupole phase." (p. 4)

**Internal evidence.** Corner nodes are the largest in Fig. 3(c) (42–58 Ω against about 10 Ω typical for the lossless noncorner nodes). The same board without resistors shows no corner concentration (Fig. 4(b), maximum 1.5 Ω), so the added loss switches the response on. Calculation (my idealised finite model, ωc, η = 10⁻³): at γ̄ = 2343 the corner node has |Zcorner| = 355 Ω against 0.47 Ω for the lossless noncorner mean; the corner is a single-bond site next to a grounded neighbour (the isolated-corner limit of A-02). The measured corners are about 8 times lower. A uniform parasitic conductance η = 0.3, chosen by me to match, gives 45 Ω against the measured 44 Ω; this is speculation about why the response is lower, not a result.

**Literature.** Imhof et al. [C-001] use corner impedance as the circuit signature of the quadrupole corner mode;.

**Alternatives.** (1) Boundary-node detuning: argued against by Fig. 4(b), same termination without R. (2) Residual loss and spread: they change the height, not the location. (3) In the strong-loss limit the response is that of a corner node isolated by clamped neighbours: the atomic limit of the same phase, but the data cannot separate it from a trivially decoupled node without a negative-control termination (P-8).

**Standard practice.** Imhof et al. also show a corner without the mode; this paper has four equivalent corners and no such control.

**Strongest reading.** The corner response in Fig. 3(c) appears only when loss is added and is of the kind the model predicts; the paper claims no more than consistency.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c), Fig. 4(b); C-001
- **Summary:** Corner response appears only after loss is added, consistent with the model; the data cannot separate topology from corner decoupling by shorted neighbours.

### C-04: P̃ peak and corner map

**Claim (verbatim).** "The experimental peak near ω/ωc = 1 and the map in Fig. 3(c) jointly identify a localized corner response." (p. 4)

**Internal evidence.** Fig. 3(e), 400-dpi crop, readings ± 0.02: experimental P̃ has three peaks, at ω/ωc ≈ 0.85 (0.86), 0.94 (0.90) and 1.01 (0.98 to 1.0, the maximum), marked (a), (b), (c); maps (a), (b) show bulk and edge responses, and (c) the corner map. So the three P̃ peaks line up with the three map types. The paper says P is not corner-specific (p. 4), and that the location "must still be determined from the impedance maps"; the claim relies on the map for location, which is how it is phrased. The experimental baseline is ≈ 0.47 of the maximum, against ≈ 0.08 for simulation and theory, so the peak stands about 2 times above the baseline in the measurement and about 12 times in the model. The normalisation hides this unless the SM Fig. S5 is read, but the paper states that normalisation "does not imply quantitative agreement". P sums over all 128 nodes, including the 64 grounded nodes whose |Zi| ≤ R.

**Literature.** None needed.

**Alternatives.** A P peak could come from edge or bulk concentration; the maps (a)–(c) separate them.

**Standard practice.** Report the corner/noncorner ratio against frequency, not only P; not shown.

**Strongest reading.** The measured P̃ maximum at ω/ωc ≈ 1.01 coincides with the corner-dominated map (c); the P̃ curve alone does not identify corners, and its contrast is weak compared with the model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c), 3(e)
- **Summary:** The P̃ maximum coincides with the corner map, with bulk and edge peaks matched to their maps; P̃ contrast is about 2 against about 12 in the model.

### C-05: Spectra "qualitatively agree" in Fig. 4(a), (b), (d)

**Claim (verbatim).** "For (a), (b), and (d), the measured spectra qualitatively agree with theory and simulations, while the maps support the predicted presence or absence of corner localization." (p. 5–6)

**Internal evidence.** The maps do show the predicted presence (a), absence (b), presence (d). For the spectra, from the Fig. 4 panels: (a) the measured peak is at ω/ωc ≈ 1.08 (ln Z ≈ 8); LTspice and theory resonate at 1 (ln Z ≈ 11, ≈ 9); (b) theory and simulation have a dip to ln Z ≈ −4 at ω/ωc = 1 and spikes near 0.65 and 1.9; the measurement stays above ln Z ≈ 4; (d) the measured curve is a broad bump with shoulders (ln Z ≈ 6.8) where theory shows a sharp doublet near 1 (ln Z ≈ 8.3). So the envelope agrees; the positions and heights of the sharp features do not. The paper notes the broadening and shifts (p. 3–4).

**Literature.** Imhof et al. [C-001]: corner-resonance height is limited by inductor series resistance, so a low peak suggests a series resistance above the modelled 10 mΩ.

**Standard practice.** Peak positions, heights and widths compared quantitatively, or a simulation with measured parasitics (possibly in SM S6, not supplied).

**Strongest reading.** Measured and modelled spectra share their overall envelope and the maps show the predicted presence or absence of corner concentration; peak positions and heights differ and are not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a), (b), (d) left panels
- **Would settle it:** the same comparison with LTspice using the measured series resistance and tolerance of each part, with peak position and height tabulated.
- **Summary:** Envelopes agree; resonance positions and heights differ (LC board: peak 8 % high in frequency, about 20 times below LTspice).

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
