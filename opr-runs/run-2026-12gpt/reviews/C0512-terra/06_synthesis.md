# Review of "Electronic inhomogeneity in Cs- and Sb-terminated surfaces of CsV3Sb5 probed by scanning photoemission spectromicroscopy"

| | |
|---|---|
| Paper | arXiv:2606.29749v1 |
| Notices on the paper | None found on arXiv landing page |
| Review | standard; 2026-12-29 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | gpt-6.1-terra; effort: medium |
| Tool | Codex CLI 0.180.0 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review, a draft for a qualified person to check. It assesses the paper's claims and evidence, not its authors. Phase 7 was completed in a fresh context. Background sources listed in reference triage remain unverified.

## 1. Summary

The displayed measurements show position- and momentum-dependent spectral contrasts in cleaved CsV3Sb5. They support a qualitative termination-dependent picture, but the small reported change in inhomogeneity is not accompanied by uncertainty and the causes, interface behavior, and close correspondence to bulk remain insufficiently established.

**In plain language.** The researchers mapped electrons at two kinds of surface of a layered material. Their maps show different signals from different places. The data do not yet show whether the small change on cooling is reproducible, what microscopic defect causes the patterns, or which surface would perform better in a superconducting device.

## 2. What the paper establishes

The reported conditions include cleavage at 120 K and measurements at 120 and 60 K (A-01, A-02). The selected Γ/A spectra show excess weight at A1/A2 relative to B (B-04), and K/H intensity is lower at B (B-05, B-08). Energy windows and spectra are displayed together, allowing a reader to inspect which signal the maps integrate. These observations concern the presented field and do not by themselves prove an atomic mechanism.

## 3. Main problems

### 3.1 Critical

#### I-1: Interface performance and hybridization remain predictions (C-05, C-08)

No superconducting interface is fabricated or characterized, and no performance metric is specified. Fig. 7 offers a reason to investigate the surfaces but cannot determine comparative device suitability or interface hybridization. Measure replicated interfaces with a specified superconducting outcome and orbital-sensitive characterization.

#### I-2: Folding and disorder mechanism is not directly tested (C-10)

Spectral heterogeneity is visible, but atomic Sb2 defect positions and Γ–A folding are not measured together. An atomic-scale defect map registered to momentum-resolved measurements or an explicit defect calculation would test the proposed link.

### 3.2 Major

#### I-3: Surface and bulk interpretation exceeds direct comparison (A-04)

Fig. 1e supports the stated rough comparison with the A-H-L calculation; Figs. 3, 5 and 6 show contrasting K/H intensities. Surface-sensitive 27 eV spectra, unknown kz calibration and matrix-element effects limit the claim that a surface dispersion is bulk-like or substantially modified. Photon-energy dependent measurements and validated surface/bulk calculations would sharpen the comparison.

#### I-4: Small temperature-dependent difference lacks uncertainty (B-01, B-02)

The Cs-region Sb-window coefficient rises from 0.105 to 0.107 (1.9% relative). Without uncertainty, repeated scans, matched masks and drift/normalization controls, even its sign as a physical change is uncertain. The fine scan covers a different region and is not an independent replication. Use matched cooling/warming cycles on several cleaves and report uncertainties.

#### I-5: Momentum-dependent disorder and correlation interpretations (C-03, C-04, C-06, C-09)

Intensity contrasts and the qualitative momentum ordering provide useful observations, but photoemission matrix elements and acquisition conditions can change intensity. No quantitative noise floor supports “negligible”, and no local structural measurement establishes Sb2 disorder or isolates changes in hybridization. A small reconstruction alone is also not a direct measure of weak electronic correlations. Matched, calibrated polarization/photon-energy studies and structural correlation would test these explanations.

## 4. Minor and cosmetic points

- The −1.5 eV feature is attributed to V 3d on pp. 2–3 but to out-of-plane Sb on p. 5 (C-11); mixed character is possible but should be stated and supported.
- Reference [18] has the title of a Cs paper but volume 3, article 30 points to a KV3Sb5 article; confirm the intended reference.
- Sample count, image normalization, and uncertainty of the V-window coefficients are not reported (B-03); conclusions about small differences should be qualified.

## 6. References

The opened Elettra beamline article [46] supports the stated general technique. ArXiv [68] supports reduced Sb-surface periodic lattice distortion in its abstract, but it does not by itself settle the claimed suppression of both specified patterns. Reference [18] is bibliographically mismatched. Other reading-list sources and notices need further checking; source access is recorded in individual files and below.

## 7. Methods

The paper specifies energy and angular resolution, photon energy, measurement temperatures, integration windows and several DFT settings. It does not provide independent sample counts, calibration/registration uncertainties, processing details or a surface-resolved DFT convergence study (Topics 1–6 in 05_methods.md).

## 8. What would settle the open questions

1. For the Critical findings: build and compare actual interfaces with a predefined superconducting outcome, and correlate atomic Sb disorder with folding using registered structural and electronic measurements.
2. Replicate matched temperature maps across cleaves and show ROI definitions, drift controls and uncertainty on differences.
3. Add photon-energy/polarization dependence, independently identify termination and compare validated surface and bulk calculations.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: the observed band dispersion roughly follows the calculation along A-H-L. | established |
| A-04: the Sb-terminated one is substantially modified around K/H point of the Brillouin zone. | established in part |
| B-01: The contrast between the bright and dark regions is reduced at 60 K. | established in part |
| B-02: the inhomogeneity embedded in the cleaved surface increases from 120 K to 60 K only slightly. | established in part |
| C-04: the disorder/defect of the surface Sb2 site is related to the electronic inhomogeneity. | established in part |
| C-05: the less inhomogeneous Cs-terminated surface is more suitable for superconducting interface. | not established |
| C-08: the electronic inhomogeneity of the Cs-terminated surface is expected to affect the Sb 5p-V 3d hybridization at interface | not established |
| C-09: the inhomogeneity of Cs termination, which is significant at Γ/A, noticeable at K/H, and negligible at M/L | established in part |
| C-10: the Sb 5p band would be related to disorders of the out-of-plane Sb and relevant for the band folding along Γ-A | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The single crystals were cleaved at 120 K and measured at 120 K and 60 K. | 1 | Supported | none | High |
| A-02 | the total energy resolution was set to about 50 meV and the angle resolution was 1 de | 1 | Supported | none | High |
| A-03 | the observed band dispersion roughly follows the calculation along A-H-L. | 2 | Supported | none | Medium |
| A-04 | the Sb-terminated one is substantially modified around K/H point of the Brillouin zon | 2 | Partially Supported | Major | Medium |
| B-01 | The contrast between the bright and dark regions is reduced at 60 K. | 2 | Partially Supported | Major | Medium |
| B-02 | the inhomogeneity embedded in the cleaved surface increases from 120 K to 60 K only s | 2 | Partially Supported | Major | Medium |
| B-03 | the inhomogeneity embedded in the cleaved surface decreases from 120 K to 60 K for th | 2 | Partially Supported | Minor | Medium |
| B-04 | the photoemission spectra at A1 (red) and A2 (green) exhibit the excess spectral weig | 2 | Supported | none | High |
| B-05 | The intensity of the V 3d band is largely reduced for the Sb termination compared to  | 2 | Supported | none | High |
| B-06 | The difference between the Cs- and Sb-terminated surfaces is inappreciable in the SPE | 2 | Partially Supported | Minor | Medium |
| B-07 | the Fermi surface geometry does not change appreciably across the charge density wave | 2 | Partially Supported | Minor | Medium |
| B-08 | the spectral weight around K/H point is higher in the Cs termination than in the Sb t | 2 | Supported | none | High |
| C-01 | the overall band dispersion of the Sb-terminated surface is similar to that of the Cs | 2 | Partially Supported | Minor | Medium |
| C-02 | the intensity at M/L point increases around -0.1 eV and around -0.3 eV with cooling f | 2 | Partially Supported | Minor | Medium |
| C-03 | The relatively small impact of the charge density wave on the band dispersions sugges | 2 | Unsupported | Major | Medium |
| C-04 | the disorder/defect of the surface Sb2 site is related to the electronic inhomogeneit | 2 | Partially Supported | Major | Medium |
| C-05 | the less inhomogeneous Cs-terminated surface is more suitable for superconducting int | 2 | Unsupported | Critical | Medium |
| C-06 | the hybridization between V 3d xy/x2 −y 2 and Sb 5px /5py orbitals at K/H is strongly | 2 | Partially Supported | Major | Medium |
| C-07 | The SPEM image at K/H in Fig. 7(d) is more inhomogeneous that that at M/L point in Fi | 2 | Partially Supported | Minor | Medium |
| C-08 | the electronic inhomogeneity of the Cs-terminated surface is expected to affect the S | 2 | Unsupported | Critical | Medium |
| C-09 | the inhomogeneity of Cs termination, which is significant at Γ/A, noticeable at K/H,  | 2 | Partially Supported | Major | Medium |
| C-10 | the Sb 5p band would be related to disorders of the out-of-plane Sb and relevant for  | 2 | Unsupported | Critical | Medium |
| C-11 | the peak at -1.5 eV corresponds to V 3d. | 2 | Partially Supported | Minor | Medium |
| C-12 | the 2×2 and 1×4 charge density waves at the Sb-terminated surface as reported by Kurt | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-017 | [Kato et al., Phys. Rev. B 106, L121112 (2022)](https://arxiv.org/abs/2209.14556) | abstract | confirmed |
| C-018 | [Kato et al., Communications Materials 3, 30 (2022)](https://www.nature.com/articles/s43246-022-00255-1) | abstract | confirmed |
| C-019 | [Hu et al., Nature Communications 13, 2220 (2022)](https://www.nature.com/articles/s41467-022-29828-x) | full_text | confirmed |
| C-046 | [Dudin et al., Journal of Synchrotron Radiation 17, 445 (2010)](https://journals.iucr.org/s/issues/2010/04/00/tc5009/) | full_text | confirmed |
| C-068 | [Kurtz et al., arXiv:2412.02599 (2024)](https://arxiv.org/abs/2412.02599) | abstract | confirmed |

## Appendix C: Limits of this review

Raw maps, acquisition and analysis code, and independent sample count were not supplied. The PDF does not explicitly reference a separate supplement. Reference and notice searches are incomplete, and several source copies were not opened; source-level conclusions must be treated accordingly. Phase 7 was performed in a fresh context. The background sources listed in reference triage remain unverified and were not used as a basis for a finding.
