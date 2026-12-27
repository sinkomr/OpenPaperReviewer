# Review of "Superconducting weak links at substrate steps in bilayer nickelate films"

| | |
|---|---|
| Paper | arXiv:2610.27729, v1 |
| Notices on the paper | none found (arXiv record, Crossref and Europe PMC records of the published DOI; the publisher's page could not be opened) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper argues that two-step superconducting transitions and incomplete zero resistance in bilayer nickelate films on SrLaAlO4 come from weak links at substrate step terraces. The central measurement holds: on a radial-contact La2SmNi2O7 device, the lower-temperature resistance is largest for current across the terraces and smallest along them, and a fit made for this review puts the maximum within about 5° of the terrace normal. Two-direction data on three films with mapped terraces show the same sense. The broader statements do not follow to the same degree. The azimuthal test is on one device, the terrace-width series has one film per width with compositions unstated, and Josephson coupling is not tested. The single most important limit is that no experiment removes or varies the steps with everything else held fixed, so steps are shown to be one source of the two-step behaviour, not the source in general.

**In plain language.** The films grow on a crystal surface that has tiny regular stairs. On one carefully wired film, supported by simpler measurements on a few others, electricity loses its resistance more easily when it runs along the stairs than across them, which is good evidence that the stairs matter. The paper has not shown that stairs explain this behaviour in all such films, or exactly what kind of barrier they form.

## 2. What the paper establishes

- Two-step or tailed transitions, with strong differences between measurement directions, occur in the films shown (A-01, A-02, A-03).
- On the radial device, the anisotropy follows the terrace direction seen by AFM (B-01, B-02, B-03). The many-direction contact design is a strong way to show this.
- In the three superconducting Fig. 5 films, resistance at low temperature is higher for current across the mapped terraces than along them (B-04).
- A disrupted region is imaged at an apparent substrate step (C-02).
- Two-region resistor models reproduce the shape and direction dependence qualitatively (D-02, D-05, D-08). The terrace periods in the AFM maps agree with the labelled widths (checked by FFT for this review).
- Among four films, the two on the widest terraces reach zero resistance both ways and the narrowest shows no superconductivity (E-01, E-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Step weak links are not shown to be the general origin (B-04, D-09, F-01, F-02)

The azimuthal correlation (Fig. 2) is from a single film. The two-direction data of Fig. 5e-g repeat its sense on three films, so the link between anisotropy and step direction is better supported than one device alone would give. It does not reach the direction-independent two-step curves (Fig. 1b,e): the paper gives no terrace data for those films, and none of the literature data sets in Fig. 1a is related to step geometry. Other routes to the same features are documented on the same substrate: two-step transitions that weaken with ozone annealing and with fewer intergrowths, attributed mainly to oxygen inhomogeneity [C-004], and optimised films reported without the second step [C-002]. Neither excludes a step mechanism, since annealing and growth could act on regions at steps, but the paper does not test this. The narrower statement that stands: structure aligned with substrate steps controls the two-step anisotropy in the films with mapped terraces, and can contribute elsewhere. What would resolve it: films with different miscut azimuth and density, including very wide terraces, at fixed composition, thickness and annealing.

#### I-2: The terrace-width series cannot isolate terrace width (E-05)

Fig. 5 has one film per width. The text says wider terraces are frequently observed to reach zero resistance more readily (p. 4), without counts. Compositions and thicknesses are not stated. The Fig. 5f curves coincide with the La2SmNi2O7 curves of Fig. 1g to within 0.01 in ρ/ρ(60 K), so sample 2 is that film, in a study that uses two compositions. At 20-30 K the across-step resistance of the 540 nm film is higher than that of the 250 nm film. The trend in zero resistance is suggestive; film-to-film differences in composition, oxygen or growth could also produce it. What would resolve it: several identified films per miscut angle from one growth and annealing series.

## 4. Minor and cosmetic points

- A-04: in all four anisotropic panels of Fig. 1 the two-step curve is the red configuration; without sample orientations, "no systematic correlation with the crystallographic axes" is not shown.
- A-05: the argument against disorder excludes only a single broad distribution of local Tc.
- C-01: line defects are called unavoidable, then an exception with secondary phases is described.
- C-05: the Josephson character of the weak links rests on a comparison of lengths only (barrier 1-5 nm from unavailable figures, ξab 2-3 nm; opened sources give about 1.4-2.2 nm for related films [C-002, C-004, C-009]). Similar lengths do not show Josephson coupling; I-V curves and critical-current field dependence along and across steps would. Rated Minor because neither the abstract nor the summary rests on it.
- C-03, C-04, D-07, E-04, E-07: evidence is in supplementary figures that were not available.
- D-01: the diagonal-stripe explanation of Fig. 1b,e is not tested against those films' terraces.
- D-03: Fig. 3d does not reproduce the resistance rise on cooling in Fig. 1d.
- D-04: the Fig. 3 plateaus (0.12, 0.23, 0.91) do not follow from the drawn stripes, which give about 0.23, 0.55 and 1.35. State the parameters or redraw. A plateau above 1 would give a rise on cooling like Fig. 1d, which may help the authors' case.
- D-06: the simulation is a consistency check, not a discriminating test.
- E-02: the 250 nm film reaches about zero below about 6 K along the steps; only the across-step curve stays finite.
- E-06, E-08: 10 nm roughening and the dense-network mechanism are asserted or proposed, not shown.
- F-03, F-04, F-06, F-07: critical current, inductive onset, substrate comparison and device prospects are not tested.
- No excitation current, uncertainties, film thickness or sample count is given; data are on request only. The text gives the 120 nm terrace width as "~100 nm" once.

## 6. References

Refs. 30, 34 and 35 support their use (35 for high-pressure data read at the plotted scale). Ref. 20 is cited accurately, but its oxygen-inhomogeneity explanation is not answered. Ref. 3 reports optimised films without a second step, which matters for the origin claim; its published correction concerns the Hall sign only. The ξab value cited to ref. 1 and the content of ref. 29 could not be checked.

## 7. Methods

The radial-contact azimuthal measurement and the AFM terrace periods are sound. Current, linearity and a second device are missing. Atomic-scale evidence in the main text is one region. The models show sufficiency, with unstated dimensions and a mismatch in Fig. 3. Sample selection, identities and replication are not reported.

## 8. What would settle the open questions

1. Azimuthal transport on several films with different miscut azimuth and density, same composition, thickness and anneal, including a very wide-terrace or step-free region. (Smallest set for I-1 and I-2, with item 2.)
2. A table of every film: composition, thickness, terrace width, step azimuth, anneal and outcome.
3. I-V and critical-current field dependence along and across steps (C-05).
4. Step statistics from cross-sectional STEM, and Figs. S1-S6.
5. Model parameters and a quantitative prediction for a configuration not used to set them.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: azimuthal correlation establishes the step connection | established in part |
| C-02: disrupted regions at step terraces | established |
| D-05: models reproduce essential features | established |
| E-05: strong dependence on terrace width | established in part |
| F-01: features arise from step weak links | established in part |
| F-02: step weak links are the origin of two-step transitions | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Two-step transitions common | 1 | Supported | none | Medium |
| A-02 | Seen in two compositions | 1 | Supported | none | High |
| A-03 | Sample-to-sample anisotropy | 1 | Supported | none | High |
| A-04 | No correlation with crystal axes | 2 | Unsupported | Minor | Medium |
| A-05 | Disorder cannot explain distinct step | 2 | Partially Supported | Minor | Medium |
| B-01 | Terrace orientation from AFM | 1 | Supported | none | High |
| B-02 | Single step along, two across | 2 | Supported | none | High |
| B-03 | Polar maximum across steps | 2 | Supported | none | High |
| B-04 | Correlation establishes step connection | 2 | Partially Supported | Major | Medium |
| C-01 | Line defects unavoidable | 2 | Partially Supported | Minor | Medium |
| C-02 | Disrupted region imaged at step | 2 | Supported | none | Medium |
| C-03 | Two mechanisms, dominance unresolved | 2 | Cannot Evaluate | Minor | High |
| C-04 | Barrier width near coherence length | 2 | Cannot Evaluate | Minor | High |
| C-05 | Josephson-type weak links | 2 | Unsupported | Minor | High |
| C-06 | YBCO precedent | 1 | Supported | none | High |
| D-01 | Diagonal stripe: identical curves | 1 | Partially Supported | Minor | High |
| D-02 | Vertical stripe: anisotropy | 1 | Supported | none | High |
| D-03 | Wide stripe reproduces extremes | 2 | Partially Supported | Minor | High |
| D-04 | Plots follow drawn geometry | 1 | Contradicted | Minor | Medium |
| D-05 | Models reproduce essential features | 1 | Supported | none | Medium |
| D-06 | Agreement supports interpretation | 2 | Partially Supported | Minor | High |
| D-07 | Stronger weak-link simulation | 1 | Cannot Evaluate | Minor | High |
| D-08 | Geometry modulates lower step | 2 | Supported | none | High |
| D-09 | Explains literature variation | 3 | Partially Supported | Major | Medium |
| E-01 | 920, 540 nm reach zero | 1 | Supported | none | High |
| E-02 | 250 nm does not reach zero | 1 | Partially Supported | Minor | High |
| E-03 | 120 nm not superconducting | 2 | Supported | none | High |
| E-04 | Comparable crystallinity, same anneal | 2 | Cannot Evaluate | Minor | High |
| E-05 | Terrace width controls superconductivity | 2 | Partially Supported | Major | High |
| E-06 | Roughening at ~10 nm | 2 | Unsupported | Minor | Medium |
| E-07 | Meandering step edges | 1 | Cannot Evaluate | Minor | High |
| E-08 | Dense network destroys zero resistance | 2 | Unsupported | Minor | Medium |
| F-01 | Features arise from step weak links | 2 | Partially Supported | Major | High |
| F-02 | Microscopic origin of two-step transitions | 3 | Partially Supported | Major | Medium |
| F-03 | Rationalizes low Jc | 2 | Unsupported | Minor | High |
| F-04 | Explains lower inductive onset | 2 | Partially Supported | Minor | Medium |
| F-05 | No two-step on LAO/NGO | 1 | Supported | none | Medium |
| F-06 | Why LAO differs | 2 | Unsupported | Minor | Medium |
| F-07 | Route to devices | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tsurumaki and Hiroi, PRB 80, 220505 (2009) | full_text | confirmed |
| C-002 | Liu et al., Nat. Mater. 24, 1221 (2025), arXiv:2501.08022 | full_text | confirmed |
| C-004 | Han et al., arXiv:2604.07807 | full_text | confirmed |
| C-005 | Tarn et al., arXiv:2510.27613 | full_text | confirmed |
| C-006 | Bhatt et al., arXiv:2501.08204 | full_text | confirmed |
| C-007 | Osada et al., arXiv:2506.15319 | full_text | confirmed |
| C-008 | Ko et al., Nature 638, 935 (2025) | abstract | unverified |
| C-009 | Zhou et al., arXiv:2412.16622 | full_text | confirmed |
| C-010 | Bhatt et al., Nature (2026), ref. 29 | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary figures S1-S6 were not obtained: the publisher returned HTTP 403, the figshare host is not allowed by the network policy, and the arXiv record has no ancillary files.
- The published Nano Letters text was not compared with arXiv v1.
- Curve values are read or traced from the embedded figure images; raw data are not available.
- Ref. 29 was not opened; the value cited from ref. 1 was not seen. The other Fig. 1a data sets were not compared with their sources.
- The toy-model check assumes equal normal-state resistivity in A and B and a perfectly superconducting A, as Fig. 3a draws.
