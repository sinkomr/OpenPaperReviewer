# Review of "Facet-selective ballistic supercurrent in a weak topological insulator"

| | |
|---|---|
| Paper | [arXiv:2607.00683v1](https://arxiv.org/abs/2607.00683v1) |
| Notices on the paper | none found on the version listing |
| Review | standard, 2026-12-29 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | gpt-6.2-sol (gpt-6.2-sol), effort: medium (Phases 0–6), gpt-6.2-sol (Phase 7, medium) |
| Tool | Codex CLI 0.180.0 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The three ZrTe₅ junctions carry Josephson current and show unusually persistent perpendicular-field oscillations. The clearest result is the change from many comparable lobes to a dominant central lobe when the field is turned in the NbN device. Two separated current concentrations are a plausible interpretation. The central limitation is that the experiment measures the maximum total current at each field. Different microscopic channels can give exactly the same maximum at both field orientations. A defensible central result is reproducible, orientation-dependent Josephson interference consistent with separated paths. Identifying ballistic topological carriers requires additional evidence.

**In plain language.** A magnetic field makes the current through these small devices rise and fall repeatedly. That is a strong clue that much of it follows separated routes. Two ordinary conducting strips could give the same clue. A separate measurement is needed to tell which kind of route the electrons use.

## 2. What the paper establishes

A weak topological insulator (WTI) can support conducting bands on selected crystal faces. A Josephson junction couples two superconducting electrodes through a bridge. Its critical current Ic depends on the relative superconducting phase. A field changes that phase differently along different paths, letting their contributions reinforce or cancel. The proposed mechanism in Fig. 1 uses a conducting path along each side of the bridge. Ballistic motion additionally requires a mean free path long compared with the flight distance.

- **All three junctions show a Josephson response.** The cold low-voltage branches, their evolution on warming and their field dependence reinforce each other (C-01–C-03). The perpendicular modulation recurs in two Al/a devices and one NbN/c device (D-01, D-02, D-10). The same-device rotation comparison is especially valuable because the leads and the current direction stay fixed (D-11).
- **The maps contain spatial information.** The nearly repeating lobes decay more slowly than the ideal homogeneous reference. The two plotted Al reconstructions have two maxima (A-08, A-09, D-04). The Fourier resolution caveat is justified (D-06). The paper explicitly leaves hinge versus surface unresolved (E-11).
- **There is an independent spectroscopic clue.** The terrace spectrum has a suppression spanning about 70 meV and the in-gap map brightens continuously along a step on a scale of several nanometres (B-08–B-10, B-12, B-14, B-15). The normal-transport anomaly and the strong orbit anisotropy are also visible (B-01, B-04, B-07).
- **The comparison of phase laws is informative in the forward direction.** The maps include sharp maxima, especially in Dev 3. The ideal sawtooth model gives triangular structures and separated peaks reproduce the recurring lobe envelope qualitatively (E-02, E-04, E-05, E-07). The ballistic thermal law has a legitimate limiting regime (C-04).
- The background supplies motivation, earlier two-dimensional examples, the ideal orientation rule, higher-order predictions and a strong-insulator comparator (A-01, A-02, A-05, A-10, A-11).

## 3. Main problems

### 3.1 Critical

#### I-1: A current map does not identify the bulk index (F-04, D-13, F-02)

The Discussion on pp8–9 claims direct topology readout. Even exact knowledge of the current distribution would leave the electronic identity of the paths ambiguous. Consider two ordinary accumulation strips separated by d along the width and extending through thickness t. For transport along c they acquire opposite phases under Bz. Integrating over thickness instead gives a central maximum and weaker satellites for By. For the simplest sinusoidal example the normalized responses are the absolute values of cos(πBzLd/Φ₀) and sinc(πByLt/Φ₀). The geometry supplies both responses without a weak index. Local harmonics can change the shape in either material class. This example tests the stated exclusion by orientation, without claiming a fit to every pixel.

![Normal and in-plane maps at left, assumed profiles and phase laws at right](figures/f5.png)

*Compare the decay of successive maxima in b and c and the effect of changing the assumed profile within each column. From Fig. 5 of Rout et al., arXiv:2607.00683v1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), cropped at 300 dpi.*

Recurrence reduces the chance of a single accidental defect, while all devices share the same class of exposed boundaries. A normal step on a cleaved sample cannot tag the Josephson paths in a processed flake. A weak phase with ordinary conducting edges is consistent with both measurements. To make the direct readout testable, predict how a calibrated spatial observable changes across a separately identified phase boundary and test it against conventional controls with comparable geometry. The experiment should distinguish known phases before being used to assign an unknown one. The material precedent, electrostatic alternative and inversion limits are documented in [C-024](04_references/ref_24.md), [C-040](04_references/ref_40.md) and [C-043](04_references/ref_43.md).

### 3.2 Major

#### I-2: Phase and channel identity are inferred across specimens (B-13, B-16, C-08)

The spatial step contrast at −31 meV (Fig. 2g) counts available states. A localized state can contribute strongly while carrying little current along the step. The top-plane and oscillation results also leave open how much mobile bulk charge is present in each contacted device. The most informative material precedent measures the side dispersion and its strain dependence [C-024]. Establish the phase under device conditions and follow the independently identified side current as the bulk depletes.

#### I-3: Field spacing and peak positions need a common forward model (A-07, D-03, D-08, D-09)

The ideal WTI picture assigns current to the allowed conducting faces. Interface weights, the mobile pocket and flux focusing enter before any topology can be inferred from a map. Fig. 4 gives ~0.72 ±0.03 and ~0.95 ±0.05 mT. Taking one flux quantum implies ~2.9 and 2.2 µm². The missing effective-area check is precisely what could test this assignment. Fourier magnitude loses position information. A strong harmonic changes the spatial frequency being sampled as well. The Al inversions and the NbN phase model involve different devices, so the appropriate current–phase relation needs to be specified separately.

![Field patterns and reconstructed profiles in the two Al junctions](figures/f4.png)

*Compare the nearly repeated maxima in a,b with the overlapping fitted components in e. Dashed curves are fits to reconstructed profiles. From Fig. 4 of Rout et al., arXiv:2607.00683v1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), cropped at 300 dpi.*

Give effective areas independent of the periods, the field alignment and the measured cross sections. Fit the original maps with a common response law for each device, varying phase assumptions and testing ordinary edge strips as well as side sheets. Two orthogonal cuts on Dev 3 provide valuable projections. They leave correlations between the two transverse coordinates undetermined.

#### I-4: The thermal slope does not distinguish the scattering regime (C-05, C-06, C-07, F-01, F-08)

The high-temperature fits in Fig. 3d are consistent with the expected clean limit. Dev 3 is especially useful because the dashed interval begins above a low-temperature plateau. Across 250–450 mK the current falls from about 108 ±6 to 22 ±5 nA by eye. An endpoint exponential has a scale of ~126 ±18 mK. A diffusive law proportional to T^(3/2) exp(−a√T) with a ≈14.5 K⁻¹ᐟ² passes through those same endpoints and predicts about 47.5 nA at 350 mK, versus 48.7 nA for the exponential. This conditional calculation directly tests the statement on p7 that the fall excludes diffusion. Dubos and colleagues describe precisely this near-degeneracy following Eq. 3 [C-045].

![Three voltage families with fitted temperature intervals at right](figures/f3.png)

*The fit in the lowest right panel covers the descending portion. From Fig. 3 of Rout et al., arXiv:2607.00683v1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), cropped at 300 dpi.*

Note 2 could constrain one bulk estimate. It cannot by itself demonstrate a long surface mean free path. Test the fitted scale against measured velocities, diffusion constants, length and contact gap across matched lengths. The shape and the thermal slope can both depend on how the same Andreev levels are occupied, which limits the claim of independent regime identification.

#### I-5: Two limiting phase laws leave intermediate cases open (E-01, E-06, F-09)

Fig. 5 compares a sine with a ramp. These limiting shapes are useful benchmarks. The long diffusive calculation places the zero-temperature current maximum at 1.27π/2 [C-045, Eq. 2 discussion]. The cited review contains a nonsinusoidal low-temperature diffusive example, and the clean ramp depends on the thermal scale and interfaces [C-044]. A pointed switching envelope is sensitive to harmonic content and to the definition of the transition. It does not determine the transmission distribution, the elastic path length or band protection. Phase bias and spectroscopy on the same junction could constrain the harmonics and interface transmission before the interference fit.

#### I-6: Priority and proposed applications exceed the demonstrated scope (F-05, F-06, F-07)

The evidence motivates facet-sensitive devices. Establishing a first facet-selective ballistic realization requires demonstrating the mechanism and defining which earlier three-dimensional edge geometries count. The explicit qualification on p8 regarding hinge states is appropriate. The higher-order proposal needs a pattern of gapped boundaries, for example the conditions in [C-025]. No relative boundary gap sign is measured. A device with separately contacted faces would test practical selectivity. A phase-sensitive check of adjacent gaps would test the additional superconducting proposal.

## 4. Minor and cosmetic points

- **F-03.** Repetition across two preparation combinations reduces concern about a unique defect. Give device yield and crossed controls before ascribing the recurrence to intrinsic properties.
- **D-05, D-07.** The dashed curves in Fig. 4 suggest half widths near 0.70 ±0.10 and 0.40 ±0.06 µm. The quoted 0.7–1.5 µm looks like a full-width range. Give the Gaussian definition and window response. Finite bandwidth explains broadening under ordinary imaging, while an upper bound requires a separate coverage test.
- **E-09.** In the sine case the box in Fig. 5d transforms to a sinc. A Gaussian with the same variance retains about 19% at the box's first zero. Identify the field interval and criterion for similarity and draw both curves.
- **A-03, A-04, A-06.** Define the priority search and state the uniform coupling assumption for the strong-insulator comparison.
- **B-02, B-03, B-05, B-06, B-11.** Show the Hall result, spectral window tests, carrier-sign evidence and step-height trace. The peak and dominant orbit themselves are clear.
- **D-12, E-03, E-08, E-10.** Fit the in-plane projection with a field-dependent background, specify the low-temperature ramp conditions, and keep the hinge proposal conditional. The text already recognizes the partially merged character.

## 5. Review scope and counts

The standard review began without specific concerns. Across 68 claims, 31 are Supported, 24 Partially Supported, 5 Unsupported, 3 Contradicted and 5 Cannot Evaluate. The findings comprise 1 Critical, 20 Major and 16 Minor. The [verification log](07_verification.md) records the independent defence of each major or critical finding. The source table contains 19 full texts, three abstracts and 31 records checked for bibliographic identity only.

## 6. References

The papers on steps [22,23] support the analogy. The photoemission comparison [24] adds a side-surface test. The Cd₃As₂ and graphene examples [39,40] in the paper's numbering concern possible broad or ordinary boundary effects in other materials. The attached erratum for [11] retains the surface attribution [C-047](04_references/ref_47.md).

The clean-link theory supports a candidate temperature scale. The graphene benchmark also used cavity data. Reference 43 explicitly limits spatial precision and 44 supplies both a conditional clean prediction and a dirty counterexample. The uncited diffusive benchmark is particularly consequential. The cited historical clean-sandwich abstract [37] leaves the coefficient unverified. The classic projection precedent [C-046] was checked only for its tunnel setting. See [reference triage](01_checklist_and_references.md) for record checks, notices and the two added method comparators.

## 7. Methods

Angular oscillations and step spectroscopy give complementary sample information. Hall reversal, oscillation processing, step controls and evidence connecting specimens determine how far the phase assignment transfers. The thermal criterion, residuals, field calibration, inversion code and replicate selection would allow the systematic errors to be tested together.

The paper documents contact stacks, current directions, a thermal series, paired field projections and atomic-scale step contrast. The comparison between two superconductors tests repeatability under two combinations of conditions. Contact and current axis change together. Only one device supplies the rotation contrast. The [methods review](05_methods.md) traces the absent links from flake identity to inversion and records all 35 checklist answers.

## 8. What would settle the open questions

1. **Smallest decisive test of I-1.** Independently determine the phase and its boundary spectrum on matched material. Predict, then blindly compare the spatial signal across a controlled transition of that phase at fixed contact layout. Constrain density and ordinary edge response at the same time. A change in a diffraction pattern alone would leave this test incomplete.
2. **Measure the propagation regime.** Compare transport mean free path with length and predict the thermal energy across a length series. Combine a direct phase measurement with clean and diffusive forward models and an independent estimate of interface transmission.
3. **Resolve which paths carry current.** Release the missing files, calibrate field projection and lead focusing, verify the forward calculation on withheld lobes and use local facet control to lift the spatial ambiguity.
4. **Test the prospective application separately.** Specify the higher-order model and seek its adjacent induced gaps and hinge response. This last test goes beyond demonstrating the present weak links.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-16: Weak phase transfer | established in part |
| C-03: Josephson coupling | established |
| C-05: Exponential intervals | established in part |
| D-01: Oscillatory envelopes | established |
| D-03: Flux calibration | not established (calibration unavailable) |
| D-09: Facet confinement | established in part |
| D-11: Orientation contrast | established |
| E-05: Observed shape | established |
| E-06: Sawtooth diagnosis | established in part |
| F-01: Ballistic mechanism | established in part |
| F-02: WTI boundary mediation | established in part |
| F-04: Direct topology readout | not established |
| F-05: Device platform | established in part |
| F-06: Higher-order platform | established in part |
| F-09: Transmission and protection | established in part |

## Appendix A: Verdict for every claim

Each row points to the evidence and alternatives for that claim. A field marked none has no finding severity.

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| [A-01](03_scrutiny/group_A.md#a-01-motivation) | Motivation | 1 | Supported | none | High |
| [A-02](03_scrutiny/group_A.md#a-02-two-dimensional-precedent) | Two-dimensional precedent | 1 | Supported | none | High |
| [A-03](03_scrutiny/group_A.md#a-03-priority-on-facets) | Priority on facets | 2 | Cannot Evaluate | Minor | Medium |
| [A-04](03_scrutiny/group_A.md#a-04-priority-in-wtis) | Priority in WTIs | 2 | Cannot Evaluate | Minor | Medium |
| [A-05](03_scrutiny/group_A.md#a-05-facet-rule) | Facet rule | 1 | Supported | none | High |
| [A-06](03_scrutiny/group_A.md#a-06-strong-insulator-coverage) | Strong insulator coverage | 2 | Partially Supported | Minor | Medium |
| [A-07](03_scrutiny/group_A.md#a-07-weak-phase-and-side-dominance) | Weak phase and side dominance | 2 | Partially Supported | Major | Medium |
| [A-08](03_scrutiny/group_A.md#a-08-two-paths) | Two paths | 1 | Supported | none | High |
| [A-09](03_scrutiny/group_A.md#a-09-uniform-limit) | Uniform limit | 1 | Supported | none | High |
| [A-10](03_scrutiny/group_A.md#a-10-higher-order-prediction) | Higher-order prediction | 1 | Supported | none | High |
| [A-11](03_scrutiny/group_A.md#a-11-strong-insulator-precedent) | Strong-insulator precedent | 1 | Supported | none | High |
| [B-01](03_scrutiny/group_B.md#b-01-resistivity-maximum) | Resistivity maximum | 1 | Supported | none | High |
| [B-02](03_scrutiny/group_B.md#b-02-carrier-crossover) | Carrier crossover | 2 | Partially Supported | Minor | Medium |
| [B-03](03_scrutiny/group_B.md#b-03-hall-corroboration) | Hall corroboration | 2 | Cannot Evaluate | Minor | Low |
| [B-04](03_scrutiny/group_B.md#b-04-oscillatory-resistance) | Oscillatory resistance | 1 | Supported | none | High |
| [B-05](03_scrutiny/group_B.md#b-05-resolved-frequencies) | Resolved frequencies | 2 | Partially Supported | Minor | Medium |
| [B-06](03_scrutiny/group_B.md#b-06-single-electron-pocket) | Single electron pocket | 2 | Partially Supported | Minor | Medium |
| [B-07](03_scrutiny/group_B.md#b-07-ellipsoid-as-description) | Ellipsoid as description | 2 | Supported | none | High |
| [B-08](03_scrutiny/group_B.md#b-08-surface-stripes) | Surface stripes | 1 | Supported | none | High |
| [B-09](03_scrutiny/group_B.md#b-09-cleaved-orientation) | Cleaved orientation | 2 | Supported | none | High |
| [B-10](03_scrutiny/group_B.md#b-10-spectral-gap-scale) | Spectral gap scale | 2 | Supported | none | High |
| [B-11](03_scrutiny/group_B.md#b-11-step-height) | Step height | 1 | Partially Supported | Minor | Medium |
| [B-12](03_scrutiny/group_B.md#b-12-in-gap-edge-contrast) | In-gap edge contrast | 2 | Supported | none | High |
| [B-13](03_scrutiny/group_B.md#b-13-conductivity-from-spectral-weight) | Conductivity from spectral weight | 2 | Partially Supported | Major | High |
| [B-14](03_scrutiny/group_B.md#b-14-step-extent) | Step extent | 2 | Supported | none | Medium |
| [B-15](03_scrutiny/group_B.md#b-15-step-continuity) | Step continuity | 1 | Supported | none | High |
| [B-16](03_scrutiny/group_B.md#b-16-weak-phase-transfer) | Weak phase transfer | 2 | Partially Supported | Major | Medium |
| [C-01](03_scrutiny/group_C.md#c-01-device-matrix) | Device matrix | 1 | Supported | none | High |
| [C-02](03_scrutiny/group_C.md#c-02-critical-current) | Critical current | 1 | Supported | none | High |
| [C-03](03_scrutiny/group_C.md#c-03-josephson-coupling) | Josephson coupling | 2 | Supported | none | High |
| [C-04](03_scrutiny/group_C.md#c-04-thermal-model) | Thermal model | 2 | Supported | none | High |
| [C-05](03_scrutiny/group_C.md#c-05-exponential-intervals) | Exponential intervals | 2 | Partially Supported | Major | Medium |
| [C-06](03_scrutiny/group_C.md#c-06-bulk-path-length) | Bulk path length | 2 | Cannot Evaluate | Major | Low |
| [C-07](03_scrutiny/group_C.md#c-07-diffusive-exclusion) | Diffusive exclusion | 2 | Contradicted | Major | High |
| [C-08](03_scrutiny/group_C.md#c-08-carrier-assignment) | Carrier assignment | 2 | Partially Supported | Major | Medium |
| [D-01](03_scrutiny/group_D.md#d-01-oscillatory-envelopes) | Oscillatory envelopes | 2 | Supported | none | High |
| [D-02](03_scrutiny/group_D.md#d-02-spacing-and-envelope) | Spacing and envelope | 2 | Supported | none | High |
| [D-03](03_scrutiny/group_D.md#d-03-flux-calibration) | Flux calibration | 2 | Cannot Evaluate | Major | Low |
| [D-04](03_scrutiny/group_D.md#d-04-reconstructed-maxima) | Reconstructed maxima | 2 | Supported | none | High |
| [D-05](03_scrutiny/group_D.md#d-05-width-convention) | Width convention | 2 | Contradicted | Minor | High |
| [D-06](03_scrutiny/group_D.md#d-06-window-resolution) | Window resolution | 1 | Supported | none | High |
| [D-07](03_scrutiny/group_D.md#d-07-resolution-as-bound) | Resolution as bound | 2 | Partially Supported | Minor | Medium |
| [D-08](03_scrutiny/group_D.md#d-08-reliability-of-position) | Reliability of position | 2 | Partially Supported | Major | Medium |
| [D-09](03_scrutiny/group_D.md#d-09-facet-confinement) | Facet confinement | 2 | Partially Supported | Major | Medium |
| [D-10](03_scrutiny/group_D.md#d-10-three-devices) | Three devices | 2 | Supported | none | High |
| [D-11](03_scrutiny/group_D.md#d-11-orientation-contrast) | Orientation contrast | 2 | Supported | none | High |
| [D-12](03_scrutiny/group_D.md#d-12-homogeneity) | Homogeneity | 2 | Partially Supported | Minor | Medium |
| [D-13](03_scrutiny/group_D.md#d-13-ordinary-boundary-test) | Ordinary boundary test | 2 | Unsupported | Major | High |
| [E-01](03_scrutiny/group_E.md#e-01-diffusive-cpr) | Diffusive CPR | 2 | Unsupported | Major | High |
| [E-02](03_scrutiny/group_E.md#e-02-sine-family) | Sine family | 2 | Supported | none | High |
| [E-03](03_scrutiny/group_E.md#e-03-sawtooth-limit) | Sawtooth limit | 2 | Partially Supported | Minor | Medium |
| [E-04](03_scrutiny/group_E.md#e-04-triangular-simulation) | Triangular simulation | 2 | Supported | none | High |
| [E-05](03_scrutiny/group_E.md#e-05-observed-shape) | Observed shape | 2 | Supported | none | High |
| [E-06](03_scrutiny/group_E.md#e-06-sawtooth-diagnosis) | Sawtooth diagnosis | 2 | Partially Supported | Major | Medium |
| [E-07](03_scrutiny/group_E.md#e-07-perpendicular-resemblance) | Perpendicular resemblance | 2 | Supported | none | High |
| [E-08](03_scrutiny/group_E.md#e-08-in-plane-resemblance) | In-plane resemblance | 2 | Partially Supported | Minor | Medium |
| [E-09](03_scrutiny/group_E.md#e-09-identical-patterns-in-caption) | Identical patterns in caption | 2 | Contradicted | Minor | High |
| [E-10](03_scrutiny/group_E.md#e-10-hinge-proposal) | Hinge proposal | 2 | Partially Supported | Minor | Medium |
| [E-11](03_scrutiny/group_E.md#e-11-acknowledged-ambiguity) | Acknowledged ambiguity | 1 | Supported | none | High |
| [F-01](03_scrutiny/group_F.md#f-01-ballistic-mechanism) | Ballistic mechanism | 3 | Partially Supported | Major | Medium |
| [F-02](03_scrutiny/group_F.md#f-02-wti-boundary-mediation) | WTI boundary mediation | 3 | Partially Supported | Major | Medium |
| [F-03](03_scrutiny/group_F.md#f-03-material-reproducibility) | Material reproducibility | 2 | Partially Supported | Minor | Medium |
| [F-04](03_scrutiny/group_F.md#f-04-direct-topology-readout) | Direct topology readout | 3 | Unsupported | Critical | High |
| [F-05](03_scrutiny/group_F.md#f-05-device-platform) | Device platform | 2 | Partially Supported | Major | Medium |
| [F-06](03_scrutiny/group_F.md#f-06-higher-order-platform) | Higher-order platform | 3 | Partially Supported | Major | Medium |
| [F-07](03_scrutiny/group_F.md#f-07-first-combined-result) | First combined result | 3 | Unsupported | Major | Low |
| [F-08](03_scrutiny/group_F.md#f-08-independence-of-indicators) | Independence of indicators | 2 | Unsupported | Major | High |
| [F-09](03_scrutiny/group_F.md#f-09-transmission-and-protection) | Transmission and protection | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

Citation numbers follow the paper, with 45 and 46 added as comparators, 47 as an erratum and 48–53 as linked notices. The scientific entries link to the version read. Background links identify records. Each [reference file](04_references/ref_43.md) records a quotation, context, access route and alignment. "Confirmed" refers to the limited use in this review, including when a source qualifies the paper. The [verification log](07_verification.md) records the checks. C-048–C-053 identify the notices linked in the checklist. Their contents remain unverified.

| Citation id | Source | Access | Status |
|---|---|---|---|
| [C-001](04_references/ref_1.md) | [Qi, Topological insulators and superconductors](https://arxiv.org/pdf/1008.2026v1) doi:10.1103/RevModPhys.83.1057 | full_text, arXiv:1008.2026v1 | confirmed |
| [C-003](04_references/ref_3.md) | [Hart, Induced superconductivity in the quantum spin Hall edge](https://arxiv.org/pdf/1312.2559v1) doi:10.1038/nphys3036 | full_text, arXiv:1312.2559v1 | confirmed |
| [C-005](04_references/ref_5.md) | [Amet, Supercurrent in the quantum Hall regime](https://arxiv.org/pdf/1512.09083v1) doi:10.1126/science.aad6203 | full_text, arXiv:1512.09083v1 | confirmed |
| [C-008](04_references/ref_8.md) | [Fu, Topological Insulators in Three Dimensions](https://arxiv.org/pdf/cond-mat/0607699v2) doi:10.1103/PhysRevLett.98.106803 | full_text, arXiv:cond-mat/0607699v2 | confirmed |
| [C-011](04_references/ref_11.md) | [Veldhorst, Josephson supercurrent through a topological insulator surface state](https://arxiv.org/pdf/1112.3527v1) doi:10.1038/nmat3255 | full_text, arXiv:1112.3527v1 | confirmed |
| [C-019](04_references/ref_19.md) | [Zhang, Electronic evidence of temperature-induced Lifshitz transition and topological nature in ZrTe5](https://arxiv.org/pdf/1602.03576v1) doi:10.1038/ncomms15512 | full_text, arXiv:1602.03576v1 | confirmed |
| [C-022](04_references/ref_22.md) | [Wu, Evidence for Topological Edge States in a Large Energy Gap near the Step Edges on the Surface of ZrTe 5](https://arxiv.org/pdf/1601.07056v1) doi:10.1103/PhysRevX.6.021017 | full_text, arXiv:1601.07056v1 | confirmed |
| [C-023](04_references/ref_23.md) | [Li, Experimental Observation of Topological Edge States at the Surface Step Edge of the Topological Insulator ZrTe 5](https://arxiv.org/pdf/1601.05930v1) doi:10.1103/PhysRevLett.116.176803 | full_text, arXiv:1601.05930v1 | confirmed |
| [C-024](04_references/ref_24.md) | [Zhang, Observation and control of the weak topological insulator state in ZrTe5](https://arxiv.org/pdf/2012.04989v1) doi:10.1038/s41467-020-20564-8 | full_text, arXiv:2012.04989v1 | confirmed |
| [C-025](04_references/ref_25.md) | [Luo, Higher-order topological superconductors based on weak topological insulators](https://arxiv.org/pdf/2103.01825v1) doi:10.1103/PhysRevB.104.104510 | full_text, arXiv:2103.01825v1 | confirmed |
| [C-026](04_references/ref_26.md) | [Schindler, Higher-order topological insulators](https://arxiv.org/pdf/1708.03636v2) doi:10.1126/sciadv.aat0346 | full_text, arXiv:1708.03636v2 | confirmed |
| [C-034](04_references/ref_34.md) | [Galeski, Origin of the quasi-quantized Hall effect in ZrTe5](https://arxiv.org/pdf/2005.12996v3) doi:10.1038/s41467-021-23435-y | full_text, arXiv:2005.12996v3 | confirmed |
| [C-036](04_references/ref_36.md) | [Kulik, Macroscopic quantization and the proximity effect in S-N-S junctions](https://www.jetp.ras.ru/cgi-bin/dn/e_030_05_0944.pdf)  | full_text | confirmed |
| [C-037](04_references/ref_37.md) | [Bardeen, Josephson Current Flow in Pure Superconducting-Normal-Superconducting Junctions](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.5.72) doi:10.1103/PhysRevB.5.72 | abstract | confirmed |
| [C-038](04_references/ref_38.md) | [Borzenets, Ballistic Graphene Josephson Junctions from the Short to the Long Junction Regimes](https://arxiv.org/pdf/1604.07320v3) doi:10.1103/PhysRevLett.117.237002 | full_text, arXiv:1604.07320v3 | confirmed |
| [C-039](04_references/ref_39.md) | [Chu, Broad and colossal edge supercurrent in Dirac semimetal Cd3As2 Josephson junctions](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10547728/fullTextXML) doi:10.1038/s41467-023-41815-4 | full_text | confirmed |
| [C-040](04_references/ref_40.md) | [Allen, Spatially resolved edge currents and guided-wave electronic states in graphene](https://arxiv.org/pdf/1504.07630v1) doi:10.1038/nphys3534 | full_text, arXiv:1504.07630v1 | confirmed |
| [C-043](04_references/ref_43.md) | [Hui, Proximity-induced superconductivity and Josephson critical current in quantum spin Hall systems](https://arxiv.org/pdf/1410.4205v1) doi:10.1103/PhysRevB.90.224517 | full_text, arXiv:1410.4205v1 | confirmed |
| [C-044](04_references/ref_44.md) | [Golubov, The current-phase relation in Josephson junctions](https://ris.utwente.nl/ws/portalfiles/portal/6702485/current-phase.pdf) doi:10.1103/RevModPhys.76.411 | full_text | confirmed |
| [C-045](04_references/ref_45.md) | [Dubos, Josephson critical current in a long mesoscopic S-N-S junction](https://arxiv.org/pdf/cond-mat/0008146v2) doi:10.1103/PhysRevB.63.064502 | full_text, arXiv:cond-mat/0008146v2 | confirmed |
| [C-046](04_references/ref_46.md) | [Dynes and Fulton, Supercurrent Density Distribution in Josephson Junctions](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.3.3015) doi:10.1103/PhysRevB.3.3015 | abstract | confirmed |
| [C-047](04_references/ref_47.md) | [Veldhorst et al., erratum to ref. 11](https://research.utwente.nl/en/publications/erratum-josephson-supercurrent-through-a-topological-insulator-su/) doi:10.1038/nmat3541 | abstract (university record) | confirmed |

**Background records only.** The following checks cover bibliographic identity and notices. They support no independent scientific conclusion here. The Phase 1 batch included background records as a check on the submitted bibliography. They are unverified for content.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-002 | [Sato et al., paper ref. 2](https://doi.org/10.1088/1361-6633/aa6ac7) | metadata | unverified |
| C-004 | [Pribiag et al., paper ref. 4](https://doi.org/10.1038/nnano.2015.86) | metadata | unverified |
| C-006 | [Vignaud et al., paper ref. 6](https://doi.org/10.1038/s41586-023-06764-4) | metadata | unverified |
| C-007 | [Rout et al., paper ref. 7](https://doi.org/10.1038/s41467-024-44952-6) | metadata | unverified |
| C-009 | [Hasan et al., paper ref. 9](https://doi.org/10.1103/RevModPhys.82.3045) | metadata | unverified |
| C-010 | [Sacépé et al., paper ref. 10](https://doi.org/10.1038/ncomms1586) | metadata | unverified |
| C-012 | [Charpentier et al., paper ref. 12](https://doi.org/10.1038/s41467-017-02069-z) | metadata | unverified |
| C-013 | [Ringel et al., paper ref. 13](https://doi.org/10.1103/PhysRevB.86.045102) | metadata | unverified |
| C-014 | [Lau et al., paper ref. 14](https://doi.org/10.1103/PhysRevB.91.085106) | metadata | unverified |
| C-015 | [Noguchi et al., paper ref. 15](https://doi.org/10.1038/s41586-019-0927-7) | metadata | unverified |
| C-016 | [Zhong et al., paper ref. 16](https://doi.org/10.1038/s41467-023-40735-7) | metadata | unverified |
| C-017 | [Yu et al., paper ref. 17](https://doi.org/10.1103/PhysRevX.14.041048) | metadata | unverified |
| C-018 | [Xu et al., paper ref. 18](https://doi.org/10.1038/s41467-024-49197-x) | metadata | unverified |
| C-020 | [Mutch et al., paper ref. 20](https://doi.org/10.1126/sciadv.aav9771) | metadata | unverified |
| C-021 | [Chen Ye et al., paper ref. 21](https://doi.org/10.1103/physrevmaterials.9.054204) | metadata | unverified |
| C-027 | [Schindler et al., paper ref. 27](https://doi.org/10.1038/s41567-018-0224-7) | metadata | unverified |
| C-028 | [Choi et al., paper ref. 28](https://doi.org/10.1038/s41563-020-0721-9) | metadata | unverified |
| C-029 | [Kononov et al., paper ref. 29](https://doi.org/10.1021/acs.nanolett.0c00658) | metadata | unverified |
| C-030 | [Li et al., paper ref. 30](https://doi.org/10.1103/PhysRevLett.124.156601) | metadata | unverified |
| C-031 | [Ando et al., paper ref. 31](https://doi.org/10.7566/JPSJ.82.102001) | metadata | unverified |
| C-032 | [Zhong et al., paper ref. 32](https://doi.org/10.1038/s41467-025-56593-4) | metadata | unverified |
| C-033 | [Kovács-Krausz et al., paper ref. 33](https://doi.org/10.1103/PhysRevB.107.075152) | metadata | unverified |
| C-035 | [Tang et al., paper ref. 35](https://doi.org/10.1038/s41586-019-1180-9) | metadata | unverified |
| C-041 | [Aharon-Steinberg et al., paper ref. 41](https://doi.org/10.1038/s41586-021-03501-7) | metadata | unverified |
| C-042 | [Zhu et al., paper ref. 42](https://doi.org/10.1038/ncomms14552) | metadata | unverified |
| C-048 | [Charpentier, notice for C-012](https://doi.org/10.1038/s41467-017-02594-x) | metadata | unverified |
| C-049 | [Charpentier, notice for C-012](https://doi.org/10.1038/s41467-018-02945-2) | metadata | unverified |
| C-050 | [Noguchi, notice for C-015](https://doi.org/10.1038/s41586-020-2392-8) | metadata | unverified |
| C-051 | [Schindler, notice for C-027](https://doi.org/10.1038/s41567-018-0308-4) | metadata | unverified |
| C-052 | [Schindler, notice for C-027](https://doi.org/10.1038/s41567-020-0902-0) | metadata | unverified |
| C-053 | [Choi, notice for C-028](https://doi.org/10.1038/s41563-020-0762-0) | metadata | unverified |

## Appendix C: Limits of this review

The public listing and source bundle contained no supplement. Fig. S1, Notes 2–7, Fig. S7 and Table S1 were unavailable. The individual Hall confirmation, path estimate and absolute flux test remain open. The review can test the main-text arguments about identifiability even where a particular implementation is unknown. No numerical transport files, original STM grids or simulation scripts were provided. Visual tolerances are approximate scale readings. They exclude experimental and analysis systematics.

Only bibliographic records were checked for refs. 2, 4, 6–7, 9–10, 12–18, 20–21, 27–33, 35 and 41–42. They remain unverified for content. They leave secondary background and the citations for the carrier crossover and pocket assignment open (A-01, B-02, B-06). Access varied by publisher and by repository. OpenAlex, the batch arXiv search, repositories and publisher abstracts provided the access recorded in Appendix B. C-037 and C-046 were accessible only at abstract level after the searches in their files. No verdict requires an unread part of either. Material comparisons, graphene flight-time evidence, the interference ambiguity and the diffusive comparison rely on the listed preprint versions. They may differ from final publications. The priority search is bounded. The designated Twente correction record was checked for [11] through its abstract. Other attached notice texts are unverified. No reference outside the source table supplies a scientific premise for a negative result. Bibliographic checks and notice links alone do not verify content. C-037 confirms rapid thermal suppression at abstract level. Its numerical coefficient remains unverified. C-038 supplies the scale comparison for C-04. C-046 is confirmed solely for the projected-coordinate statement in the publisher abstract. Web access was available throughout. Phase 7 ran in a separate context.
