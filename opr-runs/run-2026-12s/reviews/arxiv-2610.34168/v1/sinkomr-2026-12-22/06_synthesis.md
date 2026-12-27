# Review of "Field misalignment effect on the in-plane magnetoresistance in the high-temperature superconductor FeSe/SrTiO3"

| | |
|---|---|
| Paper | arXiv:2610.34168 v1 (listing gives Phys. Rev. B 114, 225413) |
| Notices on the paper | none found (arXiv listing and Crossref record; publisher page not opened) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper asks whether twofold patterns in the in-plane magnetoresistance of FeSe/SrTiO3 at 14 T come from the film or from a small tilt between field and sample. Its central experimental point holds: remounting one film changes one dip per turn into two while its zero-field transition is unchanged, and the geometric formula for the tilt angle is correct. The quantitative model is much less secure. The polar curves R(theta) shown in Fig. S4(a), said to supply the model, do not give the amplitudes or levels of the in-plane data they are fitted to (D-06). Only one mounting of one film is fitted, no single-dip data are fitted, and near the transition onset a twofold part that the geometry does not produce is large.

**In plain language.** Turning a magnet around a very thin superconductor can give patterns that look like a property of the material but come from the sample sitting slightly crooked. The paper shows this convincingly by remounting a film. Its calculation meant to reproduce the patterns in numbers does not match the input data it shows. It should be read as a good qualitative warning, not yet as a tested correction method.

## 2. What the paper establishes

- Remounting changes the line shape at 25 K from one to two minima (B-03) with unchanged zero-field R(T) for that film (A-05, in that part), so the low-temperature dips depend on mounting (C-01, C-02, C-04).
- The observed shapes are as described: twofold at high temperature, single or double dips on cooling, and unequal dips below onset in three films (B-01, B-02, B-04, B-05).
- The formula for theta(phi) and its consequences are correct: two equal dips when the sample tilt exceeds the field tilt, and unequal dips need something beyond the tilt (D-01, D-02, D-03, D-04).
- A one-per-turn signal at 15-17 K in a Corbino film is consistent with a tilted geometry (C-05).
- The premises and cited history hold (A-01 to A-04, E-05).
- Sound practice shown: a rotated remount, several films and a second contact geometry.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The fit is not tied to the measured R(theta) curves (D-06, D-07, E-01)

With the quoted angles the tilt runs from 0 to 0.86 deg, so the R(theta) curves of Fig. S4(a) fix how much the tilt can change R. Read at 600 dpi they allow 0.59 ohm at 10 K (observed swing 0.24), 8 ohm at 20 K (observed 14) and 0.11 ohm at 25 K (about 0.31 needed). No one tilt range works: matching the swings needs a largest angle of about 0.43 deg at 10 K and 1.5 deg at 20 K. At 20 K the smallest value on the R(theta) curve (98 ohm) exceeds the largest on the R(phi) curve (70 ohm). A constant offset could absorb the levels, not the temperature-dependent amplitude ratio. A different cooldown, aged state, rescaling or temperature shift might explain this, but the paper states none. The fitted lines overlay the data (D-07), but that does not test the model when its input is unknown, and the statement that the data are well captured (E-01) holds only qualitatively. Resolution: both curve families from one mounting and cooldown, the input arrays and script, and a parameter table.

#### I-2: Quantitative reproduction and disentangling are not demonstrated (E-02, E-03)

All fitted data are two-dip curves of sample 4. No single-dip data set is fitted and no angles are given for samples 1-3, so "quantitatively reproduces the observed single-dip and double-dip" line shapes is shown only for the double dip. The single-dip case is a schematic simulation (Fig. 3d-f). The angles have no independent check. Li et al. [C-001] had already used a rotated remount and a misalignment-angle fit on FeSe/SrTiO3; the added elements here are a field tilt and the use of R(theta). Resolution: fit sample 3 before and after remounting with one field tilt, and compare with two-axis mapping [C-008].

#### I-3: "Mainly misalignment" does not extend to the features near onset (C-03)

The conclusion covers the unequal dips below onset as well as the low-temperature ones. For sample 4 the curve at 30 K is almost purely twofold, and at 25 K a twofold term of 0.18 ohm peak to peak is needed within a 0.5 ohm swing (the one-per-turn part, about 0.3 ohm, is still the larger there); sample 2 near 25 K is mostly twofold. The paper itself says misalignment alone cannot explain the asymmetry. Current-direction (vortex-motion) effects were not tested; in CsV3Sb5 such a test showed a twofold upper-critical-field axis that follows the current (abstract read) [C-009]. The narrower statement supported is that the low-temperature dips are dominated by misalignment.

## 4. Minor and cosmetic points

- Sample 4 after remounting has far higher resistance than before (30 K: 265.5 against 199 ohm; 20 K: 170 against 56-70 ohm), so "remounting does not change the superconducting properties" is shown for sample 3 only (A-05).
- The twofold term is called intrinsic without a test of that; the paper does say its mechanism is not understood (D-05).
- The fitted angles carry no uncertainty; their ratio and ordering are supported by the dip positions, the absolute values are not (D-08).
- No amplitudes are reported for the twofold term at low temperature (D-09).
- The angle formula is general, but the resistance model is not shown for Corbino data (E-04).
- The factor of 30 in measurement time has no source or data (E-06).
- Fig. 1(b) labels a 1 UC film while Fig. S2 gives sample 1 as 3 UC; phi is defined from the crystal axis but in Fig. 2(e) refers to the rotator (methods, Topics 1 and 2).
- Data are available only on request (methods, Topic 4).

## 6. References

[13] supports its use and anticipates the remount diagnostic. [23] and [31] support the first-unit-cell statement, [11], [12], [15] the account of earlier handling of misalignment, and [14] the two-axis procedure. [24] supports the anisotropy only qualitatively. Passages relevant to each use were read in the arXiv versions, not the journal versions. The other references were checked for their records only.

## 7. Methods

The rotated remount and the Corbino device are good controls. Gaps: no current-direction test, temperature stability, excitation current or repeat sweeps stated; no parameter table; R(theta) and R(phi) not shown to come from the same state (Topic 3); data on request only.

## 8. What would settle the open questions

1. Plot R(theta(phi)) computed directly from Fig. S4(a) over the sample 4 data, or release the arrays and script (smallest step for I-1).
2. Fit both mountings of sample 3, including the single-dip curve, with R(theta) from the same cooldown (I-2).
3. Null the tilt on a two-axis stage and compare the remaining twofold part and the fitted angles (I-2, I-3).
4. Rotate the current by 90 deg near onset (I-3).
5. Show zero-field R(T) for sample 4 before and after remounting.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: remount turns a single dip into a double dip | established |
| C-01: low-temperature dips come from mounting | established |
| C-02: extreme sensitivity to misalignment | established |
| C-03: features mainly from misalignment | established in part |
| E-01: anisotropy well captured by the model | established in part |
| E-02: model quantitatively reproduces single and double dips | established in part |
| E-03: framework to quantify and disentangle misalignment | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample 1 transition temperatures | 1 | Supported | none | Medium |
| A-02 | Superconductivity in first unit cell | 1 | Supported | none | Medium |
| A-03 | Anisotropy gives misalignment sensitivity | 1 | Supported | none | High |
| A-04 | Earlier attribution to misalignment | 1 | Supported | none | High |
| A-05 | Remount leaves superconductivity unchanged | 1 | Partially Supported | Minor | High |
| B-01 | Twofold form at high temperature | 1 | Supported | none | High |
| B-02 | Double dip vs single dip at low T | 1 | Supported | none | High |
| B-03 | Remount turns single into double dip | 1 | Supported | none | High |
| B-04 | Asymmetric double dip below onset | 1 | Supported | none | Medium |
| B-05 | Evolution on cooling | 1 | Supported | none | High |
| C-01 | Low-T dips come from mounting | 2 | Supported | none | Medium |
| C-02 | Extreme sensitivity to misalignment | 1 | Supported | none | High |
| C-03 | Features mainly from misalignment | 2 | Partially Supported | Major | Medium |
| C-04 | Features near zero resistance from misalignment | 2 | Supported | none | Medium |
| C-05 | Corbino also affected | 2 | Supported | none | Medium |
| D-01 | Formula for theta(phi) | 1 | Supported | none | High |
| D-02 | Two crossings give double dip | 1 | Supported | none | High |
| D-03 | Phase shift from mounting | 1 | Supported | none | Medium |
| D-04 | Asymmetry needs more than misalignment | 1 | Supported | none | High |
| D-05 | Added term is intrinsic | 2 | Partially Supported | Minor | Medium |
| D-06 | R(theta) taken from measured curves | 2 | Contradicted | Major | Medium |
| D-07 | Excellent agreement of simulation | 2 | Partially Supported | Major | Medium |
| D-08 | Fitted tilt angles | 2 | Partially Supported | Minor | Medium |
| D-09 | Twofold amplitude vanishes at low T | 2 | Partially Supported | Minor | Medium |
| E-01 | Data well captured by model | 2 | Partially Supported | Major | Medium |
| E-02 | Single and double dips reproduced quantitatively | 2 | Partially Supported | Major | High |
| E-03 | Framework to disentangle misalignment | 2 | Partially Supported | Major | Medium |
| E-04 | Applies to other geometries | 1 | Partially Supported | Minor | Medium |
| E-05 | Earlier treatments of misalignment | 1 | Supported | none | Medium |
| E-06 | Two-axis takes 30 times longer | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Li et al., Capping layer influence and isotropic in-plane upper critical field of the superconductivity at the FeSe/SrTiO3 interface, Phys. Rev. Materials 5, 034802 (2021) | full_text | confirmed |
| C-002 | W.-H. Zhang et al., Direct Observation of High-Temperature Superconductivity in One-Unit-Cell FeSe Films, Chin. Phys. Lett. 31, 017401 (2014) | full_text | confirmed |
| C-003 | Q.-Y. Wang et al., Interface-Induced High-Temperature Superconductivity in Single Unit-Cell FeSe Films on SrTiO3, Chin. Phys. Lett. 29, 037402 (2012) | full_text | confirmed |
| C-004 | D. Huang and J. E. Hoffman, Monolayer FeSe on SrTiO3, Annu. Rev. Condens. Matter Phys. 8, 311 (2017) | full_text | confirmed |
| C-005 | Y. Xiang et al., Twofold symmetry of c-axis resistivity in topological kagome superconductor CsV3Sb5 with in-plane rotating magnetic field, Nat. Commun. 12, 6727 (2021) | full_text | confirmed |
| C-006 | G. Zhang et al., Spontaneous rotational symmetry breaking in KTaO3 heterointerface superconductors, Nat. Commun. 14, 3046 (2023) | full_text | confirmed |
| C-007 | A. Hamill et al., Two-fold symmetric superconductivity in few-layer NbSe2, Nat. Phys. 17, 949 (2021) | full_text | confirmed |
| C-008 | P. Wan et al., Orbital Fulde-Ferrell-Larkin-Ovchinnikov state in an Ising superconductor, Nature 619, 46 (2023) | full_text | confirmed |
| C-009 | Y.-C. Yao et al., Identification of intrinsic and extrinsic in-plane twofold symmetry in CsV3Sb5 via transport measurements, Phys. Rev. B 112, 144511 (2025) | abstract | confirmed |

## Appendix C: Limits of this review

- Journal version and publisher supplement not opened; arXiv v1 (which contains the supplement) reviewed.
- Values from Fig. S4(a) were read from the rendered figure; no raw data are available.
- Cited works were read in arXiv versions, the passages relevant to their use; C-009 by abstract only; background references by record only.
- No person has checked this review.
