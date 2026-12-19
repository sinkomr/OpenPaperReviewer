# Group E: Displacement-field tuning

### E-01: The D = −105 mV/nm map differs from D = 0

**Check.** Fig. 3e differs visibly from Fig. 3b. At 6-8 T the dominant feature is negative near n ≈ 0-0.1 ×10^12 cm^-2, with a positive feature at n ≈ −0.1-0. At D = 0 this region is dominantly positive at n ≈ 0.1-0.25. The low-field striped features have different signs and lie lower in field. The colour scales differ (±0.5 vs ±0.3 kΩ), and both are labelled. "Representative" is not explained, since only one non-zero D map is shown (P-16), but the maps do differ as the claim says.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: Magnitude and sign of hysteresis are tuned by D

**Claim (verbatim).** "the magnitude and sign of the hysteresis are tuned by the displacement field" (Abstract)

**Internal evidence.** Two hysteresis maps are shown, at D/ε0 = 0 and −105 mV/nm (Fig. 3b,e). Between them, the sign of ΔRxy in the 6-8 T window reverses in parts of the n range, and the low-field features change sign. The magnitude also changes: the colour range needed rises from ±0.3 to ±0.5 kΩ, though both saturate. The density positions of the features shift as well, so a "sign change" means a change in the sign pattern near the crossing region, not a reversal at a fixed (n, B) point. With two D values, "tuned" means changed by D. Continuity, monotonicity and reversibility in D are not shown. D was set by dual gating at fixed n (Methods), so the change is attributable to D. One device.

**Literature.** D-tuned hysteresis in Bernal tetralayer graphene, from a single-band mechanism at zero field, is reported in [C-002]: "BTG AHE is switched on by a displacement field". The dependence of hysteresis on D is plausible in Bernal multilayers generally.

**Alternatives.** A different cooldown or history between the two maps could change the hysteresis. The paper does not state whether the maps came from one cooldown, though the D-dependence of the Gxx maps (Fig. S3) shows that D does move the crossings. Gate-sweep hysteresis or charge trapping when D is changed: not discussed.

**Standard practice.** A sequence of D values, including positive D, and a return to D = 0 to check reversibility (P-7, P-16).

**Strongest reading.** At one non-zero D, the magnitude and sign pattern of the field-sweep hysteresis differ markedly from D = 0 in one device. This is the claim in its minimal form.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3e; Methods (dual gating); C-002

### E-03: "As expected from the subband LL ordering determined in compressibility"

**Claim (verbatim).** "as expected from the subband Landau-level ordering determined in compressibility measurements." (Abstract)

**Internal evidence.** No compressibility was measured at finite D in a device with independent D control. The single-gated devices give one D(n) trajectory, and the text states that "the dual-gate geometry precludes SET compressibility measurements" on D3. The finite-D LL diagram (Fig. 3g) was built by "shifting the D = 0 levels according to the evolution of the longitudinal conductance maps with D", and the Gxx maps shown are at D/ε0 = 61, −50 and −78 mV/nm (Fig. S3), not at −105 mV/nm. The Methods say these Gxx data "cannot distinguish between subband phase transitions with negative compressibility and standard LL crossings". So the ordering at −105 mV/nm is not "determined in compressibility measurements": it is inferred from transport and then used to interpret the hysteresis. The interpretation of sign changes also relies on the unsupported sign mapping of D-07. The D = 0 ordering does come from compressibility, but from a single-gated device (B-05). No prediction made before the hysteresis data, of the form "at −105 mV/nm the signs should reverse here", is presented, so "as expected" is reconstructed after the fact.

**Literature.** [C-005] shows that D moves LL crossings in Bernal trilayer graphene, which supports the general premise. It does not give the pentalayer ordering.

**Alternatives.** Other D-induced changes, such as hybridization of M with the bilayer-like bands, which [C-005] notes for trilayers, or changes in interaction-driven splittings, could rearrange the hysteresis without the specific reordering proposed.

**Standard practice.** An LL diagram at the same D, computed from the band model with the layer potential, or measured; and a sign rule (D-07) (P-9, P-10).

**Strongest reading.** The D-induced changes in hysteresis can be accommodated by a qualitatively shifted LL diagram whose shifts are inferred from transport at nearby D. This narrower form stands.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5; Methods "Displacement-field-dependent transport"; Fig. 3g, S3; C-005
- **Would settle it:** a Hartree LL fan computed at D/ε0 = −105 mV/nm with the Methods parameters, combined with a sign rule for ΔRxy, predicting the Fig. 3e pattern; or compressibility at finite D in a device whose D can be set independently.

### E-04: Valley-splitting change of (b,−1) and K/K′ exchange in (B,1)

**Claim (verbatim).** "The two features are consistent with a change in the valley splitting of (b, −1) and with the opposite orbital magnetic moments of the two valleys. Second, both low-field features reverse sign, suggesting that the (K′) and (K) levels in (B, 1) exchange their energy order." (pp. 4-5)

**Internal evidence.** The sign reversals are observed (E-01, E-02). Reading them as valley reordering requires the sign mapping (D-07, Unsupported) and the finite-D diagram (E-05, partial). The valley-splitting change of (b,−1) has independent support from the ν = 4 state in Fig. S3 (the low-field ν = 4 emerges at D ≠ 0; Methods), which is a point in its favour.

**Strongest reading.** A larger (b,−1) valley gap at finite D is independently suggested by the ν = 4 gap in Gxx. The exchange of K/K′ order in (B,1) is a hypothesis that fits the sign reversal under an unstated sign rule.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e-g, S3; Methods
- **Would settle it:** a sign rule for ΔRxy (as for D-07), plus temperature-activated gaps of the relevant states at D = 0 and at finite D.

### E-05: Finite-D LL diagram from Gxx maps

**Claim (verbatim).** "Because the dual-gate geometry precludes SET compressibility measurements on this device, we construct the LL diagram by shifting the D = 0 levels according to the evolution of the longitudinal conductance maps with D [20] (Fig. S3)." (p. 5)

**Internal evidence.** The Methods describe the logic. The boundaries of the weak-QH crossing region (grey dashed lines in Fig. S3a-d) and the low-field and high-field ν = 4 states constrain the relative energies. Fig. S3e,f give schematic diagrams for D > 0 and D < 0, while Fig. 3g is for −105 mV/nm, outside the set of measured Gxx maps (Q-5). Fig. S3 confirms the qualitative observations: the crossing region widens at 61 mV/nm, and the low-field ν = 4 state becomes visible at −50 and −78 mV/nm. This is a reasonable qualitative method, but it gives orderings, not energies. Both the D = 0 starting diagram (from D1, where D ≠ 0 at finite n) and the extrapolation to −105 mV/nm add uncertainty that is not stated.

**Literature.** [C-005] maps crossings vs D in trilayer graphene and determines the interlayer potential from crossing points, which is a quantitative version of this method.

**Strongest reading.** A qualitative ordering of the (b,−1), (b,0) and (B,1) levels at negative D, consistent with the Gxx evolution at −50 and −78 mV/nm.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S3; Methods; C-005
- **Would settle it:** Gxx at −105 mV/nm and a band-model fit of the crossing boundaries vs D, as in [20].

### E-06: Lower boundary of hysteresis moves to lower field

**Check.** The cluster of small striped hysteresis features sits at ~5.0-5.8 T at D = 0 (Fig. 3b,c) and at ~4.5-5.3 T at −105 mV/nm (Fig. 3e,f), a downward shift. In both maps, however, some features reach the bottom edge of the plotted range (≈4.6 T at D = 0, 4 T at −105 mV/nm), so the lowest boundary at D = 0 is not resolved. For the cluster near the subband transitions, the shift is visible.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03 (F-03, F-04)
- Registry changes made in this phase: none
