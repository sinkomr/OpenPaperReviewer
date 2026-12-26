# Review of "Characterization of Hydroxyls in Surface Oxide of Superconducting Tantalum and Their Mitigation in Quantum Circuits"

| | |
|---|---|
| Paper | arXiv:2607.00903v1 |
| Notices on the paper | none found on the arXiv listing (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ARXPS, ToF-SIMS and TEM of α-Ta surfaces and concludes that hydroxyls accumulate in the TaOx suboxide, that CMP and plasma nitridization reduce them, and that hydroxyls are a probable source of TLS loss. The layered Ta₂O₅ / suboxide / Ta picture and an oxide of about 3 nm stand. The SIMS data show real differences in the TaOH⁻ fraction of secondary ions between surfaces, about threefold for CMP and fifteenfold for nitridization against native. They do not establish where the hydroxyls are in nanometres or how much hydroxyl each surface holds: TaOH⁻ yield depends on the surrounding matrix, no OH⁻ profile or calibration is shown, and one profile per surface is shown. No loss is measured, so the TLS and coherence statements are hypotheses.

**In plain language.** The authors looked at the thin oxide that forms on tantalum used in quantum chips. They found a chemical signal linked to hydrogen-oxygen groups that is weaker after two surface treatments. The signal is not yet a reliable count of those groups. Whether fewer of them makes better quantum circuits was not tested.

## 2. What the paper establishes

- The oxide surface is dominated by Ta₂O₅ with a sub-stoichiometric component between it and the metal (B-01, B-02, B-04, B-07), in agreement with published depth-resolved XPS [C-003].
- Native and CMP oxides are about 3 nm thick in the imaged regions (D-01, D-02).
- In SIMS, TaOH⁻ rises where Ta₂O₅⁻ falls (C-01). Its peak fraction is higher for the native than for the CMP surface (C-04) and much higher than for the nitridized surface (E-01).
- The native and CMP comparison has a useful internal check: the two Ta₂O₅⁻ curves nearly coincide (Fig. 2). The nitridized and native pair of Fig. 4 carry the same kind of cap.
- Background statements on surface-oxide TLS and nitrogen in Nb are supported (F-01, F-07). α-phase growth on an ALD TaN seed is supported by the group's process paper (A-01).

## 3. Main problems

### 3.1 Critical

None. Each headline claim that does not stand as written stands in a narrower form.

### 3.2 Major

#### I-1: A TaOH⁻ signal is read as hydroxyl content and location (C-02, E-02, E-07)

The measured quantity is the TaOH⁻ fraction of all secondary ions. SIMS ion yields depend on the matrix, with artefacts at interfaces [C-009]. TaOH⁻ is essentially absent in Ta₂O₅ and appears where oxygen content changes (Fig. 2), which could arise from yield alone at constant hydrogen. Replacing Ta–O by Ta–N can lower the yield of a Ta–O–H ion without removing hydrogen. OH⁻ was analysed (p. 4) but is not shown. The data support a lower TaOH⁻ signal on the treated surfaces and a signal maximum beneath the Ta₂O₅⁻ maximum, not an amount of hydroxyl. This is an alternative that the data do not exclude, not a demonstration that the signal is an artefact. Resolve with OH⁻ and D-labelled profiles, matrix-matched standards or ERDA.

#### I-2: The place of the maximum in the suboxide is not fixed in depth (C-03)

The paper argues that the SIMS maximum coincides with the suboxide seen by XPS. The order of the signals agrees: in Fig. 2 the maximum lies between the Ta₂O₅⁻ fall and the Ta⁻ plateau. A coincidence in depth is not shown: XPS gives no depth in nm, and the SIMS depth calibration is not stated. The native maximum is at 4.2 ± 0.1 nm on the plotted axis; the TEM oxide is about 3.2 ± 0.3 nm (Fig. 3a). A depth-scale error could restore overlap. A calibrated common axis would settle it.

#### I-3: CMP suppression rests on one signal comparison (C-06)

The threefold lower peak is the paper's best-controlled result. One profile per surface is shown, the edge-die agreement is not shown, the CMP preparation is not detailed and its air time is given only on p. 7 and in Fig. 5, and the CMP interface differs in sharpness. A replicated, matrix-checked measurement would establish it.

#### I-4: TLS and coherence statements go beyond the measurements (F-04, F-05, F-06)

No microwave loss, TLS density or coherence is measured; the Conclusions defer this (p. 7). A non-uniform chemical signal does not show a non-uniform TLS distribution. Ref. [8] offers a single species or suboxide only as one possible model [C-002]. Hydroxyls remain a plausible candidate and the treatments are worth testing in resonators.

## 4. Minor and cosmetic points

- A-02: sample (iii) has no data; Fig. 4 shows a capped native sample that is not listed.
- A-03: the three-week recipe cites ref. [18], by title an XPS guide; not opened.
- B-03: the three-doublet fit is called best without fits or comparison.
- B-05: the inset of Fig. 1b named in the caption and text is missing.
- B-06: XPS shows a suboxide is present, not that it dominates the interface region.
- C-05: wafer-edge profiles are not shown.
- C-07: the "first time" statement cannot be evaluated; earlier ToF-SIMS work detects hydrogen in α-Ta [C-007].
- C-08: the binding-site mechanism is a postulate.
- D-03: no data on thickness uniformity.
- D-04: unchanged roughness after nitridization is not shown.
- E-03: the peak position does not show that hydroxyls entered after nitridization; the listed control, nitridized and capped at once (p. 2), is not shown.
- E-04: the native sample shows unexplained TaN⁻.
- E-05: no diffusion kinetics are measured.
- E-06: no oxygen or nitrogen spectra of the nitridized surface.
- F-02: ref. [8] finds surface and substrate losses comparable, not losses largely at the Ta–air interface.
- F-03: ref. [21] describes hydrogen tunnelling between oxygen sites, not OH rotation [C-001]; OH rotors are treated elsewhere [C-008].
- F-08: ref. [13] could not be read (unverified) [C-006].

## 6. References

[24] and [16] support their use. [8] supports its uses in part. [21] does not support the rotation wording. [17] supports the process context in part. [19] supports the fitting constraints in part. [13] could not be accessed. Lozano et al. [C-007], on hydrogen in α-Ta, is relevant and uncited.

## 7. Methods

XPS constraints and instrument settings are stated, and the qualitative layer ordering is sound. TEM supports an approximate thickness, not uniformity statements. The SIMS analysis lacks a matrix-effect check, depth calibration, OH⁻ profile and replicates. Sample (iii) is missing. No device measurement is made. Data are available only on request.

## 8. What would settle the open questions

The smallest set for the Major findings is items 1 to 4.

1. Show OH⁻, O⁻ and Ta⁻ profiles for all surfaces with replicates, and calibrate the depth scale.
2. Measure hydrogen independently of ion yield (ERDA, nuclear reaction analysis, or matrix-matched standards; D₂O exposure).
3. Show sample (iii).
4. Measure resonator TLS loss on native, CMP and nitridized surfaces from matched wafers.
5. Show XPS fits, O 1s and N 1s spectra, and multi-location TEM or AFM.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: surface dominated by Ta₂O₅ | established |
| B-02: suboxide between Ta₂O₅ and Ta | established |
| D-01: oxide thickness by TEM | established |
| C-02: hydroxyls accumulate in the suboxide | established in part |
| C-06: CMP suppresses hydroxyl incorporation | established in part |
| E-02: nitridization decreases hydroxyl loading | established in part |
| F-04: supports non-uniform TLS | established in part |
| F-05: hydroxyls a probable TLS origin | established in part |
| F-06: can enable higher-coherence circuits | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | α-phase film from TaN seed | 1 | Supported | none | Medium |
| A-02 | Sample list against data shown | 1 | Partially Supported | Minor | High |
| A-03 | Citation for the three-week recipe | 1 | Cannot Evaluate | Cosmetic | Low |
| B-01 | Ta₂O₅ dominates the surface | 1 | Supported | none | High |
| B-02 | Suboxide between Ta₂O₅ and Ta | 1 | Supported | none | Medium |
| B-03 | Three-doublet fit model | 1 | Unsupported | Minor | Medium |
| B-04 | Angle convention | 1 | Supported | none | High |
| B-05 | Missing inset | 1 | Contradicted | Cosmetic | High |
| B-06 | Interface region "dominated" by suboxide | 2 | Partially Supported | Minor | Medium |
| B-07 | Agreement with prior XPS | 1 | Supported | none | High |
| C-01 | TaOH⁻ rises as Ta₂O₅⁻ falls | 1 | Supported | none | High |
| C-02 | Where the hydroxyls are | 2 | Partially Supported | Major | Medium |
| C-03 | XPS–SIMS coincidence | 2 | Partially Supported | Major | Medium |
| C-04 | Native against CMP signal | 1 | Supported | none | High |
| C-05 | Wafer-edge reproduction | 1 | Cannot Evaluate | Minor | High |
| C-06 | CMP suppresses hydroxyl incorporation | 2 | Partially Supported | Major | Medium |
| C-07 | First demonstration | 2 | Cannot Evaluate | Minor | Low |
| C-08 | Binding-site mechanism | 2 | Unsupported | Minor | Medium |
| D-01 | Native oxide thickness | 1 | Supported | none | Medium |
| D-02 | CMP oxide thickness | 1 | Supported | none | Medium |
| D-03 | CMP interface and uniformity | 2 | Partially Supported | Minor | Medium |
| D-04 | Nitridization and roughness | 2 | Unsupported | Minor | High |
| E-01 | Lower TaOH⁻ on nitridized sample | 1 | Supported | none | High |
| E-02 | Nitridization decreases hydroxyl loading | 2 | Partially Supported | Major | Medium |
| E-03 | Hydroxyls come from air exposure | 2 | Unsupported | Minor | High |
| E-04 | TaN⁻ as nitride marker | 1 | Partially Supported | Minor | Medium |
| E-05 | Diffusion-barrier mechanism | 2 | Unsupported | Minor | Medium |
| E-06 | Oxynitride formation | 1 | Unsupported | Minor | High |
| E-07 | Ranking in Fig. 5 | 2 | Partially Supported | Major | Medium |
| F-01 | Surface oxides host TLS | 1 | Supported | none | High |
| F-02 | Where Ta device loss sits | 2 | Partially Supported | Minor | High |
| F-03 | What ref. [21] says | 2 | Contradicted | Minor | High |
| F-04 | Non-uniform TLS | 2 | Partially Supported | Major | High |
| F-05 | Hydroxyls as TLS origin | 2 | Partially Supported | Major | High |
| F-06 | Implication for coherence | 2 | Partially Supported | Major | High |
| F-07 | Nitrogen hinders oxidation of Nb | 1 | Supported | none | High |
| F-08 | Niobium analogy | 2 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L. Gordon, doi:10.1038/srep07590 | full_text | confirmed |
| C-002 | K. D. Crowley et al., doi:10.1103/PhysRevX.13.041005 | full_text | confirmed |
| C-003 | R. A. McLellan et al., doi:10.1002/advs.202300921 | full_text | confirmed |
| C-004 | X. Fang et al., doi:10.1080/21663831.2022.2126737 | full_text | confirmed |
| C-005 | E. Bhatia et al., doi:10.1116/6.0002586 | full_text | confirmed |
| C-006 | J. A. Dhas et al., doi:10.1021/acsami.4c20490 | metadata | unverified |
| C-007 | D. P. Lozano et al., arXiv:2503.12889 | full_text | confirmed |
| C-008 | A. M. Holder, arXiv:1303.6713 | full_text | confirmed |
| C-009 | J. Ekar, doi:10.1021/jasms.1c00218 | full_text | confirmed |
| C-010 | G. Greczynski and L. Hultman, doi:10.1063/5.0086359 | metadata | unverified |
| C-011 | H. J. Frost et al., arXiv:2411.10410 | full_text | confirmed |
| C-012 | K. Zheng et al., doi:10.1063/5.0082755 | full_text | confirmed |

## Appendix C: Limits of this review

- Refs. [13] and [18] were confirmed only as records.
- Refs. [8], [11], [16], [17], [24] were read as arXiv versions.
- Ref. [21] and Ekar et al. [C-009] were read through a web-fetch tool that returns extracts; of Ekar et al. only the first three quarters of the page was covered at re-check.
- Only the references on the reading list and a few others were opened; the other background references were checked as records only.
- No raw data were available; values from Figs. 1–4 were read from the figures.
- The search for earlier hydroxyl work was brief and cannot establish priority.
- No source opened here measures the TaOH⁻ ion yield against Ta oxidation state, so I-1 is an open alternative, not a shown artefact.
