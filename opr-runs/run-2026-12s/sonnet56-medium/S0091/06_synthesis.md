# Review of "Operando Surface Probe Microscopy Reveals Electrochemical Origins of Reliability Variability in Hafnia Ferroelectrics"

| | |
|---|---|
| Paper | arXiv:2609.37516v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that biased AFM scanning raises the surface uniformly in a ferroelectric Y:HfO2/LSMO film and roughens it in a leaky one, links this to oxygen exchange with the LSMO electrode, and reports 100 % ferroelectric yield after a process change. The topographic contrast between the two scanned regions is clear, and cross-sections show a new interfacial layer in one and blisters in the other. The proposed chemistry is much weaker than the images: the process fix has no stated difference from the earlier recipe and no characterization; the stated origin of the height rise, LSMO oxidation, runs against the known direction of LSMO chemical expansion; nothing shows that the transient leakage comes from oxygen-evolution electrons, and a charge estimate suggests most of it cannot; and the quoted EELS ratios do not match Fig. 5D.

**In plain language.** Scanning a thin film with a charged needle changed its surface, smoothly in a good film and roughly in a bad one. That observation is believable for the spots shown. The explanation of the chemistry behind it, and the claimed cure for bad devices, are not yet demonstrated.

## 2. What the paper establishes

- Epitaxial films with a 3:1 split of {111} spacings consistent with a rhombohedral cell and smooth surfaces (A-02, A-04).
- Capacitor outcomes differ strongly between films: 0/9, 4/9 and 6/8 ferroelectric (B-01); weak wake-up is needed (B-03).
- A biased region of a leaky film roughens from about 1 Å to 22 Å (C-02), while a ferroelectric region stays at the few-ångström level despite higher voltages (C-04, in part).
- A new ~2 nm dark interfacial layer and a thickening of the stack in the scanned ferroelectric lamella (D-01).
- Pristine Mn L3/L2 is more variable in the leaky lamella than in the ferroelectric one (D-04).
- The internal thickness comparison within a single lamella (Fig. S6) is a well-chosen check on the AFM height.

## 3. Main problems

### 3.1 Critical

#### I-1: The process fix is not identified or characterized (F-01, F-02, F-03)

The Discussion gives 10 mbar O2 and 6 °C/min cooling as the optimization, but Methods give exactly these for the growth, and p. 5 says the variable films were processed under "identical optimized conditions". No XRD, loops, EELS or SPM of the optimized film is shown, so neither the unchanged phase nor the more homogeneous Mn valence is demonstrated. The yield is 10/10 on one film (exact 95 % lower bound 69 %), which does not show reproducibility. To resolve: state old and new recipes, characterize the new film, and repeat on several films.

#### I-2: Origin of the height increase (E-02)

The abstract has LSMO oxidation followed by oxygen migration into the ferroelectric. The Discussion has LSMO oxidized by giving vacancies to YHO, which moves oxygen into LSMO; the abstract may mean oxygen vacancies. Either way, the rise is attributed to LSMO oxidation. Removing oxygen expands LSMO [C-001], and growth at low oxygen pressure (below about 50 mTorr) gives a larger c axis [C-002], so oxidizing it should contract it. The EELS does indicate oxidation, but not that it raises the surface. The paper matches the 2.8 nm thickening to a new ~2 nm dark layer (p. 10) whose composition was not measured. To resolve: composition of that layer and layer-resolved thicknesses.

#### I-3: Source of the transient current (E-04)

No O2 is detected and no current is integrated, so the attribution to oxygen-evolution electrons is untested. Review estimate, for the box in Fig. 2K taken as about 5 × 1.6 µm and 40 nm deep: removing all its oxygen releases about 5.6×10^-9 C. Current appears in sparse streaks, roughly 14 % of the box, or about 4 % of the frame time; at 20 nA or more the budget is exceeded if a frame takes longer than about 7 s. Scan time is not given, so this is conditional, and it does not exclude a minor contribution. The leaky capacitor also stays leaky over full hysteresis cycles (Fig. S2A), though a large electrode could hold many sites reacting in turn. To resolve: integrated current against reacted volume.

### 3.2 Major

#### I-4: LSMO state is not tied to failure (E-01, E-03, E-05)

One lamella per film type, no co-location of blisters with valence, no O2 detection, no deliberate variation of LSMO oxygen. Oxygen evolution with junction deformation is known from ordinary high-field oxide electroforming [C-003], so blisters alone do not show that an inhomogeneous electrode is needed. The oxygen deficiency of the as-grown LSMO has no reference measurement, and XRD (c ≈ 3.86 Å) and STEM maps (≈ 3.94 Å) disagree.

#### I-5: One region per film type is generalized to devices and to a diagnostic (C-05, C-07, F-04)

The SPM data are from bare film under a tip, one region each, chosen after electrical testing. No capacitor is examined after cycling and no film's behaviour is predicted from topography.

#### I-6: Height is not shown to track wake-up (C-10)

PFM is measured only before and after. Loops after each scan would decide it.

#### I-7: The films are not shown to be identical in thickness (A-06)

The nominal recipe and similar XRD are shown, but YHO thickness is given as 7-10 nm and is not assigned to the leaky, moderate and best films.

## 4. Minor and cosmetic points

- The EELS values in the text (3.45±0.22 to 2.91±0.07) do not match Fig. 5D (2.78±0.09 to 2.39±0.27, mean±SD read by the review); the plotted values still fall in eight of nine regions, so the direction stands (D-02).
- d(111) from 29.80° is 3.00 Å, not 2.98 Å (A-03).
- Roughening begins at scan 5 (-9 V), not scan 6 (C-01); Fig. 3H starts at 1.25 Å, not 1.8 Å (C-03).
- The height rise continues by about 40 % after scan 4 (C-08).
- LSMO c centre is about 3.94 Å in the histograms, not 3.92 Å (D-05).
- PFM non-ferroelectric origins are not excluded (C-09); the Fig. 4C caption contradicts the text.
- Fig. S3 current units and polarization ticks look wrong (B-02).
- Current transience is from one frame (C-06); "no visible interdiffusion" rests on a low-magnification image (A-05); one θ-2θ scan does not show phase purity (A-01); later roughening is attributed to leakage without current data (E-06); Mn/Sr counts are weak and Joule heating is asserted (D-06, D-07).
- References 1/7, 28/29, 16/32 are duplicates; 2 and 25 are incomplete; Fig. 6 labels its last panel F with no E; composition is written 0.67/0.33 and 0.7/0.3.

## 6. References

[25] and [34] support the oxygen-exchange statement they are cited for; [25] also reports lattice behaviour that bears against E-02. [10] supports the rhombohedral and wake-up-free statements. [37] supports the method in part (abstract only). [8] could not settle the wake-up statement from its abstract. [14] carries a figure correction that no claim depends on. Other references were checked for existence only.

## 7. Methods

Sound: bias sequences and images are shown, several EELS regions are plotted, and S6 compares pristine and scanned material in one image. Gaps: no zero-bias AFM control or scan parameters; no PFM artefact tests; no EELS standards or STEM calibration; film count, thickness and areas not tied to yields; no data statement.

## 8. What would settle the open questions

Smallest set for the Critical findings: (1) the old and new growth recipes, with XRD, loops and EELS for several optimized films; (2) composition (EELS O K, EDS) of the dark layer and layer-resolved thickness before and after biasing; (3) current-time data with integrated charge.

Further: corrected EELS numbers with spectra; a zero-bias scan control and several regions per film; PFM and height after each scan; films with deliberately varied LSMO oxygen content; a blind prediction of yield from biased topography.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-05: Leaky devices roughen and blister | established in part |
| C-07: Uniform height increase | established in part |
| E-02: Origin of the height increase | contradicted |
| E-03: Origin of leaky failure | established in part |
| E-04: Transient leakage from OER electrons | not established |
| F-01: Processing suppresses pathways | not established |
| F-02: Reproducible 100 % yield | established in part |
| F-03: Optimization homogenized LSMO | not established |
| F-04: Surface evolution as diagnostic | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase purity | 1 | Partially Supported | Minor | Medium |
| A-02 | Rhombohedral symmetry | 2 | Supported | none | Medium |
| A-03 | d(111) values | 1 | Contradicted | Minor | High |
| A-04 | Smooth surface | 1 | Supported | none | High |
| A-05 | Sharp interfaces | 1 | Partially Supported | Minor | Medium |
| A-06 | Nominally identical films | 2 | Partially Supported | Major | High |
| B-01 | Yield counts | 1 | Supported | none | Medium |
| B-02 | Remanent polarization | 1 | Partially Supported | Minor | Medium |
| B-03 | Weak wake-up | 1 | Supported | none | Medium |
| B-04 | Literature: wake-up free | 1 | Supported | none | Medium |
| C-01 | No change before scan 6 | 1 | Contradicted | Minor | High |
| C-02 | Leaky region roughens | 2 | Supported | none | High |
| C-03 | Ferroelectric roughness values | 1 | Contradicted | Minor | High |
| C-04 | Leaky and ferroelectric contrast | 2 | Partially Supported | Minor | High |
| C-05 | Leaky devices roughen and blister | 2 | Partially Supported | Major | High |
| C-06 | Transient localized conduction | 2 | Partially Supported | Minor | Medium |
| C-07 | Uniform height increase | 2 | Partially Supported | Major | High |
| C-08 | Sharp then marginal rise | 1 | Partially Supported | Minor | High |
| C-09 | PFM switching after biasing | 2 | Partially Supported | Minor | Medium |
| C-10 | Height tracks wake-up | 2 | Unsupported | Major | Medium |
| D-01 | Interfacial dark layer | 2 | Supported | none | High |
| D-02 | L3/L2 values | 2 | Contradicted | Minor | High |
| D-03 | Homogeneous ferroelectric oxidation | 2 | Partially Supported | Minor | Medium |
| D-04 | Inhomogeneous leaky LSMO | 2 | Supported | none | Medium |
| D-05 | Lattice spread | 2 | Partially Supported | Minor | Medium |
| D-06 | Mn and Sr in blister | 1 | Partially Supported | Minor | Low |
| D-07 | Joule heating | 2 | Unsupported | Minor | Medium |
| E-01 | As-grown LSMO deficient | 2 | Unsupported | Major | Medium |
| E-02 | Origin of the height increase | 3 | Contradicted | Critical | Medium |
| E-03 | Origin of leaky failure | 3 | Partially Supported | Major | Medium |
| E-04 | Transient leakage from OER electrons | 3 | Unsupported | Critical | Medium |
| E-05 | Explains variability | 3 | Unsupported | Major | Medium |
| E-06 | Later roughening is leakage | 2 | Unsupported | Minor | Medium |
| F-01 | Processing suppresses pathways | 3 | Unsupported | Critical | High |
| F-02 | Reproducible 100 % yield | 3 | Partially Supported | Major | High |
| F-03 | Optimization homogenized LSMO | 2 | Unsupported | Critical | High |
| F-04 | Surface evolution as diagnostic | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Nukala et al. 2021 (preprint) | full_text | confirmed |
| C-002 | Kumari et al. 2020 | full_text | confirmed |
| C-003 | Yang et al. 2009 | abstract | confirmed |
| C-004 | Balke et al. 2015 | abstract | confirmed |
| C-005 | Wei et al. 2018 | abstract | confirmed |
| C-006 | Yun et al. 2022 | abstract | confirmed |
| C-007 | Varela et al. 2009 | abstract | confirmed |
| C-008 | Shao et al. 2024 (arXiv version) | full_text | corrected |
| C-009 | Publisher Correction to Schroeder et al. 2022 | full_text | corrected |

## Appendix C: Limits of this review

No raw data. [25] and [34] were read as preprints. [8], [10], [37] and the two outside benchmarks were read as abstracts. Core-checklist benchmark sources were not opened and no finding rests on them. Values from plots were read by eye. Publisher versions of most references were not opened. The charge estimate depends on an unstated scan time.
