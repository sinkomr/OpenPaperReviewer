# Review of "Anomalous Quantum Griffiths Singularity in Nanocrystalline Nb2.5Sn Thin Films"

| | |
|---|---|
| Paper | arXiv:2612.16357, version v1 (10 Dec 2026) |
| Notices on the paper | none found (arXiv landing page opened 2026-12-12; single version, no notice) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da) |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetotransport down to 0.3–0.4 K on sputtered, granular Nb2.5Sn films 11–13 nm thick. It claims a field-tuned superconductor–insulator/metal transition with a continuum of crossing points, a crossing-field "phase boundary" that first rises and then falls on cooling, an effective exponent zν that grows towards a critical field (taken as an anomalous quantum Griffiths singularity), and an origin in strong superconducting fluctuations from low superfluid stiffness rather than spin–orbit coupling. The observations hold up well: multiple crossings and a non-monotonic crossing-field line are clearly present in all three films (C-03, E-02, E-03, E-04). The quantum-Griffiths interpretation holds only in part (D-09): the scaling collapses are in a supplement that was not supplied, no uncertainty is given, the infinite-randomness exponent is fixed rather than tested, each divergence rests on one to three points, and for two films the measured boundary already lies below the fitted zero-temperature critical field. The mechanism claim does not stand (F-04, F-05). The single most important reason is that no superfluid-stiffness, spin–orbit or fluctuation measurement is made on the 11–13 nm films, and the earlier Pb work the paper contrasts itself with had already attributed the same anomaly to superconducting fluctuations.

**In plain language.** The authors cooled very thin, grainy films of a niobium–tin superconductor and measured how their electrical resistance changes in a magnetic field. They see an unusual pattern: the field needed to destroy superconductivity first grows and then shrinks as the films get colder, a pattern previously seen in only two other materials. That pattern is real in their data. Their further claims, that it is a specific kind of quantum critical behaviour and that it is caused by weak superconducting "stiffness" rather than spin–orbit effects, are not backed by the measurements shown, and the cause they propose is the one already proposed for one of those earlier materials.

## 2. What the paper establishes

- **The films and their zero-field behaviour.** Normal-state resistance rises and the transition moves down as thickness decreases from 15 to 9 nm (B-01, B-02); the 9 nm film is insulating at zero field (C-09). The 11 and 12 nm films show clear re-entrant R(T) (B-03 in part, B-04), qualitatively consistent with a granular picture (B-05 in part).
- **Field-tuned transitions with multiple crossing points.** In the 13 nm film, perpendicular field drives the low-temperature dR/dT from positive to negative near 2 T (C-02) and adjacent isotherms cross over a wide field window, ≈ 0.35–2.23 T (C-03). Parallel field produces no crossing in the 13 nm film (C-01) but does in the 12 nm film (C-07).
- **A non-monotonic crossing-field boundary in all three films.** It is well sampled in the 12 nm film (maximum 4.68 T near 2.2 K, falling to ≈ 1.0 T at 0.4 K, E-02) and the 11 nm film (maximum 13.7 mT near 2 K, falling to ≈ 1.4 mT at 0.5 K, E-03), and seen on two points in the 13 nm film (E-01 in part). The abstract's statement that the critical field changes non-monotonically is established in this operational sense (E-04), and it does contrast with conventional QGS boundaries (E-05).
- **Correct use of the standard analysis.** The grouped finite-size scaling and the activated-scaling fit follow the procedure used in the field ([28], [27]; C-001, C-006), applied consistently to three films. The cited 2D exponents are correct ([46], C-005; D-04). The cited superfluid stiffness of the 23 nm film (Js(0) ≈ 8 K) is reported accurately from [32] (F-02, C-003).
- **Significance in general terms.** A robust bulk superconductor, made thin and granular, shows re-entrance, field-tuned transitions and an anomalous boundary (G-04).

## 3. Main problems

### 3.1 Critical

**C1. The mechanism is attributed without measuring it on the films concerned (F-04, F-05; also F-01, F-03).** The abstract attributes the anomaly to "a large decrease in the superfluid stiffness", and the Summary says the results "demonstrate" it "is driven by enhanced superconducting fluctuations rather than spin-orbit coupling". But the only superfluid-stiffness value in the paper is for a 23 nm film from Ref. [32] (Discussion p. 12; C-003), although Methods say Js was measured "of the films"; the Summary's "Js ~ Tc" for the 11–13 nm films has no data behind it. No fluctuation-correction calculation of the boundary is made (unlike [28], which compared its boundary with a fluctuation model; C-001). No spin–orbit measurement is made: SOI is "expected to be moderate" (p. 11), uncited. Disorder is not quantified for these films, though Hall measurements are mentioned. Further, the contrast with prior work is misframed: the Pb study [28] attributed its anomalous boundary to superconducting fluctuations and rejected an SOI-only (WHH) explanation (C-001), with SOI later described as one factor enhancing the fluctuations (C-006); the LAO/KTO study [29] names "quantum fluctuations and conductivity corrections" (abstract, C-002). The paper describes both as SOI-driven (E-08). The proposed mechanism is plausible, and is the established one, but it is not tested here. **Would resolve it:** Js(T) by two-coil measurement on the 11–13 nm films; spin–orbit scattering time from weak-antilocalization magnetoconductance; a fluctuation-correction model of the boundary using these values.

### 3.2 Major

**M1. The quantum Griffiths singularity is inferred from a fixed-exponent fit to a handful of points without uncertainties (D-01, D-02, D-03, D-05, D-06, D-07, D-09).** The scaling collapses that give zν (Figs. S2, S3) were not supplied, so D-01 cannot be evaluated. In every fit νψ is fixed at 0.6 (Figs. 3(b), 3(c), 4(d), 4(h)), so the infinite-randomness form is assumed, not tested (D-07); no free-exponent fit or direct activated-scaling collapse is shown, a step the review [27] notes stronger studies take (C-006). Each divergence rests on one to three points: in Fig. 3(c) two parameters are fitted to three points; in Fig. 4(d) one point (zν ≈ 10.6) carries the divergence. In Fig. 3(b) zν never exceeds ≈ 2 and the fitted divergence (2.46 T) lies above every measured crossing field (maximum 2.23 T), which the downturning boundary never reaches (D-02). The text calls 2.46 T "Bc*", the figure "Bc**", and Fig. 3(c) gives Bc* = 1.70 T for the same film (D-03). **Would resolve it:** the supplement, uncertainties on zν and Bc*, a free-exponent fit or direct activated-scaling collapse for at least one film, and data below 0.3 K (the Pb result was followed to 60 mK; C-001).

**M2. Fitted critical fields conflict with the measured boundaries (D-06, D-08).** For the 12 nm film the crossing field at 0.4 K is ≈ 1.0 T, below the fitted zero-temperature Bc* = 1.25 T (Fig. 4(c) vs 4(d)); for the 11 nm film it is ≈ 1.4 mT at 0.5 K, below Bc* = 1.8 mT (Fig. 4(g) vs 4(h)). In the framework the paper adopts (Fig. 5(b); [28]) the boundary approaches Bc* from above as T → 0, so these values are internally inconsistent. **Would resolve it:** lower-temperature crossing points and a fit that respects the measured boundary.

**M3. The 11 and 12 nm films never reach zero resistance, and the 11 nm data sit at remanent-field scales (C-05, C-06, D-08, Topic 3).** The 12 nm film's zero-field Rsq is ≈ 3 kΩ at 0.4 K (Figs. 1(a), 4(a)); the 11 nm film's never falls below ≈ 21 kΩ, about 3.3 h/4e² (Fig. 4(e)). Calling these superconductor–insulator transitions overstates what is shown: they are field-driven sign changes of dR/dT in resistive films. For the 11 nm film every field of interest (1.4–13.7 mT) is comparable to the remanent field of a superconducting magnet, and the paper gives no field calibration, reset, remanence measurement or sweep direction; a few-mT offset would shift the 1.8 mT "critical field" by 100 %. The non-monotonic shape (E-03) survives a constant offset; the values do not. **Would resolve it:** low-field data after a magnet reset with a Hall probe at the sample, both sweep directions; zero-field R(T) of the 12 nm film to lower temperature.

**M4. The low-temperature downturn in the 13 nm film rests on two points with no thermometry or heating check (E-01, D-05, Topics 3–4).** The excitation current, thermometer type and location and any electron-temperature check are not given. Both the downturn and the largest zν come from the lowest one or two temperatures, where heating or thermal lag would distort crossings. **Would resolve it:** repeat of the lowest isotherms at reduced current, and extension below 0.4 K.

**M5. "Tuning with thickness" compares one film per thickness in different field orientations (E-09, G-03, C-07).** The 13 and 11 nm films were analysed in perpendicular field and the 12 nm film in parallel field (Fig. 4 caption), field orientation is never stated relative to the film plane, and the same nominal thickness shows different normal-state resistance in different figures (13 nm: ≈ 9, ≈ 10.5 and ≈ 14.5 kΩ in Figs. 1(a), 2(a), 2(c); Topic 1). The B∥ "control" on the 13 nm film therefore appears to be a different sample or cooldown from the B⊥ data. The granularity link rests on Fig. S1, not supplied (A-02). [29] already reports tuning an anomalous QGP by orientation and gating (C-002). **Would resolve it:** a single-orientation series, two films per thickness, against measured Rsq or kFl, with sample identity tabulated.

**M6. "New platform" and "establish" are stronger than the evidence (G-01).** Given M1–M5, the films are a candidate platform with anomalous-QGS-like behaviour, not an established one.

## 4. Minor and cosmetic points

- B-06 (Contradicted): the text says the 9 nm film's Rsq "increases monotonically upon cooling", but Fig. 1(a) shows a local drop from ≈ 49 to ≈ 46 kΩ between ≈ 12 and ≈ 9 K before the insulating rise.
- B-03: re-entrance is clear for 11 and 12 nm but not for 13 nm (two-step transition without a resistance rise).
- B-05, B-07: the EJ/EC picture is qualitative; no EJ or EC estimate.
- C-04: crossings at 1.6–2.8 K lie inside the ordinary thermal transition and follow the mean-field Hc2(T) line, as [27] notes for Ga (C-006); they are not by themselves evidence of coexisting regions.
- C-08: "films thicker than 13 nm do not exhibit any magnetic-field-driven SMT/SIT" is asserted without data.
- A-01: no composition values are shown for the 9–15 nm films.
- A-03: the coherence length "~4 nm" is not in the main text of the cited source [32] (C-003); the reviewer's rough estimate from [32]'s Hc2 data is 5–7 nm, still below the film thickness.
- A-04: "∼ 30 − 50 nm" grain size is unsourced and cannot be a Scherrer size for 11–13 nm films; [32] reports 36–9 nm for this series.
- G-02: "beyond the previously studied 2D and 3D superconductors" is not testable as written; the paper itself invokes "an effective 2D regime".
- E-06 (Cosmetic): in conventional QGS, Bc approaches a finite Bc*; it is zν, not Bc, that diverges.
- D-04 (citation form): [45] treats 1D wires (ν ≈ 2), not the 2D ν = 1.2, which comes from [46].
- Fig. 4 caption describes panels (a)–(g) and assigns both films to (d); panel (h) is undescribed.
- The Discussion names "Larkin et al." without a reference number.
- References: [42] venue printed as "Sci. Technol." (Supercond. Sci. Technol.); [29] article number "1402" (eadp1402); [34] title omits the opening words "A review of the" of the record's title.
- Methods: "8000C" for the substrate temperature; Hall and two-coil measurements described with no results shown.
- The competing-interests section contains only a journal template sentence.
- No text addressed to reviewers or AI systems was found.

## 5. Concerns raised at intake

Not applicable: standard review; no concerns were given.

## 6. References

Six references were deep-read; all 47 references with identifiers matched their bibliographic records, with no corrections or retractions found (`01_checklist_and_references.md`).

- [28] Liu et al., Pb films (C-001, arXiv full text): supports in part. It reports the same anomalous boundary and the same reversal of zν divergence, but attributes them to superconducting fluctuations and rejects an SOI-only explanation, contrary to how the paper presents it.
- [29] Wang et al., LAO/KTO(110) (C-002, abstract only): supports in part. It confirms an anomalous QGP in perpendicular field; its abstract names quantum fluctuations, not SOI; the full text could not be reached.
- [32] Poojary et al., NbxSn films (C-003, arXiv full text): supports in part. It confirms Js(0) ≈ 8 K at 23 nm, granularity and composition for the series, but has no Js for 11–13 nm films and no numerical coherence length in its main text.
- [45] Del Maestro et al. (C-004): supports in part (1D, ν ≈ 2). [46] Kovács & Iglói (C-005): supports (2D ν = 1.24, ψ = 0.48).
- [27] Wang et al., review (C-006): supports; also used for the conventional-boundary benchmark and the Pb mechanism.
- Not read: [17] (Xing et al., Ga films), [39], [41]–[43] and others cited only in passing; they are listed as unverified in Appendix B.

## 7. Methods

- **Film growth and composition (Topic 1):** growth parameters given; thickness uncertainty and per-film composition not given; same-thickness films differ in Rsq between figures.
- **Structure (Topic 2):** no XRD or SEM data for 11–13 nm films in the main text; grain-size statements inconsistent with [32].
- **Transport (Topic 3):** four-probe dc stated; excitation current, Rsq geometry, field orientation to the film plane, remanent field and sweep direction not stated.
- **Thermometry (Topic 4):** nothing stated, though the headline rests on the lowest temperatures.
- **Scaling (Topic 5):** the field's standard procedure, applied consistently; collapses missing, no uncertainties, fixed exponent, fitted Bc* inconsistent with boundaries.
- **Controls and mechanism (Topic 6):** no measured Js, SOI or disorder for the relevant films; >13 nm control not shown.
- **Replication and availability (Topic 7):** one film per thickness; data on request; supplement not supplied.

## 8. What would settle the open questions

1. **(Resolves Critical C1)** Two-coil Js(T) and weak-antilocalization spin–orbit scattering times for the 11, 12 and 13 nm films, with a fluctuation-correction model of the crossing-field boundary built from them.
2. The supplementary Figs. S1–S3 and the ln T–ln t fits, with uncertainties on every zν and Bc*.
3. For one film, isotherms below 0.3 K with a free-exponent fit or a direct activated-scaling collapse.
4. Excitation-current dependence and thermometry details for the lowest isotherms.
5. For the 11 nm film, data after a magnet reset with the field at the sample measured by a Hall probe, both sweep directions.
6. A perpendicular-field series with two films per thickness, a stated orientation relative to the plane, a table of sample identity per figure, and data for 14–15 nm films.
7. Corrections to the text: B-06, D-03 labelling, E-06, E-08 wording, Fig. 4 caption.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: 13 nm film goes from superconducting to insulating at ~2–3 T (B⊥) | established |
| C-03: continuum of multiple crossing points | established |
| C-05: 12 nm film shows a field-tuned SIT (B∥) with re-entrance | established in part |
| C-06: 11 nm film shows a field-induced SIT at very low fields | established in part |
| D-02: zν shows a clear divergence approaching Bc** (13 nm) | established in part |
| D-09: critical exponent diverges for all films, indicating anomalous QGS | established in part |
| E-01: 13 nm boundary turns down at low temperature, pointing to quantum criticality | established in part |
| E-02: 12 nm critical field suppressed at low temperature | established |
| E-03: 11 nm MCPs and anomalous boundary | established |
| E-04: critical field changes non-monotonically with temperature | established |
| E-05: contrasts with the conventional QGS boundary | established |
| F-04: anomaly due to fluctuations from a large Js decrease driven by disorder | not established |
| F-05: driven by fluctuations rather than spin–orbit coupling | not established |
| G-01: establishes Nb2.5Sn as a new platform for QGS | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Same composition across thicknesses | 1 | Unsupported | Minor | Medium |
| A-02 | Grain size decreases with thickness (Fig. S1) | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | Thickness > ξ ~4 nm | 1 | Partially Supported | Minor | Low |
| A-04 | Grain sizes ~30–50 nm | 1 | Unsupported | Minor | Medium |
| B-01 | Negative TCR in all films | 1 | Supported | none | High |
| B-02 | Rsq up, Tc down with decreasing thickness | 1 | Supported | none | High |
| B-03 | Re-entrance for films < 14 nm | 2 | Partially Supported | Minor | High |
| B-04 | ~3 % resistance rise (12 nm) | 1 | Supported | none | High |
| B-05 | Re-entrance from Josephson coupling vs Coulomb blockade | 2 | Partially Supported | Minor | Medium |
| B-06 | No re-entrance < 10 nm; Rsq monotonic | 1 | Contradicted | Minor | High |
| B-07 | EC ≫ EJ below 10 nm | 2 | Partially Supported | Minor | Medium |
| C-01 | No crossing for B∥, 13 nm | 1 | Supported | none | High |
| C-02 | 13 nm superconducting to insulating, B⊥ | 2 | Supported | none | Medium |
| C-03 | Continuum of crossing points | 2 | Supported | none | High |
| C-04 | MCPs reflect coexisting regions, rare regions | 2 | Unsupported | Minor | Medium |
| C-05 | 12 nm field-tuned SIT, B∥ | 2 | Partially Supported | Major | Medium |
| C-06 | 11 nm SIT at very low fields | 2 | Partially Supported | Major | Medium |
| C-07 | SIT also in B∥ for thinner films | 2 | Supported | none | Medium |
| C-08 | No SIT above 13 nm | 1 | Unsupported | Minor | High |
| C-09 | Films < 10 nm insulating at zero field | 1 | Supported | none | High |
| D-01 | Scaling collapse well preserved | 2 | Cannot Evaluate | Major | Medium |
| D-02 | Clear divergence of zν, 13 nm | 2 | Partially Supported | Major | Medium |
| D-03 | Bc* = 2.46 T | 2 | Partially Supported | Minor | High |
| D-04 | ν = 1.2, ψ = 0.5 are 2D IRQCP exponents | 1 | Supported | none | High |
| D-05 | Divergence towards the superconducting side | 2 | Partially Supported | Minor | Medium |
| D-06 | 12 nm divergence at Bc* ≈ 1.25 T | 2 | Unsupported | Major | Medium |
| D-07 | Hallmark of infinite-randomness criticality | 2 | Unsupported | Major | Medium |
| D-08 | 11 nm Bc* = 1.8 mT | 2 | Unsupported | Major | Medium |
| D-09 | zν diverges for all films; anomalous QGS | 2 | Partially Supported | Major | Medium |
| E-01 | 13 nm downward curvature | 2 | Partially Supported | Major | Medium |
| E-02 | 12 nm Bc suppressed at low T | 2 | Supported | none | Medium |
| E-03 | 11 nm MCPs and anomalous boundary | 2 | Supported | none | Medium |
| E-04 | Critical field non-monotonic in T | 2 | Supported | none | Medium |
| E-05 | Contrasts with conventional boundary | 2 | Supported | none | High |
| E-06 | Conventional Bc diverges as T → 0 | 1 | Partially Supported | Cosmetic | High |
| E-07 | Anomalous phase only in Pb and LAO/KTO | 1 | Supported | none | Medium |
| E-08 | Prior cases attributed to strong SOI | 1 | Partially Supported | Major | Medium |
| E-09 | Anomalous QGS tuned by disorder and thickness | 2 | Partially Supported | Major | Medium |
| F-01 | SOI moderate, not the driver | 2 | Unsupported | Major | Medium |
| F-02 | Js(0) ≈ 8 K at 23 nm (Ref. [32]) | 1 | Supported | none | High |
| F-03 | Js may approach the gap; rare regions | 2 | Partially Supported | Major | Medium |
| F-04 | Anomaly from fluctuations via low Js | 2 | Unsupported | Critical | Medium |
| F-05 | Fluctuations rather than SOI | 2 | Unsupported | Critical | Medium |
| G-01 | New platform for QGS | 2 | Partially Supported | Major | Medium |
| G-02 | Beyond 2D and 3D superconductors | 2 | Unsupported | Minor | Medium |
| G-03 | Governed by granularity; tunable via intergranular coupling | 2 | Unsupported | Major | Medium |
| G-04 | Bulk superconductor shows rich quantum behaviour when disordered | 1 | Supported | none | Medium |

Totals: 16 Supported, 16 Partially Supported, 12 Unsupported, 1 Contradicted, 2 Cannot Evaluate (47 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu et al., Nat. Commun. 10, 3633 (2019) [28] (arXiv:1809.09353) | full_text | confirmed |
| C-002 | Wang et al., Sci. Adv. 10, eadp1402 (2024) [29] | abstract | confirmed |
| C-003 | Poojary et al., J. Alloys Compd. 1058, 186937 (2026) [32] (arXiv:2603.00954) | full_text | confirmed |
| C-004 | Del Maestro et al., PRL 101, 035701 (2008) [45] (arXiv:0802.3900) | full_text | confirmed |
| C-005 | Kovács & Iglói, PRB 82, 054437 (2010) [46] (arXiv:1005.4740) | full_text | confirmed |
| C-006 | Wang et al., Rep. Prog. Phys. 87, 014502 (2024) [27] (arXiv:2312.07354) | full_text | confirmed |
| C-007 | Xing et al., Science 350, 542 (2015) [17] | metadata | unverified |
| C-008 | Hebard & Paalanen, PRL 65, 927 (1990) [14] | metadata | unverified |
| C-009 | Qi et al., PRL 133, 226001 (2024) [22] | metadata | unverified |
| C-010 | Wang et al., PRB 109, 224508 (2024) [23] | metadata | unverified |
| C-011 | Matthias et al., Phys. Rev. 95, 1435 (1954) [33] | metadata | unverified |
| C-012 | Godeke, Supercond. Sci. Technol. 19, R68 (2006) [34] | metadata | unverified |
| C-013 | Raychaudhuri & Dutta, JPCM 34, 083001 (2022) [39] | metadata | unverified |
| C-014 | Yadav et al., Sci. Rep. 13, 22701 (2023) [41] | metadata | unverified |
| C-015 | Parab et al., Supercond. Sci. Technol. 30, 055005 (2017) [42] | metadata | unverified |
| C-016 | Postolova et al., Sci. Rep. 7, 1718 (2017) [43] | metadata | unverified |

The unverified sources are mentioned only as context; no verdict rests on them.

## Appendix C: Limits of this review

- Supplementary material (Figs. S1–S3 and the zν extraction) is cited but was not supplied, and the arXiv record lists no ancillary files. D-01 and A-02 are Cannot Evaluate for this reason; other scaling verdicts are limited by it.
- The published versions of [28], [29] and [32] could not be opened (publisher pages unreachable from this session); [28] and [32] were read as arXiv preprints and [29] as an abstract only. Whether [29]'s full text gives SOI a role is unknown.
- [17] and other references cited in passing were not opened (Appendix B).
- No raw data were available; all numbers were read from the figures at 250–300 dpi and carry reading uncertainty of a few per cent.
- The coherence-length estimate in A-03 is the reviewer's rough recomputation from [32]'s Hc2 data and is not a value from either paper.
- No sub-agents were available in this run; every phase, including the Phase 7 verification, was carried out by the same agent (see `07_verification.md`).
- No person checked this review.
