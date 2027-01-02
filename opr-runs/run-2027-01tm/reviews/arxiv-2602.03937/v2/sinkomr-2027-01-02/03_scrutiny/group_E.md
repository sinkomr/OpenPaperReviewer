# Group E: Structural mechanism

### E-01: Doping alone does not close the gap

**Claim (verbatim).** "In the first case, the first P layer’s bands shift downwards without any gap reduction, and bulk states remain unchanged" (p. 5, Fig. S5(a))

**Internal evidence.** Measured on Fig. S5(a): first-P-layer bands at Y near -0.56, -1.01 and -1.29 eV, so the electron-hole separation is 0.73 ± 0.03 eV against 0.71 eV before dosing (Fig. 4(g)).

**Literature.** Not applicable.

**Alternatives.** One K coverage and one adsorption site are modeled.

**Standard practice.** Adequate for the statement about this model.

**Strongest reading.** In the unrelaxed model, K gives a nearly rigid shift.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Electron and hole bands shift together in the unrelaxed slab.

### E-02: Distortion alone gives inversion

**Claim (verbatim).** "with the K-induced structural distortion retained but without K atoms, the first P layer still exhibits a band inversion" (p. 5, Fig. S5(b))

**Internal evidence.** In Fig. S5(b) the first-P-layer bands meet near Y close to 0 eV. No mirror labels, invariant or resolvable inversion depth are shown for this model, unlike Fig. S4(b).

**Literature.** Not applicable.

**Alternatives.** A touching or barely overlapping pair looks the same at this plot scale.

**Standard practice.** Label band symmetry for this model (P-4).

**Strongest reading.** The distortion alone closes the gap in DFT.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5(b)
- **Would settle it:** Mirror eigenvalues and an enlarged Y-point plot for the Fig. S5(b) model.
- **Summary:** Fig. S5(b) shows closure; an inversion is not demonstrated.

### E-03: Transition is structurally, not electronically, driven

**Claim (verbatim).** "directly proving that the observed topological phase transition is structurally driven, not electronically" (p. 6)

**Internal evidence.** Figs. S5 and S6 show, within DFT, that K-induced relaxation of the first P layer closes the gap and that charge without relaxation does not. The experimental support offered is the momentum shift of Figs. S7-S8 (E-05, not established). The supplement itself states that structural change and doping 'cannot be experimentally separated' (p. 14).

**Literature.** In LaSbTe, K deposition drives a similar surface switching that was attributed to electron doping, with the accompanying structural change inferred and left to be confirmed [C-004]. In black phosphorus K closes the gap by the Stark effect [C-003].

**Alternatives.** A surface electric field (Stark shift), K-induced disorder or intercalation, and correlation effects could contribute. The DFT test excludes the field only for one coverage, site and functional. The relaxation is itself caused by charge transfer and bonding from K.

**Standard practice.** A structural probe of the surface (LEED, surface XRD, STM) is normal for a structural mechanism (P-5, P-6).

**Strongest reading.** In the authors' DFT model, the gap closure requires K-induced relaxation of the first P layer. That the observed transition is structurally driven is a theoretical interpretation, not a demonstration.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6, p. 14, Figs. S5-S7; C-004
- **Would settle it:** A quantitative surface-structure measurement of the buried P layer before and after dosing, with the measured distortion fed into the calculation.
- **Summary:** DFT supports the mechanism; the experiment does not isolate or confirm it.

### E-04: P-P angle falls to 98.0 degrees

**Check.** Fig. S6(b,e) gives 100.5° and 98.0°. The first-layer P-P bonds also lengthen by 0.4 to 6.8%, which the text does not mention.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. S6 reports the stated angles.

### E-05: ARPES shows the lattice change directly

**Claim (verbatim).** "Beyond theoretical calculations, we provide direct experimental evidence of a subtle lattice modification in the first P layer" (p. 6, Figs. S7, S8)

**Internal evidence.** The dotted lines in Figs. S7(c) and S8(c) put the Y-Y spacing after dosing at about 0.955 of its value before (read ± 0.01). Neither plot has a momentum axis, uncertainty or fit. The DFT cell keeps the same period: from Fig. S6 bond lengths and angles, the chain repeat is 5.383 Å before and 5.387 Å after, so the calculation predicts no such shift. The Fig. S8 reference features near Γ are about 3.5 times closer together than the Y markers, so a common scale error would move them by correspondingly less.

**Literature.** Momentum conversion depends on the photoelectron kinetic energy and work function [C-008]; K deposition changes the surface potential.

**Alternatives.** A change of momentum scale or alignment on dosing (work function, local fields, sample position); estimate for a 3 eV change at about 76 eV kinetic energy: δk/k ≈ 3/(2×76) ≈ 2%, so this effect alone would cover less than half of the 4.5% read here, and the rest would need alignment, local fields or processing. Different band positions from symmetrization: the dosed map's noise is mirrored about Y. A buried layer with a 4-5% different period under an unchanged SGd layer would be incommensurate and should give replica bands, none reported.

**Standard practice.** A labeled momentum scale, a sensitive internal reference, repeats, and a structural probe (P-4, P-16).

**Strongest reading.** The plotted Y markers are closer after dosing; that this measures an in-plane change in the first P layer is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. S6, S7(c), S8(c); C-008
- **Would settle it:** LEED or surface diffraction of the dosed surface, or repeated ARPES with a calibrated momentum scale and a reference feature at large |k|.
- **Summary:** The momentum shift lacks a scale, controls and a matching calculation.

### E-06: Only first P layer changes lattice constant

**Claim (verbatim).** "only the first P layer exhibits a significant change in in-plane lattice constant, while the second and deeper layers remain essentially unchanged" (p. 14, Fig. S6)

**Internal evidence.** Fig. S6 shows the same cell box before and after. Chain repeat from the printed values: 2.279 + 2.282 + 2 × 2.256 × cos(79.5°) = 5.383 Å before; 2.433 + 2.292 + 2 × 2.377 × cos(82.0°) = 5.387 Å after; second layer 5.388 and 5.387 Å. Bond lengths and angles change; the lattice constant does not.

**Literature.** Not applicable.

**Alternatives.** A slab calculation with one periodic in-plane cell cannot give one layer its own lattice constant.

**Standard practice.** State which structural parameter changes.

**Defence.** The main text and the conclusion state the mechanism as a distortion in bond angle (pp. 5, 7; Fig. S6), not as a changed lattice constant, so they stand once the wording is corrected. What the fixed period means for the ARPES shift is judged under E-05.

**Strongest reading.** The first P layer shows a large internal relaxation (bond angle and bond length) at fixed in-plane periodicity.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S6(a-f), p. 14
- **Would settle it:** Replace 'in-plane lattice constant' with the internal coordinates that change, or give a calculation that allows a separate period.
- **Summary:** The figure's own numbers give an unchanged period.

### E-07: Perfect square net is not restored

**Check.** Fig. S10 shows intensity at the Y points and none at the X points, so the surface is still twofold. Matrix elements could also affect this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. S10 shows pockets along one axis only.

### E-08: Change confined to the sub-surface P layer

**Claim (verbatim).** "only the bands from the topmost P layer are significantly affected by K adsorption" (p. 5, Fig. 4(g,h))

**Internal evidence.** Fig. 4(g,h) and S6 show large changes in the first P layer and negligible ones in the second.

**Literature.** In LaSbTe the corresponding slab calculations also find mainly the first layer affected [C-004].

**Alternatives.** The top SGd layer also relaxes (Fig. S6(a,d)). The result is calculated.

**Standard practice.** Adequate for a model statement (P-6).

**Strongest reading.** In DFT, K adsorption affects the first P layer far more than deeper ones.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** In the slab calculation only the first P layer changes markedly.

## Group E summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-03
- Registry changes made in this phase: none
