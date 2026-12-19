# Review of "Probing phase robustness and size effect in 2D nanosized copper chalcogenides via in situ tracking"

| | |
|---|---|
| Paper | arXiv:2612.00273, v1 (30 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper heats ~50 nm CuS nanoplatelets, µm CuS nanosheets grown from them, and µm CuSe nanosheets, and follows their conversion from layered covellite/klockmannite to a cubic Cu-rich phase by single-crystal in situ TEM, ensemble in situ XRD, and ex situ Raman and optical absorption. It claims a size-dependent onset, an anion-dependent transformation width, and a two-step mechanism (dimer breaking with restacking, then continued chalcogen loss). The structural part holds well: the hexagonal-to-fcc restacking with (001)hex ∥ {111}fcc, the irreversible loss of the S–S and Se–Se modes, and the earlier transformation of the platelet sample in every technique are all shown. What does not hold as written is the mechanism's second step and the anion conclusions: "continued chalcogen loss" is inferred from lattice expansion and ex situ optics without any composition-versus-temperature measurement, and the stated 40 °C later onset of CuSe disappears when the paper's own onset criterion is applied consistently to Fig. S4 (TEM and Raman agree with this). The single most important reason is that composition, sample thickness and onset criteria — the variables the conclusions turn on — are not measured or not applied uniformly.

**In plain language.** When these tiny copper sulfide and selenide crystals are heated, their atomic layers rearrange into a different, cubic structure. The paper shows this rearrangement clearly and shows that the smallest crystals change at lower temperatures than the larger ones. But it does not measure how much sulfur or selenium the crystals lose as they heat, so its claim that the change happens in two separate steps is a reasonable guess, not a demonstration. Its claim that the selenide starts changing later than the sulfide is not borne out by its own data.

## 2. What the paper establishes

- **Starting materials.** Phase-pure covellite and klockmannite with the stated morphologies (A-01, A-02).
- **Single-crystal transformation sequences.** For one crystal of each sample, the TEM traces show coexistence of parent and product spots over 6–26 °C, product cubic cells of 5.64–5.72 Å, and discontinuous jumps of the tracked spacing of 3.4% (CuS NS) and 2.0% (CuSe NS), which recompute from the quoted reciprocal spacings (B-02 to B-05). The frame-by-frame FFT tracking of every reflection is an informative design (Topic 1).
- **Orientation relationship.** Only reflections with N = h² + hk + k² divisible by three survive, which is exactly the set allowed in an fcc [111] zone, and the XRD of flat-lying sheets shows basal reflections replaced by cubic (111): the parent basal plane becomes a {111} plane of the product (B-08, F-01; ref [50] supports the extinction premise, C-006).
- **Products.** Both systems convert to cubic cells matching Cu-rich digenite and berzelianite (C-02, C-07, G-03), and size does not change the product (F-06).
- **Irreversible loss of the chalcogen dimers.** No S–S or Se–Se stretch is detected in cooled samples after the transformation (D-01, D-04).
- **Ordering by size.** The platelet sample transforms earlier than the nanosheets grown from it in TEM, XRD, Raman and optical absorption (D-03, E-04, with E-01).
- **Narrower range for CuSe.** The CuSe nanosheets complete the transformation over a narrower range than the CuS nanosheets in both TEM and XRD, by a factor of about 1.5–2 on a consistent criterion (C-06).
- **Practical temperatures.** The onset ranges do give usable upper processing temperatures for these materials (G-07).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails outright; each stands in a narrower form.

### 3.2 Major

**(a) The second step ("continued chalcogen loss") is inferred, not measured** (G-01, F-10, B-06, D-06, F-11, E-05). The evidence is (i) the cubic product's lattice expanding after the parent has gone, about ten times the parent's rate in one TEM crystal but only ~2.4 times in the ensemble XRD of the same sample (~8 × 10⁻⁵ vs 3.6 × 10⁻⁴ K⁻¹; p. 12, Fig. 2a), and compared with the parent rather than with the product phase's own thermal expansion, for which data exist (ref [56] measured Cu1.8S cells versus temperature, C-003); the fit figure S7 is missing; (ii) NIR absorbance surviving in an air-heated CuSe aliquot at 310 °C that was never shown to be cubic (E-05); (iii) one before/after EDS pair on CuS (Fig. S6) whose Si-normalised signals show S nearly unchanged (S/Si 0.20 → 0.19) and Cu up 75% (D-06). Alternatives — intrinsic expansion of the superionic product, Cu redistribution among sites (described for high digenite in ref [41], C-009), coherency-strain relaxation, beam effects — are not tested. The supporting citation [57] concerns solution deposition of films (C-008, abstract). *Would resolve:* thermogravimetry/evolved-gas analysis under the XRD conditions; the product's lattice parameter on cooling (fixed composition) compared with heating.

**(b) "Klockmannite starts to convert 40 °C later" is contradicted by the paper's own data** (F-07, and F-08 which rests on it). Under the paper's onset definition (p. 5), the (006) intensities in Fig. S4b,c begin their sustained decline at ~200 °C in both nanosheet samples, and the first product signal appears at ~240 °C in both; the quoted 200 vs 240 °C mixes the two criteria. In situ TEM gives CuSe 245 °C and CuS NS 255 °C (p. 5); Raman loses both dimer modes between 280 and 320 °C (p. 8). The volatility argument for chalcogen removal setting the onset (F-08) therefore has no premise. *Would resolve:* onsets from one numerical criterion with uncertainties for both samples.

**(c) The size and anion attributions are not isolated** (A-04, A-05, F-04, G-02, G-04, G-05). The nanosheets were grown from the platelets with additional precursor (amount given as the placeholder "(amount)", p. 14), and no thickness, defect density or ligand content is reported for any sample; the CuSe nanosheets come from a different synthesis (220 °C, oleylamine/ODE). Each comparison uses one batch of each sample. The observed differences are real; their cause — lateral size, thickness or growth history; anion or synthesis — is not shown. "Tuned by lateral size" rests on two sizes of one compound (G-04). *Would resolve:* thickness measurements (AFM or cross-section TEM); a third lateral size; CuS and CuSe sheets from one route.

**(d) The ex situ–in situ bridge is weaker than stated** (F-02, D-02, E-02, E-05). Fig. S5 shows ex situ XRD for one CuS sample only (no CuSe), heated 5 min rather than the 3 min used for Raman and optics, and its 250–310 °C patterns contain reflections that coincide with the plotted hexagonal Cu2S reference, not only digenite. The optics temperatures differ from the Raman series, and the NPL dimer mode disappears ~60 °C before the parent in situ (p. 11). Comparisons of "before/after" orderings across air, N2 and vacuum therefore carry an unquantified atmosphere effect. *Would resolve:* indexed ex situ XRD of every sample at every optical/Raman temperature, or in situ Raman/NIR in N2.

**(e) Onset values carry no uncertainty and depend on the criterion** (C-01, G-02). The NPL covellite (110) falls monotonically from 40 °C (Fig. S4a), so the literal definition would give ~40–60 °C; "160 °C" is where the decline steepens, and the product (220) is detectable from ~120–180 °C, while the text says it "appears … from 240 °C" (C-03). The NPL-before-NS ordering survives every reading.

## 4. Minor and cosmetic points

- Fig. 5b shows no resonance at 250 °C, contradicting "Their resonance persists until about 250 °C" (E-03).
- TEM CuS parent lattice parameters are ~2% above covellite (3.86–3.88 vs 3.794 Å) while CuSe matches; no TEM calibration is given, and the "within the calibration uncertainty" explanation of the TEM–XRD difference (C-05) fails because the sign of the difference flips between CuS and CuSe (B-01, C-05).
- "Stoichiometric" is not measured; the only EDS gives Cu:S = 0.83 (A-03).
- "A dimer can only break if one of its two atoms leaves the crystal as a neutral atom" (p. 8) overstates the Discussion's "One simple way" (p. 10); residual oleylamine is a possible reductant (D-05, F-12).
- The plasmon-before-structure ordering in the NPLs compares air-heated optics with N2 XRD; ligand loss and aggregation also redshift an LSPR (E-02).
- The tilt explanation for the NPL [112] pattern is conjecture (B-07); single-crystal-vs-ensemble widths may reflect heating rate rather than crystal-to-crystal variation (F-03).
- The interfacial-mismatch explanation of the narrower CuSe range is a two-point correlation (F-09).
- The outlook "can be applied to other 2D nanomaterials" is untested (G-06).
- Ref [30], cited for a "measured" size dependence, is computational (C-005); ref [31] concerns a different transition (C-004) (F-05).
- Text: "chalcogen removal is sets the onset" (p. 13), "may also the temperature range" (p. 12), placeholder "(amount)" (p. 14); Fig. S7 cited but missing; Raman temperatures in Methods (40 °C steps) omit the 220 °C NPL point; UV–Vis said to be "from the same ex situ sample series as the Raman" but at different temperatures; Fig. 5 normalisation unstated; Raman laser power not stated; no electron dose reported.

## 6. References

All 23 references with a DOI that were run through `verify_citations.py` match their records; none carries a notice. Of the references the argument leans on: ref [50] supports the extinction rule (C-006); ref [31] (C-004) and ref [36] (C-007) support their uses only in part (different transition / different reaction); ref [30] supports in part, as theory rather than the measurement the text says (C-005); ref [41] supports the digenite structure but its abstract does not address the composition–cell relation (C-009); ref [56] measured cell parameters of CuS and Cu1.8S versus temperature (C-003), which makes the product's own expansion the appropriate benchmark; ref [57] could not be judged from its abstract, which concerns a different process (C-008). Refs [43] (Raman assignments) and [45] (bulk covellite decomposition at ~300 °C) could be reached only as bibliographic records (C-001, C-002); statements resting on them are unverified, and F-05 is Cannot Evaluate for that reason.

## 7. Methods

- **In situ TEM (Topic 1):** informative continuous tracking; no dose, no pixel or MEMS temperature calibration, one crystal per sample.
- **In situ XRD (Topic 2):** useful intensity curves (Fig. S4); onset criterion not applied uniformly; no uncertainties; different reflections for different samples.
- **Samples (Topic 3):** sensible design varying one parameter at a time in intent; thickness, composition and ligands not measured; one batch each.
- **Ex situ bridge (Topic 4):** ex situ XRD added (good), but only for one CuS sample and with unassigned reflections.
- **Composition (Topic 5):** the weakest link — two EDS spectra on one specimen.
- **Consistency (Topic 6):** size ordering consistent across techniques; expansion rate and CuSe-vs-CuS onset inconsistent between techniques.
- **Availability (Topic 7):** no data or code; Fig. S7 missing.

## 8. What would settle the open questions

1. Thermogravimetry with evolved-gas mass spectrometry under the XRD conditions for all three samples: directly tests continued chalcogen loss and its amount (G-01, F-10, F-11).
2. Onsets and completion temperatures for all samples from one numerical criterion, with uncertainties (F-07, C-01, C-06, G-02, G-05).
3. Thickness (AFM or cross-section TEM) of all three samples, and one intermediate lateral size of CuS (A-04, A-05, F-04, G-04).
4. The cubic product's lattice parameter on cooling from 400 °C, compared with heating; and Fig. S7 (B-06, F-10).
5. Indexed ex situ XRD of every sample at the Raman/optical temperatures and heating time, or in situ Raman/NIR in N2 (F-02, E-05).
6. Dose-controlled, same-area EDS and a beam-blanked heating run (D-06, B-06).

No Critical findings; items 1–3 are the smallest set that would resolve the Major findings on the mechanism and on the size and anion attributions.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01: two decoupled steps — dimers break and layers restack, then continued chalcogen loss | established in part |
| G-02: CuS stability depends on size; NPLs 160–300 °C, NSs stable to 200 °C | established in part |
| G-03: CuSe similar stability, transforming after 240 °C; both form a cubic Cu-rich phase | established |
| D-04: S–S and Se–Se modes disappear irreversibly | established |
| G-04: thermal robustness can be tuned by lateral size | established in part |
| G-05: the anion sets the temperature range of the transformation | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | NPL ~50 nm; NSs 1–4 µm | 1 | Supported | none | Medium |
| A-02 | Index to covellite / klockmannite | 1 | Supported | none | High |
| A-03 | Stoichiometric | 1 | Partially Supported | Minor | Medium |
| A-04 | CuS samples differ only in lateral size | 2 | Unsupported | Major | High |
| A-05 | NSs differ only in the anion | 2 | Unsupported | Major | High |
| B-01 | Initial TEM a = 3.88/3.86/3.94 Å | 1 | Partially Supported | Minor | High |
| B-02 | NPL TEM sequence | 2 | Supported | none | Medium |
| B-03 | CuS NS TEM sequence | 2 | Supported | none | Medium |
| B-04 | CuSe NS TEM sequence | 2 | Supported | none | Medium |
| B-05 | Jumps of 3.4% and 2.0% | 2 | Supported | none | High |
| B-06 | Product expands ten times faster | 2 | Partially Supported | Major | Medium |
| B-07 | NPL ends on [112], probably tilted | 1 | Partially Supported | Minor | Medium |
| B-08 | (001)hex ∥ {111}fcc from extinctions | 2 | Supported | none | High |
| C-01 | XRD onsets 160 / 200 °C | 2 | Partially Supported | Minor | Medium |
| C-02 | NS digenite (111), a = 5.58 Å | 1 | Supported | none | High |
| C-03 | NPL cubic (220) from 240 °C | 1 | Partially Supported | Minor | Medium |
| C-04 | No intermediate crystalline phase | 2 | Supported | none | Medium |
| C-05 | XRD–TEM 1% within calibration | 1 | Unsupported | Minor | High |
| C-06 | CuSe range 40 vs CuS 120 °C | 2 | Partially Supported | Minor | Medium |
| C-07 | CuSe cubic (111) 31.1° → 30.5° | 1 | Supported | none | Medium |
| D-01 | Dimer-mode loss temperatures | 1 | Supported | none | Medium |
| D-02 | Dimer lost with parent in every sample | 2 | Partially Supported | Minor | High |
| D-03 | All techniques show the same size effect | 2 | Supported | none | Medium |
| D-04 | Dimer modes disappear irreversibly | 1 | Supported | none | High |
| D-05 | Dimer can only break by neutral-atom loss | 2 | Unsupported | Minor | Medium |
| D-06 | EDS Cu:S 0.83 → 1.56 | 2 | Partially Supported | Major | Medium |
| E-01 | NPL LSPR redshift and weakening | 1 | Supported | none | Medium |
| E-02 | Plasmon changes before structure | 2 | Partially Supported | Minor | Medium |
| E-03 | NS resonance persists to ~250 °C | 1 | Contradicted | Minor | High |
| E-04 | Delayed optics in NSs supports size effect | 2 | Supported | none | Medium |
| E-05 | CuSe carriers evolve after parent gone | 2 | Partially Supported | Major | Medium |
| F-01 | Restacking; compositional transformation | 2 | Supported | none | Medium |
| F-02 | Ex situ XRD same sequence as in situ | 2 | Partially Supported | Major | Medium |
| F-03 | Onset varies crystal to crystal | 2 | Partially Supported | Minor | Medium |
| F-04 | 40 °C difference: genuine size dependence | 2 | Partially Supported | Major | Medium |
| F-05 | Below bulk 300 °C by a consistent margin | 2 | Cannot Evaluate | Minor | Low |
| F-06 | Size sets when, not what | 1 | Supported | none | Medium |
| F-07 | Klockmannite starts 40 °C later | 2 | Contradicted | Major | Medium |
| F-08 | Chalcogen removal sets the onset | 2 | Unsupported | Major | Medium |
| F-09 | Larger mismatch, wider range | 2 | Unsupported | Minor | Medium |
| F-10 | Excess expansion from chalcogen loss | 2 | Unsupported | Major | Medium |
| F-11 | 40–50% of chalcogen leaves | 2 | Partially Supported | Major | Medium |
| F-12 | Chalcogen loss supplies the electrons | 2 | Partially Supported | Minor | Medium |
| G-01 | Two decoupled steps | 2 | Partially Supported | Major | Medium |
| G-02 | CuS stability depends on size | 2 | Partially Supported | Major | Medium |
| G-03 | CuSe similar; cubic Cu-rich products | 2 | Supported | none | Medium |
| G-04 | Robustness tunable by lateral size | 2 | Partially Supported | Major | Medium |
| G-05 | Anion sets the temperature range | 2 | Partially Supported | Major | Medium |
| G-06 | Applicable to other 2D nanomaterials | 2 | Unsupported | Minor | Medium |
| G-07 | Helps define processing temperatures | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ishii et al., J. Solid State Chem. 105, 504 (1993) [ref 43] | metadata | unverified |
| C-002 | Sarapajevaite and Baltakys, J. Therm. Anal. Calorim. 147, 10951 (2022) [ref 45] | metadata | unverified |
| C-003 | Selivanov et al., Inorg. Mater. 43, 573 (2007) [ref 56] | abstract | confirmed |
| C-004 | Rivest et al., J. Phys. Chem. Lett. 2, 2402 (2011) [ref 31] | abstract | confirmed |
| C-005 | Hu et al., Chem. Mater. 36, 7108 (2024) [ref 30] | abstract | confirmed |
| C-006 | Kirkland et al., Proc. R. Soc. Lond. A 440, 589 (1993) [ref 50] | abstract | confirmed |
| C-007 | McDowell et al., Nano Lett. 15, 1264 (2015) [ref 36] | abstract | confirmed |
| C-008 | Dennyson Savariraj et al., J. Phys. Chem. C 121, 25440 (2017) [ref 57] | abstract | confirmed |
| C-009 | Will et al., Eur. J. Mineral. 14, 591 (2002) [ref 41] | abstract | confirmed |

## Appendix C: Limits of this review

- Figure S7 (expansion-coefficient fits; ⟨112⟩ indexing) is cited but not in the PDF, and arXiv lists no ancillary files; B-06, B-07 and F-10 were judged without it. The FFT script was not supplied.
- No raw data were available; all values from figures were read from rendered pages (Fig. S4 at 250 dpi, Fig. 5 at 400 dpi, Fig. 4 at 600 dpi) and are approximate.
- Refs [43] and [45] could not be opened beyond their records (publisher hosts not reachable from this session); refs [30], [31], [36], [41], [50], [56], [57] were read at abstract level only. No reference was read in full.
- Other references were checked only for their bibliographic record, or not at all where no DOI was found.
- Phase 7 was done in the same context as the review, because no sub-agent tool was available in this session.
