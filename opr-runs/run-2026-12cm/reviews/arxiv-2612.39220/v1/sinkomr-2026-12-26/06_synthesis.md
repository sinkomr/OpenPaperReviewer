# Review of "Picosecond photoelastic response to terahertz coherent phonons in kagome semimetal Mn3Sn"

| | |
|---|---|
| Paper | arXiv:2612.39220v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports picosecond pump-probe polarimetry on 20 and 30 nm Mn3Sn films driven by strain pulses sent through an MgO substrate. The measurement is the solid part: polarization rotation shows narrow features, reproducible across spots, temperatures and probe angles, while ellipticity is smoother. The wording "terahertz phonons" goes beyond the data, whose spectrum ends near 0.3 THz. The explanation by a transfer-matrix model shows what is possible, not what happens: its index conflicts with the measured transmittance and it reproduces the ellipticity poorly. A lesser point: the step that rules out an isotropic index depends on a sign convention the paper states inconsistently.

**In plain language.** The authors hit a thin magnetic-metal film with a very short sound pulse and watched how reflected light changed its polarization. One of the two polarization signals shows surprisingly sharp spikes, and that observation holds up. The sound frequencies actually seen are about ten times lower than one terahertz. The computer model offered to explain the spikes can make them, but other choices might too.

## 2. What the paper establishes

- A remote excitation geometry with negligible pump light at the film (A-01), with nonlinear arrival that advances with fluence (B-04) and lead-trail groups 40 ps apart (A-06).
- Narrow, reproducible features in rotation (B-01, B-03) and broader ellipticity (B-02), persisting to 150 K (C-01).
- A clean probe-angle selection rule (B-07) that excludes a strong first-order magneto-optical term (B-08), with the field dependence correctly reported as unresolved (B-09).
- Low-noise balanced detection (B-06).
- Elementary modelling results that this review reproduces: mean strain (D-01), absorption-limited resolution (D-02), dependence of peak shapes on photoelastic parameters (D-03), and the need for anisotropy (D-04, E-02).
- Qualitative agreement on the presence of peaks at both thicknesses (D-07), and picosecond dynamics in films whose transit time is several picoseconds (E-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The detected response is sub-terahertz, and the picosecond-steep drive is simulated (A-03, A-05, E-03)

Fig. S9 and its text place the rotation spectrum below about 0.3 THz, and p. 10 says a 30 nm layer covers only the sub-THz range. The title and abstract speak of terahertz phonons; terahertz detection elsewhere means content up to about 3 THz [C-007]. The roughly 1 ps strain edges come from a one-dimensional simulation that omits diffraction from a 2.25 µm source over 170 µm. The established statement is a picosecond-scale photoelastic response to sub-THz coherent phonons. A measured strain waveform and a spectrum with signal near 1 THz would change this.

#### I-2: The model is not constrained enough to identify the origin (D-06, E-01)

The data comparison uses nx = 0.6+3.7i, outside the paper's own interval of 2.8-3.2. For film on MgO this review finds Tx/Ty of about 0.5-0.65 where Table S1 has about 1.05. Relative to rotation, the simulated ellipticity is about five times smaller than measured (Fig. 4e is in arbitrary units, so compare with Fig. 2). It has no broad plateau, and small changes of one phase change its shape. The paper calls the comparison semi-quantitative, but the abstract states that the calculations show where the features come from. They show that the interplay of complex parameters can produce such features.

## 4. Minor and cosmetic points

- s_Mn3Sn = 4.7 km/s: the cited elastic constants give about 4.2 km/s along the film normal [C-001]; p. 10's 7.5 ps does not equal 30 nm / 4.7 km/s (A-08).
- Refractive index: D_y = 0.83 should apparently read about 0.09; ny is 3.0i in one place and 3.1i in another; "approximately 10%" applies to |n|, not Re n (A-07).
- The exclusion of an isotropic index (D-05) depends on the sign of ellipticity. For nx = ny the signal is (p13 - p23) times one complex function, so the search is a single phase angle. With the sign that reproduces the paper's simulated curves, no phase fits, as the paper says. The Jones vector of S4.2, however, makes positive ellipticity clockwise, while the text says counter-clockwise. With that opposite sign an isotropic index of 0.6+3.0i gives notched rotation and notch-free ellipticity with the measured signs, over a narrow window and with a small rotation plateau (figure below); these are not fits. The paper's conclusion, anisotropy of dielectric and/or photoelastic properties, holds either way.
- The probe-fluence control (C-02) used ellipticity, which has no picosecond peaks (Fig. S8), so it does not test the rotation features. Their persistence from 5 to 150 K makes probe heating an unlikely cause.
- Fig. S4 titles read 0.6+0.3i where 0.6+3i is evidently meant.
- Magnetic state at 5 K is inferred from other films [C-002] (A-02); the ~1 ps edge duration is a simulated value stated as fact (A-04).
- Reflectivity is too noisy to show absence of features (B-05); the leakage and extra-layer arguments are narrower than worded (C-03, C-04).
- The exclusion of elastic origin for the 10 ps oscillations assumes nominal interfaces (B-10).
- "Kagome metals are promising candidates" is not tested by this experiment (E-05).
- Fig. 3 features sit about 8 ps earlier than in Fig. 2, unexplained.
- Ref. 53 DOI should be 10.1063/5.0225441 [C-003]; "Refs. 58, 67, and 67"; "n the present work" (p. 2).

![Model sign test](figures/model_sign_test.png)

*Review's own calculation (film on MgO, Ta/W and caps omitted), not data from the paper. Rows: the paper's Fig. 4e parameters; an isotropic index with the opposite ellipticity sign at 30 nm and at 20 nm.*

## 6. References

Refs. 58, 53, 57, 23, 46 and 38 support their use. Ref. 62 supports a different velocity than the one quoted. Ref. 49 supports the magnetic reading only in part. Refs. 63 and 48 could not be judged from their abstracts. Most sources were read as abstracts or preprints.

## 7. Methods

Sound: remote geometry, balanced detection, repetition over spots, temperature and probe-angle series, and a fully written-out polarimetry derivation whose amplitude factors check out. Gaps: no measured strain waveform; no independent sign calibration of ellipticity; probe-fluence control on the wrong observable; weakly constrained model; data only on request and no code.

## 8. What would settle the open questions

1. Calibrate the sign of ellipticity against rotation and state one convention for data and code (smallest step for D-05).
2. Ellipsometry on the same films, then a global fit of all traces with parameter intervals, and a prediction at a second wavelength or thickness.
3. Rotation against probe fluence.
4. A reference measurement of the strain waveform, and its bandwidth.
5. Deposit traces and simulation code.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: picosecond-steep pulses injected | established in part |
| A-05: response to terahertz phonons | established in part |
| B-01: picosecond features in rotation | established |
| B-02: slower, conventional ellipticity | established |
| E-01: origin in complex-parameter interplay | established in part |
| E-03: ultrafast dynamics under THz drive | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Remote geometry | 1 | Supported | none | High |
| A-02 | Magnetic state at 5 K | 2 | Partially Supported | Minor | Medium |
| A-03 | Picosecond-steep injected pulses | 2 | Partially Supported | Major | Medium |
| A-04 | Edge duration | 2 | Partially Supported | Minor | Medium |
| A-05 | Terahertz phonons | 2 | Partially Supported | Major | High |
| A-06 | 40 ps separation | 1 | Supported | none | High |
| A-07 | Refractive index | 2 | Partially Supported | Minor | High |
| A-08 | Sound velocity | 1 | Contradicted | Minor | Medium |
| B-01 | Picosecond features in rotation | 2 | Supported | none | Medium |
| B-02 | Ellipticity slower | 1 | Supported | none | Medium |
| B-03 | Reproducibility across spots | 1 | Supported | none | High |
| B-04 | Fluence-dependent onset | 1 | Supported | none | High |
| B-05 | Reflectivity comparison | 1 | Partially Supported | Minor | High |
| B-06 | Balanced detection noise | 1 | Supported | none | High |
| B-07 | Polarization selection rule | 1 | Supported | none | High |
| B-08 | No strong first-order magneto-optics | 2 | Supported | none | High |
| B-09 | Field dependence | 1 | Supported | none | High |
| B-10 | Origin of 10 ps oscillations | 2 | Partially Supported | Minor | Low |
| C-01 | Persistence to 150 K | 1 | Supported | none | High |
| C-02 | Probe-fluence control | 2 | Unsupported | Minor | High |
| C-03 | Direct excitation and probe | 2 | Partially Supported | Minor | Medium |
| C-04 | Extra layers | 2 | Partially Supported | Minor | Medium |
| D-01 | Mean strain | 1 | Supported | none | High |
| D-02 | Absorption depth and resolution | 1 | Supported | none | High |
| D-03 | Peaks from parameter choice | 2 | Supported | none | High |
| D-04 | Anisotropy required | 1 | Supported | none | High |
| D-05 | Isotropic index excluded by sign | 2 | Unsupported | Minor | Medium |
| D-06 | Fit at 30 nm | 2 | Partially Supported | Major | High |
| D-07 | Two thicknesses | 2 | Supported | none | Medium |
| E-01 | Origin of the features | 2 | Partially Supported | Major | High |
| E-02 | Anisotropy conclusion | 1 | Supported | none | High |
| E-03 | THz-driven dynamics | 2 | Partially Supported | Major | High |
| E-04 | Picosecond dynamics in thick layers | 2 | Supported | none | High |
| E-05 | Kagome metals as candidates | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | F. Theuss et al., Strong magnetoelastic coupling in Mn3X (X = Ge, Sn), Phys. Rev. B 105, 174430 (2022) | full_text | confirmed |
| C-002 | K. Gas et al., Magnetic phase diagram of Mn3+xSn1-x epitaxial thin films, APL Mater. 13, 041105 (2025) | full_text | confirmed |
| C-003 | D. Gao et al., Anisotropic optical and magneto-optical properties of antiferromagnetic Weyl semimetal Mn3Sn epitaxial thin films, APL Mater. 12 (2024) | abstract | confirmed |
| C-004 | S. Miwa et al., Giant Effective Damping of Octupole Oscillation in an Antiferromagnetic Weyl Semimetal, Small Sci. 1, 2000062 (2021) | full_text | confirmed |
| C-005 | A. Devos and C. Lerouge, Evidence of Laser-Wavelength Effect in Picosecond Ultrasonics, Phys. Rev. Lett. 86, 2669 (2001) | abstract | confirmed |
| C-006 | W. Singhsomroje and H. J. Maris, Generating and detecting phonon solitons in MgO using picosecond ultrasonics, Phys. Rev. B 69, 174303 (2004) | abstract | confirmed |
| C-007 | Y. Yoon et al., Terahertz phonon engineering with van der Waals heterostructures, Nature 631, 771 (2024) | abstract | confirmed |
| C-008 | X. Chen and Z. Z. Lin, Efficient Nitrogen Reduction on Weyl Antiferromagnet Mn3Sn, ChemPhysChem 25, e202300451 (2024) | abstract | confirmed |
| C-009 | I. A. Mogunov et al., Large non-thermal contribution to picosecond strain pulse generation using the photo-induced phase transition in VO2, Nat. Commun. 11, 1690 (2020) | abstract | confirmed |
| C-010 | C. Thomsen, H. T. Grahn, H. J. Maris, J. Tauc, Surface generation and detection of phonons by picosecond light pulses, Phys. Rev. B 34, 4129 (1986) | abstract | confirmed |

## Appendix C: Limits of this review

No author data or code were available. Refs. 53, 57, 23, 46, 63, 48 and 38 were read as abstracts only; refs. 62, 58 and 49 as preprints. The re-calculation omits the Ta, W, Ru and MgO cap layers and the KdV propagation, and uses an idealized N-wave; its sign and shape conclusions, not its amplitudes, carry weight. The experimental sign calibration cannot be checked from the paper.
