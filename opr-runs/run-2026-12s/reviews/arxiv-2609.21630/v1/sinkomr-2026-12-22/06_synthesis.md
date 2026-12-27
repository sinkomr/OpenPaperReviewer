# Review of "Spatially resolved quantum magnetometry and stray-field reconstruction of permalloy microdisks using boron-vacancy centers in hexagonal boron nitride"

| | |
|---|---|
| Paper | arXiv:2609.21630v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper places an hBN flake with boron-vacancy (VB-) spin defects on a 4 µm permalloy disk and maps the ODMR splitting with and without a 10 mT in-plane field. The central observation holds: with the field on, the splitting rises strongly around the disk rim, with maxima at opposite edges, and the largest value corresponds to about 11 mT. The stronger statements about quantitative reconstruction and model validation are not established as written. The model's amplitude is fitted to the data it is then said to agree with, the field signs come from the model, registration of the zero-field baseline is not shown, the standoff is not given and the supplement was not available.

**In plain language.** A thin crystal containing atom-sized magnetic sensors was laid on a tiny magnetic disk. The sensors clearly pick up a magnetic field at the disk's edges when an external magnet is applied. The size of that field is roughly right, but the paper's checks on its accuracy mostly compare the data with a curve adjusted to fit the same data.

## 2. What the paper establishes

- The transferred flake keeps its optical and spin response (A-01, A-02, A-05).
- The zero-field splitting map is flat to tens of MHz, a useful null (B-02); a vortex zero-field state is consistent with the MFM and with expectation (B-01).
- At 10 mT, edge signals with maxima at opposite sides appear (C-01), consistent with edge magnetic charges in a field-displaced vortex (D-01, D-05). The reviewer's rigid-vortex estimate, about 0.48 T mean magnetization [C-001] [C-006], agrees in size with the quoted 0.51 T.
- The maximum |Bz| at the sensor is about 10-11 mT (C-05): the uncorrected splitting gives 11.2-11.6 mT, the corrected map about 10.4 mT in visible cells. The circle fit (C-08), the unresolved core (B-05) and the small effect of a 0.9 mT bias in the model (D-07) also stand. The limited search found no earlier VB- study of permalloy disks (E-02, low confidence).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Model agreement is not an independent test (D-02, D-04, D-08)

The amplitude b0 is fitted to an angular profile from the same measurement and then compared with the peak field (D-04). The profile stays above 4.3 mT where model C falls to 2.15 mT, and a free floor fits better (RMS 0.97 against 1.67 mT) (D-02). Model C is closest of the three plotted (D-03), but A and B fit worse than a constant (2.2 mT). The forward maps are calculations from the same model (D-08). What stands: a cos(θ − φ) charge density accounts for the two maxima and their positions. Resolution: predict the amplitude from measured geometry and standoff, show 2D residuals and compare with alternatives that include a free offset.

#### I-2: Baseline and bias correction not demonstrated (B-04)

The zero-field and field-on maps have different extents (about 6.5 × 5.3 and 9.0 × 6.7 µm), and no registration is described. The effect on the edge peaks is small (below 0.1 mT for ±8 MHz in E0); it matters in weak-field pixels. The 0.9 mT bias is not established (C-04), and the plots and quoted extrema disagree on how it was applied (C-07). Resolution: co-registered maps, the correction formula and a comparison with a uniform baseline.

#### I-3: "Quantitative magnetometry" outruns the demonstration (E-01)

One disk, one field, no uncertainties, no independent check and no stated standoff. What stands is a map of |Bz| of order 10 mT at the edges at about 200 nm resolution. Earlier quantitative hBN VB- imaging exists [C-002] [C-003].

## 4. Minor and cosmetic points

- C-06: ODMR gives magnitude; Fig. 4b takes its sign from the model, as the paper says, yet the text says the map reveals the dipolar polarity. A bias larger than the stray field would measure it.
- C-07: Fig. 4b reaches only about +9.7 and −9.9 mT in visible cells, against the quoted +11.2 (upper) and −10.2 mT (lower); every plot puts the larger magnitude on the lower edge. The maps look like 0.9 mT subtracted from the magnitude at both edges, the quoted pair like a signed correction (medium confidence; colour readings).
- C-02, C-04: in-plane fields are neglected. They barely affect the peak but can produce mT-level apparent Bz in weak pixels, and the far-field shift used for the 0.9 mT bias is comparable to their effect.
- D-06, A-03: μ0 Meff depends on the standoff. A simple forward model reproduces 11 mT with 0.51 T only near 300 nm; "close proximity" is not quantified.
- A-07: the disk outline with its rim measures about 5.0 µm on the AFM scale bar, against the quoted 4.2 µm.
- B-03: the zero-field map bounds the field at about 1.7 mT; it does not show it to be zero.
- A-04, A-06, C-03, E-03: PL explanation untested; sensitivity and filter depend on missing material; outlook not demonstrated.
- The fitted amplitude is 11.4 mT in the text and 11.5 mT in the caption; Eq. 2 is absent; ref. 24 is listed but not cited.

## 6. References

All 26 listed references match their DOI records; no notices were reported. Ref. [16] supports the axial Zeeman relation but not the E0 form under an in-plane bias. Ref. [25] was read as an abstract only and could not settle the surface-charge use. Refs. [22] and [23] support the fit form. Refs. [10], [11] and [26] and the background references were not read.

## 7. Methods

Sound: a zero-field reference was measured; the fit form is standard; the paper says that signs are model-assigned and that the MFM core is not resolved. Gaps: transverse-field terms, baseline registration, undefined filter, bias calibration, standoff, model comparison without a competitive null, single device, data only on request.

## 8. What would settle the open questions

Smallest set first (there are no Critical findings; 1 and 3 address the Major ones, 2 the field sign):

1. Measure the standoff and predict the edge field with no fitted amplitude.
2. Repeat with an out-of-plane bias above the stray field to measure the sign.
3. Release raw f+ and f− cubes, registration and filter code; fit with the full Hamiltonian.

Then: a field series including reversal, residual maps, and uncertainties on the peak and bias.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: per-pixel referencing and bias correction give a quantitative reconstruction | established in part |
| C-01: stray-field signatures at opposite edges | established |
| C-05: peak field about 11.2 mT | established |
| D-01: field-induced surface charges | established |
| D-02: model reproduces distribution and amplitude | established in part |
| D-08: agreement validates the inversion | established in part |
| E-01: transferred hBN VB- sensors established for quantitative magnetometry | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | VB- creation | 1 | Supported | none | High |
| A-02 | Spin sensing retained | 1 | Supported | none | High |
| A-03 | Sensor proximity | 2 | Unsupported | Minor | Medium |
| A-04 | PL reduction | 1 | Unsupported | Minor | Medium |
| A-05 | Fit procedure | 1 | Supported | none | High |
| A-06 | Field sensitivity | 1 | Cannot Evaluate | Minor | Medium |
| A-07 | Disk diameter | 1 | Partially Supported | Minor | Medium |
| B-01 | Vortex ground state | 1 | Supported | none | Medium |
| B-02 | Zero-field null | 1 | Supported | none | High |
| B-03 | Upper bound at zero field | 1 | Partially Supported | Minor | High |
| B-04 | Pixel-wise zero-field referencing | 2 | Partially Supported | Major | Medium |
| B-05 | Core not resolved | 1 | Supported | none | High |
| C-01 | Edge signatures | 1 | Supported | none | High |
| C-02 | Axial inversion formula | 1 | Partially Supported | Minor | High |
| C-03 | Adaptive filtering | 1 | Cannot Evaluate | Minor | High |
| C-04 | Residual bias field | 2 | Unsupported | Minor | Medium |
| C-05 | Peak field | 2 | Supported | none | Medium |
| C-06 | Signed dipolar map | 2 | Unsupported | Minor | High |
| C-07 | Signed extrema | 1 | Contradicted | Minor | Medium |
| C-08 | Circle fit | 1 | Supported | none | Medium |
| D-01 | Field-induced surface charges | 1 | Supported | none | Medium |
| D-02 | Model reproduces distribution and amplitude | 2 | Partially Supported | Major | High |
| D-03 | Model C preferred | 2 | Supported | none | High |
| D-04 | Independent amplitude agreement | 2 | Partially Supported | Major | High |
| D-05 | Magnetization axis | 1 | Supported | none | High |
| D-06 | Effective magnetization | 2 | Cannot Evaluate | Minor | Medium |
| D-07 | Bias-field forward calculation | 1 | Supported | none | High |
| D-08 | Validation of the inversion | 2 | Partially Supported | Major | High |
| E-01 | Platform for quantitative magnetometry | 2 | Partially Supported | Major | Medium |
| E-02 | Novelty for permalloy | 2 | Supported | none | Low |
| E-03 | Wider applicability | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Guslienko, Novosad, Otani, Shima, Fukamichi, Magnetization reversal due to vortex nucleation, displacement, and annihilation in submicron ferromagnetic dot arrays, Phys. Rev. B 65, 024414 (2001) | abstract | confirmed |
| C-002 | Healey et al., Quantum microscopy with van der Waals heterostructures, Nat. Phys. 19, 87 (2023) | full_text | confirmed |
| C-003 | Kumar et al., Magnetic imaging with spin defects in hexagonal boron nitride, Phys. Rev. Appl. 18, L061002 (2022) | full_text | confirmed |
| C-004 | Gottscholl et al., Room temperature initialisation and readout of intrinsic spin defects in a van der Waals crystal (arXiv version of Nat. Mater. 19, 540, 2020) | full_text | confirmed |
| C-005 | Tetienne et al., Quantitative stray field imaging of a magnetic vortex core | full_text | confirmed |
| C-006 | Lyberatos, Komineas, Papanicolaou, Precessing vortices and antivortices in ferromagnetic elements | full_text | confirmed |
| C-007 | Shinjo et al., Magnetic vortex core observation in circular dots of permalloy, Science 289, 930 (2000) | abstract | confirmed |
| C-008 | Healey et al., Optimisation of electron irradiation for creating spin ensembles in hexagonal boron nitride, Mater. Quantum Technol. 4, 035701 (2024) | full_text | confirmed |
| C-009 | Stern et al., Room-temperature optically detected magnetic resonance of single defects in hexagonal boron nitride, Nat. Commun. 13, 618 (2022) | full_text | confirmed |

## Appendix C: Limits of this review

- The Supporting Information (S1-S10, Fig. S7) was not supplied and is not among arXiv files; claims A-06, C-03 and D-06 cannot be evaluated, and it might answer parts of B-04, C-04, D-02 and D-03.
- Field and splitting values were read from colour maps and plots; uncertainties are stated where used.
- The forward and Hamiltonian calculations use assumed blur, standoff range and E orientation.
- Refs. [1]-[9], [10], [11], [12]-[15], [17]-[21], [26] were checked as records only; [25] as an abstract.
- No raw data or code were available.
