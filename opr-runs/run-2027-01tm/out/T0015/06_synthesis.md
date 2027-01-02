# Review of "Supermoiré Formation and Robust Topological Edge State in Helical Trilayer Graphene"

| | |
|---|---|
| Paper | arXiv:2611.07435, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports scanning tunneling microscopy of one helical trilayer graphene device near 1.7°. It shows that the lattice relaxes into triangular domains with two registries related by a twofold rotation, that gated spectra are strongly suppressed inside domains, that walls between domains carry extra conductance in that window, and that the favoured carbon sublattice reverses across a wall. The structural result is well supported. Three statements are stronger than the evidence: "spectrally uniform" wall states are not measured; the topological origin rests on resemblance to one model, with no measurement that separates it from ordinary wall states; and the sublattice reversal shows a change of symmetry, from which the change of topology is inferred by theory. The most important reason is that no control or perturbation distinguishes a topological channel from any other state bound to a moiré-scale wall.

**In plain language.** Three stacked, twisted sheets of carbon form a pattern of large triangular tiles. The microscope images clearly show the tiles and extra electronic signal along their borders. Theory says those border signals should be a special protected kind of current channel. The measurements fit that idea but do not prove it.

## 2. What the paper establishes

- Supermoiré domains of about 100-120 nm with two C2z-related local registries (A-01, A-02, A-03, B-01, B-03, B-04). The rigid beat of the two measured moiré lattices accounts for the domain size, and the interface twists 1.74° and 1.61° are reproducible from the quoted vectors (A-04, A-07).
- Suppressed-conductance windows at ν = ±4 of roughly 40-50 meV, consistent with the quoted ∼40 meV remote gaps (C-01). No edge criterion is stated.
- Site-resolved flat-band contrast and a strongly suppressed domain-interior conductance at ν = +4, with a measured background subtracted and shown with its scatter (C-04, C-07, C-08).
- A connected network of enhanced in-gap conductance along domain walls, of about 5% of the flat-band peak, varying between walls (D-04, D-07, D-08), and a separate, stronger response at a substrate step (D-11).
- A reversal of net sublattice asymmetry across one wall (E-01). The figure is noisy, but this review's demodulation of the published raster finds the net sign change; in a strip-by-strip demodulation only one of three lattice directions changes sign.
- Overall, observations consistent with the predicted domain-wall network (F-05), and correct use of the main theory and transport literature (F-01, F-02, F-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Spectral uniformity along walls is not shown (D-01)

No spectra at different positions along a wall are given. Fig. 3f shows periodic modulation and much brighter junctions, and p. 4 states that walls differ in amplitude and width. What stands: walls carry enhanced in-gap conductance along their length. Resolution: position-energy maps along each wall direction.

#### I-2: The topological origin is not separated from ordinary wall states (D-02, D-03, D-05, D-06)

The support is qualitative resemblance to a model wall (small flat weight, a few moiré periods wide). Measured gap windows are narrower than calculated (about 30-50 against 57-70 meV), the model has no gate field, and its wall width is set without a shown fit. The argument that width varying with wall direction disfavours trivial states does not work: a trivial state bound to a moiré-scale registry or strain profile would also follow that profile. Non-topological boundary states are known [C-009][C-010], and the substrate step of Fig. S6, not claimed as topological, gives a stronger in-gap signal. No magnetic-field, scattering or disorder test addresses "robust". The theory that registry reversal implies a valley Chern mismatch [C-002][C-003][C-004] is the strongest support, and the data agree with it. A preprint posted earlier on the same system reports wall states and says their topological origin could not be determined, also after magnetic-field measurements up to 2.5 T [C-001]. What stands: in-gap states where theory predicts topological channels, consistent with them.

#### I-3: Sublattice reversal images a symmetry change, not a topological one (E-02)

Two registries related by C2z must show opposite sublattice preference whether or not their bands are topological. The link to opposite valley Chern numbers is the model's [C-002], and no calculated sublattice-resolved LDOS is shown. What stands: the sublattice asymmetry reverses, consistent with the domains theory calls topologically distinct.

## 4. Minor and cosmetic points

- The ∼40 meV gap has no stated edge criterion or uncertainty; the digitized width ranges from about 24 to 53 meV with side and threshold, and the calculated gaps (about 57-80 meV) are not compared with it (C-01, judged Supported as an approximate value).
- Layer strains are not fixed to the quoted precision: |l2| used in S3 is 2.5% longer than 0.246 nm, and reasonable changes alter individual strains by about their own size (A-05).
- The effect of strain on bandwidth and topology is taken from bilayer studies (A-06).
- The ∼9% area for d vectors away from walls is compared with the whole unit cell; a rigid lattice with the same selection would occupy about 17-37% (this review's estimate). The conclusion holds with a smaller margin (B-02).
- Remote-band peak heights rank the stacking sites oppositely in Fig. 2c and 2d (C-02).
- The stated ∼10 meV offset differs from the ∼17 meV between the dashed lines drawn in Fig. 2c,d, and varies from about 5 to 20 meV by feature (C-03).
- The explanation for soft gaps is given without analysis (C-06).
- The wall model is called fitted, but no fit is shown (D-09, D-10).
- The sublattice link to topology holds in a chiral limit; its degree in this model is not shown (E-03).
- The common topograph for Fig. 4h,i is not shown (E-05, Cannot Evaluate).
- The statement that atomic-scale validation had not been achieved omits an STM preprint of 30 Sep 2026 [C-001] (F-04).
- No data or code availability statement; numbers of domains, walls and spectra are not given.
- Fig. 4 caption: a 0 meV map "simultaneously acquired" with a 1 V setpoint topograph needs the acquisition mode stated. The enlarged maps' colour ranges (0.31-0.52 nS) exceed that of the parent strip (0.26-0.40 nS) without explanation.

## 6. References

Refs. 25, 26, 27, 33 and 34, on which the theory and prior-work statements rest, support their use (read as preprints). Refs. 38 and 39 support the strain statement only in part: both treat bilayers near 1°, where heterostrain of this order has a visible effect. The records of all 48 references were checked; ref. 32 carries a correction whose content could not be retrieved. One closely related work is not cited: arXiv:2609.39986, which reports about 100 meV remote gaps and discrete wall-state peaks, unlike the values here [C-001].

## 7. Methods

Geometry extraction gives robust twist angles; layer strains lack a calibration budget. Spectroscopy includes a measured background and error bars in one inset, but no gap criterion or sample counts. Wall measurements lack spectra along walls, a control boundary and a perturbation test. The model is fully specified, but omits gate field and measured strain. Sublattice imaging uses one scan across both domains, a good control, without a quantitative asymmetry measure. Data and code are not offered.

## 8. What would settle the open questions

Smallest set for the Major findings: items 1-4.

1. Quasiparticle interference, a comparison boundary without a Chern change or field dependence (to higher field than the 2.5 T tried in [C-001]), to test the topological origin.
2. Position-energy maps along each wall direction.
3. Gap widths with a stated criterion over several domains, beside a calculation that includes gate field and measured geometry.
4. Calculated sublattice-resolved LDOS for both registries and the measured asymmetry plotted across the wall with uncertainties.
5. Atomic-lattice calibration of the moiré images with strain uncertainties.
6. Raw data, registration procedure and numbers of independent regions.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: STM/S of HTG domains at ∼1.7° | established |
| B-01: relaxation into supermoiré domains | established |
| C-01: remote gaps of ∼40 meV | established |
| D-01: spectrally uniform wall states | established in part |
| D-02: excellent agreement with edge-mode calculation | established in part |
| D-05: topological origin supported | established in part |
| D-06: robust topological edge state (title) | established in part |
| E-02: topological change revealed by sublattice reversal | established in part |
| F-05: evidence for the predicted network | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | STM/S of HTG at ∼1.7° | 1 | Supported | none | High |
| A-02 | Domain size ∼120 nm | 1 | Supported | none | High |
| A-03 | Rigid overlay reproduces the triangle | 2 | Supported | none | High |
| A-04 | Interface twists 1.74° and 1.61° | 2 | Supported | none | High |
| A-05 | Layer strains | 2 | Partially Supported | Minor | High |
| A-06 | Effect of strain on bands | 2 | Partially Supported | Minor | Medium |
| A-07 | Origin of small, distorted domains | 2 | Supported | none | High |
| B-01 | Relaxation into domains | 2 | Supported | none | High |
| B-02 | The ∼9% concentration argument | 2 | Partially Supported | Minor | High |
| B-03 | Two registries match theory | 2 | Supported | none | High |
| B-04 | Uniform lattice within a domain | 1 | Supported | none | High |
| C-01 | Remote-band gaps of ∼40 meV | 2 | Supported | none | Medium |
| C-02 | Site dependence of spectra | 2 | Partially Supported | Minor | High |
| C-03 | Energy offset and its cause | 2 | Partially Supported | Minor | Medium |
| C-04 | Interior conductance near noise floor | 1 | Supported | none | High |
| C-05 | No correlated features resolved | 1 | Supported | none | Medium |
| C-06 | Why gaps are not hard | 2 | Unsupported | Minor | High |
| C-07 | Flat-band weight by site | 1 | Supported | none | High |
| C-08 | Model Chern numbers | 1 | Supported | none | High |
| D-01 | Uniform edge states along walls | 2 | Partially Supported | Major | High |
| D-02 | Agreement with edge-mode calculation | 3 | Partially Supported | Major | High |
| D-03 | Width argument against trivial states | 3 | Unsupported | Major | High |
| D-04 | Walls differ from each other | 1 | Supported | none | Medium |
| D-05 | Topological origin of wall states | 3 | Partially Supported | Major | Medium |
| D-06 | Title: robust topological edge state | 3 | Partially Supported | Major | High |
| D-07 | Size of in-gap weight | 2 | Supported | none | High |
| D-08 | Calculated wall branches | 2 | Supported | none | Medium |
| D-09 | Wall model fitted to data | 2 | Unsupported | Minor | High |
| D-10 | Transverse extent | 2 | Partially Supported | Minor | Medium |
| D-11 | States at a substrate step | 1 | Supported | none | High |
| E-01 | Sublattice contrast reverses across a wall | 3 | Supported | none | Medium |
| E-02 | Topological change revealed | 3 | Partially Supported | Major | High |
| E-03 | Topology tied to sublattice | 2 | Partially Supported | Minor | Medium |
| E-04 | Similar topography in both domains | 1 | Supported | none | High |
| E-05 | Reversal between energies | 2 | Cannot Evaluate | Minor | Medium |
| E-06 | Contrast is electronic | 2 | Supported | none | Medium |
| F-01 | Theoretical prediction | 1 | Supported | none | High |
| F-02 | Prior transport | 1 | Supported | none | High |
| F-03 | Prior SET imaging | 1 | Supported | none | High |
| F-04 | Novelty of atomic-scale study | 2 | Partially Supported | Minor | High |
| F-05 | Evidence for the predicted network | 3 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Jiang et al., arXiv:2609.39986 | full_text | confirmed |
| C-002 | T. Devakul et al., doi:10.1126/sciadv.adi6063 | full_text | confirmed |
| C-003 | D. Guerci et al., doi:10.1103/PhysRevResearch.6.L022025 | full_text | confirmed |
| C-004 | N. Nakatsuji et al., doi:10.1103/PhysRevX.13.041007 | full_text | corrected |
| C-005 | J. C. Hoke et al., doi:10.1038/s41563-025-02423-3 | full_text | confirmed |
| C-006 | N. Nakatsuji et al., doi:10.1103/PhysRevB.105.245408 | full_text | confirmed |
| C-007 | Z. Bi et al., doi:10.1103/PhysRevB.100.035448 | full_text | confirmed |
| C-009 | F. Nichele et al., doi:10.1088/1367-2630/18/8/083005 | full_text | corrected |
| C-010 | O. Shtanko et al., doi:10.1073/pnas.1722663115 | full_text | corrected |
| C-011 | L. Huder et al., doi:10.1103/PhysRevLett.120.156405 | full_text | confirmed |
| C-014 | N. Tilak et al., doi:10.1038/s41467-021-24480-3 | full_text | confirmed |
| C-015 | L.-Q. Xia et al., doi:10.1038/s41567-024-02731-6 | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data: gap widths, LDOS ratios and peak positions were read from figures; Fig. 4 tests used the rendered raster inside the PDF and assume its colour bars are linear. They were re-derived in Phase 7, are indicative only, and the scripts are not part of this folder.
- The band-structure calculations were not re-run.
- Cited works were read as arXiv versions, not the published ones; only the passages bearing on the use made here were examined.
- References 1-24, 28-32, 35-36, 40-44, 47-48 were checked as records only or not used as evidence (except ref. 42); supplementary-only references were not checked.
- The novelty search was limited to two web searches and is not exhaustive.
- Citation verification covers the outside sources this review relies on (Appendix B). The sources behind the method's checklist cards and the paper's other references were not opened, and no finding rests on them.
