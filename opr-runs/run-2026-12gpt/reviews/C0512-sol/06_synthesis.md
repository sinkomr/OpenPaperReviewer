# Review of "Electronic inhomogeneity in Cs- and Sb-terminated surfaces of CsV3Sb5 probed by scanning photoemission spectromicroscopy"

| | |
|---|---|
| Paper | arXiv:2606.29749v1 |
| Notices on the paper | none found on the [v1 listing](https://arxiv.org/abs/2606.29749v1) or linked article page |
| Review | standard, 2026-12-29 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | gpt-6.2-sol (gpt-6.2-sol), effort: medium for Phases 0–6 and Phase 7 in separate contexts |
| Tool | Codex CLI 0.180.0 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

[Phase 7 verification](07_verification.md) was completed in a fresh context.

## 1. Summary

Mizokawa et al. resolve spatial differences in photoemission from cleaved CsV₃Sb₅. The clearest comparison is between the spectra at K/H, where two surface regions differ markedly in intensity, and M/L, where the selected spectra nearly coincide. At Γ/A even the interior of one region has different local spectra. The most consequential gap is the inference from intensity to atomic disorder. The maps contain no independent measurement of Sb defects. Their slight change in relative spread on cooling also lacks an uncertainty estimate. The evidence supports a description of these fields and leaves the proposed connection to band folding and superconducting interfaces open.

**In plain language.** A focused light beam found patches where electrons leave the crystal with different distributions of energies. The difference is easy to see for some electron states and hard to see for others. The experiment cannot identify which misplaced atoms, if any, made the patches. Testing which surface makes the better superconducting contact requires a contact measurement.

## 2. What the paper establishes

The experiment combines submicron scanning, energy windows, local spectra and momentum cuts on the same nominal regions. The methods specify cleavage, thermal endpoints and resolution (A-01, A-03, A-04, A-08). This design makes it possible to check a map against its underlying spectrum at the marked points. The A and B labels have a plausible spectroscopic basis (A-07).

At 120 K both A spectra carry extra shoulder weight compared with B (C-01). At K the selected B spectrum is weaker over two windows (C-08, C-14, D-09). At M the wide-field comparison and the two fine-scan spectra show little visible separation (C-10, D-05). At 60 K the darker Γ location has lower near-edge intensity (D-02). The reversal deeper in the spectrum makes a single multiplicative gain change inadequate (D-03). The momentum maps preserve much of the gross contour on cooling (B-07), and the two regions share broad dispersions despite local changes in intensity (B-08, B-09, B-14).

## 3. Main problems

### 3.1 Critical

#### I-1: The proposed Sb disorder mechanism lacks a local structural measurement (E-06, E-08, E-16)

Fig. 7 measures spatially varying intensity. Fig. 1a identifies candidate sites in an ideal cell. Nothing links a particular patch to the number or arrangement of out-of-plane Sb atoms. The distinction matters because the marker in the text belongs to in-plane Sb1, the proposed cause is Sb2 and the −1.5 eV comparison peak changes assignment between pp3 and 5. An electrostatic shift can produce opposite intensity changes in the two windows. The inverse trend gives a reason to study local electronic structure, with no site-specific diagnosis. Polarity provides an independently observed alternative [C-017, C-069].

Test a predeclared association between an atomically resolved defect map averaged over the beam footprint and the local spectrum, controlling for slopes and potential. In the meantime the paper can present defects as a candidate explanation.

#### I-2: The link from disorder to perpendicular folding is missing (E-09, B-12, E-10, E-13)

The best evidence for a temperature response is around M/L in Fig. 6c. It shows a brighter upper lobe at 60 K. The cut does not follow the central pocket along Γ–A. Two temperatures at one photon energy cannot associate coherent folding with the spatial pattern of defects. The distinction between a disordered occupation and a periodic displacement is essential. A sharp folded branch requires a well-defined modulation wave vector over a sufficient coherence length. Diffraction on the Sb surface limits lattice distortion, leaving room for charge modulation [C-068].

![The two surface cuts and M comparison](figures/f6.png)

*The lower pair shows how the M feature changes. The upper pair compares faces at one temperature. Fig. 6, Mizokawa et al., arXiv:2606.29749v1, cropped at 300 dpi without adjusting colour.*

A decisive comparison would measure the intensity ratio of replica and parent bands versus perpendicular momentum on the same patches, across cooling and warming, while tracking local structural order independently. A calibrated gap fit could separately test the M interpretation [C-013, C-017]. The printed coordinates of [18] concern KV₃Sb₅. Reference [17] reports Cs-side splitting and proposes a doubling mechanism in CsV₃Sb₅.

#### I-3: The interface predictions lack a measured interface response (E-11, E-12)

The measurements stop at a free surface at 60 K. The quoted superconducting transition is about 2.5 K. Neither the neighbouring material nor a performance metric is specified. Even a robust free-surface uniformity ranking would leave the effects of charge transfer and bonding upon contact unresolved. A spatially resolved intensity change supplies no measure of a buried hopping amplitude.

Define one contact stack and compare matched interfaces on the two terminations. Measure how orbital mixing changes upon forming the contact and how a superconducting observable such as transparency varies across it. The current evidence can motivate that experiment.

### 3.2 Major

#### I-4: The domain markers and intensity changes leave band energies ambiguous (A-07, B-06, C-15, E-02, E-05)

The shoulder and K contrast support two spectral regions. The independent polarity study used core spectra as well as bands. Both terminations can carry a feature around 0.5 eV binding, and the additional branch matters [C-017]. A valence window used to assign the label also supplies the claimed difference. An independent same-field marker would test the chemical assignment.

Figs. 1e and 6a agree broadly with some calculated branches. Fig. 6b shares much of that dispersion. K intensity loss can arise through changes of transition probability or chemical potential even if orbital mixing stays fixed. The published abstract reports bulk Sb core binding energy agreement with the Cs face [C-045]. Extract peak positions, widths and avoided-crossing splittings at matched geometry before drawing conclusions about hybridization. Report the cell and a bulk or slab comparison on the same energy scale.

#### I-5: Cooling changes two different measures of contrast (C-03, C-12, C-13)

In Fig. 2 the broad termination boundary becomes harder to see in the upper window. The paper gives the relative spread within a selected Cs region. Those numbers cannot measure the gap between the two regional means. The distinction resolves the apparent tension in the abstract. Both effects can coexist. Each requires its own estimate.

![Gamma maps at both temperatures and point spectra](figures/f2.png)

*Compare the first two columns across the broad boundary and then the red box within one domain. The third column enlarges the selected area at 60 K. Fig. 2, Mizokawa et al., arXiv:2606.29749v1, cropped at 300 dpi, no intensity changes.*

The reported wide-map relative spread changes from 0.105 to 0.107. At fixed absolute scatter, multiplying the mean by 0.105/0.107 ≈ 0.9813 explains the entire change. This is especially relevant given the reported shoulder suppression. The fine scan gives 0.110 at 60 K and changes the area sampled. Its difference from the cold wide value exceeds the temperature difference. The deep-window coefficient moves down, giving an informative comparison with a potentially different count rate. There is no way to tell from the printed figures whether the rise exceeds measurement scatter.

Return to the same independently masked coordinates, estimate both the between-region contrast and within-region spread, and propagate count variance, image drift and spatial correlation. A reversible temperature series would test an onset at the charge density wave transition.

#### I-6: Selected patches establish a qualitative momentum pattern (C-11, D-07, D-08)

The Γ image has extended shading and the two spectra differ. The fine K and M maps are closer to each other in appearance. The small M difference between two points gives no upper bound on variation throughout the domain. The 60 K image used to compare the terminations shows a patch near B, while the fine box samples only the assigned Cs side. The result applies to these views.

![Three momentum windows and the narrow Cs scans](figures/f7.png)

*Compare the red boxes in a, c and e with the larger views in b, d and f. The 10 µm bars belong to fine maps. Fig. 7, Mizokawa et al., arXiv:2606.29749v1, cropped at 300 dpi, labels and colours retained.*

Separate common intensity changes from spectral redistribution with registered ratios and a topographic control. Compare matched areas on both faces with a shared scale, equivalent momentum points and an uncertainty on the spatial variance at each momentum. Define a maximum residual variation that would count as negligible at M.

## 4. Minor and cosmetic points

- Methods describes a cubic cell. The cited structure and the Brillouin zone point to hexagonal symmetry. Correct the description and supply the actual input to resolve whether this affects any curve (A-06, C-001).
- The Fig. 1e dotted cut appears on c. Its caption points to a. Specify A1 consistently in Fig. 1 and clarify which map supplies the B path in Fig. 6 (B-15, Topic 5).
- State the final-state offset behind the perpendicular momentum. At the stated conversion the repeat distance is about 9.28 Å. The angular width spans about 0.04 Å⁻¹ in a representative near-edge estimate (B-02 to B-05).
- Give masks, counts and colour limits for both channels. The reported coefficients cannot be independently extracted from the printed images. Clarify the origin of the deeper peak and the interpretation of a slight decrease in its spread (C-05 to C-07, C-18, D-03).
- Correct the coordinates or title of [18], restrict the core-level conclusion to the observed component and give a sensitivity limit for impurity statements (B-13, E-15, A-02). The cross-material orbital comparison requires a defined symmetry observable (E-14).

## 6. References

[1] provides the hexagonal starting structure. [13] supports M-sensitive gaps and [17] supports a polarity-related spectral signature. [18] repeats the title of [17] but its journal record identifies a K study. It cannot supply the stated Cs termination comparison. A separate series study [C-069] gives an experimental reason to consider polarity. [19] supplies momentum-dependent orbital context. Its preprint does not calibrate a local hopping from an intensity map. The [published abstract of 45](https://doi.org/10.1103/PhysRevB.109.155108) supports the Sb binding-energy comparison and a V splitting below detectability. [46] documents the instrument capability. [68] addresses periodic displacement on Sb and leaves the electronic amplitudes of the two orders open. See the individual records in [Phase 4](04_references/).

## 7. Methods

The wide-field surveys, nested scans and point spectra make the spatial observations inspectable. Different windows and M provide useful internal comparisons. The analysis needs calibration linked to each field, independent termination labels, registration and uncertainty across cleaves. The DFT settings provide a starting recipe. Quantitative comparison needs cell vectors and branch assignments. Raw maps, count statistics and masks would allow independent reconstruction of the cooling difference. The [methods audit](05_methods.md) addresses all 29 checklist items.

## 8. What would settle the open questions

1. Reprocess the existing fields with registered masks and flux calibration. Separate the two contrast measures and give intervals at each momentum. Repeat across cleaves and through a thermal cycle. This establishes the baseline for every subsequent comparison.
2. **Minimum test for I-1 and I-2.** Obtain a co-registered structural and spectroscopic series. Identify the terminations independently, measure Sb2 defects and periodic order, then track replicas across perpendicular momentum through the transition. Compare matched fields differing in disorder at fixed doping. A temperature series alone cannot identify a defect species.
3. **Minimum test for I-3.** Build the same contact on both faces and compare spectra before and after formation. Measure a defined superconducting response on the same contacts. A single face can test a change on contact, while ranking faces requires both.
4. Fit common and termination-specific peak positions and publish the DFT input. Separate this free-surface band comparison from the interface experiment.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: Bulk likeness | established in part |
| C-03: Cooling contrast | established in part |
| C-11: Local electronic variation | established in part |
| C-12: Slight increase | established in part |
| C-15: K band modification | established in part |
| D-07: Momentum hierarchy | established in part |
| D-08: Relative uniformity | established in part |
| E-08: Cs disorder driver | not established |
| E-09: Disorder and folding | not established |
| E-11: Interface suitability | not established |
| E-12: Interface hybridization | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| [A-01](03_scrutiny/group_A.md#a-01-two-temperatures) | Two temperatures | 1 | Supported | none | High |
| [A-02](03_scrutiny/group_A.md#a-02-bulk-purity) | Bulk purity | 2 | Partially Supported | Minor | Medium |
| [A-03](03_scrutiny/group_A.md#a-03-focused-probe) | Focused probe | 1 | Supported | none | Medium |
| [A-04](03_scrutiny/group_A.md#a-04-resolution-settings) | Resolution settings | 1 | Supported | none | High |
| [A-05](03_scrutiny/group_A.md#a-05-calculation-recipe) | Calculation recipe | 1 | Supported | none | High |
| [A-06](03_scrutiny/group_A.md#a-06-input-symmetry) | Input symmetry | 1 | Contradicted | Minor | High |
| [A-07](03_scrutiny/group_A.md#a-07-domain-labels) | Domain labels | 2 | Partially Supported | Major | Medium |
| [A-08](03_scrutiny/group_A.md#a-08-spem-survey) | SPEM survey | 1 | Supported | none | High |
| [B-01](03_scrutiny/group_B.md#b-01-central-pocket-and-edge-states) | Central pocket and edge states | 2 | Partially Supported | Minor | Medium |
| [B-02](03_scrutiny/group_B.md#b-02-central-crossing) | Central crossing | 2 | Partially Supported | Minor | Medium |
| [B-03](03_scrutiny/group_B.md#b-03-corner-crossings) | Corner crossings | 2 | Partially Supported | Minor | Medium |
| [B-04](03_scrutiny/group_B.md#b-04-perpendicular-momentum) | Perpendicular momentum | 2 | Partially Supported | Minor | High |
| [B-05](03_scrutiny/group_B.md#b-05-a-h-l-selection) | A-H-L selection | 2 | Partially Supported | Minor | Medium |
| [B-06](03_scrutiny/group_B.md#b-06-bulk-likeness) | Bulk likeness | 2 | Partially Supported | Major | Medium |
| [B-07](03_scrutiny/group_B.md#b-07-contour-stability) | Contour stability | 2 | Supported | none | Medium |
| [B-08](03_scrutiny/group_B.md#b-08-redistribution-at-depth) | Redistribution at depth | 2 | Supported | none | Medium |
| [B-09](03_scrutiny/group_B.md#b-09-common-dispersion) | Common dispersion | 2 | Supported | none | High |
| [B-10](03_scrutiny/group_B.md#b-10-correlation-strength) | Correlation strength | 2 | Partially Supported | Minor | Medium |
| [B-11](03_scrutiny/group_B.md#b-11-ml-cooling-signal) | M/L cooling signal | 2 | Partially Supported | Minor | Medium |
| [B-12](03_scrutiny/group_B.md#b-12-doubling-and-gap) | Doubling and gap | 2 | Partially Supported | Major | Medium |
| [B-13](03_scrutiny/group_B.md#b-13-kato-comparison) | Kato comparison | 2 | Partially Supported | Minor | High |
| [B-14](03_scrutiny/group_B.md#b-14-central-intensity) | Central intensity | 2 | Supported | none | Medium |
| [B-15](03_scrutiny/group_B.md#b-15-caption-cut-pointer) | Caption cut pointer | 1 | Contradicted | Cosmetic | High |
| [C-01](03_scrutiny/group_C.md#c-01-shoulder-contrast) | Shoulder contrast | 2 | Supported | none | High |
| [C-02](03_scrutiny/group_C.md#c-02-spectral-marker) | Spectral marker | 2 | Partially Supported | Minor | Medium |
| [C-03](03_scrutiny/group_C.md#c-03-cooling-contrast) | Cooling contrast | 2 | Partially Supported | Major | High |
| [C-04](03_scrutiny/group_C.md#c-04-point-dependence) | Point dependence | 2 | Partially Supported | Minor | Medium |
| [C-05](03_scrutiny/group_C.md#c-05-sb-window-coefficient) | Sb window coefficient | 2 | Cannot Evaluate | Minor | Low |
| [C-06](03_scrutiny/group_C.md#c-06-deep-coefficient) | Deep coefficient | 2 | Cannot Evaluate | Minor | Low |
| [C-07](03_scrutiny/group_C.md#c-07-deep-cooling-trend) | Deep cooling trend | 2 | Partially Supported | Minor | Medium |
| [C-08](03_scrutiny/group_C.md#c-08-k-weight) | K weight | 2 | Supported | none | High |
| [C-09](03_scrutiny/group_C.md#c-09-temperature-selectivity) | Temperature selectivity | 2 | Partially Supported | Minor | Medium |
| [C-10](03_scrutiny/group_C.md#c-10-m-comparison) | M comparison | 2 | Supported | none | High |
| [C-11](03_scrutiny/group_C.md#c-11-local-electronic-variation) | Local electronic variation | 2 | Partially Supported | Major | Medium |
| [C-12](03_scrutiny/group_C.md#c-12-slight-increase) | Slight increase | 2 | Partially Supported | Major | High |
| [C-13](03_scrutiny/group_C.md#c-13-cdw-reconstruction) | CDW reconstruction | 2 | Partially Supported | Major | Medium |
| [C-14](03_scrutiny/group_C.md#c-14-k-fermi-weight) | K Fermi weight | 2 | Supported | none | Medium |
| [C-15](03_scrutiny/group_C.md#c-15-k-band-modification) | K band modification | 2 | Partially Supported | Major | High |
| [C-16](03_scrutiny/group_C.md#c-16-fine-k-image) | Fine K image | 2 | Supported | none | Medium |
| [C-17](03_scrutiny/group_C.md#c-17-near-edge-character) | Near-edge character | 2 | Partially Supported | Minor | Medium |
| [C-18](03_scrutiny/group_C.md#c-18-deep-v-assignment) | Deep V assignment | 2 | Partially Supported | Minor | Medium |
| [C-19](03_scrutiny/group_C.md#c-19-three-spectra-on-cooling) | Three spectra on cooling | 2 | Partially Supported | Minor | Medium |
| [D-01](03_scrutiny/group_D.md#d-01-patch-around-b) | Patch around B | 2 | Supported | none | Medium |
| [D-02](03_scrutiny/group_D.md#d-02-dark-spectrum) | Dark spectrum | 2 | Supported | none | High |
| [D-03](03_scrutiny/group_D.md#d-03-deep-sb-assignment) | Deep Sb assignment | 2 | Partially Supported | Minor | High |
| [D-04](03_scrutiny/group_D.md#d-04-fine-k-versus-centre) | Fine K versus centre | 2 | Supported | none | Medium |
| [D-05](03_scrutiny/group_D.md#d-05-m-pair) | M pair | 2 | Supported | none | Medium |
| [D-06](03_scrutiny/group_D.md#d-06-fine-k-versus-m) | Fine K versus M | 2 | Partially Supported | Minor | Medium |
| [D-07](03_scrutiny/group_D.md#d-07-momentum-hierarchy) | Momentum hierarchy | 2 | Partially Supported | Major | High |
| [D-08](03_scrutiny/group_D.md#d-08-relative-uniformity) | Relative uniformity | 2 | Partially Supported | Major | High |
| [D-09](03_scrutiny/group_D.md#d-09-wide-k-contrast) | Wide K contrast | 2 | Supported | none | High |
| [D-10](03_scrutiny/group_D.md#d-10-window-comparison) | Window comparison | 2 | Supported | none | High |
| [E-01](03_scrutiny/group_E.md#e-01-k-assignment) | K assignment | 2 | Partially Supported | Minor | Medium |
| [E-02](03_scrutiny/group_E.md#e-02-reduced-k-mixing) | Reduced K mixing | 2 | Partially Supported | Major | Medium |
| [E-03](03_scrutiny/group_E.md#e-03-m-mixing) | M mixing | 2 | Partially Supported | Minor | Medium |
| [E-04](03_scrutiny/group_E.md#e-04-m-protection) | M protection | 2 | Partially Supported | Minor | Medium |
| [E-05](03_scrutiny/group_E.md#e-05-k-disorder-response) | K disorder response | 2 | Unsupported | Major | Medium |
| [E-06](03_scrutiny/group_E.md#e-06-sb-surface-defects) | Sb surface defects | 2 | Unsupported | Major | Medium |
| [E-07](03_scrutiny/group_E.md#e-07-surface-order-reference) | Surface order reference | 2 | Partially Supported | Minor | Medium |
| [E-08](03_scrutiny/group_E.md#e-08-cs-disorder-driver) | Cs disorder driver | 2 | Unsupported | Critical | High |
| [E-09](03_scrutiny/group_E.md#e-09-disorder-and-folding) | Disorder and folding | 2 | Unsupported | Critical | High |
| [E-10](03_scrutiny/group_E.md#e-10-transition-attribution) | Transition attribution | 2 | Partially Supported | Major | Medium |
| [E-11](03_scrutiny/group_E.md#e-11-interface-suitability) | Interface suitability | 2 | Unsupported | Critical | High |
| [E-12](03_scrutiny/group_E.md#e-12-interface-hybridization) | Interface hybridization | 2 | Unsupported | Critical | High |
| [E-13](03_scrutiny/group_E.md#e-13-cdw-suppression-mechanism) | CDW suppression mechanism | 2 | Unsupported | Major | Medium |
| [E-14](03_scrutiny/group_E.md#e-14-orbital-symmetry) | Orbital symmetry | 2 | Unsupported | Minor | Medium |
| [E-15](03_scrutiny/group_E.md#e-15-core-stability) | Core stability | 2 | Partially Supported | Minor | Medium |
| [E-16](03_scrutiny/group_E.md#e-16-gamma-site-mechanism) | Gamma site mechanism | 2 | Unsupported | Major | Medium |

## Appendix B: Sources

Numbers through 68 correspond to manuscript numbering. C-069 is additional. Source status refers to the restricted use here and is recorded in [citations.json](citations.json). Version-specific passages and searches are recorded in Phase 4.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [Ortiz et al., Phys. Rev. Materials 3, 094407 (2019)](https://www.osti.gov/servlets/purl/1594783) · [repository manuscript at OSTI, journal full text unavailable](04_references/ref_1.md) | full_text | confirmed |
| C-013 | [Nakayama et al., Phys. Rev. B 104, L161112 (2021)](https://arxiv.org/pdf/2104.08042v2) · [arXiv:2104.08042v2](04_references/ref_13.md) | full_text | confirmed |
| C-017 | [Kato et al., Phys. Rev. B 106, L121112 (2022)](https://arxiv.org/pdf/2209.14556v1) · [arXiv:2209.14556v1](04_references/ref_17.md) | full_text | confirmed |
| C-018 | [Kato et al., Communications Materials 3, 30 (2022)](https://arxiv.org/pdf/2206.02315v1) · [arXiv:2206.02315v1](04_references/ref_18.md) | full_text | confirmed |
| C-019 | [Hu et al., Nature Communications 13, 2220 (2022)](https://arxiv.org/pdf/2106.05922v1) · [arXiv:2106.05922v1](04_references/ref_19.md) | full_text | confirmed |
| C-045 | [Takegami et al., Phys. Rev. B 109, 155108 (2024)](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.109.155108) · [published abstract only](04_references/ref_45.md) | abstract | confirmed |
| C-046 | [Dudin et al., J. Synchrotron Rad. 17, 445 (2010)](https://journals.iucr.org/s/issues/2010/04/00/tc5009/) · [published version](04_references/ref_46.md) | full_text | confirmed |
| C-068 | [Kurtz et al., cited preprint 2024](https://arxiv.org/pdf/2412.02599v1) · [arXiv:2412.02599v1](04_references/ref_68.md) | full_text | confirmed |
| C-069 | [Kato et al., Phys. Rev. B 107, 245143 (2023), additional source](https://arxiv.org/pdf/2301.12034v1) · [arXiv:2301.12034v1](04_references/ref_69.md) | full_text | confirmed |

### Other records consulted

[Background records and notice links](01_checklist_and_references.md) document record checks only. The [citation inventory](citations.json) records the 60 background works checked at metadata level. Their scientific content remains unverified. This includes pressure attribution [12], methods context and the cross-material comparisons. The [correction attached to reference 8](https://doi.org/10.1103/PhysRevX.11.041010) identifies two sentences in Section II. No Cs surface verdict rests on the corrected article. The [v1 record](https://arxiv.org/abs/2606.29749v1) and [related journal listing](https://journals.aps.org/prb/abstract/10.1103/q934-3b6y) supplied the notice checks.

## Appendix C: Limits of this review

The evidence is v1 as supplied. The public copy fetched with the skill matched the supplied PDF byte for byte. The linked publication was checked at its landing page. The supplied paper cites no missing supplement. No raw count arrays, input cell, scan registration, calibration histories or independent sample counts were available. Visual tolerances in the extraction record describe reading precision. All calculations on the published coefficients are conditional on their extraction. The two initial-level state assignments and the proposed mechanisms require expert and experimental checks.

The published full text of [45] remains unverified after APS, open index, title and institutional searches. The abstract and repository summary are sufficient only for the reported core observations. The preprint or manuscript versions for [1,13,17,18,19,68] and C-069 are identified above. The public preprint for [18] concerns K, as does the journal record. Published supplements were outside these version checks. No verdict assumes that unpublished pixels or an unread journal version agree with an interpretation. Background entries marked unchecked in Phase 1 and references outside the reading list remain unverified for content. The correction to [8] is a notice check only. The web was available. Human review remains outstanding.
