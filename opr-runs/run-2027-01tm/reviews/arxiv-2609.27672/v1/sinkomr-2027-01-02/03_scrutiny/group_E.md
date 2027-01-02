# Phase 3: Group E, Core levels and interface

### E-01: Te 4d shift

**Check.** Peak markers read at about 39.90 and 40.05 eV: a shift of 0.15 ± 0.04 eV, with a visibly broader multilayer peak. No fit or energy calibration is reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shift and broadening are visible.

### E-02: Te 4d shift read as p-type

**Claim (verbatim).** "This trend is consistent with the stronger intrinsic p-type character of thicker SnTe, for which Sn vacancies are known to act as acceptor defects [29–31]." (p.4)

**Internal evidence.** Core-level binding energies are referenced to E_F. More holes move E_F down and, for a rigid shift, move all core levels to lower binding energy. A study of SnTe reports exactly this: fewer Sn vacancies move both Sn and Te core levels to higher binding energy [C-007]. Here the more p-type film would have the higher Te 4d binding energy, and Sn 4d barely moves. The rigid-shift expectation is therefore opposite to the observation.

**Literature.** [29] and [31] (abstracts) support Sn vacancies as acceptors [C-008], [C-009]; they do not address this core-level direction.

**Alternatives.** A local chemical shift of Te next to vacancies (the model of Fig. 4f) can raise binding energy, and is the authors' implicit route; it predicts a separate component, not a rigid shift of the whole peak, and no fit is shown. Screening by the substrate in the monolayer, or a different structural phase, would also shift Te.

**Standard practice.** Component fits with vacancy-adjacent Te identified, and the valence-band shift between films quantified (P-27).

**Strongest reading.** Sn vacancies make SnTe p-type; the Te 4d shift is not by itself evidence for more of them.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b; C-007
- **Would settle it:** Fitted Te 4d and Sn 4d components with a common energy reference, plus the rigid valence-band offset.
- **Summary:** A rigid shift from more holes would have the opposite sign.

### E-03: Multilayer more p-type

**Claim (verbatim).** "multilayer SnTe exhibits a more ringlike momentum-space distribution, interlayer-split valence bands, and a stronger p-type character" (Abstract)

**Internal evidence.** The ringlike map and split bands stand (D-01, D-02); this block judges the added p-type statement, on which the sentence turns. The paper says the maximum is near E_F in both films (p.4), which gives no difference. In Fig. 3 the thick film's bands visibly reach E_F and the thin film's do not, which favours more holes or states near E_F in the thick film, but different bands are being compared. The conclusion cites core levels too, where the sign is wrong for a rigid shift (E-02). No carrier density or Fermi surface area is extracted.

**Literature.** A STM review gives Sn-vacancy densities of 10^20–10^21 cm⁻³ in the cubic-derived phase and 10^17–10^18 cm⁻³ in the layered phase [C-001], so a thicker film containing the former would be more p-type.

**Alternatives.** Matrix-element and coverage differences can make states near E_F visible in one film only.

**Standard practice.** Fermi-surface area or a rigid valence-band offset with uncertainty (P-18).

**Strongest reading.** Thicker SnTe is plausibly more hole doped, on the valence spectra and earlier STM; these measurements do not show it through the core levels.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.4; Fig. 3e,f; Fig. 4a; C-007
- **Would settle it:** Luttinger count or valence-band offset for both films.
- **Summary:** Plausible from literature and spectra, but not quantified and not shown by core levels.

### E-04: Sn 4d line shape

**Claim (verbatim).** "its linewidth is slightly broader toward the low-binding-energy side in the monolayer [Fig. 4(b)]" (p.4)

**Internal evidence.** In Fig. 4(b) the monolayer trace lies above the multilayer trace between the doublet and stays raised, nearly flat, out to 23.5 eV, about 1 eV below the 5/2 peak, where the two traces coincide on the other side (27 eV). A broader line would decay; a step like this is what a different background gives. No background subtraction or fit is described.

**Literature.** None needed.

**Alternatives.** Inelastic or secondary background differences, normalisation offset, or a weak extra component such as excess Sn. None is excluded.

**Standard practice.** Background-subtracted fits with widths and asymmetry (P-27).

**Strongest reading.** The two Sn 4d traces differ in their low-binding-energy baseline.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** Background-subtracted Voigt fits of both Sn 4d spectra.
- **Summary:** The difference looks like a baseline offset; no width is extracted.

### E-05: Graphene Dirac cone

**Claim (verbatim).** "Within the uncertainty of the present analysis, no clearly resolvable shift of the graphene Dirac cone is established." (p.4, Fig. 4(c),(d))

**Internal evidence.** The dashed markers (≈0.14 and 0.12 eV) are EDC maxima at K, not the Dirac point: the branches cross near 0.45 eV, as expected for graphene on SiC, where E_F − E_D = 0.45 eV [C-010]. The reviewer fitted two Lorentzians to MDCs of the embedded images between 0.65 and 0.98 eV. Branch separations at equal energies differ by −4 to +6 pixels with a mean near zero (≈0 ± 0.015 eV at a common velocity); free linear fits put the crossing at 0.47 (bare) and 0.42 eV (with SnTe). So a shift larger than about 0.05 eV is not present.

**Literature.** [C-010].

**Alternatives.** Momentum scale assumed identical in the two panels.

**Standard practice.** State the MDC-derived E_D and its uncertainty.

**Strongest reading.** As claimed; the better evidence is the cone branches rather than the marked peaks.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d; C-010
- **Summary:** Holds on the cone branches (within ~0.05 eV), although the marked energies are not the Dirac point.

### E-06: Charge transfer bound

**Check.** With n = E_D²/(π(ħv)²), ħv = 6.6 eV Å, moving E_D from 0.47 to 0.42 eV changes n by about 3×10¹² cm⁻² (1.6 to 1.3×10¹³). That is about 0.003 electron per SnTe formula unit (≈1×10¹⁵ cm⁻²), so 'not substantial' holds. The paper does not give the bound.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Any transfer is at most a few 10¹² cm⁻².

### E-07: Interfacial electrostatic screening

**Claim (verbatim).** "modifying the local interfacial electrostatic environment in the monolayer limit" (Abstract)

**Internal evidence.** The chain is: no resolvable graphene Dirac shift (so no average charge transfer), plus a Sn 4d line shape "slightly broader" in the monolayer, therefore "more likely a weak local screening" (p.4). The first is a null and the second is not shown to be a width (E-04). Fig. 4(f) is a schematic. The main text words this as a suggestion; the abstract and conclusion state it as shown.

**Literature.** No cited work is offered for the effect.

**Alternatives.** Background differences; Sn vacancies or excess Sn; a phase-dependent chemical shift. The monolayer's 0.15 eV lower Te 4d binding energy would be compatible with extra final-state screening, but Sn 4d moves by only about 0.03 eV and the paper assigns the Te shift to doping.

**Standard practice.** A quantity that screening predicts (rigid shift of all film core levels with thickness, Auger parameter, or DFT with graphene) measured or computed (P-11).

**Strongest reading.** A conducting substrate may screen the adjacent layer, as physics would suggest; these data do not show it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p.4; Fig. 4b,c,d
- **Would settle it:** Thickness series of both core levels with fits, and an Auger parameter or slab calculation with graphene.
- **Summary:** The only positive evidence is an unfitted line-shape difference that looks like background.

### E-08: Graphene stabilizes the monolayer

**Claim (verbatim).** "graphene is not a passive support for ultrathin SnTe, but actively stabilizes and renormalizes the monolayer limit." (p.4)

**Internal evidence.** Orientation selection is shown (A-05). No measurement or calculation compares stability with and without graphene. The paper's own DFT finds the puckered layer favoured without any substrate (Table I), and its account of graphene is that it reduces the puckering (p.3), so "interface-stabilized puckered limit" has no support for "stabilized".

**Literature.** Monolayer SnTe has been grown on graphene with van der Waals bonding [C-001].

**Alternatives.** The layer is intrinsically puckered and graphene mainly sets orientation.

**Standard practice.** A second substrate or a substrate-inclusive energy calculation (P-7).

**Strongest reading.** Graphene influences domain orientation; it may affect the distortion amplitude.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; p.3; Fig. 2d
- **Would settle it:** Adsorption and distortion energies with graphene in the cell, or a substrate comparison.
- **Summary:** Orientation is affected; stabilization is not tested.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
