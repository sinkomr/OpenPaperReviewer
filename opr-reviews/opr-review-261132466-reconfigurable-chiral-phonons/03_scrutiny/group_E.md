# Group E: Electrical gating

Re-read: p. 9; Fig. 5c–f (rendered at 220 dpi for 5c,d).

### E-01: incomplete screening gives a layer-dependent potential

**Check.** [48] (full text) treats twisted bilayer graphene with an interlayer potential asymmetry and shows optical spectra that are highly sensitive to it [C-007]; [49] (full text) observes, in gated twisted monolayer-bilayer graphene, polarity-dependent redistribution of spectral weight between the monolayer and bilayer constituents and notes that the gate both dopes and applies a field [C-008]. Together they support the statement for this class of stack.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: calculated relative shift of 1LG- and 2LG-derived bands splits the vHS

**Claim (verbatim).** "The band components associated with the 1LG and 2LG constituents exhibit a pronounced relative shift under gate bias, which leads to a splitting of the corresponding vHS features." (p. 9)

**Internal evidence.** Fig. 5d shows band structures and layer-projected DOS for t(1+2)LG-CCW at 13.2° labelled Vg = −40, 0, +40 V; at 0 V the 1LG and 2LG DOS peaks near 1.7 eV coincide, at ±40 V they separate by ≈0.3–0.5 eV (read from dashed markers), with opposite order for the two polarities. This is a model result, shown. What is not given is how a gate voltage on 90 nm SiO2 was converted into layer potentials (the Stark-term magnitudes), whether carrier doping (Fermi-level shift) was included, and whether any screening model was used (Methods not supplied). Without this mapping the "Vg" labels on the calculation cannot be compared quantitatively with the device.

**Alternatives.** Not applicable to a model statement; the issue is the undisclosed mapping (P-2).

**Strongest reading.** For an assumed layer-dependent potential, the 1LG- and 2LG-derived bands shift relative to each other and their DOS peaks split; the correspondence of the potentials to −40 and +40 V on this device is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d, p. 9
- **Would settle it:** The Vg-to-potential mapping (capacitance, screening model, resulting layer potentials and Fermi level).

### E-03: gate tunes the C2,1 DoCP from −0.9 to 0.5

**Claim (verbatim).** "At Eex = 1.58 eV, the Raman intensity of the C2,1 phonon shows a pronounced gate voltage dependence under both σ+σ− and σ−σ+ configurations, and the extracted DoCP evolves from −0.9 to 0.5 as gate voltage is swept from −40 to +40 V" (p. 9)

**Internal evidence.** Fig. 5e: σ+σ− intensity is strong over most of the range and weaker at the negative end, σ−σ+ intensity is strong at negative Vg and weak at positive Vg, both on a normalized colour scale. Fig. 5f1: about 40 points, smooth sigmoid from ≈ −0.9 at −40 V through zero near −10 V to ≈ +0.5 at +20 to +40 V. The smoothness across ~40 independent spectra indicates good signal-to-noise. One device, one sweep shown; no sweep direction, rate, hold time, back sweep, gate leakage or uncertainty is given (P-34). How the colour maps were normalized ("normalized Raman intensity") and whether σ+σ− and σ−σ+ share one normalization is not stated; DoCP depends on their ratio, so this matters for the numbers but not for the trend.

**Alternatives.** (1) Drift of the laser spot or focus during the sweep: would not give a monotonic sigmoid tied to Vg, and would affect both configurations similarly. (2) Laser heating: not excluded (no power given), but would not depend on Vg sign. (3) Hysteresis from trapped charge in SiO2: would shift the curve along Vg but not create it.

**Standard practice.** P-34: forward and backward sweeps and leakage are expected for a gate-dependence claim; the claim itself is about one sweep, which is shown.

**Strongest reading.** As written, for one device and one sweep.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e, 5f1

### E-04: gate-induced C2,1 frequency shift is consistent with doping-modified interlayer coupling

**Claim (verbatim).** "The accompanying small phonon-frequency shift is consistent with gate-modified interlayer coupling through carrier doping.[50]" (p. 9)

**Internal evidence.** In Fig. 5e the C2,1 peak position moves by roughly 1 cm⁻¹ or less across the Vg range (read from the colour maps); no fitted positions are given. [50] reports a doping-induced blue shift of interlayer modes in 3R-MoS2 under electric-double-layer gating [C-009], a different material and a much larger doping range than a SiO2 back gate. Note that this sentence attributes part of the gate response to carrier doping, while E-06 attributes the DoCP change to potential redistribution; the two are not separated (see E-06).

**Strongest reading.** A small shift is seen and doping-modified interlayer coupling is one possible cause, supported only by analogy.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e; C-009
- **Would settle it:** Fitted C2,1 position versus Vg with uncertainties and the estimated carrier density.

### E-05: calculated and measured gate dependences agree, in "closely analogous resonance regimes"

**Claim (verbatim).** "Although the experimental and calculated cases differ in absolute twist angle and excitation energy, they were intentionally chosen to lie in closely analogous resonance regimes, as evidenced by their very similar zero-field DoCP values (see Fig. S9). Under these conditions, the calculated DoCP ... agrees well with the experimental trend." (p. 9)

**Internal evidence.** Experiment: 8.0°, 1.58 eV. Calculation: 13.2°, 2.32 eV. Fig. 5f2 (calculated) runs from ≈ −0.85 at −40 V to a maximum of ≈ +0.5 near +20 V and ≈ +0.4 at +40 V; Fig. 5f1 (measured) from ≈ −0.9 to ≈ +0.5, saturating. The overall sign change and range agree; the measured zero crossing is near −10 V, the calculated one near −5 to 0 V (read from the figures). The justification for comparing these two cases is that their zero-field DoCP values are similar (Fig. S9, not supplied). That is a weak criterion: the paper's own Fig. 5b1 shows the DoCP of one sample passing through any given value between −0.9 and +0.9 at two or more excitation energies with different local slopes, so equal zero-field DoCP does not establish an equivalent position within the resonance, nor an equal response to a shift of the bands. Why the 8.0° device was not calculated at 8.0° and 1.58 eV is not explained.

**Literature.** Gate-induced redistribution in tMBG [C-008] supports the general mechanism, not the specific match.

**Alternatives.** The agreement could be a coincidence of choosing a calculated case whose DoCP happens to increase with Vg; with only one calculated case, nothing tests this. A calculation at 8.0° and 1.58 eV, or at several Eex for 13.2°, would.

**Standard practice.** P-35: a calculation that tests the interpretation should be done for the measured structure; P-33: the hBN-covered device and the calculation's dielectric environment are not compared.

**Strongest reading.** A calculation at a different twist angle and excitation energy, with similar zero-field DoCP, shows a qualitatively similar gate trend; it does not show that the measured device's trend is reproduced.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5f1, 5f2, Fig. 5b1, p. 9
- **Would settle it:** The same calculation for the measured structure (8.0°, 1.58 eV), or at several Eex for 13.2° showing the trend is robust within the resonance window.

### E-06: gate-induced interlayer potential redistribution enables substantial and reversible in situ modulation

**Claim (verbatim).** "while gate-induced interlayer potential redistribution enables substantial and reversible in situ modulation." (Abstract)

**Internal evidence.** "Substantial ... in situ modulation": shown, a change of DoCP by ≈1.4 (from −0.9 to +0.5) in one device (E-03). "Reversible": the main text shows one trace per configuration (Fig. 5e, 5f1); no backward sweep, no repeated cycling and no return to the starting value is shown, and sweep conditions are not stated (P-34). Electrostatic back-gating through SiO2 is ordinarily reversible, so reversibility is plausible, but it is asserted, not shown. "Gate-induced interlayer potential redistribution" as the cause: supported by [48], [49] in general (E-01) and by one calculation at a different θ and Eex (E-05). The gate also dopes the stack (the paper itself attributes the frequency shift to doping, E-04; [49] notes the gate does both [C-008]); the calculation includes only the Stark term, so doping-related effects on the resonance (for example on the relevant transition energies or matrix elements) are not separated from the potential redistribution.

**Literature.** C-007, C-008 support the general mechanism of field-induced layer asymmetry in twisted graphene stacks.

**Alternatives.** Carrier doping (Fermi-level shift, change of screening or of electron-phonon coupling) contributing to the DoCP change: not separated. Trapped-charge hysteresis: not checked.

**Standard practice.** P-34: forward and backward sweeps; P-29: separate doping from field (for example with a dual-gated device holding doping fixed while varying the field).

**Strongest reading.** Back-gating changes the C2,1 DoCP substantially and in situ in one device, and the change is consistent with gate-induced layer-asymmetric potentials; reversibility and the separation from doping are not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e,f; p. 9; C-008
- **Would settle it:** Forward and backward Vg sweeps (and repeated cycles) of the DoCP; ideally a dual-gated device separating field from doping.

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-06 (F-01)
- Registry changes made in this phase: none
