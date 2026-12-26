# Review of "Large electrostrain ~ 1% in thin polycrystalline BaTiO3 piezoceramic without defect dipoles"

| | |
|---|---|
| Paper | arXiv:2612.16008v1 (Tina, Das Adhikary, Ranjan) |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code (cloud session) 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that thinning BaTiO3 ceramic discs from 0.7 to 0.15 mm raises the measured electrostrain from about 0.2% to about 1.1%, that discs sintered at higher temperatures become strongly asymmetric, and it attributes these to reduced grain constraint and to oxygen vacancies. The displacement readings, the thickness trend, the diameter test showing bending in one ceramic, and the rise in near-surface domain switching are shown. That ~1% is true thickness strain is not: it is larger than domain switching can give in a randomly oriented tetragonal ceramic with the lattice distortion seen in the paper's own diffraction data. The vacancy and general Pb-free conclusions go further than the measurements.

**In plain language.** The authors thinned ceramic discs and their instrument reported much larger shape changes. The crystal structure limits how much this material can stretch, and the reported values are well above that limit, so something besides stretching is probably moving the sensor. What that is remains to be measured.

## 2. What the paper establishes

- Four tetragonal, dense BaTiO3 ceramics were made with grain sizes from 0.84 to 27 µm (B-01).
- The displayed strain rises on thinning; BT1250 and BT1280 loops stay nearly symmetric, BT1300 and BT1350 become strongly asymmetric (C-01, C-02, C-04).
- For BT1300 most of the asymmetry goes away on a smaller disc, which supports bending (C-05, C-06). This is a useful control.
- P-E loops show no internal bias (B-04).
- The displayed BT1280 strain depends on frequency as reported and changes by 7% over 1e5 cycles (D-01, D-02).
- Near-surface domain switching rises from about 0.11 to 0.25 on thinning and is asymmetric in the higher-sintered ceramics (E-03, E-05).

## 3. Main problems

### 3.1 Critical

#### I-1: The ~1% reading is not shown to be thickness strain (C-07, C-08)

The zero-field {200} peaks (Fig. 3, about 44.86° and 45.35°) give c/a - 1 = 1.05 ± 0.1%. For random grain orientations, going from unpoled to fully switched gives 0.368 × 1.05% = 0.39%, in line with the 0.368% stated for BaTiO3 ceramics in [C-002]; even from the worst to the best domain state in every grain gives 0.67%; a single crystal switched through 90° gives 1.05%. The reported BT1280 values are 1.04-1.10% bipolar and up to 1.44% unipolar. The paper's switching fraction accounts for about 0.26%, and lattice strain of about 0.1% would not close the gap. The diameter independence of BT1280 (Fig. S5) argues against simple bending and is the strongest point in the paper's favour, together with symmetric and repeatable loops. It does not exclude other disc motion or a sensor or mounting effect, and it does not lift the crystallographic ceiling. The bound assumes no strong texture, which untemplated processing would not be expected to give (the powder pattern of Fig. S2 cannot test it), and no longer lattice spacing than the tetragonal c axis. It would be resolved by an independent measurement of thickness change from both faces.

#### I-2: The general Pb-free conclusion (G-03)

"Our results confirm" that clamping reduction is the primary cause in Pb-free ceramics rests on one compound whose large strain is itself in question (I-1). Other Pb-free reports give other mechanisms [C-004, C-010]. It would need the same validated measurement across material families.

### 3.2 Major

#### I-3: Switching and clamping do not account for the thickness effect (E-04, G-01)

From 0.7 to 0.15 mm, η002 rises 2.2 times while strain rises 5.2 times; the added switching is worth about 0.14% strain against an added 0.80%. Constraint is not measured, and BT1250, with about 180 grains across 0.15 mm, still shows a nearly fourfold rise, so "a large fraction" of free-surface grains cannot be the case there on a one-grain-layer estimate.

#### I-4: Oxygen vacancies are neither measured nor isolated (F-01, F-03, F-05)

The 531.5 eV O 1s shoulder is not a vacancy signal [C-009]; the cited support, judged by its title a cerium-oxide study, was not read [C-012]. The argon etch may have removed much adsorbed material, but no control shows what the remaining shoulder is. Sintering temperature changes grain size along with any vacancy content. Migration is not shown, and one pinning reference treats 180° walls [C-007]. Atmosphere anneals at fixed grain size would test this.

#### I-5: Bending mechanism and defect dipoles (F-04, G-02)

The lateral-contraction mechanism is reasonable but inferred from one face at two polarities, without measuring curvature. "Defect dipoles play no role" is shown only in the sense that none were deliberately added and no ageing signature appears in unaged samples.

#### I-6: Thermally stable 1.2% longitudinal strain (D-03)

The claimed 1.2% longitudinal strain fails with I-1. As a displayed value, Fig. 2(d) stays near or above 1.2% to about 100 °C (1.16% there) but falls from 1.33% at 30 °C to 0.73% at 120 °C, so "stable close to ~120 °C" is too generous.

## 4. Minor and cosmetic points

- A-02: defect-dipole strain in doped BaTiO3-based ceramics was reported in 2004 [C-002].
- A-03: abstracts of [11]-[13] do not give defect dipoles as the mechanism; [13] contains lead.
- B-03: the BT1300 half-cycle treated as longitudinal drops from 0.46% to 0.30% on the smaller disc.
- B-05: flipped-disc loops keep their type but differ by up to 20% in amplitude.
- C-03: 1.10% at 30 kV/cm is about 3700 pm/V, not 3800; the PZT value was not verified.
- D-04: no sensor or actuator test.
- E-01, E-02: the orthorhombic phase rests on an unfitted shoulder.
- E-06: the {111} strain trend holds for one polarity of one ceramic.
- F-02: the positive-face shoulder is not below the virgin one.
- Also: Fig. 3(g) strain (0.99%, 0.77%) differs from Fig. 1(e) (1.10%, 0.81%); abstract repeats "electric field driven"; "hetrovalent"; Fig. 2 caption labels panel (d) as (c).

## 6. References

[3] and [32] support their use; [26] supports that thin ceramics bend, and its preprint also reports almost no thickness effect in BaTiO3 (0.17% to 0.18%), which the paper does not discuss. [30] supports in part. [12], [13] do not support the defect-dipole attribution; [31] calculates 180° walls, not ferroelastic ones. [11], [27], [29] could not be judged from what was reached.

## 7. Methods

Sound: the diameter series and flipping test as controls; in-situ XRD as evidence of near-surface switching. Gaps: one disc per condition, no uncertainties, no calibration or two-sided strain check, no strain budget, vacancy content confounded with grain size, data only as plots.

## 8. What would settle the open questions

1. **Smallest set for the Critical findings:** double-beam or differential interferometry (or mapped displacement of both faces) on the 0.15 mm BT1280 disc.
2. Surface-displacement maps and a thickness series with several discs per condition, plus a calibrated reference sample of the same thickness.
3. Transmission diffraction giving bulk lattice and switching strain under field.
4. Reducing and oxidizing anneals at fixed grain size, with EPR or conductivity.
5. Strain against thickness-to-grain-size ratio.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-08: ~1% electrostrain without defect dipoles | contradicted |
| G-01: less constrained grains enable ~1% | established in part |
| F-05: vacancies play a deterministic role | established in part |
| F-04: asymmetric switching drives bending | established in part |
| G-02: defect dipoles play no role | established in part |
| E-04: switching explains the enhancement | established in part |
| G-03: clamping is the primary cause in Pb-free ceramics | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | conventional bulk strain level | 1 | Supported | none | Medium |
| A-02 | no validation in doped ceramics for two decades | 2 | Contradicted | Minor | Medium |
| A-03 | what refs [11]-[20] attribute the strain to | 1 | Contradicted | Minor | Medium |
| B-01 | dense and tetragonal | 1 | Supported | none | High |
| B-02 | same-disc thinning | 1 | Supported | none | Medium |
| B-03 | concave side reads longitudinal strain | 1 | Partially Supported | Minor | Medium |
| B-04 | centred P-E loops | 1 | Supported | none | High |
| B-05 | flipping the discs | 1 | Partially Supported | Minor | High |
| C-01 | symmetric loops for BT1250 and BT1280 | 2 | Supported | none | High |
| C-02 | displayed strain rises from 0.2% to 1.1% | 2 | Supported | none | High |
| C-03 | d33* against thin PZT | 2 | Partially Supported | Minor | Medium |
| C-04 | asymmetry below 0.3 mm in BT1300 and BT1350 | 1 | Supported | none | High |
| C-05 | the asymmetry is bending | 2 | Supported | none | Medium |
| C-06 | diameter reduction for BT1300 | 2 | Supported | none | High |
| C-07 | BT1280 strain is most likely longitudinal | 3 | Contradicted | Major | Medium |
| C-08 | ~1% electrostrain achieved without defect dipoles | 3 | Contradicted | Critical | Medium |
| D-01 | frequency dependence | 2 | Supported | none | High |
| D-02 | fatigue to 1e5 cycles | 2 | Supported | none | Medium |
| D-03 | thermally stable 1.2% strain | 2 | Contradicted | Major | Medium |
| D-04 | use for multiaxial sensors and actuators | 2 | Unsupported | Minor | High |
| E-01 | field-induced orthorhombic phase | 2 | Unsupported | Minor | Medium |
| E-02 | stronger O peak in BT1280 | 2 | Unsupported | Minor | High |
| E-03 | switching fraction rises 0.1 to 0.25 | 2 | Supported | none | Medium |
| E-04 | switching explains the strain enhancement | 2 | Partially Supported | Major | Medium |
| E-05 | asymmetric switching in BT1300 and BT1350 | 2 | Supported | none | High |
| E-06 | lattice strain follows the switching trend | 2 | Partially Supported | Minor | High |
| F-01 | XPS shows more vacancies in BT1300 | 2 | Unsupported | Major | Medium |
| F-02 | enhanced at negative, suppressed at positive | 2 | Partially Supported | Minor | Medium |
| F-03 | vacancies at the negative face reduce switching | 2 | Unsupported | Major | Medium |
| F-04 | unequal lateral contraction drives bending | 2 | Partially Supported | Major | Medium |
| F-05 | oxygen vacancies play a deterministic role | 2 | Partially Supported | Major | Medium |
| G-01 | less triaxially constrained grains enable ~1% | 2 | Partially Supported | Major | Medium |
| G-02 | defect dipoles play no role | 3 | Partially Supported | Major | Medium |
| G-03 | clamping is the primary cause in Pb-free ceramics generally | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ren, Nat. Mater. 3, 91 (2004) | abstract | confirmed |
| C-002 | Zhang et al., Appl. Phys. Lett. (2004), Mn-doped (Ba,Sr)TiO3 | abstract | confirmed |
| C-003 | [11] Zhang et al., APL 91, 112906 (2007) | abstract | confirmed |
| C-004 | [12] Liu and Tan, Adv. Mater. 28, 574 (2016) | abstract | confirmed |
| C-005 | [13] Narayan et al., Nat. Mater. 17, 427 (2018) | abstract | confirmed |
| C-006 | [27] Das Adhikary et al., Nature 637, 333 (2025) | abstract | confirmed |
| C-007 | [31] He and Vanderbilt, PRB 68, 134103 (2003) | full_text | confirmed |
| C-008 | [32] Kitanaka et al., PRB 81, 094114 (2010) | abstract | confirmed |
| C-009 | Crossley et al., Chem. Commun. (2025), review of vacancies in cobalt electrocatalysts | full_text | confirmed |
| C-010 | [26] Tian et al., PRL 133, 186802 (2024), read as arXiv:2312.03175v1 | full_text | confirmed |
| C-011 | [30] Hanzig et al., PRB 88, 024104 (2013) | abstract | confirmed |
| C-012 | [29] Holgado et al., Appl. Surf. Sci. 158, 164 (2000) | metadata | unverified |
| C-013 | [8] Li et al., Nat. Mater. 4, 776 (2005) | abstract | confirmed |
| C-014 | [20] Li et al., Mater. Today Chem. 26, 101237 (2022) | metadata | unverified |

## Appendix C: Limits of this review

- [29] and [20] were confirmed only as records. [1], [2], [4]-[7], [9], [10], [14]-[19], [21]-[25] were not read.
- [27] was read as an abstract only (publisher returned HTTP 503).
- [26] was read as its arXiv preprint; the preprint supplement was not opened.
- No raw data; plot readings carry the uncertainties given in the extraction.
- The crystallographic ceiling uses peak positions read from Fig. 3 and assumes a random, untextured tetragonal ceramic; it was computed for this review and agrees with one published theoretical value [C-002]. Texture was not tested by any measurement on the discs.
- The cause of the excess reading was not identified.
