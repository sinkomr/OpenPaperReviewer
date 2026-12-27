# Group F: Cross-wafer comparison and significance

Re-read for this group: p.2 para 1, p.10 para 1 to p.11 para 1; S3 (sensitivity), S4, Table S1; Fig. 4(a) inset.

### F-01: The 30 meV sample has higher residual bulk resistivity than the 39 meV sample

**Claim (verbatim).** "The sample with the smaller calculated inverted gap of 30 meV exhibits a higher residual bulk resistivity than the sample with a 39 meV gap (Table S1, Supporting Information)." (p.11)

**Internal evidence.** Table S1: wafer A Hall bars 5.9 and 5.8 MΩ/□; wafer B Hall bar 3.3 and Corbino 2.9 MΩ/□; no uncertainties. S3 states for the same wafer-A devices at the same Vg,min = −5 V: "Near the charge neutrality point, σb drops below the sensitivity of the fit, about 0.2 µS". 0.2 µS corresponds to 5 MΩ/□, so 5.9 and 5.8 MΩ/□ (σb ≈ 0.17 µS) lie at or below the stated resolution: they are not resolved values, though they do imply ρb ≳ 5 MΩ/□. The wafer-B Hall-bar value (σb ≈ 0.30 µS) is just above that floor. The direction of the difference therefore holds if the floor is taken as a lower bound, but its size (≈2×) is not measured. Two devices per wafer; the wafers also differ in buffer layers (S1) and the comparison mixes fitted (Hall bar) and direct (Corbino) values. The paper itself says the comparison "does not isolate the influence of gap size".

**Literature.** Ref. [19] found bulk σb varying from 1 × 10⁻² to 1 µS·µm between devices from one wafer [C-001] (the unit is printed so), a spread far larger than a factor of two.

**Alternatives.** Wafer-to-wafer differences in defect density, buffer and growth; device-to-device spread; fit sensitivity limit. None is excluded.

**Standard practice.** Report uncertainties and the detection limit next to the values; compare several devices per wafer (P-12, P-13, P-28).

**Strongest reading.** In these four devices at 4.2 K, the wafer-A (30 meV) Hall bars have bulk resistivity at or beyond the fit's detection limit (≳5 MΩ/□), and the wafer-B (39 meV) devices 2.9–3.3 MΩ/□; the larger gap did not give higher bulk resistivity here.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: S3 (fit sensitivity ≈0.2 µS); Table S1; S1
- **Would settle it:** Give Table S1 with uncertainties and detection limits, for several devices per wafer, ideally at 30–80 K where σb is resolved.

### F-02: Multiprobe agrees with Corbino on wafer B

**Check.** 3.3 (Hall bar, fit) and 2.9 MΩ/□ (Corbino, direct) on the same wafer agree within ≈13 %, without uncertainties. As a single cross-check it supports the multiprobe extraction at this level, as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-03: Complementary routes that simultaneously strengthen edge transport and bulk insulation

**Claim (verbatim).** "We demonstrate that dielectric engineering and electrostatic control provide complementary routes to simultaneously strengthen edge transport and bulk insulation in InAs/GaInSb/InAs trilayer quantum wells." (abstract)

**Internal evidence.** Dielectric engineering: shown only for edge transport, in one pair of devices (B-06, C-01); Table S1 gives the same bulk resistivity for the SiO₂/Si₃N₄ and HfO₂ Hall bars on wafer A (5.9 vs 5.8 MΩ/□), so no bulk benefit of the dielectric is shown. Gate training: raises λ in the wafer-A Hall bars at 4.2 K (B-05), and raises ρb in the wafer-B Corbino (D-02). Edge and bulk improvements were measured on different devices and wafers, with optimal Vg,min of −5.5 V and −1.5 V for λ and −0.5 V (or −1 V in another cooldown) for ρb. No device shows both improvements at once, so "simultaneously" is inferred.

**Literature.** Gate training improving QSH edges is established in HgTe [C-008].

**Alternatives.** Different devices and wafers could respond to training differently; whether one training state optimises both channels in one device is open.

**Standard practice.** Measure edge and bulk in the same device or same-wafer devices with the same history (P-8, P-9).

**Strongest reading.** Gate training improved edge transport in two Hall bars and bulk insulation in one Corbino disk on another wafer; one HfO₂ Hall bar showed longer λ than one SiO₂/Si₃N₄ Hall bar. Both are routes worth pursuing; their simultaneous action and the dielectric's effect on the bulk are not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-06, D-02
- **Basis:** paper: Table S1 (5.9 vs 5.8 MΩ/□); S1 (devices and wafers); Figs. 2, 4
- **Would settle it:** Measure λ and ρb together, at several temperatures, on Hall bars and Corbino disks from one wafer and both dielectrics, with the same training history.

### F-04: A promising route toward robust operation at 77 K and above

**Claim (verbatim).** "These findings highlight two approaches to optimizing quantum spin Hall transport beyond band-gap engineering, offering a promising route toward robust operation at 77 K and above." (abstract)

**Internal evidence.** All edge data are at 4.2 K. At 80 K the trained ρb,max is ≈0.02 MΩ/□ (Fig. 4a inset). For the 30 µm × 20 µm Hall-bar section this gives a bulk resistance of ≈30 kΩ, against an edge resistance of order 75 kΩ (λ = 5.2 µm at 4.2 K): the bulk would carry most of the current. For short devices the bulk resistance could still exceed the edge resistance. The 60 % gain at 80 K (partly sweep-direction, D-02) is small next to the ≈250-fold fall in ρb,max from 4.2 to 80 K. "Promising route" is a qualitative outlook, and no device operating at 77 K is reported.

**Literature.** Ref. [12] states that for quantization "the bulk resistance must still exceed the helical edge resistance" and reports QSH in this platform up to 60 K, with hysteresis preventing higher temperatures [C-004]. The direction of the improvements here matches what that work identifies as limiting.

**Alternatives.** Not applicable (significance claim).

**Standard practice.** A significance claim about 77 K operation would normally rest on transport at or near 77 K in a QSH device, or on a quantitative projection (P-9).

**Strongest reading.** The paper shows improvements in the direction needed for higher-temperature QSH operation, with a bulk gain of ≈60 % that remains at 80 K; whether this brings 77 K operation within reach is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-03, D-02
- **Basis:** paper: Fig. 4(a) inset; Fig. 2; C-004
- **Would settle it:** Edge and bulk transport at 60–80 K in a trained, short HfO₂-gated QSH device, with the edge fraction of the current.

### F-05: Electrostatic disorder limits both channels

**Claim (verbatim).** "Taken together, the improvements in edge transport and bulk insulation suggest that electrostatic disorder plays an important role in limiting both transport channels in quantum spin Hall insulators" (p.10)

**Internal evidence.** Rests on training changing both channels (B-05, D-02) and on the hopping analysis (E-06). Training changes trapped charge and therefore disorder, but it also changes the vertical field at the CNP (the CNP shifts by several volts, Fig. 1), which the paper notes (p.2) modifies the band structure; for the bulk, the unchanged Egap (D-04) argues against a band-structure explanation, but for the edges this is not tested.

**Literature.** Ref. [21]: puddle formation from impurity potential is "the major obstacle" in HgTe QSH [C-008]; consistent.

**Alternatives.** Vertical-field effects on the edges; device-to-device variation. Not excluded.

**Standard practice.** A hedged synthesis ("suggest").

**Strongest reading.** The results are consistent with electrostatic disorder limiting both channels; this is a reasonable hypothesis, not a demonstration.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-08, D-05
- **Basis:** paper: Fig. 1 (CNP shift); p.2 (field modifies band structure); Fig. 4(c)
- **Would settle it:** Separate field and trapped-charge effects with a dual-gated device.

### F-06: Material quality is the main limiting factor near 77 K

**Claim (verbatim).** "While the gap energy still is important to maximize for higher-temperature operation, the main limiting factor to at least achieve the quantum spin Hall effect reproducibly around the temperature of liquid nitrogen (T = 77 K) is the material quality in these systems." (S4)

**Internal evidence.** Based on Table S1 (four devices, two wafers, values at 4.2 K, wafer-A values at the fit's detection limit; F-01). Material quality is not measured or defined (no defect densities, mobilities or growth comparisons). No data at 77 K enter the comparison.

**Literature.** Ref. [12] attributes its 60 K limit to device-to-device variation in residual bulk conductivity, hysteresis and the moderate gap [C-004], which partly agrees.

**Alternatives.** Gap size, hysteresis, buffer design; not excluded.

**Standard practice.** Would need systematic variation of gap at fixed quality, or of quality at fixed gap, measured near 77 K.

**Strongest reading.** At 4.2 K, the wafer with the larger calculated gap did not have higher bulk resistivity in these devices.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** F-01
- **Basis:** paper: Table S1; S4
- **Would settle it:** Bulk resistivity at 60–80 K for wafers that differ in gap but share buffer and growth conditions, with an independent measure of defect density.

### F-07: QSH transport near 77 K remains rare

**Check.** Ref. [9] reports QSH in monolayer WTe₂ "at temperatures up to 100 kelvin" [C-007] and Ref. [12] up to 60 K in this platform [C-004]; that few such demonstrations exist is a fair summary of these and the paper's other citations.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group F summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
