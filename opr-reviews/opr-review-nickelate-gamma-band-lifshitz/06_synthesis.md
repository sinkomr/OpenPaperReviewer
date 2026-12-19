# Review of "Reconciling γ-band Fermi-surface topologies in bilayer nickelate thin films: evidence for a three-dimensional Lifshitz transition"

| | |
|---|---|
| Paper | arXiv:2611.39754, version v2 (1 Dec 2026); supplementary figures S1–S8 referred to but not supplied |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da) |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures ARPES at several photon energies on three-unit-cell La1.5Pr1.5Ni2O7 films strained by four substrates, plus one SLAO film annealed under less oxidizing conditions. It concludes that the dz² γ band moves down with compressive strain and, in the superconducting SLAO film, crosses EF only over part of the kz range (a "three-dimensional Lifshitz transition"); that oxygen deficiency moves γ back up across the same boundary; that the Hall sign tracks these changes; and that strain, oxygen and kz together reconcile conflicting γ-band reports. The sample series, the β-pocket expansion, the absence of a γ crossing at 153 eV only in the SLAO film, the reappearance of γ at 153 eV in the oxygen-deficient film and the Hall sign pattern all hold. The three-dimensional part does not. On the paper's own kz scale (V0 = 10 eV, c from Fig. 1c), the two photon energies used as "distinct kz sections", 75 and 153 eV, are about three γ-band kz periods apart, so they probe nearly the same reduced kz (05_methods.md, Topic 1). A difference between them cannot show that γ crosses EF at some kz and not at others.

**In plain language.** The authors squeeze or stretch very thin films of a nickel-oxide superconductor and use light to map which electron states cross the energy that matters for conduction. They see one band sink below that energy in the most squeezed film, the only one that superconducts, and rise again when the film has less oxygen; that part of the story is shown. Their further claim, that the band crosses at some depths of momentum and not at others, rests on two light energies that, by the paper's own numbers, look at essentially the same depth. So the "three-dimensional" part, and with it the claim to reconcile earlier conflicting reports, is not yet demonstrated.

## 2. What the paper establishes

- **A coherent strain series of phase-pure films.** The four films are n = 2 RP phase (A-01), coherently strained to their substrates by RSM (A-02), with c increasing monotonically with compressive strain (Fig. 1c), nominal strains that recompute correctly (A-03), and 2222 stacking imaged on SLAO (A-05). Only the SLAO film superconducts, onset ~30 K, field-suppressed (A-04). The growth recipe is given in repeatable detail and samples were transferred cold under UHV to limit oxygen loss (05_methods.md, Topic 3).
- **Bilayer matrix-element modulation of γ.** The γ intensity is modulated along kz with a period of 1.645 Å⁻¹ = 2π/3.82 Å, matching the intra-bilayer spacing, as expected for bilayer interference (B-01 to B-03); β is quasi-2D (B-04). These are used sensibly to pick photon energies where each band is visible.
- **β pocket expands under compressive strain.** The β MDC peaks converge from STO to SLAO at 103 eV (C-01).
- **γ crosses EF at 153 eV in STO, LSAT, LAO but not in SLAO** (C-04, C-05), and the γ dispersion near EF flattens with compressive strain (C-07). The direction of the γ shift agrees with independent ARPES on compressively strained films (C-002, C-003).
- **The oxygen-deficient SLAO film** is non-superconducting with an insulating upturn (D-01), has nearly unchanged β kF (D-03), and shows γ crossings at 153 eV that the superconducting SLAO film does not (D-04).
- **Hall sign.** R_H is negative only for the superconducting SLAO film, positive for the other four (D-06), in line with an independent oxygen-tuning study (C-010); the abstract's hedged statement that the Hall changes suggest a connection to multiband transport is supported (D-07).
- **Citations of earlier ARPES results** (B-08, E-08) and of theory (E-05) are accurate.

## 3. Main problems

### 3.1 Critical

**The kz-selective γ Fermi crossing in the superconducting SLAO film is not shown** (C-10; basis: Fig. 1c, Fig. 2a caption, Figs. 3d, 3g; C-001, C-002). The abstract's central new claim is that in the SLAO film γ "crosses the Fermi energy only over part of the measured kz range". Its only evidence is a weak γ-related feature at 75 eV (C-09) and its absence at 153 eV (C-05). On the paper's own kz scale (V0 = 10 eV, c ≈ 20.77 Å) these two photon energies sit at reduced kz ≈ 0.46 and 0.56 of the γ-band period 4π/c, equivalent by mirror symmetry to 0.46 and 0.44, i.e. the same kz section within the expected kz broadening; over V0 = 5–20 eV they never differ by more than ~0.11 Å⁻¹ (05_methods.md, Topic 1). Two measurements at the same kz cannot show that the band crosses at some kz and not at others; the difference between them needs another explanation (matrix elements, the weak 75 eV shoulder, background subtraction). Ref. [30] (C-002) reports the γ top below EF at 144–200 eV in compressively strained films and explicitly rules out kz dispersion as the cause of differing appearances. This is the three-dimensional part of the title claim; the narrower statement that γ lies below EF at 153 eV in the SLAO film while crossing in the less compressed films stands (C-12). Resolution: γ kF or band-top energy measured through a full 4π/c period on the SLAO film, with photon energies chosen from its c and a fitted V0.

### 3.2 Major

**(a) The two photon energies used as distinct kz sections probe nearly the same reduced kz** (B-05, B-06, C-11, C-12; underlying the Critical finding on C-10; 05_methods.md Topic 1). The paper converts photon energy to kz with V0 = 10 eV (Fig. 2a caption) and treats 75 and 153 eV as "distinct kz sections". With that V0 and the measured c (Fig. 1c), the two energies are 1.88 Å⁻¹ apart at the γ crossing, which is 3.0 periods of the γ band's kz dispersion (4π/c ≈ 0.62 Å⁻¹ for STO, the half-unit-cell periodicity stated in ref. [16], C-001) and 3.1 for SLAO; over V0 = 5–20 eV the separation stays within 2.9–3.2 periods. The reduced positions therefore differ by at most ~0.1 Å⁻¹, less than the expected kz broadening (C-011). The 1.645 Å⁻¹ period the paper identifies is the matrix-element period, not the band's. Consequently the 75/153 eV comparison cannot show "intrinsic kz dependence" (B-05, Unsupported), and the SLAO result (crossing feature at 75 eV, none at 153 eV) cannot show that γ crosses EF "at some kz values but remains below EF at others" (C-10, Unsupported). Ref. [30] (C-002) found the γ top below EF at 144–200 eV in compressively strained films with negligible photon-energy dependence. The narrower result that stands: under compressive strain γ moves down relative to EF, and at 153 eV it crosses in the STO, LAO and LSAT films but not in the SLAO film (C-12, Partially Supported). Resolution: map γ kF or band-top energy through a full 4π/c period on the LAO and SLAO films, with V0 fitted and photon energies chosen per film from its c.

**(b) Fixed-photon-energy comparisons across films are at different reduced kz** (C-08, C-12; Topic 1). Because c changes by 3% across the series, 153 eV probes reduced kz ≈ 0.25, 0.29, 0.44 and 0.56 of the period (V0 = 10 eV) for STO, LSAT, LAO and SLAO. For a band said to have pronounced kz dispersion, part of the cross-film difference can come from this. Only the LAO–SLAO change in γ position is actually shown; "progressively" is not (C-08, Partially Supported).

**(c) The 75 eV γ "crossing" in SLAO is weak** (C-09, Partially Supported). The γ arrow in Fig. 3g marks a shoulder comparable to neighbouring noise, the MDC integration window is unstated, and no EDC at kF is shown; with a band top tens of meV below EF and 10–20 meV resolution, such a shoulder need not be a Fermi crossing. Resolution: EDCs at the claimed kF with Fermi-function fits.

**(d) Oxygen content is not measured** (A-06, D-02, D-05; Topic 3). The "oxygen-deficient" film is identified only by its milder anneal and its transport; no film's oxygen content or the O-def film's c-axis is measured. Since the paper's own data show oxygen moving γ by an amount comparable to strain, the strain series is not shown to vary strain alone (A-06), and the oxygen comparison not to vary oxygen alone (D-02). The γ moves up in the O-def film, the opposite of the downward dz² shift predicted by ref. [40], which the paper cites as the mechanism (C-006; D-05, E-04). Resolution: O K-edge XAS or another oxygen probe and c-axis on every film.

**(e) "Reconciling" earlier reports is not demonstrated** (E-03, Partially Supported). The paper does not place earlier studies on its strain–oxygen–kz map. For the two most directly conflicting reports on compressively strained SLAO films, each sees the same γ behaviour at both kz it probes (ref. [16]: crossing at kz ~ 0 and π, C-001; ref. [30]: below EF at 144–200 eV, C-002), so probed kz cannot be what separates them; strain or oxygen differences remain possible but untested.

**(f) One film per condition** (Topic 6). Every comparison, including the decisive LAO–SLAO and SC–O-def pairs, is n = 1, and the paper does not state how many films were grown or measured. With oxygen-sensitive films, sample-to-sample scatter could match the effects reported (affects A-06, C-08, C-12, D-05, E-01, E-02).

## 4. Minor and cosmetic points

- C-02, C-03, C-06, C-13: evidence only in Figs. S2–S6, not supplied (Cannot Evaluate). The ~50 meV γ top in SLAO (C-06) has no uncertainty or stated EF reference.
- D-08: the Introduction's "indicating a concomitant reconstruction of multiband transport" is stronger than the evidence and than the paper's own Discussion.
- E-04: the vacancy mechanism is cited to a calculation that predicts the opposite shift direction (C-006).
- E-06: ref. [41]'s abstract supports tensile-strain pair-breaking nesting but does not name β–γ (C-009).
- E-07: the suggested relevance of γ "three-dimensional topology" to superconductivity rests on C-12.
- Fig. 1f shows seven bilayer labels for a film described as 3 UC (six bilayers).
- The SLAO 153 eV MDC in Fig. 4c is the same measurement as in Fig. 3g, reused as the reference; a caption note would help.
- The Fig. 2a overlay and Fig. 4e lower panels appear to draw the γ kz dispersion with the 1.645 Å⁻¹ matrix-element period rather than the 4π/c band period.
- The R_H ordering among positive films (LAO > STO > LSAT) is not monotonic in strain and is not discussed.
- References [28], [33], [37] lack volume/article numbers; [32] is dated 2026 but the arXiv record is 2025. The ref. [36] PRL record was not located in this run (its preprint was).
- The transport excitation is printed with a symbol-font character (presumably 5 μA).
- No data-availability statement.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Ten references were read (04_references/). Refs. [16], [30], [31], [15], [32], [36] were read in full as arXiv preprints; [21], [41], [40], [39] at abstract level. All support the specific statements the paper cites them for ([40], [39], [41] in part). Two of them bear on the paper's interpretation beyond what it cites them for: ref. [16] gives the γ kz period as half the unit cell, which places 75 and 153 eV at nearly equivalent kz (Major problem a); ref. [30] reports the γ top below EF with negligible photon-energy dependence in compressively strained films and explicitly not a kz effect (problems a and e). Ref. [40] predicts a downward dz² shift with inner-apical vacancies, opposite to the observed upward γ shift (problem d). Ref. [36] already reported the oxygen-driven Hall sign change in similar films. Ref. [38] was reached only as a record. Ref. [30]'s published version carries a correction notice in Crossref that was not opened; the preprint was used. All 49 reference records were checked: 47 match, ref. [32] has a year mismatch, and the ref. [36] PRL record was not located (preprint found).

## 7. Methods

- **kz assignment (Topic 1):** gap; V0 assumed, reduced kz not given, and the chosen photon energies are nearly kz-equivalent; fixed-hν comparisons across films are not at fixed kz.
- **ARPES processing (Topic 2):** raw MDCs and fits are shown for most cuts (sound), but EF reference, MDC window and uncertainties are missing, and the γ crossing/no-crossing calls rest on weak shoulders and a background-subtracted cut.
- **Samples and oxygen (Topic 3):** growth recipe and cold UHV transfer are sound and repeatable; oxygen content is unmeasured.
- **Structure (Topic 4):** sound for the claims made.
- **Transport and Hall (Topic 5):** antisymmetrized Hall and clear sign pattern (sound); raw data, field range and multiband analysis missing.
- **Replication (Topic 6):** one film per condition.
- **DFT (Topic 7):** not enough detail; figures missing.
- **Availability (Topic 8):** supplement and data not available.

## 8. What would settle the open questions

1. **Smallest set for the Major findings:** a photon-energy scan of the LAO and SLAO films (ideally also O-def) sampling reduced kz from 0 to π, with V0 fitted from the γ or β periodicity and photon energies chosen per film from its c; report γ kF or band-top energy vs reduced kz with uncertainties (B-05, C-10, C-12, D-05).
2. EDCs with Fermi-function fits at the claimed γ kF for SLAO at 75 eV and O-def at 153 eV, with the MDC window stated (C-09, D-04).
3. Oxygen content (O K-edge XAS or equivalent) and c-axis for every film, especially both SLAO films (A-06, D-02, D-05).
4. A repeat film for SLAO and LAO (Topic 6).
5. Placement of earlier studies (refs. 15, 16, 29–31) on the strain–oxygen–kz map (E-03).
6. The supplement (S2–S8), notably S6 and S8, and a two-carrier Hall analysis (C-06, D-06–D-08).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: only SLAO film superconducts (~30 K onset) | established |
| C-01: β pocket expands from tensile to compressive strain | established |
| C-08: compressive strain progressively shifts γ downward | established in part |
| B-06: γ Fermi surface extends across the measured kz range (STO) | established in part |
| C-10: in SLAO, γ crosses EF at some kz but not others | not established |
| C-11: γ crosses EF at all measured kz in STO, LSAT, LAO | established in part |
| C-12: strain-driven three-dimensional Lifshitz transition | established in part |
| D-05: oxygen deficiency shifts γ upward across the same Lifshitz boundary | established in part |
| D-06: Hall coefficient negative only for the superconducting film | established |
| D-07: γ changes accompanied by Hall differences, suggesting a link to multiband transport | established |
| E-01: strain and oxygen deficiency as distinct tuners of 3D γ topology | established in part |
| E-03: strain–oxygen–kz framework reconciles disparate γ observations | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | n = 2 RP phase, no other RP reflections | 1 | Supported | none | Medium |
| A-02 | films fully strained (RSM) | 1 | Supported | none | High |
| A-03 | nominal misfit strains +1.9 … −2.0% | 1 | Supported | none | Medium |
| A-04 | SC onset ~30 K only on SLAO | 1 | Supported | none | High |
| A-05 | 2222 stacking in imaged region | 1 | Supported | none | High |
| A-06 | well-characterized, controlled strain series | 2 | Partially Supported | Major | Medium |
| B-01 | γ intensity modulation, period 1.645 Å⁻¹ | 1 | Supported | none | High |
| B-02 | 3.82 Å ≈ intra-bilayer Ni–Ni spacing | 1 | Supported | none | Medium |
| B-03 | bilayer matrix-element effect | 1 | Supported | none | Medium |
| B-04 | β quasi-2D | 1 | Supported | none | Medium |
| B-05 | 75/153 eV difference shows γ kz dependence | 2 | Unsupported | Major | Medium |
| B-06 | γ FS extends across measured kz (STO) | 2 | Partially Supported | Major | Medium |
| B-07 | γ′ may arise from correlations | 1 | Supported | none | Medium |
| B-08 | earlier study established γ kz dispersion | 1 | Supported | none | High |
| C-01 | β pocket expands with compressive strain | 2 | Supported | none | Medium |
| C-02 | β trend consistent with DFT (S3, S4) | 1 | Cannot Evaluate | Minor | Low |
| C-03 | β photon-energy dependence (S5) | 1 | Cannot Evaluate | Minor | Low |
| C-04 | γ crossings at 153 eV for STO, LSAT, LAO | 2 | Supported | none | Medium |
| C-05 | no γ crossing at 153 eV for SLAO | 2 | Supported | none | Medium |
| C-06 | SLAO γ top ~50 meV below EF | 2 | Cannot Evaluate | Minor | Low |
| C-07 | γ slope decreases with compressive strain | 2 | Supported | none | Medium |
| C-08 | compressive strain progressively shifts γ down | 2 | Partially Supported | Major | Medium |
| C-09 | distinct γ crossing at 75 eV in SLAO | 2 | Partially Supported | Major | Medium |
| C-10 | SLAO γ crosses EF at some kz, not others | 3 | Unsupported | Critical | Medium |
| C-11 | γ crosses at all measured kz in STO, LSAT, LAO | 2 | Partially Supported | Major | Medium |
| C-12 | strain-driven 3D Lifshitz transition | 3 | Partially Supported | Major | Medium |
| C-13 | modulation also in LAO (S2) | 1 | Cannot Evaluate | Minor | Low |
| D-01 | O-def film not SC, metal-to-insulator crossover | 1 | Supported | none | High |
| D-02 | film is oxygen-deficient | 2 | Partially Supported | Major | Medium |
| D-03 | β kF nearly unchanged at 103 eV | 1 | Supported | none | Medium |
| D-04 | γ crossings at 153 eV in O-def film only | 2 | Supported | none | Medium |
| D-05 | oxygen deficiency shifts γ up across same boundary | 2 | Partially Supported | Major | Medium |
| D-06 | R_H negative only for SC SLAO film | 2 | Supported | none | Medium |
| D-07 | Hall differences suggest link to multiband transport | 2 | Supported | none | Medium |
| D-08 | Hall sign change "indicating… reconstruction" | 2 | Partially Supported | Minor | Medium |
| E-01 | strain and oxygen tune 3D γ topology | 2 | Partially Supported | Major | Medium |
| E-02 | findings "establish" strain and oxygen as tuners | 2 | Partially Supported | Major | Medium |
| E-03 | framework reconciles disparate γ observations | 3 | Partially Supported | Major | Medium |
| E-04 | inner-apical vacancies as possible mechanism | 1 | Partially Supported | Minor | Medium |
| E-05 | Ryee et al. theory | 1 | Supported | none | Medium |
| E-06 | Le et al. β–γ nesting | 1 | Partially Supported | Minor | Low |
| E-07 | γ position and 3D topology may matter for SC | 2 | Partially Supported | Minor | Medium |
| E-08 | earlier reports of γ below or crossing EF | 1 | Supported | none | Medium |

Totals: 43 claims; 22 Supported, 15 Partially Supported, 2 Unsupported, 0 Contradicted, 4 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li Y. et al., PRX 16, 031016 (2026) [ref. 16], preprint arXiv:2604.08430 | full_text | confirmed |
| C-002 | Wang B. Y. et al., PRX 16, 031008 (2026) [ref. 30], preprint arXiv:2504.16372 | full_text | confirmed |
| C-003 | Sun W. et al., Nat. Phys. 22, 1409 (2026) [ref. 31], preprint arXiv:2507.07409 | full_text | confirmed |
| C-004 | Li P. et al., Natl. Sci. Rev. 12, nwaf205 (2025) [ref. 15], preprint arXiv:2501.09255 | full_text | confirmed |
| C-005 | Miao Y. et al., arXiv:2502.18068 [ref. 32] | full_text | confirmed |
| C-006 | Sui X. et al., PRB 109, 205156 (2024) [ref. 40] | abstract | confirmed |
| C-007 | Liu Y. B. et al., PRL 131, 236002 (2023) [ref. 39] | abstract | confirmed |
| C-008 | Ryee S. et al., PRL 135, 236003 (2025) [ref. 21] | abstract | confirmed |
| C-009 | Le C. et al., arXiv:2501.14665 [ref. 41] | abstract | confirmed |
| C-010 | Wang M. et al., arXiv:2508.15284 [ref. 36] | full_text | confirmed |
| C-011 | Strocov, JESRP 130, 65 (2003) | abstract | confirmed |
| C-012 | Dong Z. et al., Nature 630, 847 (2024) [ref. 38] | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Figs. S1–S8 were not available (not in the PDF; no arXiv ancillary files). C-02, C-03, C-06, C-13 are Cannot Evaluate for this reason, and C-05, C-07, D-06 rest partly on missing details.
- The kz analysis in Topic 1 is the reviewer's calculation from the paper's stated V0 and measured c, using the free-electron final-state model and an assumed work function (4.4 eV); its conclusion is insensitive to V0 over 5–20 eV, but it has not been checked against the authors' raw photon-energy data.
- Published versions of refs. [16], [30], [31], [15], [36] were not opened; their arXiv preprints were read. Ref. [30]'s correction notice was not opened. Refs. [21], [39], [40], [41] were read at abstract level only; ref. [38] only as a record (C-012, unverified; no verdict rests on it). Refs. [13], [14], [29], [34], [35], [6], [11] were not opened.
- Substrate lattice constants used in A-03 and the Ni–Ni distance in B-02 are standard values recalled, not re-verified; both verdicts are positive and carry Medium confidence.
- No raw data were available.
- The review was run by a single agent (no sub-agent tool was available), so Phase 7 was not done in a fresh context.
