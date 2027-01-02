# Review of "Frustrated Interlayer Coupling Creates a Higher-Order Helical Superstructure in a Twist-Bend Smectic Phase"

| | |
|---|---|
| Paper | arXiv:2611.18347v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper maps four series of bent liquid-crystal dimers and reports a new modulated smectic phase, SmCTB-mod, whose resonant x-ray pattern it explains by a double helix with a periodically modulated four-layer unit. The phase behaviour at short and intermediate chain length is well supported, and a resonant pattern unlike either neighbouring phase is shown in two long-chain compounds. The structural account is weaker than stated. Only three of the four claimed reflections are visible, and the model that carries the structure predicts a strong reflection where none is seen and the wrong order of the two weak ones. The paper's rejection of layer chirality that alternates between neighbouring layers does not follow from its own equations.

**In plain language.** The authors made a family of bent molecules and watched how they stack into layers as they cool. In a narrow temperature range they see a new kind of x-ray signal and propose a three-level twisted structure to explain it. Something new does appear to be there, but the data shown do not yet pin down that structure.

## 2. What the paper establishes

- The four series share the coarse trend with chain length (A-01). The single-helix, double-helix and especially the modulated phase are not all shown in each, and resonant data are given only for CT4O2Me; the paper notes deviations (p. 4, p. 8; Fig. 1 caption).
- For intermediate chain lengths, the sequence SmA, single-helix SmCTB-SH, double-helix SmCTB-DH, with the resonant signatures of each (A-04, B-03, B-05, B-06). The four-layer unit of SmCTB-SH is not an ideal clock (B-04).
- The twist-bend nematic pitch shortens on cooling (B-01); the intercalated phase is most stable at m = 4 (A-03).
- Long homologues have a bilayer-type layering (A-07), gain synclinic and four-layer phases (A-09, E-03), and show a window with tilt domains and no resonant signal (C-02).
- Wedge cells show registry that alternates every two bilayers in SmC4 (C-10).
- A new resonant state exists in m = 16 and 18 that one double helix cannot produce (D-02, E-06), with outer reflections stronger than the inner one (C-06). The proposed model does place four first-order reflections at the stated positions (D-04).
- The broad coverage of homologues and the supplied synthesis data are strengths.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The fourth reflection is not shown (C-05)

Fig. 3b plots four positions for m = 18, but the one at 0.032 Å⁻¹ is drawn grey, at two temperatures instead of three, without explanation. The map in Fig. 3a shows no maximum at the corresponding 2θ of about 13 deg, and Fig. S5b has only three new reflections for m = 16. No intensity profile is given. A weak peak could be hidden by the colour scale.

![Difference of colour-derived row profiles from Fig. 3a](figures/fig3a_mod_rows.png)

*What to look at: the line at 13 deg, where a fourth maximum is expected, and the three visible maxima; the feature near 23 deg is the neighbouring DH reflection. From Fig. 3a of Pearson et al., arXiv:2611.18347v2; redrawn by this review from the colour map (median of rows in the mod window minus rows in the SmCS window, colour converted to an uncalibrated index).*

Resolution: I(q) curves at one temperature inside the window, for both compounds.

#### I-2: The model does not fit the whole pattern (D-08)

With the SI parameters the computed inner reflection near 13 deg (not visible) is 0.36 of the upper outer peak, while the visible one near 19.5 deg is 0.13; the SI itself says this order cannot be reproduced. A recomputation also gives a reflection from the same structure at about 29.4 deg, with 1.0 to 3.7 times the intensity of the upper outer peak depending on the assumed arm separation. Fig. 3a extends to 30 deg and shows nothing there. The reflection is a consequence of the choice C4 = C2 and sits about 0.6 deg inside the window edge. The SI treats only the first-order reflections. The fitted constants (C4 = C2) are also a different family from the single-helix and SmC4 units used elsewhere in the paper (C4 = C2 + π), for which the model gives an inner peak as strong as the outer one. Fig. S8f draws C3 = 0 although C3 = π is stated. θ and α are chosen, not measured. The 29.4 deg result rests on this review's reconstruction of the unstated arm geometry from reference [13] [C-001], which reproduces the SI's homochiral curves.

#### I-3: Alternating layer chirality is not excluded (D-07)

The two outer reflections come only from layers 1 and 3. Reversing the tip direction of layers 2 and 4, which is alternation between adjacent layers as the SI and Fig. 6a describe it, leaves their ratio unchanged at about 4, not at most 1.6. In the recomputation the alternating case also gives Ipm = 0.35 and Imp = 0.20 (observed about 0.4 and not visible), a better fit than the homochiral case. A value near 1.5 results only if layers 1 and 3 have opposite tips, and that assignment reproduces the SI's heterochiral curves for this ratio. The authors may mean tips in a fixed laboratory direction, but their figure captions define the tip relative to each layer's tilt direction. With these constants the alternating case also predicts a reflection at 29.4 deg (0.7 of the upper outer peak), so it is not thereby shown to be correct. The SI should state its layer-by-layer assignment.

#### I-4: The hierarchical structure and its place between DH and SmC4 remain hypotheses (D-03, E-01, E-02)

The reflections do index as q4(1 ± a ± b) with a close to the neighbouring double-helix value, which favours some modulation of that structure. But this rests on three clear positions and two free parameters. Coexisting helices with two pitches, which also give pairs symmetric about q4, are not discussed or excluded. The fitted unit is not on a path between the double helix and the all-in-one-plane SmC4 structure, and the window lies between SmCS and DH, not next to SmC4. Frustration is offered without a model that produces the phase.

#### I-5: SmC4 as all-in-one-plane is a proposal, not a determination (D-01)

A four-layer reflection, biaxiality and two-bilayer registry also fit a distorted clock. No polarisation or intensity analysis of SmC4 is given, and the paper calls SmC4 both uniaxial (Fig. 3 caption) and biaxial (p. 8).

## 4. Minor and cosmetic points

- A-02: m = 1 and 2 show no SmCTB-C.
- A-05: the bilayer period is about 1.5 molecular lengths on the paper's own spacings, not close to 2.
- B-02: the nematic pitch of 83 Å is about 2.4 molecular lengths, not 4.
- A-06: Table S12 does not show a gradual narrowing of the SmCTB-SH range (4, 5, 4, 5, 3 K).
- A-08: Table S13 lists no SmCTB-DH for CT6O2Me.S18; the phases SmY and SmCSRe are not described.
- C-07: Table S12 row m = 16 lacks SmCTB-mod and disagrees with Fig. S5 and Fig. 1a.
- C-03: the SmC4 onset is 145 °C in Table S12 and about 138 °C in Fig. S4b; a higher onset does not show a different mechanism.
- C-01, C-04: the upper DH window rests on one temperature point.
- C-08: tilt is not shown through the whole sequence. C-09: SmC4 optical symmetry is stated both ways.
- D-05: ε is 0.67 in the text and 0.62 in the SI and Fig. 6; the plotted positions give about 0.63 and γ about 1.26.
- D-06: the 1–2 coupled alternative is not shown.
- D-09: with the fitted γ neighbouring four-layer units differ by about 130°, not continuously.
- E-05: SmCS has no four-layer period.
- Table S14, m = 12: N = 117 °C is below SmA (probably 177). The DOI link of reference [6] begins 0.1039. No data or code statement.

## 6. References

Reference [13] supports its use for the double helix, the model framework and the anticlinic trend; reference [14] for the double-helix evolution; reference [23] for continuous change from single to double helix in one case; reference [20] for the nematic pitch. The remaining references were checked for existence only. Reference [12] carries an addendum; no retraction was found [C-005].

## 7. Methods

Coarse phase identification uses DSC, optics and x-ray on many homologues, and the wedge-cell measurements agree with their geometry. The resonant data are shown as colour maps without profiles, colour scales, polarisation or uncertainties. The model omits the arm positions and the chirality assignment and treats only first-order reflections. Transition tables contain inconsistencies, and no data are deposited.

## 8. What would settle the open questions

1. I(q) profiles over the full q range at fixed temperature in the modulated window, m = 16 and 18, on heating and cooling. This settles I-1 and tests I-2.
2. The model code with the layer-by-layer chirality assignment, and predicted intensities at every order overlaid on those profiles (I-2, I-3).
3. Microbeam or polarisation-resolved RSoXS to separate one modulated structure from coexisting helices (I-4) and to fix the SmC4 azimuth sequence (I-5).
4. Independent θ for CT4O2Me.18.
5. Corrected Tables S12–S14.

There are no Critical findings; items 1 and 2 are the smallest set that would resolve most of the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: same trends in four series | established |
| A-04: SmA, SH, DH sequence | established |
| B-03: SH four-layer reflection | established |
| B-05: DH split reflection | established |
| C-05: four resonant peaks | established in part |
| D-01: SmC4 all-in-one-plane | established in part |
| D-03: new hierarchical level | established in part |
| D-08: fitted modulated structure | established in part |
| E-02: phase arises from comparable tendencies | established in part |
| E-03: longer chains suppress twist-bend order | established |
| E-06: previously unrecognised phase | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Same trends in all four series | 2 | Supported | none | Medium |
| A-02 | Short homologues: N, NTB, SmCTB-C | 1 | Partially Supported | Minor | High |
| A-03 | Intercalated phase most stable at m = 4 | 1 | Supported | none | High |
| A-04 | SmA → SH → DH for intermediate chains | 1 | Supported | none | High |
| A-05 | Layer period near twice the molecular length | 1 | Partially Supported | Minor | Medium |
| A-06 | SH range narrows gradually | 1 | Unsupported | Minor | Medium |
| A-07 | Bilayer organisation for m = 16, 18 | 1 | Supported | none | High |
| A-08 | DH is the lowest smectic phase of all long homologues | 2 | Contradicted | Minor | High |
| A-09 | SmC4 from SmA or from SmCS | 2 | Supported | none | Medium |
| B-01 | NTB pitch unwinds near N | 1 | Supported | none | High |
| B-02 | NTB pitch near 4 molecular lengths | 1 | Partially Supported | Minor | Medium |
| B-03 | SH shows a four-layer reflection | 1 | Supported | none | High |
| B-04 | Four-layer unit is distorted from an ideal clock | 1 | Supported | none | High |
| B-05 | DH splits q4 symmetrically | 1 | Supported | none | High |
| B-06 | Secondary pitch shortens on cooling | 1 | Supported | none | High |
| C-01 | Five tilted phases below SmA in m = 18 | 2 | Partially Supported | Minor | Medium |
| C-02 | No-signal window has tilt domains (SmCS) | 2 | Supported | none | Medium |
| C-03 | Higher onset shows a different mechanism | 2 | Unsupported | Minor | Medium |
| C-04 | Re-entrant DH of about 1 K | 2 | Partially Supported | Minor | Medium |
| C-05 | Four resonant peaks symmetric about q4 | 2 | Partially Supported | Major | Medium |
| C-06 | Outer satellites stronger | 1 | Supported | none | Medium |
| C-07 | SmCTB-mod also in m = 16 | 2 | Partially Supported | Minor | High |
| C-08 | Smooth tilt and spacing imply azimuthal rearrangement | 2 | Partially Supported | Minor | Medium |
| C-09 | SH, SmCS and SmC4 are biaxial | 1 | Partially Supported | Minor | Medium |
| C-10 | Alternating birefringence in SmC4 wedge | 1 | Supported | none | High |
| D-01 | SmC4 is all-in-one-plane, synclinic and anticlinic alternating | 2 | Partially Supported | Major | Medium |
| D-02 | A single double helix cannot give the pattern | 2 | Supported | none | High |
| D-03 | A new hierarchical level on the double helix | 3 | Partially Supported | Major | Medium |
| D-04 | Model splits q4 into four | 1 | Supported | none | High |
| D-05 | ε = 0.67, γ = 1.14 | 1 | Partially Supported | Minor | Medium |
| D-06 | Only 1–3 coupling reproduces the intensities | 2 | Unsupported | Minor | Medium |
| D-07 | Homochiral layers agree better than heterochiral | 2 | Contradicted | Major | Medium |
| D-08 | C2 = C4 = 0, C3 = π captures the main features | 2 | Partially Supported | Major | Medium |
| D-09 | Units evolve continuously between syn- and anticlinic | 3 | Partially Supported | Minor | High |
| E-01 | Intermediate between DH and all-in-one-plane SmC4 | 3 | Unsupported | Major | Medium |
| E-02 | Modulated phase arises where tendencies become comparable | 3 | Partially Supported | Major | Medium |
| E-03 | Longer chains suppress twist-bend order | 2 | Supported | none | Medium |
| E-04 | DH tends to anticlinic on cooling | 1 | Supported | none | High |
| E-05 | Four-layer periodicity across the sequence | 2 | Partially Supported | Minor | High |
| E-06 | Previously unrecognised modulated phase | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Salamończyk et al. 2019 (arXiv:1901.00780v1) | full_text | confirmed |
| C-002 | Pearson et al. 2026, Nat. Commun. 17, 6090 | full_text | confirmed |
| C-003 | Pociecha et al. 2021, Adv. Mater. 33, 2103288 | full_text | confirmed |
| C-004 | Zhu et al. 2016 (arXiv:1512.08340v2) | full_text | confirmed |
| C-005 | Abberley et al. 2018, Nat. Commun. 9, 228 (record and addendum notice only) | metadata | unverified |

## Appendix C: Limits of this review

- No raw scattering data or model code were available. Intensities were judged from published colour maps, and positions read from plots (about ±0.0005 Å⁻¹).
- The model was rebuilt from the SI and reference [13]; the arm separation and light polarisation are assumptions. It reproduces the homochiral SI curves; the heterochiral Imm/Ipp curves only with opposite tips on layers 1 and 3, and the heterochiral inner-peak curves not at all.
- References [13] and [20] were read as preprints. The supplementary information of [14] and [23] was not opened. Other references were checked for record only, so citation verification is partial.
- The search for earlier reports of a similar phase was limited.
- Molecular lengths in A-05 and B-02 are estimates.
