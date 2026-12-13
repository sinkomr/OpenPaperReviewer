# Review of "Magnetic order in Tb and Dy substituted La3Ni2O7 and effects of high-pressure high-temperature O2 annealing"

| | |
|---|---|
| Paper | arXiv:2611.25349, v1 |
| Notices on the paper | none found (arXiv abstract page checked; no journal version) |
| Review | standard; 2026-12-12 to 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that 10% Tb or Dy on the La site of polycrystalline La3Ni2O7 produces low-temperature magnetic order (χ anomalies near 13 and 11 K, a spin-flop-like field response, and extra neutron peaks), and that a high-pressure oxygen anneal makes all samples more metal-like, keeps the density-wave anomaly, creates a secondary La3Ni2O7-type phase and nearly removes the Tb/Dy magnetic signatures. The observations hold: the χ and m(H) features, the extra neutron scattering and its field suppression, the metallization and the suppression of the magnetic signatures by annealing are all plainly in the data (29 of 51 claims Supported). What does not fully hold is the interpretation placed on them. The neutron data do not show that the order is long-range (peak widths are not compared with the resolution), do not fix the onset temperatures, and give no propagation vector or ordered moment, so neither the bulk nature of the order in the 327 phase nor its antiferromagnetic character is established. The attribution of the anneal's effect to structural change rather than oxygen uptake is not tested. The single most important reason: no ordered moment or magnetic structure is extracted, so the size and location of the order remain open.

**In plain language.** The authors replaced a small part of the lanthanum in a nickel oxide (a relative of a new high-temperature superconductor) with terbium or dysprosium. Magnetic measurements and neutron scattering show that these added atoms become magnetically ordered below about 13 and 11 kelvin, which is solid evidence of some magnetic ordering. But the data do not yet show how far the order extends, what pattern it has, or that it fills the whole sample. Heating the samples in high-pressure oxygen made them conduct more like metals and wiped out the magnetic signals, but the experiment cannot tell whether that is due to added oxygen or to the new crystal phase the treatment created.

## 2. What the paper establishes

- **Sample series.** Pr, Eu, Gd, Tb and Dy enter the Amam La3Ni2O7 structure with only trace NiO, while 10% Ho, Er, Tm, Yb leave oxide impurities (A-01, A-03). Both PXRD and, for Tb and Dy, high-resolution NPD support the phase purity.
- **Annealing.** The ~70 bar O2 anneal creates a secondary phase in every Ln sample except La2PrNi2O7 (A-05), consistent with a published study of unsubstituted La3Ni2O7 (C-008); it turns the high-temperature R(T) metal-like in every sample (E-03) while the density-wave anomaly survives with upward shifts of at most ~15 K (E-04).
- **Magnetism of the other Ln.** Pr, Gd and Ho–Tm samples are paramagnetic to 2 K, Eu is Eu3+ (J = 0), and the Er shoulder fits Er2O3 (B-01–B-03). The paper rightly declines to claim superconductivity from a tiny low-field feature in La2PrNi2O7 (B-04).
- **Tb and Dy anomalies.** The χ(T) shoulder and peak (B-05), the dm/dH maxima at ~1.1 and ~0.8 T that exist only below TN (B-06), and free-ion effective moments (B-09) are clear. The extra neutron scattering grows on cooling and is seen at the same d-spacings on both diffractometers (recomputed: 4.67 Å and 2.97 Å, which fall exactly where the 8 T difference patterns on Echidna show field-suppressed dips) (C-02, C-07). The binary Tb and Dy oxides and NiO are excluded as the source (B-08). This is a well-made combination of thermodynamic and neutron evidence that the Ln moments enter a magnetically correlated state at low temperature.
- **Annealing suppresses the Tb/Dy signatures** in χ(T) and m(H) (E-08), while the magnetism of the other Ln samples is unchanged (E-07), a useful within-paper control.
- **Structure and discussion.** The Ni–O–Ni angle of the Tb and Dy samples is well below that of La3Ni2O7 and matches the Pr and Sm values in the cited studies (D-03, confirmed by recomputing from [24] and reading [31]); the departure of Gd from de Gennes scaling is clear (F-01); the molecular-field arithmetic is correct (B-11).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**(a) Long-range order and its onset are not shown by the neutron data (C-03; also C-06).** The headline says the extra neutron peaks "indicate that both samples develop long-range magnetic order below ~13 and 11 K". The doublet components have FWHM 1.21° and 1.42° (Fig. 5 caption), but the instrumental resolution is not given and no comparison with the nuclear peaks is made; in the Fig. 5 insets the nuclear reflections look narrower. Fig. 5(c) shows the Tb intensity rising from ~21 K with no break at 13 K; Fig. 5(d) has no Dy points between 13 and 30 K. The transition temperatures therefore come from χ alone. No heat capacity is reported. What would resolve it: magnetic peak widths against the measured resolution, and finer temperature steps through 10–25 K.

**(b) Bulk order of the 327 phase, and its AFM character, not demonstrated (C-09; B-07, B-10, B-12).** No propagation vector, magnetic structure or ordered moment is derived, so it cannot be checked that the magnetic intensity corresponds to the Ln content of the whole 327 phase. Tb is ≈7.3 wt% of the compound, so an undetected Tb-rich phase at ~1 wt% would hold ~12% of the Tb; detection limits are not stated and Ln homogeneity was not mapped. After annealing, ~77% (Tb) and ~87% (Dy) of the sample is still Amam (Fig. 2(d)), yet the order nearly disappears (E-08), which sits awkwardly with a robust intrinsic property of the Amam phase unless the anneal also changed that phase. The AFM assignment rests on a powder dm/dH maximum, which a metamagnetic transition of strongly anisotropic Tb3+/Dy3+ moments could also give, and on negative Curie–Weiss temperatures that, for non-Gd rare earths fitted down to 30 K, include crystal-field contributions (C-003). Spin-glass freezing, proposed for the same composition in [44] (C-010), was not tested by ac susceptibility (C-005). The claim that the structure is "incommensurate" (C-04) has no propagation-vector search behind it (C-004). What would resolve it: an ordered moment per Ln from the existing data, a k-search, and ac χ through TN and TN′.

**(c) The cause of the anneal-induced suppression is undetermined (E-09; E-05, E-06).** The abstract suggests "a possible association with the accompanying structural modifications". Oxygen content was not measured before or after annealing (E-06), the secondary phase is not identified (A-07), and the comparison with [43] could not be checked (C-009). The persistence of most of the Amam phase while the order vanishes argues that the anneal changed the remaining Amam phase (for example its oxygen content), the very alternative the paper sets aside. [34] (C-008) reports that fast cooling avoids the secondary phase, which would make a direct control.

**(d) Identity of the secondary phase (A-07).** The abstract states that annealing formed "La3Ni2O7 polymorphs", while the text says the secondary phase "cannot be unambiguously determined" from PXRD; candidate models are not compared quantitatively and composition was not measured.

**(e) Comparisons with Pr, Nd and Sm and the "platform" claim (F-04, F-05).** Pr (this work) and Nd ([30], C-006) are reported paramagnetic, but no source checked reports the absence of order for Sm ([31] does not discuss it, C-007), and compositions differ (x = 0.3 vs ~1). No measurement under pressure is reported, the order is removed by the anneal often used to improve superconducting samples, and the paper itself notes that Tb/Dy distortions "may further suppress superconductivity" (p. 13), so "establishing ... promising platforms" goes beyond the evidence.

## 4. Minor and cosmetic points

- A-02/D-01: the ~0.2% volume change from PXRD (Eu → Dy) disagrees with the 1.5–1.7% implied by Table 1 against La3Ni2O7; no La3Ni2O7 was made in this work.
- A-04: the 23–55% Ln fraction in impurities follows only if the host keeps x = 0.3; with the nominal composition conserved, the same weight fractions give ≈29% (Ho), 79% (Er), 90% (Tm) and ~100% (Yb).
- D-05: the in-plane Ni–O "shrinkage" (2.006/2.042 → 1.91–1.93 Å) comes from La3Ni2O7 values that could not be found in [14] (C-001) and are geometrically unusual; La2.7Pr0.3Ni2O7 in [24] has 1.917/1.938 Å (recomputed, C-002).
- D-04: "strongest per-Ln suppression of θ to date" compares 3–5 K values with 295 K ones and does not survey the literature.
- D-06: "higher electrical resistivity shown in Fig. 7(a)" cannot be read from normalized R.
- E-01: the Dy sample shows no identifiable DW anomaly before annealing, so "all of the samples" is eight of nine.
- E-02: no La3Ni2O7 control, and TDW is defined differently from [14] (dR/dT midpoint vs ρ minimum).
- C-05: the calculated oxide magnetic peak positions are asserted, not shown.
- B-12: small HA/HE follows from the spin-flop model assumed, so it cannot confirm weak anisotropy.
- No uncertainties on TN, TN′, µ0HSF, TCW, µeff, TDW or weight fractions; no Rietveld agreement indices.
- NPD samples are from different batches than the VSM samples, and their χ(T) is not shown.
- Cosmetic: Fig. 7 caption says the TDW markers are in "panels b and d" (they are in c and d); refs. [26] and [66] are the same paper; ref. [40] has an incomplete arXiv identifier (a matching Nat. Commun. 17, 9267 (2026) paper exists); ref. [34] is cited under its arXiv title with the journal venue; Fig. S4 is not referred to in the main text; "Echidna spectrometer" in the Table 1 caption (Echidna is a diffractometer, as Sec. 2.4 says).

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Deep-dives in `04_references/`. Support their use: [24] (C-002; θ values reproduced from its coordinates), [30] (C-006, abstract), [34] (C-008), [44] (C-010, abstract), [55] (C-011, abstract). Support in part: [14] (C-001; sol-gel route, δ ≈ 0.07 and TDW confirmed, but the 5 K structural values in Table 1 were not found in the arXiv version, and the published full text could not be opened), [31] (C-007; angle confirmed, magnetic order of Sm not discussed). Could not access: [43] (C-009, metadata only). Bibliographic records of all 84 references were checked: all exist; [20] and [22] carry correction notices (background only).

## 7. Methods

Sound: the combination of χ, m(H) and NPD on two instruments; the field-dependent NPD with an above-TN comparison; before/after-anneal comparisons with the other Ln samples as controls; a named data repository. Gaps: no measured composition or oxygen content and one sample per composition (Topic 1); no magnetic structure, ordered moment, resolution comparison or detection limit in the NPD (Topic 2); borrowed χ0, no uncertainties and crystal-field effects not treated in the magnetization analysis (Topic 3); no La3Ni2O7 reference and no refinement statistics in the structural work (Topic 4); normalized resistance only (Topic 5); oxygen uptake and phase formation not separated in the anneal (Topic 6).

## 8. What would settle the open questions

1. An ordered moment per Tb/Dy from the existing Wombat/Echidna data (magnetic intensity normalised to nuclear peaks), with a propagation-vector search. Would settle C-03, C-04, C-09.
2. Magnetic peak widths compared with the measured instrumental resolution, and NPD temperature scans in 1–2 K steps through 10–25 K. Would settle "long-range" and the onsets (C-03, C-06).
3. ac susceptibility at several frequencies through TN and TN′, and heat capacity of the same samples (B-07, C-03).
4. TGA oxygen content before and after annealing, and a fast-cooled anneal that avoids the secondary phase, followed by χ(T) and NPD (E-05, E-06, E-09).
5. A La3Ni2O7 sample made, measured and refined in the same way (A-02, D-01, D-05, E-02).
6. Absolute resistivities; χ(T) of the NPD batches; χ(T) of a Sm-substituted sample (D-06, C-03, F-04).

No finding is Critical, so no set is marked as resolving Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: annealing creates a secondary phase (not in the Pr sample) | established |
| A-07: annealing forms La3Ni2O7 polymorphs | established in part |
| B-05: χ shoulder at TN ≈ 13.2/10.7 K and peak at TN′ | established |
| B-06: spin-flop-like m(H) below TN | established |
| C-02: extra neutron peaks grow on cooling | established |
| C-03: long-range magnetic order below ~13 and 11 K | established in part |
| C-09: order is AFM and belongs to the Amam-327 phase | established in part |
| E-03: more metallic R(T) after annealing | established |
| E-04: DW persists with slightly higher TDW after annealing | established |
| E-08: annealing strongly suppresses the Tb/Dy magnetic signatures | established |
| E-09: suppression associated with structural changes rather than oxygen alone | established in part |
| F-04: Tb, Dy differ from Pr, Nd, Sm, which do not order | established in part |
| F-05: promising platforms for MO/superconductivity interplay | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Pr–Dy single-phase Amam | 1 | Supported | none | High |
| A-02 | a, c contract; ~0.2% volume | 1 | Partially Supported | Minor | Medium |
| A-03 | Ho–Yb exceed solubility | 1 | Supported | none | High |
| A-04 | 23–55% of Ln in impurities | 1 | Partially Supported | Minor | High |
| A-05 | Anneal creates secondary phase, not in Pr | 2 | Supported | none | High |
| A-06 | Secondary phase up to ~40 wt% (Gd) | 1 | Supported | none | Medium |
| A-07 | Secondary phase is a La3Ni2O7 polymorph | 2 | Partially Supported | Major | Medium |
| A-08 | Insulating impurities do not dominate R(T) | 1 | Supported | none | Medium |
| B-01 | No ordering in Pr, Eu, Gd, Ho, Er, Tm | 1 | Supported | none | High |
| B-02 | Gd paramagnetic to 2 K | 1 | Supported | none | High |
| B-03 | Eu3+ J = 0 | 1 | Supported | none | Medium |
| B-04 | Pr 3.4 K anomaly not superconductivity | 1 | Supported | none | High |
| B-05 | χ shoulder at TN, peak at TN′ | 1 | Supported | none | High |
| B-06 | Spin-flop-like m(H) below TN | 2 | Supported | none | High |
| B-07 | Likely AFM at TN (and TN′) | 2 | Partially Supported | Minor | Medium |
| B-08 | Named Ln oxides and NiO excluded | 2 | Supported | none | Medium |
| B-09 | µeff equals free-ion values | 1 | Supported | none | High |
| B-10 | AF Ln–Ln interactions from negative TCW | 2 | Partially Supported | Minor | Medium |
| B-11 | HE, HA, HSF–P estimates | 2 | Supported | none | Medium |
| B-12 | Exchange dominates anisotropy | 2 | Unsupported | Minor | Medium |
| C-01 | 30 K NPD fits Amam + NiO | 1 | Supported | none | Medium |
| C-02 | Extra peaks grow on cooling | 2 | Supported | none | Medium |
| C-03 | Long-range MO below ~13 and 11 K | 2 | Partially Supported | Major | Medium |
| C-04 | Incommensurate structure | 2 | Unsupported | Minor | High |
| C-05 | Peaks do not match Ln oxides | 1 | Partially Supported | Minor | Medium |
| C-06 | NPD increase below 13 K and 11 K | 2 | Partially Supported | Minor | Medium |
| C-07 | 8 T suppresses extra peaks, enhances nuclear | 2 | Supported | none | Medium |
| C-08 | Field reduces AFM, adds uniform component | 2 | Supported | none | Medium |
| C-09 | AFM order of the Amam-327 phase | 2 | Partially Supported | Major | Medium |
| D-01 | a, c contract vs La3Ni2O7 | 1 | Partially Supported | Minor | Medium |
| D-02 | b unchanged RT to 3 K | 1 | Supported | none | Medium |
| D-03 | Smaller θ, comparable to Sm, Pr | 1 | Supported | none | Medium |
| D-04 | Strongest per-Ln θ suppression to date | 2 | Partially Supported | Minor | Medium |
| D-05 | In-plane Ni–O shrink | 2 | Unsupported | Minor | Medium |
| D-06 | Reduced θ consistent with higher resistivity | 1 | Unsupported | Minor | High |
| D-07 | More orthorhombic, away from tetragonal | 1 | Supported | none | Medium |
| E-01 | All samples show DW upturn | 1 | Partially Supported | Minor | High |
| E-02 | Ln suppresses TDW to ~110 K | 2 | Partially Supported | Minor | Medium |
| E-03 | More metallic after anneal | 2 | Supported | none | High |
| E-04 | DW persists, TDW slightly higher | 2 | Supported | none | Medium |
| E-05 | DW robust to Ln and oxygen tuning | 2 | Partially Supported | Minor | Medium |
| E-06 | Oxygen ~6.9 before, ~7.0 after | 1 | Partially Supported | Minor | Medium |
| E-07 | Other Ln magnetism unchanged by anneal | 1 | Supported | none | High |
| E-08 | Tb/Dy signatures suppressed by anneal | 2 | Supported | none | High |
| E-09 | Structural change rather than oxygen | 2 | Partially Supported | Major | Medium |
| F-01 | Departure from dG scaling | 2 | Supported | none | High |
| F-02 | TN ratios vs dG ratio | 1 | Supported | none | Medium |
| F-03 | MO weakly affects transport | 1 | Supported | none | Medium |
| F-04 | Tb, Dy differ from Pr, Nd, Sm | 2 | Partially Supported | Major | Medium |
| F-05 | Promising platforms | 2 | Partially Supported | Major | Medium |
| F-06 | Pr, Nd, Sm comparable Pc, Tc, TDW | 1 | Supported | none | Medium |

Totals: 29 Supported, 18 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wang et al., PRX 14, 011040 (2024) [14] | full_text (arXiv version) | confirmed |
| C-002 | Wang et al., Nature 634, 579 (2024) [24] | full_text (arXiv version) | confirmed |
| C-003 | Mugiraneza and Hallas, Commun. Phys. 5, 95 (2022) | full_text | confirmed |
| C-004 | Wills, Appl. Phys. A 74, S856 (2002) | full_text (arXiv version) | confirmed |
| C-005 | Vincent and Dupuis, Springer Ser. Mater. Sci. 275, 31 (2018) | full_text (arXiv version) | confirmed |
| C-006 | Feng et al., PRB 110, L100507 (2024) [30] | abstract | confirmed |
| C-007 | Li et al., Nature 649, 871 (2026) [31] | full_text (arXiv version) | confirmed |
| C-008 | Zhang et al., JSSC 355, 125757 (2026) [34] | full_text (arXiv version) | confirmed |
| C-009 | Jiao et al., J. Supercond. Nov. Magn. 38, 151 (2025) [43] | metadata | unverified |
| C-010 | Jiang et al., PRB 113, 094513 (2026) [44] | abstract | confirmed |
| C-011 | Hill, J. Phys. C 19, 673 (1986) [55] | abstract | confirmed |
| C-012 | Bonrath et al., Phys. Kondens. Mater. 4, 382 (1966) [56] | metadata | unverified |

## Appendix C: Limits of this review

- [43] (C-009) could not be read (publisher host unreachable; no abstract); the paper's contrast between its annealing result and [43]'s is unchecked. [56] (C-012): only the record was confirmed; the Dy2O3 ordering temperature is unverified.
- The published version of [14] could not be opened; the arXiv version contains no 5 K structural data, so the origin of Table 1's La3Ni2O7 column is unresolved rather than shown wrong.
- [30] and [44] were read as abstracts only.
- The OSF data repository named on the title page was not opened; no raw data were analysed. Values from figures were read from 100 dpi page renderings.
- The method's sub-agent phases were run in one agent (no sub-agent tool in this session), so Phase 7 was not done in a fresh context.
