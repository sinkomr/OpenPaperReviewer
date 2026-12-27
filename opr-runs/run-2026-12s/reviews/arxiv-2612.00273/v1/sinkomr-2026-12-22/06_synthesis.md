# Review of "Probing phase robustness and size effect in 2D nanosized copper chalcogenides via in situ tracking"

| | |
|---|---|
| Paper | arXiv:2612.00273v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper heats colloidal CuS platelets, CuS sheets and CuSe sheets and follows their conversion from the hexagonal structure to a cubic copper-rich one by in situ TEM and XRD, with ex situ Raman, optical and EDS data. The conversion to a cubic phase, its topotactic character in the sheets, the loss of the dimer Raman modes and the earlier transformation of the platelet batch than the sheet batch are shown. The stated 40 °C later start of CuSe compared with CuS is not: the paper's own TEM and XRD intensity curves show CuSe converting at the same or lower temperature. Several other statements depend on an unstated onset threshold, on sample properties that were not matched or measured, or on air-heated specimens whose phases differ from those in situ.

**In plain language.** The authors heated very thin copper sulfide and copper selenide crystals and watched their internal structure rearrange. They show clearly that the rearrangement happens and that the smaller sulfide crystals change first. Their statement that the selenide holds out longer than the sulfide is not borne out by their own measurements. How much sulfur or selenium escapes can be inferred from the crystal phases formed, but whether more escapes after the structure has changed was not measured.

## 2. What the paper establishes

- The starting materials have the covellite and klockmannite structures and the stated size classes (A-01, A-02).
- Single-crystal TEM shows parent and cubic reflections replacing one another, with a discontinuous change of spacing and a coexistence interval (B-01, B-03, B-04, B-05). Tracking a reflection continuously during heating is a clear way to resolve this.
- All three materials form a cubic product in situ (B-06, C-02), with no other crystalline intermediate seen (C-04), and the nanosheets keep their layer orientation (E-04, E-05).
- The S–S and Se–Se Raman modes disappear and do not return on cooling (D-01, D-04).
- The platelet batch transforms earlier than the sheet batch by XRD, TEM and Raman (D-03, F-02); the direction holds at every XRD threshold.
- Loss of 40–50% of the chalcogen follows from the identified cubic phases if copper is retained (E-02).
- The CuSe cubic reflection keeps shifting after conversion (C-07).

## 3. Main problems

### 3.1 Critical

#### I-1: CuSe is not shown to start later than CuS (F-04, F-05)

The cubic product appears at the same temperature, 240 °C, in the XRD series of both sheet samples (pp. 6, 8), and in TEM at 245 °C in the CuSe crystal against 255 °C in the CuS sheet (p. 5). CuSe then reaches half loss of the parent near 258 °C against 301 °C for CuS (Fig. S4, my reading). The stated onsets of 200 and 240 °C are parent-curve values: they can be reproduced by taking the first point below the whole low-temperature range, but only because the CuSe curve dips at 80 °C, and at 240 °C both parents have lost the same fraction relative to 180 °C. With a common threshold of 90% of each low-temperature mean CuSe is later by about 19 °C, one temperature step in one run, and the order reverses from 80% downwards. The inference that chalcogen removal, and selenium's lower volatility, set the onset therefore has no established ordering to explain. Repeated XRD with refined phase fractions, compared at several conversion levels, would settle it.

### 3.2 Major

#### I-2: The size comparison does not isolate lateral size (A-03, F-01)

Thickness, ligand content and composition of the CuS platelets and sheets are not measured. Earlier work by this synthesis route gives platelets 3–5 nm thick and micron sheets 10–40 nm thick [C-001]. The platelets do transform first; the cause could be lateral size, thickness or another batch difference.

#### I-3: Onset temperatures and the anion's effect on the range rest on unmatched readings (C-01, C-05, F-06)

The onset rule on p. 5 has no numerical threshold. The platelet parent intensity falls from 40 °C onward, and the platelets are followed by (110), the sheets by (006). The quoted 160, 200 and 240 °C are defensible readings, but the CuS and CuSe values do not compare like with like (I-1). CuSe does convert over a narrower range (about 48 against 108 °C from 90% to 10%, half the contrast the text's 40 against 120 °C suggests), in one run each and with thickness and synthesis route not matched, so attributing it to the anion is open.

#### I-4: The ex situ series is not on the same footing as the in situ data (D-05, D-09)

Fig. S5, the only test of equivalence, is CuS only, and after 250–310 °C in air its peaks follow the hexagonal Cu2S lines rather than cubic digenite, with an extra sharp peak near 36.3°. The CuSe Se–Se mode survives at 280 °C, where in situ klockmannite is gone. The argument that carriers keep evolving after the parent phase has disappeared therefore mixes two treatments.

#### I-5: The second, "decoupled" stage is not demonstrated (E-08, E-09)

The cubic cell keeps growing, which is shown. That this is chalcogen loss separate from the first stage is not: no composition against temperature, no isothermal test and no beam control. The expansion rate from TEM (about 3.6 × 10⁻⁴ K⁻¹) is about four times that implied by the XRD shift of the same sample (about 8 × 10⁻⁵ K⁻¹), and the cited Figure S7 is missing.

## 4. Minor and cosmetic points

- The Cu:S rise in EDS is not from matched material and has no uncertainty (E-01); residual amine ligands could supply electrons for dimer reduction (E-03).
- Raman and XRD dimer and parent loss agree only within the step size and across different protocols (D-02); Fig. 5c is unchanged to 250 °C and mostly lost by 310 °C, earlier than the wording suggests (D-08).
- The tenfold expansion rate holds for one TEM crystal; XRD gives about 2.4 times the parent rate (B-09). The 40 against 120 °C width contrast is nearer 48 against 108 °C on one definition (C-06).
- Figure 2h circles four reflections, not the six described (B-07).
- The growing reflection in Fig. 3b is near 31.6–31.9°, not 32.3°, so the quoted a = 5.58 Å is doubtful; the integrated intensity rises about 12-fold, not more than 30-fold (C-03).
- No TEM calibration uncertainty; CuS parent cells read about 2% high; the XRD–TEM difference has the opposite sign for CuSe (B-02, B-10).
- The [112] exclusivity cannot be checked; Figure S7 is cited twice and absent (B-08).
- "Stoichiometric" is not measured; CuS EDS gives 0.83 (A-04).
- UV–vis normalization is undefined; the NS resonance is nearly gone at 250 °C (D-06, D-07).
- One crystal per sample cannot show crystal-to-crystal spread (B-11).
- Ordering dimer loss against structural change across two treatments is not supported (E-07); preserved orientation does not make the change non-displacive (E-06); two materials do not establish a mismatch–width link (F-07).
- The bulk comparison uses a different kind of transition and a computational study (F-03); the novelty statement was not evaluated (F-08); processing temperatures apply to short anneals (F-09).
- Editorial: "(amount)" placeholder (p. 14); "may also the temperature range" and "removal is sets" (pp. 12–13); ref. 14 prints "covellite, cuse" for covellite, CuS.

## 6. References

Full text read: refs. 4, 5 (arXiv versions) and 31. Abstract only: 8, 13, 18, 26, 30, 41, 49, 56, 57. Record only: 16, 42, 43, 45. Ref. 4 supports the synthesis but reports no thermal size study; ref. 31 concerns a reversible Cu2S polymorph change; ref. 30 is computational; ref. 18 supports S–S reduction and also shows an alternative electron source; ref. 57's abstract concerns low-temperature deposition and does not appear to address the statement it is cited for, though the full text was not read. All looked-up records match; only ref. 21 carries an erratum.

## 7. Methods

- **Sound:** continuous single-crystal tracking; two in situ techniques agreeing on the cubic product; low-frequency Raman modes as a second marker.
- **Gaps:** sample dimensions and composition; TEM calibration, dose and replication; a numerical onset threshold and consistent reflections; equivalence of the air-heated series; calibrated composition; uncertainties, data and code.

## 8. What would settle the open questions

The first two would resolve the Critical issue.

1. Repeated in situ XRD of CuS and CuSe sheets with refined phase fractions and one onset definition.
2. Measured thickness and ligand content of all three batches, matched where a comparison is made.
3. TGA with mass spectrometry, or calibrated EDS on marked crystals, for chalcogen release against temperature.
4. Raman, XRD and optics on the same specimens, or ex situ heating under N2, with indexed patterns.
5. A beam-blanked TEM run and a temperature and scale calibration.
6. Raw optical spectra, Figure S7, the Fig. 2h raw FFT and the analysis code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: all three form a cubic product | established |
| C-01: CuS onsets 160 and 200 °C | established in part |
| C-05: CuSe transforms from 240 to 280 °C | established in part |
| D-04: dimer modes disappear irreversibly | established |
| E-02: 40–50% of the chalcogen leaves | established |
| E-04: restacking with preserved orientation | established |
| E-08: two decoupled steps | established in part |
| F-01: robustness tunable by lateral size | established in part |
| F-04: CuSe starts 40 °C later than CuS | contradicted |
| F-05: chalcogen removal sets the onset | not established |
| F-06: the anion sets the transformation range | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Morphology and lateral size | 1 | Supported | none | Medium |
| A-02 | Phase identity of the starting materials | 1 | Supported | none | High |
| A-03 | CuS samples differ only in lateral size | 2 | Unsupported | Major | Medium |
| A-04 | Stoichiometric starting materials | 1 | Unsupported | Minor | Medium |
| B-01 | Hexagonal [001] patterns at room temperature | 1 | Supported | none | High |
| B-02 | Starting lattice parameters | 1 | Partially Supported | Minor | High |
| B-03 | NPL coexistence window | 1 | Supported | none | High |
| B-04 | CuS NS transformation sequence | 1 | Supported | none | High |
| B-05 | CuSe NS transforms over a short interval | 1 | Supported | none | Medium |
| B-06 | Cubic product in all three crystals | 2 | Supported | none | Medium |
| B-07 | Six reflections in the CuS NS product | 1 | Contradicted | Minor | Medium |
| B-08 | NPL ends on a [112] zone | 1 | Cannot Evaluate | Minor | Medium |
| B-09 | Fast expansion of the cubic product | 2 | Partially Supported | Minor | Medium |
| B-10 | TEM and XRD cell sizes agree within calibration | 1 | Partially Supported | Minor | Medium |
| B-11 | Onset varies between crystals | 1 | Unsupported | Minor | Medium |
| C-01 | CuS onset temperatures by XRD | 2 | Partially Supported | Major | Medium |
| C-02 | Both CuS samples form the same cubic product by XRD | 1 | Supported | none | Medium |
| C-03 | NS cubic reflection position and growth | 1 | Contradicted | Minor | Medium |
| C-04 | No other crystalline intermediate | 1 | Supported | none | Medium |
| C-05 | CuSe onset and completion | 2 | Partially Supported | Major | Medium |
| C-06 | CuSe converts over a narrower range | 2 | Partially Supported | Minor | Medium |
| C-07 | CuSe cubic reflection keeps shifting | 1 | Supported | none | Medium |
| D-01 | Last temperature showing the dimer modes | 1 | Supported | none | High |
| D-02 | Dimer loss tracks parent loss | 2 | Partially Supported | Minor | Medium |
| D-03 | Raman shows the CuS size effect | 1 | Supported | none | Medium |
| D-04 | Irreversible loss of the dimer modes | 1 | Supported | none | Medium |
| D-05 | Ex situ XRD matches the in situ sequence | 2 | Contradicted | Major | Medium |
| D-06 | NPL plasmon shift and weakening | 1 | Partially Supported | Minor | High |
| D-07 | NS plasmon persists to 250 °C | 1 | Partially Supported | Minor | High |
| D-08 | CuSe response onset and collapse | 1 | Partially Supported | Minor | High |
| D-09 | Carriers outlast the parent phase in CuSe | 2 | Unsupported | Major | Medium |
| E-01 | EDS shows the composition change | 2 | Partially Supported | Minor | Medium |
| E-02 | Fraction of chalcogen lost | 2 | Supported | none | Medium |
| E-03 | Only chalcogen loss can break a dimer | 2 | Unsupported | Minor | Medium |
| E-04 | Restacking with preserved layer orientation | 2 | Supported | none | Medium |
| E-05 | Extinction of N ≠ 3n reflections | 1 | Supported | none | High |
| E-06 | Transformation is compositional, not displacive | 2 | Unsupported | Minor | Medium |
| E-07 | Dimers break as the transformation advances | 2 | Unsupported | Minor | Medium |
| E-08 | Two decoupled steps | 2 | Partially Supported | Major | Medium |
| E-09 | Excess expansion attributed to continued loss | 2 | Unsupported | Major | Medium |
| F-01 | Robustness tunable by lateral size | 2 | Partially Supported | Major | Medium |
| F-02 | Size sets when, not what | 1 | Supported | none | Medium |
| F-03 | Onsets below bulk consistent with size | 1 | Partially Supported | Minor | Medium |
| F-04 | CuSe starts 40 °C later than CuS | 2 | Contradicted | Critical | Medium |
| F-05 | Chalcogen removal sets the onset | 2 | Unsupported | Critical | Medium |
| F-06 | Anion sets the temperature range | 2 | Partially Supported | Major | Medium |
| F-07 | Width follows interfacial mismatch | 2 | Unsupported | Minor | Medium |
| F-08 | Prior work has not separated stability from pathway | 1 | Cannot Evaluate | Minor | Low |
| F-09 | Defines processing temperatures | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lesyuk et al. 2018, Nanoscale | full_text | confirmed |
| C-002 | Zhang et al. 2024, Chem. Mater. | abstract | confirmed |
| C-003 | Rivest et al. 2011, JPCL | full_text | confirmed |
| C-004 | Will et al. 2002, Eur. J. Mineral. | abstract | confirmed |
| C-005 | Liu et al. 2017, Chem. Mater. | abstract | confirmed |
| C-006 | Machado et al., arXiv:cond-mat/0402012 | full_text | corrected |
| C-007 | Xie et al. 2015, Chem. Mater. | abstract | confirmed |
| C-008 | Hu et al. 2024, Chem. Mater. | abstract | confirmed |
| C-009 | Parekh et al. 2026, Small | full_text | confirmed |
| C-010 | Sarapajevaite and Baltakys 2022 | metadata | unverified |
| C-011 | Chakrabarti and Laughlin 1981 | metadata | unverified |
| C-012 | Ishii et al. 1993 | metadata | unverified |
| C-013 | Selivanov et al. 2007 | abstract | confirmed |
| C-014 | Dennyson Savariraj et al. 2017 | abstract | confirmed |
| C-015 | Egerton 2019, Micron | abstract | confirmed |
| C-016 | Newbury and Ritchie 2013, Scanning | abstract | confirmed |
| C-017 | Kaur et al. 2007 | metadata | unverified |
| C-018 | Parekh et al. 2026, Nano Lett. | abstract | confirmed |
| C-019 | Coughlan et al. 2017, Chem. Rev. | abstract | confirmed |

## Appendix C: Limits of this review

- Figure S7 is cited and was not supplied; no ancillary files are listed.
- No raw data, frames or code are available. Values from figures were read by eye from rendered or embedded images, with the uncertainties stated.
- Several publisher sites were outside the session's network allowance. Refs. 16, 42, 43 and 45 were not read; others only as abstracts.
- The identification of possible Cu2O in Fig. S5 was not checked against a reference pattern.
- No person has checked this review.
