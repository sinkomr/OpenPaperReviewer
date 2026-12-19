# Review of "Crystallographic-orientation dependence of the early-stage oxidation of Zr single crystals: an XPS study of suboxide formation and in-depth distribution"

| | |
|---|---|
| Paper | arXiv:2609.31496, v1 (submitted 25 Sep 2026) |
| Notices on the paper | none found on the arXiv landing page (read 2026-12-19) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: the abstracts or full text of nine outside sources were opened (C-001 to C-004, C-008 to C-011, C-014); five sources (C-005 to C-007, C-012, C-013) were reached at record level only, and every statement in this review that rests on them is marked unverified (F-04, C-03, E-05, E-01's reference to [5]).

## 1. Summary

The paper compares the room-temperature oxidation of one basal and one near-prismatic α-Zr single-crystal specimen at three O2 pressures by XPS, and reports that the near-prismatic specimen takes up more oxygen, forms a thicker oxide and shows two resolved sub-oxide components distributed through the film. What holds: at every pressure the near-prismatic specimen shows a higher O 1s/Zr 3d ratio, a lower metallic Zr fraction and a larger computed thickness than the basal one, in the direction an earlier ellipsometry study of the same two orientations also found. What does not hold as written: the difference is not shown to be an orientation effect (one specimen per orientation, uncontrolled and unequal start states, no anneal or order check); the exposure scale at the lowest doses cannot be reconciled with the oxygen found; the absolute O content exceeds what the Zr 3d chemical states permit; the two "compounds" and their "homogeneous" distribution are not tested against alternative fits and depth models; the thicknesses depend on a uniform-film model that the paper's own angle data do not fit; and the conclusions on the sub-oxide-to-ZrO2 balance and on the central role of texture in nuclear alloys go beyond or against the data. The single most important reason is that two specimens, each prepared once, cannot separate orientation from specimen and surface state, so the orientation-dependence headline stands only as a difference between these two specimens.

**In plain language.** The authors dosed two pieces of the same zirconium crystal, cut at different angles, with oxygen and measured how much oxide formed. The piece cut near a prism plane gained more oxide than the piece cut along the basal plane, as might be expected. But there is only one piece of each kind, and the surfaces were not shown to start in the same clean, ordered state, so it is not shown that the angle of the cut is what caused the difference. Several numbers also do not agree with each other when checked against the paper's own figures.

## 2. What the paper establishes

- At each of the three pressures, the near-prismatic specimen shows a higher O at.% (by about 8–11 points at the last exposure, against 2–3 points of stated noise) and a lower metallic Zr fraction than the basal one (B-04, B-05 narrow form; Tables 2, 3; Fig. 1). A computed film thickness is larger for Z2 at every step after the start (E-03).
- Zr 3d spectra at saturation can be described with metal, ZrO2 and two intermediate doublets at +1.3 and +2.3 eV (C-01 narrow form, C-02), and the numerical splits in Table 2 match the text (C-05).
- ZrO2 is the most surface-weighted component in both specimens (D-03), and the sub-oxide fractions are independent of take-off angle within about 3 points between 20° and 60° (D-02), so the sub-oxides are not concentrated at the outer surface.
- Table 3 follows from Table 2 by a uniform-overlayer calculation (E-01), so the tables are internally consistent apart from the unstated factor noted there.
- The direction of the effect agrees with the abstract of an earlier single-crystal study [12] (C-001) and with an early report of orientation-dependent oxidation rates [11] (C-003). The paper states several of its own limitations: that Z2 is 12° from, not on, a prism plane; that the first kinetic stage was not resolved at 1e-6 torr; that the sub-oxides are characterised only by electronic signature; and that the texture comparison with polycrystals is future work.
- Method choices that are sound as described: both specimens come from one crystal and were dosed together; all points for both specimens are plotted; end-member line shapes were fixed from reference spectra; the energy scale was calibrated on Au 4f.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: The starting surfaces are neither shown clean nor shown ordered (A-02, A-06)

By the paper's own figures the Z2 surface carries oxygen before exposure in two of three series. Fig. 1 reads O ≈ 6.5 at.% (1e-8 torr) and ≈ 7 at.% (1e-6 torr) for Z2 at 0 L against ≈ 2 and ≈ 0 for Z1; Fig. 3 shows Z2 at 1e-8 torr starting with ≈ 12.5% (ZrO)a; Fig. 5 gives Z2 an oxide of 3.3 Å (1e-8) and 2.3 Å (1e-7) at 0 L. Sec. 2.1 states that sputtering continued until O 1s was undetectable, and Sec. 3.4 reads the 3.3 Å point as the "first exposure step" although the first step (0.1 L) is a separate point. Fig. 1 also disagrees with Figs. 3 and 5 at 1e-6 torr (Z2 ≈ 7 at.% O against 0 oxide). No annealing, LEED or roughness assessment is described after 5 keV Ar⁺ sputtering, while the earlier single-crystal study [12] used alternating sputter and anneal cycles. The paper calls the surfaces "structurally well-defined". What would resolve it: the clean-surface Zr 3d and O 1s spectra for each series, the anneal procedure, and an order check.

#### I-2: Orientation is not separated from the specimen (A-04, B-05, B-06, F-01)

One Z1 and one Z2 were measured, in three dose series on the same two pieces (B-07). The statement that composition and impurity differences are "excluded by construction" (A-04) addresses the bulk, not the surface state at the start of oxidation, which differs (I-1) and is not controlled for roughness, sputter damage, position, timing or residual-gas adsorption. The Z2 – Z1 thickness gain from the start state at 1e-8 torr is equal within error (10.1 against 10.8 Å; Fig. 5), and 1.4, 2.1 and 2.2 standard deviations of the quoted ±2 Å separate the saturation thicknesses (B-05). "Faster" is not measured as a rate, and "from the earliest stage" (B-06) uses first steps at 1 and 10 L at two pressures. The conclusion "orientation is a determining factor" (F-01) stands as: these two specimens differ in the direction expected. What would resolve it: a second crystal of each orientation prepared by sputter and anneal with an order check, the same series on each, and uncertainties on the differences.

#### I-3: The exposure scale at the lowest doses is not reconcilable with the oxygen found (B-01)

0.1 L at 1e-8 torr delivers at most 7.2 × 10¹³ O atoms cm⁻² (Hertz–Knudsen flux, unit sticking). Fig. 5 gives 8.4 Å (Z1) and 11.3 Å (Z2) of oxide at that exposure, holding 2.0–2.8 × 10¹⁵ O cm⁻² (28–39 times the dose), and Fig. 1 gives 24.5 at.% O, which is about 35 times the dose. At 1 L (1e-7 torr) the factors are 2.8 and 4.9. At 10 L and above the oxygen found is compatible with the dose. Candidate causes include gauge or dosing geometry, adsorption of background gas during acquisition (0.3–0.9 L per 10–30 min at the stated base pressure; an assumption on the acquisition time), and pre-existing oxide (I-1). Everything the paper says about the first stage, the "earliest stage" and the point at which sub-oxides appear uses this scale. What would resolve it: gauge type, correction and position, a dose calibration, and the residual-gas composition.

#### I-4: The two sub-oxide "compounds" and their depth distribution are not tested (C-01, D-04)

The four-component fit uses fixed symmetric metal and ZrO2 line shapes, and the clean-surface spectra in Fig. 2a and 2c leave unfitted intensity at 181.5–184 eV, which the extra doublets would absorb in oxidised spectra. No residuals, χ², alternative models or parameter correlations are given, and the "±0.05 eV" is a spread of fits, not an uncertainty. The paper itself says the components are characterised "solely by their electronic/chemical signature". The literature on the number of sub-oxides (one, two or three) is split, as the paper notes. For depth, constant sub-oxide fractions over 20°–60° do not select a homogeneous distribution: a ZrO2/sub-oxide/metal stack of 11–16 Å gives a sub-oxide fraction that drifts by 4 points or fewer for three of four splits tried (calculation in D-04). What would resolve it: fits with asymmetric metal line shapes and one, two and three intermediate components with residuals, and a depth-model fit to the angle data.

#### I-5: The thickness values depend on a uniform-film model that the angle data do not fit (E-02)

Table 3 follows from Table 2 only with an effective Λ of 15.6 Å (18 Å × sin 60°), not the stated 18 Å (E-01); the model then predicts 7–28% metal at α = 20° against 29–47% measured (D-03). The ±2 Å is unexplained and identical for all values, and the series end at different exposures (10, 30, 100 L), which by themselves explain the apparent pressure dependence of the "limiting thickness": at 10 L the thickness is the same at all three pressures within ±2 Å (E-04). Z2 is still thickening at 1e-6 torr. What would resolve it: the thickness expression and geometry, a second thickness measure, and series compared at equal exposure.

#### I-6: The nuclear conclusion on texture goes beyond the evidence (F-03)

Agreement of two Z2 numbers with polycrystal values from [4] within ±2 Å, with no texture data and without [4] having been reached, is offered as indicating that prismatic texture is the cause (E-06). The conclusion that the results give "clear evidence that surface texture is central ... in nuclear applications" (F-03) extends a two-specimen, room-temperature result with 1–2 nm films to alloys oxidised in water or steam at 300–1200 °C, where the review the paper cites [20] (C-002) describes the effect of texture as contested. Only a candidate role for orientation follows. What would resolve it: the texture of the polycrystal, or the same experiment on a textured polycrystal in the same instrument; for the nuclear claim, measurements in the relevant regime.

#### I-7: The sub-oxide-to-ZrO2 balance is not set by orientation (F-02)

The ratio ZrO2/[(ZrO)a + (ZrO)b] in Table 2 is 0.59 and 0.55 (1e-8), 0.80 and 0.86 (1e-7), 1.11 and 1.02 (1e-6 torr) for Z1 and Z2, i.e. within 8% between orientations and varying by a factor 1.9 with pressure. What differs is the (ZrO)a/(ZrO)b split (1.1 for Z1 against 1.6–2.5 for Z2) and the metal fraction. The conclusion that orientation governs the "sub-oxide-to-ZrO2 balance" is contradicted by Table 2 as it reads, unless the authors mean the split between the two sub-oxides. What would resolve it: the authors' definition of "balance" and its uncertainty.

## 4. Minor and cosmetic points

- A-01: the orientation tolerance, Laue patterns and prism family of Z2 are not given.
- A-03: "strictly identical conditions" is not shown for measurement order, timing, position and surface state.
- A-05: the stated 2–3% is a noise-limited precision. The O at.% at saturation give O/Zr of 0.72–1.86 against a ceiling of 0.73–1.21 set by the Zr 3d states of Table 2 (excess 0–53%; calculation in the block), so the absolute O values carry an unquantified systematic error (transmission function, surface species; no O 1s spectrum is shown). The Z2 > Z1 ordering also rests on the Zr 3d metal fractions (Table 2) and the thicknesses (Table 3), which do not use O 1s.
- B-02: three stages are visible at 1e-8 torr only; the first stage is unresolved at 1e-6 torr, and thickness is still rising at 1e-7 and 1e-6 torr.
- B-03: no logarithmic law is fitted; any saturating curve is "consistent".
- B-04: the quoted saturation O at.% match Fig. 1, but the values are end points and exceed the Zr 3d ceiling (A-05).
- B-07: "reproduced independently" means three dose series on the same two specimens, an "internal consistency check" as the sentence itself says (Sec. 3.1, p. 5), not independent specimens; the replication gap is carried by I-2.
- C-02: the shifts follow from Table 1; ±0.05 eV is a spread, not an uncertainty.
- C-03, E-05: the agreement with [4] cannot be checked; no values from [4] are given and [4] was not reached.
- C-04: shifted components are present at the first measured step, but that step is at 1 and 10 L at two pressures, and Zr 3d cannot separate chemisorption from oxide.
- C-06: "(ZrO)a first" is seen at 1e-8 torr only; the 1e-7 torr series is not shown in Fig. 3.
- C-07: the conversion sequence is proposed without a measurement, and places the sub-oxide at the interface, which conflicts with "homogeneous".
- D-01: Figs. 3 and 4 omit 1e-7 torr although the text says "every pressure studied".
- E-01: the thickness expression is not written out and omits the sin 60° factor needed to reproduce Table 3; the "metal-to-ZrO2 density ratio" label may be inverted.
- E-03: the thickness gain from the start at 1e-8 torr is equal for the two specimens within error.
- E-04: the pressure dependence of the "limiting thickness" is not separated from the exposure dependence.
- E-06: the attribution of the match with [4] to prismatic texture rests on two numerical agreements within ±2 Å and no texture data; the paper itself calls the texture-resolved comparison future work (Sec. 3.4, p. 9) and the match "a further indication" (Sec. 4, p. 11), and the nuclear-texture conclusion is judged in I-6.
- F-04: the DFT statement could not be checked; "quantitatively" has no numbers behind it.
- F-05, F-06: [12] covers both orientations from 300 K with real-time monitoring and AR-XPS at a fixed pressure; it is not "a single, fixed oxygen dose", and the novelty statement is narrower than it reads. The paper does not say that [12] found the same direction.
- F-07: [3] is cited for two sub-oxides in Sec. 2.3 and for three in Sec. 1 and Sec. 4.
- F-09: the passage of [20] on sub-oxide identity as open and contradictory was not found; [20] concerns 300–1200 °C.
- Sec. 3.2, p. 5: the sentence on the (ZrO)a saturation in Z1 is garbled ("similar saturation concentration in Z1 (≈ 12%) but, in Z2, ...").

## 5. Concerns raised at intake

None (standard review).

## 6. References

Seven references were examined (ref_*.md). [12] (abstract): supports the direction of the effect; the paper's description of it as a single-dose study is inaccurate, and it used sputter and anneal cycles. [20] (full text, keyword-searched): supports the statement that texture mechanisms are contentious in alloy oxidation at high temperature; the sub-oxide statement was not found. [11] (abstract) and [3] (abstract) support the statements they are cited for, apart from [3]'s use for both two and three sub-oxides. [14], [4] and [5] were reached at record level only and are unverified: the DFT statement, the polycrystalline values and the thickness expression rest on them. All 24 reference records with an identifier match their citations; no notices were reported. [25] has no identifier and was not checked.

## 7. Methods

Eight topics (05_methods.md). Sound: single-crystal specimens from one crystal, simultaneous dosing, all data points shown, end-member line shapes fixed from reference spectra, and a table of fit parameters. Gaps: surface preparation without anneal or order check; unverified dose scale; O quantification inconsistent with Zr 3d speciation; peak fitting without alternative models; depth analysis without model fits; no replication or uncertainty on differences; inconsistent 0 L states between figures; data only on request.

## 8. What would settle the open questions

Smallest set that would resolve the Major findings:

1. A second crystal of each orientation, each prepared by sputter and anneal with an order check, with clean-surface Zr 3d and O 1s shown for every series (I-1, I-2).
2. The dose calibration and residual-gas data for the low-exposure points, and doses below 0.1 L (I-3).
3. Fits with asymmetric metal line shapes and alternative component counts with residuals; a depth-model fit to the angle data, including 1e-7 torr (I-4).
4. The thickness expression, the geometry and a second thickness measure; series compared at equal exposure (I-5).
5. Measurements in the relevant regime, or the same experiment on a textured polycrystal of measured texture (I-6); for the minor points, the O 1s spectra and transmission function (A-05) and the texture and values of [4] (E-06).
6. The authors' definition of "balance" (I-7).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: Z2 "incorporated oxygen faster and to a greater extent" than Z1 | established in part |
| B-06: the difference is present from the first exposure step | established in part |
| C-01: two sub-stoichiometric Zr–O compounds resolved | established in part |
| D-03: ZrO2 is the outermost compound | established |
| D-04: sub-oxides distributed nearly homogeneously | established in part |
| E-02: thicknesses 10–13 Å (Z1), 14–19 Å (Z2) | established in part |
| F-01: orientation is a determining factor in early-stage oxidation of Zr | established in part |
| F-03: clear evidence that surface texture is central in nuclear applications | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Orientation of the two crystals | 1 | Partially Supported | Minor | Medium |
| A-02 | Sputter cleaning to undetectable C and O | 1 | Partially Supported | Major | High |
| A-03 | Identical conditions for Z1 and Z2 | 1 | Partially Supported | Minor | Medium |
| A-04 | Orientation isolated "by construction" | 2 | Unsupported | Major | High |
| A-05 | Quantification uncertainty of 2–3% | 1 | Partially Supported | Minor | Medium |
| A-06 | "well-defined single-crystal surfaces" | 2 | Unsupported | Major | Medium |
| B-01 | Exposure axis | 1 | Unsupported | Major | Medium |
| B-02 | Three-stage uptake with saturation | 1 | Partially Supported | Minor | Medium |
| B-03 | "Consistent with a logarithmic-type law" | 1 | Unsupported | Minor | Medium |
| B-04 | Saturation O concentrations | 1 | Partially Supported | Minor | Medium |
| B-05 | Z2 takes up oxygen faster and to a greater extent | 2 | Partially Supported | Major | Medium |
| B-06 | Difference present from the first step | 2 | Partially Supported | Major | Medium |
| B-07 | "Reproduced independently" | 2 | Partially Supported | Minor | High |
| C-01 | Two sub-stoichiometric compounds resolved | 2 | Partially Supported | Major | Medium |
| C-02 | Binding-energy shifts of 1.3 and 2.3 eV | 1 | Partially Supported | Minor | Medium |
| C-03 | Match with polycrystalline Zr results of [4] | 1 | Cannot Evaluate | Minor | Low |
| C-04 | Sub-oxides present from the first exposure | 2 | Partially Supported | Minor | Medium |
| C-05 | Sub-oxide split in Z1 and Z2 | 1 | Supported | none | Medium |
| C-06 | (ZrO)a first to appear and fastest to saturate | 1 | Partially Supported | Minor | Medium |
| C-07 | Growth sequence (ZrO)a → (ZrO)b → ZrO2 | 2 | Unsupported | Minor | Medium |
| D-01 | Trend of ZrO2 and metal with take-off angle | 1 | Partially Supported | Minor | High |
| D-02 | Sub-oxide fractions flat with angle | 1 | Supported | none | Medium |
| D-03 | ZrO2 is the outermost compound | 2 | Supported | none | Medium |
| D-04 | Sub-oxides "distributed nearly homogeneously" | 2 | Partially Supported | Major | Medium |
| E-01 | Thickness expression and parameters | 1 | Partially Supported | Minor | High |
| E-02 | Thickness ranges 10–13 Å (Z1) and 14–19 Å (Z2) | 2 | Partially Supported | Major | Medium |
| E-03 | Z2 thicker than Z1 at every pressure | 2 | Partially Supported | Minor | Medium |
| E-04 | Limiting thickness increases with pressure | 1 | Unsupported | Minor | Medium |
| E-05 | Z2 thicknesses agree with polycrystalline Zr of [4] | 2 | Cannot Evaluate | Minor | Low |
| E-06 | Agreement attributed to prismatic texture | 2 | Unsupported | Minor | Medium |
| F-01 | Orientation is "a determining factor" | 3 | Partially Supported | Major | Medium |
| F-02 | Orientation governs the "sub-oxide-to-ZrO2 balance" | 2 | Contradicted | Major | Medium |
| F-03 | "clear evidence that surface texture is central ... in nuclear applications" | 3 | Partially Supported | Major | High |
| F-04 | DFT support for the packing argument | 2 | Cannot Evaluate | Minor | Low |
| F-05 | Novelty statement | 1 | Partially Supported | Minor | Medium |
| F-06 | Description of [12] | 1 | Partially Supported | Minor | Medium |
| F-07 | [3] as support for two sub-oxides | 1 | Partially Supported | Minor | Low |
| F-08 | Pemsler [11] | 1 | Supported | none | Medium |
| F-09 | The 2026 review [20] on sub-oxides | 1 | Partially Supported | Minor | Medium |

Counts: 4 Supported, 24 Partially Supported, 7 Unsupported, 1 Contradicted, 3 Cannot Evaluate. Severity: 12 Major, 23 Minor, 4 none; no Critical.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bakradze, Jeurgens, Mittemeijer, J. Appl. Phys. 110, 024904 (2011) | abstract | confirmed |
| C-002 | Liu, Han, Commun. Mater. 7, 137 (2026) | full text (keyword-searched) | confirmed |
| C-003 | Pemsler, J. Electrochem. Soc. 105, 315 (1958) | abstract | confirmed |
| C-004 | Sanz et al., Surf. Interface Anal. 10, 177 (1987) | abstract | confirmed |
| C-005 | Chiang et al., Comput. Mater. Sci. 98, 112 (2015) | metadata | unverified |
| C-006 | Oviedo de González, García, Surf. Sci. 193, 305 (1988) | metadata | unverified |
| C-007 | Kumar, Sarma, Krummacher, Appl. Surf. Sci. 32, 309 (1988) | metadata | unverified |
| C-008 | Major et al., J. Vac. Sci. Technol. A 38, 061203 (2020) | abstract | confirmed |
| C-009 | Jablonski, Powell, J. Vac. Sci. Technol. A 27, 253 (2009) | abstract | confirmed |
| C-010 | Doniach, Šunjić, J. Phys. C 3, 285 (1970) | abstract | confirmed |
| C-011 | Perlovich et al., Inorg. Mater. Appl. Res. 6, 259 (2015) | abstract | confirmed |
| C-012 | Zhang et al., Surf. Sci. 245, 373 (1991) | metadata | unverified |
| C-013 | Wei et al., J. Nucl. Mater. 571, 153992 (2022) | metadata | unverified |
| C-014 | Bakradze, Jeurgens, Mittemeijer, J. Phys. Chem. C 115, 19841 (2011) | abstract | confirmed |

## Appendix C: Limits of this review

- Sources C-005 to C-007, C-012 and C-013 were reached at record level only (abstracts withheld or publisher pages refused). The DFT statement (F-04), the polycrystalline values and sub-oxide energies of [4] (C-03, E-05), the thickness expression of [5] (E-01) and the paper's reading of [17] (D-03, D-04) are not checked.
- Sources opened at abstract level (C-001, C-003, C-004, C-008 to C-011, C-014) were not read in full, so what they say beyond the abstract is not known. [20] (C-002) was searched by keyword, not read line by line.
- The review's own calculations use recalled constants (Zr and ZrO2 densities, Zr(0001) lattice parameter) and standard formulae (Hertz–Knudsen flux, uniform-overlayer attenuation); none was taken from an opened source. The conclusions that rest on them (I-3, A-05, I-5) hold for 10–20% changes of these constants (stated in the blocks).
- Values read off figures have the reading uncertainties given in 00_extraction.md (about ±1 at.% and ±0.3 Å).
- The residual-gas estimate in I-3 assumes acquisition times of 10–30 min, which the paper does not state.
- No supplementary material exists; no raw data were available, so no fit could be repeated.
- No person has checked this review.
