# Review of "Gate-tunable electronic properties of epitaxial Bi (111) films using a printable hexagonal boron nitride ionogel"

| | |
|---|---|
| Paper | arXiv:2608.07900v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a printed hBN ionogel gate at ±0.4 V changes the Hall conductivity of a 30 nm and a 16 nm Bi(111) film, and argues that the sign of the change rules out a rigid-band shift and points to a gate-tuned Rashba coupling. The raw effect is clear: the compensation field and low-field slope move monotonically with gate voltage, and the 16 nm device becomes hole-like at all fields at +0.4 V. The interpretation is not established. No measurement probes band structure or spin splitting, the polarity convention and leakage are not reported, reproducibility is stated but not shown, and the plotted electron densities (about 10¹⁴ cm⁻²) cannot reproduce the plotted Hall curves. Two smaller errors: the stated high-field limit is reversed, and one comparison of high-field slopes is the opposite of what Fig. 2b shows.

**In plain language.** The authors put a thin printed gel on two bismuth films and applied less than half a volt. The way the films respond to a magnetic field clearly changed. Why it changed is not yet shown, and some of the numbers derived from the data do not fit the data.

## 2. What the paper establishes

- Smooth, (111)-oriented Bi films on GaAs (A-01, A-02).
- A sign-changing, nonlinear Hall conductivity showing both electron-like and hole-like carriers (B-01).
- At 5 K, ±0.4 V through the ionogel moves the compensation field of the 30 nm device from about 3.0 T to 1.45 and 4.0 T (B-03) and changes the low-field slope on both devices (B-04, B-07).
- The 16 nm device has a smaller electron-like response than the 30 nm one at 0 V (B-06), and at +0.4 V its Hall slope is positive at all measured fields (B-08), up to 40 K (D-01).
- The electron-like response grows on heating (D-03); the two devices respond differently (B-11).
- The cited statements on 5 nm films and on the usual gating sign hold (B-10, E-05), and no earlier study of this kind was found (F-01).

## 3. Main problems

### 3.1 Critical

#### I-1: Non-rigid bands and Rashba tuning are not shown (E-02; also E-04, Major)

The abstract states that the data indicate a non-rigid band response and gate-tunable Rashba coupling. The support is that the simplest rigid-band picture gives the other sign, plus a model in which surface hybridization is switched on or off, which is not a calculation of what a ±0.4 V gate does. No quantity measured here is sensitive to band dispersion or spin splitting, and no hole density is determined at any gate voltage (p.8 says it cannot be). The text itself says which gate polarity strengthens the Rashba term is hard to determine (p.9), yet says the data "strongly" indicate a Rashba-field mechanism (p.10). It hedges elsewhere ("plausible", "possible", "likely"), but the abstract does not. The mechanism may be right; it has not been shown. Resolving it needs gate-dependent quantum oscillations, photoemission under bias or a spin-splitting probe.

### 3.2 Major

#### I-2: Alternatives to non-rigid bands are not excluded (A-03, E-01)

The sign argument assumes a polarity convention that is not stated, fixed mobilities (Fig. 4b shows μ_e changing) and purely electrostatic action. Ionic-liquid gating can act by surface electrochemistry, as shown for gold films [C-009]. Reproducible modulation is stated (p.5) but no return to 0 V is shown; leakage, induced charge and the temperature at which Vg was set are not reported. A wiring statement, gate loops back to 0 V and a joint n, μ fit would settle much of this.

#### I-3: Fitted densities and mobilities do not fit the data (C-02)

For the 16 nm film at 0 V, Fig. 4b,c (n_e = 4.3×10¹⁴ cm⁻², μ_e = 2370 cm²/Vs) imply, in the paper's own two-band expression, an electron term of slope en μ² ≈ 3.9×10⁻² Ω⁻¹/T. The measured net slope is about 9×10⁻⁷ Ω⁻¹/T (Fig. 4d), a factor of 4×10⁴ smaller. The electron sheet resistance would be about 6 Ω. Earlier ungated 16 and 32 nm films of the same growth give 3.5×10¹¹ to 1.0×10¹² cm⁻² [C-001, read as preprint], and photoemission gives 5.5×10¹² cm⁻² for the Bi(111) surface electrons [C-002, abstract]. Replacing 10¹⁴ by 10¹¹ would still leave a mismatch of about 40 with the slope. The fits, their units and constraints need to be shown or redone.

#### I-4: Electrons are not shown to be entirely removed (B-09)

At +0.4 V and 5 K the 16 nm curve is hole-like in sign, but its low-field slope (about 2×10⁻⁶) is smaller than at 5–7 T (about 3.5×10⁻⁶ Ω⁻¹/T), a negative slope returns at 50 K, and Fig. 4b,c keep finite electron parameters. "Net hole-like" is established; "suppresses the electron contribution entirely" is not.

#### I-5: The model's link to the films is not shown (E-03)

Fig. 3b,c show new contours when hybridization is on, but a density-of-states map does not show carrier type, no parameters or pocket areas are given, and the slab is about 2.4 nm thick against 16 and 30 nm films. Real Bi(111) surfaces have six Γ–M hole pockets without any gate [C-002, abstract; C-001].

#### I-6: A general gating method is not yet established (F-02)

Two devices of one material, with reproducibility stated but not shown and no leakage data, do not establish a "powerful approach" for topological semimetals.

## 4. Minor and cosmetic points

- The high-field limit is stated as μB ≫ 1 (p.8) (C-01). A carrier's term there falls as n/B; a linear term with coefficient en_hμ_h² needs μ_hB ≪ 1, and how the electron term was removed is not said. No value from this fit is reported.
- The high-field slope at +0.4 V is not enhanced in the 30 nm device (B-05). Traced from Fig. 2b between 4 and 5.9 T, it is 0.81, 0.97 and 1.15 (±0.04) ×10⁻⁵ Ω⁻¹/T for +0.4, 0 and −0.4 V: the +0.4 V curve is higher but less steep. In the 16 nm device the +0.4 V slope is slightly the largest.
- No saturation data beyond ±0.5 V (A-04).
- The M-point assignment is a hypothesis in the cited work (B-02).
- The low-field slope fixes the difference of hole and electron terms, not the electron term (C-03).
- At 75 K neither the 0 V nor the −0.4 V curve crosses zero within 7 T, contrary to "irrespective of temperatures" (D-02).
- Excitation "across the gap" is not demonstrated (D-04).
- The ungated 16 nm device differs strongly from the ungated 16 nm film of ref. [17] (B* ≈ 2.2 T against no crossing to 14 T; σxy one to two orders smaller, read from plots; that source read as a preprint). The effect of printing the gel on the film should be shown.
- Wording and labels: Fig. 3 caption colours and panel letters disagree with the figure; "Fig. 2c" does not exist; the thick film is 30 nm in places and 32 nm in the Fig. 4 caption; "1 bilayer = 0.39Aº" should be about 3.9 Å; the Fig. 2a scale bar reads "500 nm" but device dimensions imply 500 µm; the two-band formula has e twice and an inconsistent sign label; conductivity formulas give 3D units against per-square axes; Fig. 2b's caption mentions only the black curve; the arXiv listing abstract says "less than 0.4 V" and "gat tunable".
- No data or code statement.

## 6. References

Refs. [17], [13], [8], [27] and [18] support what they are cited for ([17] for the M-point assignment only as a hypothesis; [13], [18] read as abstracts). [28] supports only in passing. [24] supports in part and has a published correction that was not opened. [7] and [23] could not be judged from their abstracts. Refs. [25] and [26] concern Rashba theory and were read as abstracts; neither abstract reports gate tuning of Bi. A reader would expect discussion of electrochemical gating mechanisms [C-009].

## 7. Methods

Structural characterization is sound. B* and slope signs and trends are readable directly from the curves. The weak points are the gate characterization (no polarity, leakage, loops or capacitance), the absence of raw Rxx and uncertainties, the two-band analysis, single devices with no before-and-after printing control, and an undescribed model.

## 8. What would settle the open questions

Smallest set for the Critical issue: (1) gate-dependent quantum oscillations or another probe of the Fermi surface or spin splitting. Then:
2. State the polarity and the gating protocol; show loops back to 0 V and leakage.
3. Show σxx and σxy with a joint multicarrier fit overlaid, with units and uncertainties.
4. Measure one device before printing, after printing, and after cycling.
5. Give model parameters and a field-dependent calculation at realistic thickness.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: efficient low-voltage gating coupled to surface states | established in part |
| B-01: nonlinear multiband Hall response | established |
| B-03: compensation field shifts | established |
| B-04: low-field slope evolves | established |
| B-08: positive slope at +0.4 V in 16 nm | established |
| B-09: electrons entirely suppressed | established in part |
| B-11: depends on thickness and temperature | established |
| E-01: rigid-band shift cannot explain | established in part |
| E-02: non-rigid bands, tunable Rashba | not established |
| F-02: powerful general approach | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | epitaxy from XRD | 1 | Supported | none | Medium |
| A-02 | smooth film | 1 | Supported | none | High |
| A-03 | efficient low-voltage gating | 2 | Partially Supported | Major | Medium |
| A-04 | saturation beyond ±0.5 V | 1 | Unsupported | Minor | High |
| B-01 | nonlinear multiband Hall response | 1 | Supported | none | High |
| B-02 | M-point electrons | 2 | Partially Supported | Minor | High |
| B-03 | B* shifts with Vg | 2 | Supported | none | High |
| B-04 | low-field slope evolves | 2 | Supported | none | High |
| B-05 | high-field slope enhanced at +0.4 V | 2 | Contradicted | Minor | High |
| B-06 | 16 nm baseline | 1 | Supported | none | High |
| B-07 | negative Vg steepens slope | 2 | Supported | none | High |
| B-08 | positive slope at +0.4 V | 2 | Supported | none | High |
| B-09 | electrons entirely suppressed | 2 | Partially Supported | Major | High |
| B-10 | 5 nm hole-dominated | 1 | Supported | none | Medium |
| B-11 | thickness and temperature dependence | 2 | Supported | none | Medium |
| C-01 | high-field limit | 1 | Contradicted | Minor | High |
| C-02 | fitted μ and n | 2 | Contradicted | Major | High |
| C-03 | electron weight highest at −0.4 V | 2 | Partially Supported | Minor | High |
| D-01 | hole-like up to 40 K | 2 | Supported | none | High |
| D-02 | B* at all temperatures | 1 | Contradicted | Minor | High |
| D-03 | slope grows with T | 1 | Supported | none | High |
| D-04 | carriers across gap | 2 | Partially Supported | Minor | Medium |
| E-01 | not rigid-band | 3 | Partially Supported | Major | Medium |
| E-02 | Rashba, non-rigid bands | 3 | Unsupported | Critical | High |
| E-03 | model pockets | 2 | Partially Supported | Major | Medium |
| E-04 | hole density rises | 3 | Unsupported | Major | High |
| E-05 | usual gating sign | 1 | Supported | none | High |
| F-01 | unexplored | 1 | Supported | none | Low |
| F-02 | powerful approach | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Jena et al. (doi:10.1063/5.0304277) | full_text | confirmed |
| C-002 | Ast and Höchst (doi:10.1103/PhysRevLett.87.177602) | abstract | confirmed |
| C-003 | Chen et al. (doi:10.1038/s41563-024-01894-0) | full_text | corrected |
| C-004 | Liu et al. (doi:10.1038/am.2015.110) | full_text | confirmed |
| C-005 | Katsnelson (doi:10.1038/nphys384) | full_text | confirmed |
| C-006 | Yue et al. (doi:10.1103/hptx-pw9s) | abstract | confirmed |
| C-007 | Dill et al. (doi:10.1063/5.0248998) | full_text | confirmed |
| C-008 | Kim (doi:10.1063/1.353424) | abstract | confirmed |
| C-009 | Petach (arXiv:1603.08286) | full_text | confirmed |
| C-010 | Hyun et al. (doi:10.1039/c9fd00113a) | abstract | confirmed |
| C-011 | Ast and Gierz (doi:10.1103/PhysRevB.86.085105) | abstract | confirmed |
| C-012 | Tokatly (doi:10.1103/PhysRevB.91.035403) | abstract | confirmed |

## Appendix C: Limits of this review

- No raw data; values were read from embedded figure images.
- Refs. [17], [8], [27], [28], [24] were read as preprints; [13], [7], [18], [23], [25], [26] only as abstracts. The repository copies of [13] and [18] could not be reached and the publisher refused [7].
- The correction to [24] was not opened.
- The prior-work search for F-01 was brief.
- The tight-binding calculation could not be checked.
