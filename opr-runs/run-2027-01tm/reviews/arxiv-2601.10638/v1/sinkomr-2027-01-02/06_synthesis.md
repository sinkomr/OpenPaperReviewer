# Review of "Emergent electric field induced by dissipative sliding dynamics of domain walls in a Weyl magnet"

| | |
|---|---|
| Paper | arXiv:2601.10638v1 |
| Notices on the paper | none found (a published version exists: doi:10.1038/s41567-025-03124-z; this review is of v1) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports domain-wall imaging, domain-wall resistance and an out-of-phase (imaginary) resistivity in FIB devices of NdAlSi, and attributes the last to an emergent electric field from friction-dominated wall motion. The measured signal is clear: -0.17 uOhm cm at zero field, 3.7 K, vanishing at 8 K and above the field where walls disappear. What is not established is its origin and the quantitative model. The single most important reason is that the model, with the paper's own parameters, does not close: at the roughly 17 Hz drive, its sign requires negligible intrinsic tilt pinning (or a depinned tilt), and its out-of-phase to in-phase ratio for the quoted damping and fitted field coefficient is orders of magnitude below the measured one.

**In plain language.** The team sees a small delayed voltage in a magnetic crystal that appears only when the crystal contains boundaries between magnetic regions. They explain it as the boundaries moving sluggishly under an alternating current. The voltage is real, but other explanations are not visibly ruled out in this version, and the numbers in their explanation do not yet fit together.

## 2. What the paper establishes

- Domain walls are imaged and their length measured against field (A-02, A-04, A-05).
- Domain-wall-related resistivity of 1.64 uOhm cm, about 5 % (B-02), tracking wall population qualitatively (B-05).
- An out-of-phase signal with null controls at 8 K and high field (B-03), Q of 0.53 % (C-01).
- Large wall scattering is consistent with Weyl-semimetal theory as a consistency statement (B-10).
- Within the model, Eq. (2) follows from the linearised equations (D-03) and the out-of-phase response arises from phase lag (D-05).
- A limited search found no earlier use of the EEF to quantify friction (F-01, low confidence).
- The published version deposits source data, which made the checks here possible [C-012].

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Origin of the out-of-phase signal is not isolated (B-04, B-06, B-08, F-03)
The signal tracks the wall resistance, but its frequency and current dependence for the transport device, the heating exclusion and the model-independent Cole-Cole argument are all in Extended Data or Supplementary items not in v1 and not obtained. An out-of-phase part proportional to -frequency with finite resistance can also be a resistor-capacitor response [C-003], and time-varying Joule heating can produce apparent current-nonlinear signals [C-004], though how far it explains published data is disputed [C-013, C-014]. The removed parasitic phase (below 0.1 degrees) is comparable to a third of the signal (0.31 degrees); a field-independent one cannot create the bell shape, a wall-dependent one is not bounded. Imaging was at 2 K on a 6 um device; transport at an estimated 3.7 K on a 0.8 um device, where bulk NdAlSi is in a modulated incommensurate state [C-001]. Resolution: Im(f, j) and 3f data, a reference device, transport below 3.3 K.

#### I-2: Sign and mechanism rest on an unverified assumption (D-01, D-02, D-07)
In the deposited numerics at small current the imaginary part has the opposite sign at the lowest computed frequencies for every pinning ratio; linear response requires Omega_int < omega^2/Omega_ext for the observed sign, or a current above the tilt depinning threshold (the deposited frequency axis also sits a factor of about 1/alpha from the equations, as if in units of alpha Omega_ext; reviewer inference). Neither is shown for the experiment. The premise that walls tilt freely is attributed to two works that do not study walls; dipolar wall anisotropy is absent from the model. The sign is compatible with friction-dominated motion, not evidence for it on its own.

#### I-3: "Sliding dominates" needs restating (D-04)
With small Omega_int the tilt amplitude exceeds the slide by about Omega_ext/omega and the emf of Eq. (9) is mainly d(phi)/dt. Sliding sets only the pinning energy scale, and the ratio is assumed.

#### I-4: Field dependence and damping are not established (E-04, E-05, F-02)
The fit C3 = 89 T^-2 makes the small-field correction 1.5 at Bd, outside the expansion. C3 hardly depends on alpha. With alpha = 1e-3 to 1e-4 and the Omega_ext implied by C3 (about 4e10 s^-1), |Im/Re| of the wall emf is 3e-6 to 3e-5 at 17 Hz, against about 0.1 measured. This is a reviewer calculation assuming linear response and that Omega_ext from C3 is the one meant. The proposed new probe of dissipation therefore has no demonstrated output.

## 4. Minor and cosmetic points
- A-01: commensurate ferrimagnetism only below 3.3 K in bulk.
- A-03, A-06: caption and text wording on images.
- B-01, B-07, B-09, E-01: rest on unseen items.
- C-02: comparison cites a theory paper and microdevices; C-03: Q_DW is about 10 % at zero field and the "perfect crystal" projection is unsupported.
- D-06: Eq. (10) disagrees with Eq. (18) and is dimensionally inconsistent; the figures use numerics.
- E-02, E-03: correlation and fit hold on average only.
- E-06: damping benchmarks are for Gd and 3d metals.
- The field sweeps in the source data are symmetrised; the paper does not say so.

## 6. References
[31] supports its use; [21] and [27] in part; [28], [38] and [39] do not support the specific statement; [5] and [9] were read only as abstracts and could not be judged.

## 7. Methods
Wall imaging, wall-length extraction and the 8 K control are sound. Gaps: circuit-phase and heating tests not visible, imaging and transport conditions differ, no uncertainties or device count, symmetrisation unstated, model parameters incomplete and mutually inconsistent.

## 8. What would settle the open questions
No finding is Critical. Most decisive first:
1. Im and Re against frequency and current on the transport device, with 3f and a dummy device, below 3.3 K.
2. One parameter set (Omega_int including dipolar terms, Omega_ext, alpha, beta, j_th) solved at 17 Hz and compared in sign and size.
3. Independent damping measurement.
4. The unseen supplementary items.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: walls imaged and quantified | established |
| B-01: exceptionally strong wall scattering | not established (comparison not seen) |
| B-03: out-of-phase anomaly below Bd | established |
| B-04: dissipative wall motion generates an EEF | established in part |
| B-06: Cole-Cole shows dissipation | not established (not seen) |
| D-02: negative sign heralds friction | established in part |
| D-04: sliding dominates over tilting | established in part |
| D-05: phase delay impacts the EEF | established |
| F-03: platform for emergent fields | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | magnetic order | 1 | Partially Supported | Minor | High |
| A-02 | equal populations | 1 | Supported | none | High |
| A-03 | wall in Fig. 2b | 1 | Partially Supported | Cosmetic | High |
| A-04 | wall imaging | 1 | Supported | none | High |
| A-05 | wall length vs field | 1 | Supported | none | High |
| A-06 | caption sign | 1 | Contradicted | Cosmetic | Medium |
| B-01 | exceptional scattering | 2 | Cannot Evaluate | Minor | Medium |
| B-02 | wall resistivity | 1 | Supported | none | High |
| B-03 | out-of-phase anomaly | 2 | Supported | none | High |
| B-04 | EEF from wall motion | 2 | Partially Supported | Major | Medium |
| B-05 | resistivity as wall measure | 1 | Supported | none | Medium |
| B-06 | Cole-Cole analysis | 2 | Cannot Evaluate | Major | High |
| B-07 | sign over f and j | 1 | Cannot Evaluate | Minor | High |
| B-08 | heating excluded | 2 | Cannot Evaluate | Major | High |
| B-09 | spin-orbit torque control | 1 | Cannot Evaluate | Minor | High |
| B-10 | scattering theory | 1 | Supported | none | Medium |
| C-01 | Q | 1 | Supported | none | High |
| C-02 | comparison with helimagnets | 1 | Unsupported | Minor | Medium |
| C-03 | Q_DW projection | 2 | Unsupported | Minor | High |
| D-01 | model sign map | 2 | Partially Supported | Major | High |
| D-02 | role of friction | 2 | Partially Supported | Major | Medium |
| D-03 | Eq. (2) limit | 1 | Supported | none | High |
| D-04 | sliding versus tilting | 2 | Partially Supported | Major | High |
| D-05 | phase delay | 1 | Supported | none | High |
| D-06 | Eq. (10) | 1 | Contradicted | Minor | High |
| D-07 | nearly degenerate walls | 2 | Unsupported | Major | High |
| E-01 | 1/cos theta | 1 | Cannot Evaluate | Minor | High |
| E-02 | proportionality | 1 | Partially Supported | Minor | High |
| E-03 | fit quality | 1 | Partially Supported | Minor | High |
| E-04 | saturation mechanism | 2 | Unsupported | Major | High |
| E-05 | damping value | 2 | Unsupported | Major | High |
| E-06 | damping benchmark | 1 | Unsupported | Minor | High |
| F-01 | novelty | 1 | Supported | none | Low |
| F-02 | new probe of dissipation | 2 | Unsupported | Major | Medium |
| F-03 | platform | 1 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gaudet et al. 2021 | full text (arXiv) | confirmed |
| C-002 | Bouaziz et al. 2024 | full text (arXiv) | confirmed |
| C-003 | Furuta et al. 2023 | full text (arXiv) | confirmed |
| C-004 | Furuta et al. 2024, Joule heating | full text (arXiv) | confirmed |
| C-005 | Yokouchi et al. 2020 | abstract | confirmed |
| C-006 | Nagaosa 2019 | abstract | confirmed |
| C-007 | Seib and Faehnle 2010 | abstract | confirmed |
| C-008 | Mankovsky et al. 2013 | full text (arXiv) | confirmed |
| C-009 | Kobayashi et al. 2018 | full text (arXiv) | confirmed |
| C-010 | Kurebayashi and Nagaosa 2021 | full text (arXiv) | confirmed |
| C-011 | Published article page (Nature Physics) | abstract | confirmed |
| C-012 | Source data, Zenodo | full text | confirmed |
| C-013 | Yokouchi et al. 2025, Comment on the Joule-heating analysis | abstract (arXiv) | confirmed |
| C-014 | Furuta et al. 2025, Reply | abstract (arXiv) | confirmed |

## Appendix C: Limits of this review
- Extended Data images and Supplementary Information of the published version were not obtained (hosts refused by this session's network); only captions were read. v1 contains neither.
- The main text of the published version was not read (subscription), so changes after v1 are unknown.
- Sources marked abstract were not read in full. Preprint versions were read for C-001, C-002, C-003, C-004, C-008, C-009, C-010, C-013, C-014.
- Only the deep-dived references were opened; other records were checked by DOI only.
- The order-of-magnitude estimates (dipolar tilt frequency, |Im/Re|) are the reviewer's, with assumed quantities as stated.
- The checklist benchmarks marked judgement are not externally verified.
