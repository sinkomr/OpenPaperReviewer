# Review of "Superconducting weak links at substrate steps in bilayer nickelate films"

| | |
|---|---|
| Paper | arXiv:2610.27729, version v1 (20 Oct 2026); arXiv lists the related DOI 10.1021/acs.nanolett.6c03024 (Nano Lett. 26, 12409, 2026) |
| Notices on the paper | none found (arXiv page; Crossref update records for the Nano Letters DOI; the publisher page could not be opened) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper argues that the two-step superconducting transitions and incomplete zero resistance often seen in bilayer nickelate films on SrLaAlO4 come from superconducting weak links formed where the film grows over substrate steps. The core observation holds: on an angle-resolved device the lower-temperature resistive step appears for current across the AFM-determined step direction and vanishes along it, a STEM image shows a disrupted region above a substrate step, and stripe models with lower-Tc regions at the steps reproduce the anisotropy classes (B-02, C-03, D-03). The stronger conclusions hold only in narrower form (B-04, C-04, E-04, G-01, G-02). The main reason is that nothing measured distinguishes a Josephson weak link from a strip of lower-Tc material at the steps, and the angle correlation and terrace-width trend each rest on very few samples, with the control for annealing and crystallinity in supplementary material that was not available.

**In plain language.** These nickelate films become superconducting in two stages, and the authors trace the second stage to tiny steps on the crystal the film is grown on. They show convincingly that the second stage appears when current crosses the steps and not when it runs along them, and that the film is disrupted at a step. What is not yet shown is exactly what the disrupted region is electrically, or that steps rather than other film differences explain why some films never superconduct; that rests on four films and on data not included in the preprint.

## 2. What the paper establishes

- **The phenomenon across samples (A-01, A-03, A-04).** Two-step transitions occur in both La2PrNi2O7 and La2SmNi2O7 films, with sample-to-sample variation from identical to strongly anisotropic configurations (Fig. 1). The literature compilation in Fig. 1a states its selection rule (A-02).
- **Step-oriented anisotropy on one device (B-01, B-02, B-03).** AFM autocorrelation gives a clear diagonal step direction; five four-probe configurations on the same device show a single-step transition for current along the steps and a pronounced lower step across them, with intermediate angles in between (Fig. 2d,e; Fig. 4a,c). Because the steps run diagonal to the sample edges, this separates the step direction from the crystal axes. This is the paper's strongest evidence and it is clearly presented.
- **Structural disruption at a step (C-01, C-03, C-05).** The step-height mismatch (6.3 Å vs 10.3 Å) is correct, and an ADF-STEM image with fully stated imaging conditions shows lost registry above a substrate step, consistent with step-induced extended defects reported for SLAO films in ref 29. The YBCO precedent is cited accurately.
- **Modelling (D-01, D-03).** A two-region model and finite-element simulations of step-aligned stripes reproduce the identical, anisotropic and stripe-dominated classes and the dependence on electrode separation, at the qualitative level the paper claims.
- **Terrace-width observation (E-02).** In the four films of Fig. 5, transition quality worsens monotonically from 920 nm to 120 nm terraces, ending in no superconductivity.
- **Literature facts used in the discussion (F-02, F-04, F-07).** Mutual-inductance onsets below transport temperatures (refs 3, 15) and single-step transitions on LaAlO3 (ref 34) are reported as cited.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**M1. Weak link versus lower-Tc strip is not distinguished (C-04, C-10, D-04, G-01).** Every piece of evidence (angle dependence, STEM, models) is equally consistent with a strip of material at each step whose own Tc is lower: the paper itself describes (La,Pr)2NiO4 compensation and residual strain at steps (p.3), and ref 29 reports local oxygen variability (C-003). The simulations assign region B a lower-Tc resistivity with no Josephson physics (Fig. 3a, S3). The Josephson-regime argument compares a barrier width taken from unavailable figures (C-08, Cannot Evaluate) with ξab and is a compatibility condition, not a test (C-10, Unsupported). No magnetic-field, current or I–V dependence of the lower step is shown (P-12). If the disrupted regions are indeed only a few nm wide, the two pictures merge into a junction, which is the strongest reply available from the paper; it rests on the unavailable width estimate. Resolution: field and current dependence of the lower step for along- and across-step current; a weak link should be suppressed by much smaller fields and currents than the pristine transition.

**M2. The step correlation rests on one angle-resolved device (B-04).** Fig. 2 and, apparently, Fig. 4 come from one La2SmNi2O7 device; the three Fig. 5 samples add across/along comparisons but with steps parallel to a sample edge, which does not separate steps from crystal axes. No sample count or yield is given (A-05, E-01; Topic 2). The diagonal step direction in Fig. 2 is a real strength, and the result is coherent across all samples shown. Resolution: angle-resolved data on further devices, ideally with different step orientations, and a list of all measured films.

**M3. The terrace-width dependence has one sample per width and its control is missing (E-01, E-03, E-04, G-05).** Composition, thickness and anneal endpoint of the four Fig. 5 films are not reported; the crystallinity comparison is in Fig. S5 (not supplied, and per the SI list a symmetric scan only); the narrowest-terrace AFM was taken after an extra anneal. Ref 3, from the same group, shows that stopping the ozone anneal before resistivity saturation gives "broad and incomplete" transitions (C-002), and its protocol is adaptive, so "same protocol" does not guarantee the same oxygen state. The complete absence of superconductivity at 120 nm terraces, roughly 40–70 times ξab, needs the additional, untested network argument (E-05, E-07, Unsupported). Resolution: several films per miscut, grown and annealed together, with thickness, strain and anneal traces reported.

**M4. Generalization to "the microscopic origin" across the literature (G-02, G-04, D-05).** The step directions of the Fig. 1 samples and of the literature samples in Fig. 1a are unknown, and the cited works attribute their two-step or percolative transitions to annealing, intergrowths, crystallinity and oxygen distribution (C-002, C-005, C-008). The narrower statement stands: step-related regions are an origin of the two-step transition in the authors' SLAO films and a plausible contributor elsewhere. The mutual-inductance explanation (F-03) is offered without mutual-inductance data on any sample here.

## 4. Minor and cosmetic points

- A-05: "no systematic correlation with the crystallographic axes" is asserted without a sample count; in all four anisotropic samples of Fig. 1 the lower step is in the red (horizontal-current) configuration.
- A-06: the argument against random disorder excludes only a continuous Tc distribution; randomly placed two-Tc inhomogeneity also gives a distinct second step.
- C-02: "line defects … unavoidable" is qualified two sentences later by compensation through (La,Pr)2NiO4.
- C-09: ξab ~2–3 nm is attributed to ref 1, whose text could not be read; ref 3 (same group, La2PrNi2O7/SLAO) gives ≈1.7 nm.
- D-02: the two-step-function model does not reproduce the non-monotonic red curve of Fig. 1d or its failure to reach zero.
- D-05, F-01, F-05: geometry, low Jc and the absence of two-step behaviour on LAO/NGO are explained by the step picture without a test (no Jc anisotropy, no controlled substrate comparison).
- E-06: "STEM measurements reveal frequent interfacial roughening (~10 nm)" has no figure behind it.
- G-03: "a route to superconducting devices" is not developed.
- F-06: "~7 bilayers" for YBCO recovery could not be confirmed in the sources reached; ref 30 gives ~10 unit cells of total thickness. Cosmetic.
- E-08: the comparable domain length scale in ref 33 was not found in its text. Cosmetic.
- Fig. 2e has no angular tick labels; Fig. 5 does not state film compositions; no uncertainties are given for terrace widths, L_strain or ξab; the excitation current is not stated.
- Cannot Evaluate because the SI was not available: C-06, C-07, C-08, D-06, E-03.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Deep-dives (04_references/) on refs 1, 3, 4, 15, 29, 30, 34, 35. Refs 3, 15, 29 (for C-03), 30 and 34 support their use in full text. Ref 4 and ref 35 support in part: ref 4 presents its Jc as an improvement rather than as low, and ref 35's curves could not be viewed. Ref 29 supports "sensitivity of superconductivity to local distortions" only in part, since that link is drawn from DFT. Ref 1 could be read only at abstract level; the ξab value attributed to it could not be checked. Two cited sources from the paper's own reference list give explanations that the paper does not engage: ref 3 attributes broad and incomplete transitions to incomplete ozone annealing, and ref 4 attributes the absence of a two-step drop to crystallinity. All 38 reference records match their identifiers; refs 1, 3 and 28 carry corrections that do not affect the statements cited (C-011, C-012 opened in full; ref 28's publisher correction found as a record only).

## 7. Methods

- Topic 1, transport: normalized four-terminal resistance comparisons are appropriate and contact choices are drawn; excitation current, contact checks and raw resistances are missing, and the field/current test of the lower step is absent.
- Topic 2, replication: one angle-resolved device; one sample per terrace width; no sample counts.
- Topic 3, AFM: orientation from autocorrelation is sound; width extraction and uncertainty are not described, and the narrowest-terrace image was taken after an extra anneal.
- Topic 4, STEM: imaging conditions fully stated and the image places the disruption at a step; how many steps, which sample, and the analysis in S1/S2 are unavailable.
- Topic 5, modelling: sound as a demonstration of stripe-geometry effects; does not model Josephson coupling or a random alternative; inputs and code unavailable.
- Topic 6, preparation: the terrace-width control (XRD, same anneal) is missing or asserted.
- Topic 7, availability: data on request; SI not in the preprint.

## 8. What would settle the open questions

1. Magnetic-field and current dependence of the lower transition for current across and along the steps (settles M1, C-04, C-10, G-01). *Smallest set for the Major findings: items 1 to 3.*
2. Angle-resolved transport on further devices, including steps rotated relative to the crystal axes, with a list of all measured films (M2, B-04, A-05, E-01).
3. A controlled miscut series with several films per miscut, grown and annealed together, with thickness, RSM and anneal-saturation records, and Fig. S5 (M3, E-03, E-04).
4. Mutual inductance on the angle-resolved device compared with its across-step zero-resistance temperature (F-03, G-04).
5. Simulation of a random two-Tc patch geometry, and of AFM-derived meandering step networks (A-06, D-04, E-05).
6. The supplementary figures S1–S6, and the ξab source (C-06 to C-09, D-06).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: single-step along steps, two-step across them (Fig. 2d) | established |
| B-04: correlation with step orientation establishes the step connection | established in part |
| C-03: ADF-STEM shows structurally disrupted regions at steps | established |
| C-04: disrupted regions act as superconducting weak links | established in part |
| D-03: simple model and finite-element simulations reproduce essential features | established |
| E-04: strong dependence on average terrace width, including the occurrence of superconductivity | established in part |
| G-01: the features arise from weak links at substrate steps | established in part |
| G-02: step-induced weak links are the microscopic origin of two-step transitions | established in part |
| G-04: framework reconciles literature and probe-dependent Tc | established in part |
| G-05: step-terrace engineering established as essential | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ambient-pressure SC above 40 K on SLAO | 1 | Supported | none | High |
| A-02 | Two-step transition repeatedly observed in literature | 1 | Supported | none | Medium |
| A-03 | Two-step in La2PrNi2O7 and La2SmNi2O7 | 1 | Supported | none | High |
| A-04 | Identical vs anisotropic vdP configurations | 1 | Supported | none | High |
| A-05 | No systematic correlation with crystal axes | 2 | Partially Supported | Minor | Medium |
| A-06 | Random disorder does not explain a distinct second step | 2 | Unsupported | Minor | Medium |
| B-01 | AFM step orientation | 1 | Supported | none | High |
| B-02 | Single-step along, two-step across steps | 2 | Supported | none | High |
| B-03 | Polar plot of ρ(20 K)/ρ(60 K) | 1 | Supported | none | Medium |
| B-04 | Correlation establishes the step connection | 2 | Partially Supported | Major | Medium |
| C-01 | Step height 6.3 Å vs 10.3 Å | 1 | Supported | none | Medium |
| C-02 | Line defects at steps unavoidable | 1 | Partially Supported | Minor | High |
| C-03 | STEM shows disrupted regions at steps | 1 | Supported | none | Medium |
| C-04 | Disrupted regions act as weak links | 2 | Partially Supported | Major | Medium |
| C-05 | Step weak links in ultrathin YBCO, weaker | 1 | Supported | none | High |
| C-06 | Steps compensated by (La,Pr)2NiO4 (S2a) | 1 | Cannot Evaluate | Minor | Low |
| C-07 | Residual strain likely generates weak links (S2b,c) | 2 | Cannot Evaluate | Minor | Low |
| C-08 | L_strain ~1–5 nm | 2 | Cannot Evaluate | Minor | Low |
| C-09 | ξab ~2–3 nm (ref 1) | 1 | Partially Supported | Minor | Medium |
| C-10 | Josephson-type weak-link regime | 2 | Unsupported | Major | Medium |
| D-01 | Two-region model results | 1 | Supported | none | Medium |
| D-02 | Fig. 3 captures key features of Fig. 1 | 1 | Partially Supported | Minor | High |
| D-03 | Models reproduce essential features | 1 | Supported | none | Medium |
| D-04 | Agreement supports weak-link interpretation | 2 | Partially Supported | Minor | Medium |
| D-05 | Geometry explains variation in Fig. 1 and literature | 2 | Partially Supported | Minor | Medium |
| D-06 | Fig. S4 simulations of Fig. 1c,f | 1 | Cannot Evaluate | Minor | Low |
| E-01 | Wider terraces frequently reach zero resistance | 2 | Partially Supported | Major | Medium |
| E-02 | The four Fig. 5 samples | 1 | Supported | none | Medium |
| E-03 | Comparable crystallinity and same anneal (S5) | 2 | Cannot Evaluate | Major | Low |
| E-04 | Strong dependence on terrace width | 2 | Partially Supported | Major | Medium |
| E-05 | Fragmented weak-link network at narrow terraces | 2 | Unsupported | Minor | Medium |
| E-06 | STEM shows ~10 nm interfacial roughening | 1 | Unsupported | Minor | Medium |
| E-07 | SC suppressed locally in narrowest-terrace film | 2 | Unsupported | Minor | Medium |
| E-08 | Comparable domain length in infinite-layer nickelates | 1 | Partially Supported | Cosmetic | Low |
| F-01 | Weak links explain low Jc | 2 | Partially Supported | Minor | Medium |
| F-02 | MI onset below transport onset | 1 | Supported | none | High |
| F-03 | Weak-link picture explains MI onset | 2 | Unsupported | Minor | Medium |
| F-04 | No two-step on LAO/NGO | 1 | Supported | none | Medium |
| F-05 | Why LAO/NGO lack two-step behaviour | 2 | Unsupported | Minor | Medium |
| F-06 | YBCO step effects ultrathin; recovery ~7 bilayers | 1 | Partially Supported | Cosmetic | Low |
| F-07 | Thicker films relax and form competing phases | 1 | Supported | none | Medium |
| G-01 | Features arise from weak links at steps | 2 | Partially Supported | Major | Medium |
| G-02 | Step weak links are the microscopic origin | 2 | Partially Supported | Major | Medium |
| G-03 | Framework and route to devices | 1 | Partially Supported | Minor | High |
| G-04 | Reconciles literature, probe-dependent Tc | 2 | Partially Supported | Major | Medium |
| G-05 | Step-terrace engineering essential | 2 | Partially Supported | Major | Medium |

Counts: 16 Supported, 18 Partially Supported, 7 Unsupported, 0 Contradicted, 5 Cannot Evaluate (46 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ko et al., Nature 638, 935 (2025) [ref 1] | abstract | confirmed |
| C-002 | Liu et al., Nat. Mater. 24, 1221 (2025) [ref 3] | full_text | confirmed |
| C-003 | Bhatt et al., Nature (2026) [ref 29] | full_text | confirmed |
| C-004 | Tsurumaki & Hiroi, PRB 80, 220505 (2009) [ref 30] | full_text | confirmed |
| C-005 | Zhou et al., Natl Sci Rev (2026) nwag151 [ref 15] | full_text | confirmed |
| C-006 | Tarn et al., Adv. Mater. 38, e20724 (2026) [ref 34] | full_text | confirmed |
| C-007 | Osada et al., Commun. Phys. 8, 251 (2025) [ref 35] | full_text | confirmed |
| C-008 | Hao et al., Nat. Mater. 24, 1756 (2025) [ref 4] | full_text | confirmed |
| C-009 | Hu et al., Nat. Commun. 15, 5104 (2024) [ref 33] | full_text | confirmed |
| C-010 | Cantoni et al., PRB 71, 054509 (2005) [ref 37] | abstract | confirmed |
| C-011 | Author Correction to ref 1, Nature (2026) | full_text | confirmed |
| C-012 | Author Correction to ref 3, Nat. Mater. (2025) | full_text | confirmed |
| C-013 | Nano Letters record of this paper, doi:10.1021/acs.nanolett.6c03024 | metadata | unverified |
| C-014 | Wang et al., Physica C 252, 125 (1995) [ref 36] | metadata | unverified |
| C-015 | Shi et al., Adv. Mater. 38, e10394 (2026) [ref 11] | abstract | confirmed |
| C-016 | Publisher Correction to ref 28, Nat. Commun. (2018) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Figures S1–S6 and the simulation details were not available: the arXiv PDF has no SI, arXiv lists no ancillary files, and the Nano Letters page returned HTTP 403. C-06, C-07, C-08, D-06 and E-03 are Cannot Evaluate for this reason, and the SI-dependent parts of C-02, C-04, C-10, D-03, E-04 and E-05 were judged without it.
- Ref 1 was readable only at abstract level (paywall, no open version found), so the ξab attribution (C-09) could not be checked.
- Ref 35's figures and ref 33's figures were not viewed; ref 36 was reached only as a record; ref 37 only as an abstract; ref 11 only as an abstract.
- No source data or code were available.
- The review was run in a single agent: no sub-agent tool was available in this session, so Phase 7 was not done in a fresh context.
- No person checked this review.
