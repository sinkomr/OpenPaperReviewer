# Review of "Terahertz anomalous Hall effect in magnetic Weyl semimetal Co3Sn2S2"

| | |
|---|---|
| Paper | arXiv:2608.27195v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports THz longitudinal conductivity and zero-field polarization rotation of Co3Sn2S2 (a 50 nm film) at 5–100 K, and compares them with a two-band Weyl model of three node pairs. The model's equations are largely correct, and its plotted curves can be reproduced. The main problem is that the reproduction needs an unstated degeneracy factor g = 2. The nodes are spin-polarized, so g should be 1. The model's dc Hall conductivity is then about 500 Ω−1cm−1, not the plotted 1000, and its agreement with the data weakens. The claim of "stringent constraints" on material parameters is not supported: there is no fit and no uncertainty, and the fitted quantity barely depends on the node separation. The measurements lack a sample description and a magnetization-reversal control.

**In plain language.** The authors shone terahertz light through a thin magnetic metal and saw its polarization rotate. They explain this with a simple model of special points in the material's electronic structure. As far as this review can tell, the model counts those points twice, so with the count corrected it falls well short of the measured effect. The measurements may well be right, but the paper does not give enough to check them.

## 2. What the paper establishes

- A large zero-field polarization rotation (0.14–0.25 rad, 0.25–2 THz) and a metallic, roll-off conductivity were recorded, within the limits in I-3 (E-01, C-01).
- The two-band model's node separation (B-02), the purely interband origin of its Hall response (B-03), the small interband part of σxx (B-04) and the linear-node µ(T) formula, which also holds well for the model's own bands (B-06, B-07), are correct.
- The model curves show a resonance near 2µ and a positive imaginary part above it, as stated (D-02, D-03); the µ and b trends of Fig. 6 reproduce (E-05, E-06).
- The cited node energy and separation are quoted correctly (B-08, B-09), and the background statements hold (F-07 to F-10, A-01).

## 3. Main problems

### 3.1 Critical

#### I-1: No constraint on material parameters is demonstrated (F-04, D-05)

No parameter has an uncertainty, no fit procedure is given, and Fig. 6 contains no data. In the model, separations of 0.35 to 0.43 Å−1 give the same σxx as 0.40 Å−1 to within 2% once µ is moved by a few meV (own calculation). σxx therefore cannot select "∼0.4 Å−1". θF does change with the separation, but can fix it only once g and the substrate index are settled. A joint fit of σxx and θF with g = 1, the right substrate index and stated confidence regions would resolve this.

### 3.2 Major

#### I-2: The node Hall response is doubled (C-03, D-01, F-02, F-03)

The introduction gives σxy = e²|Q|/(πh) for nodes separated by Q. The cited source has nodes at ±k0 and σxy = e²k0/(πh), which is e²Q/(2πh) [C-001]. Integrating the paper's Hamiltonian gives the latter: at most 740 Ω−1cm−1 for three pairs at Q = 0.4 Å−1, and about 500 at µ = 43 meV. Fig. 4 shows 1000. Figs. 3(b), 4, 5(b) and 6 are all reproduced with g = 2, which Eq. 5 leaves unspecified. The compound is half-metallic [C-003] and the three pairs already count all six nodes. With g = 1 and the paper's other values, the model gives σxx about half the measured value and θF of 112–160 mrad (ns = 1.6) or 95–132 mrad (ns = 3.07) against about 150–230 measured. Raising µ to about 49 meV restores σxx but lowers θF to about 50–66 mrad (5 K, ns = 1.6). Node separation then gives the right order of magnitude but not the explanation claimed. Measured σxy values are about 1100–1300 Ω−1cm−1, part of which earlier work assigns to nodal-ring bands [C-002]. Resolve by stating g and redoing the figures.

#### I-3: The measurements are not yet isolated or documented (A-02, A-03, C-01, E-01, F-01)

No sample growth or characterization, substrate thickness, uncertainty or repeat is given. The rotation was measured after cooling in one field direction only; the earlier study antisymmetrized ±field data [C-002]. Its 42 nm film gave about 80–90 mrad at 20 K, against about 150–180 mrad here, and a far stronger temperature dependence. The films may differ, but the paper does not discuss it. The caption's ns = 1.6 is not sapphire's THz index, 3.07 [C-005]. If it was also used to extract σxx, every measured value is low by a factor of 1.57. Resolve with a sample section, both field directions, an above-Tc null and the Tinkham inputs.

#### I-4: The comparison with earlier optical Hall data does not hold (D-04, F-05)

At 86, 100 and 150 meV the model gives Re σxy of about 1900, 830 and −310 Ω−1cm−1. The cited experiment shows about 450, 370 and 100 (±100, read from its Fig. 3c), with the sign change near 0.2 eV [C-002]. It has no data between 8 and 80 meV. The qualitative pattern (positive then negative real part) is shared.

## 4. Minor and cosmetic points

- B-01: the introduction's e²|Q|/(πh) is twice the value in its cited source for node separation Q [C-001].
- C-02: the qualitative σxx agreement uses hand-set parameters and an unstated g.
- C-05: the 100 K drop in model σxx needs both µ(T) and the scattering rate; at fixed µ it rises.
- A-04: the FFT origin of the ripples is not demonstrated.
- C-04: Figs. 3(b), 5(b) use µ(T) although a fixed 43 meV is stated.
- C-06: the model's σxx scales roughly as µ^3.6 near 30–43 meV, not µ².
- E-02: Re θF ≈ Re σxy/Re σ̃xx overstates θF by about 45% at 2 THz.
- E-03, E-04: the temperature explanation holds for the model more than for the data.
- E-07: Fig. 6 shows no data, so it cannot show what the data require.
- B-05: Eq. A18 lacks a factor −πe²/ħ² (cosmetic).
- Fig. 6's frequency is not stated (about 1.2–1.3 THz reproduces it, with intraband σxx only).

## 5. Concerns raised at intake

None (standard review; the run was automated).

## 6. References

Four were read. Ref. 3 supports the proportionality but not the prefactor as written. Ref. 14 supports the node energy and half-metallicity; it does not report 43 meV. Ref. 21 supports 0.3 Å−1 (its correction concerns an affiliation). Ref. 22 does not support the statement that all Fig. 4 features agree with experiment.

## 7. Methods

The algebra is mostly sound and the model is described well enough to reproduce, apart from g and the Fig. 6 frequency. Gaps: single-sign field cooling, no null, no sample description, unstated Tinkham inputs, no uncertainties, no fit procedure, no data availability statement.

## 8. What would settle the open questions

1. State g; redo Figs. 3–6 with g = 1. (Smallest set for the Critical finding: 1 and 2.)
2. Fit σxx and θF together, with confidence regions for µ and b.
3. Measure with both cooling-field signs and above Tc.
4. Report film characterization (dc σxx, σxy, Tc, M) and the substrate index and thickness used.
5. Overlay the model on the Ref. 22 σxy(ω) data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: measured σxx spectra | established in part |
| E-01: measured Faraday rotation spectra | established in part |
| F-01: systematic study of the intrinsic response | established in part |
| F-02: node separation explains the observations | established in part |
| F-03: model reproduces σxx and θF behaviour | established in part |
| F-04: stringent constraints on parameters | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Field history | 1 | Supported | none | Medium |
| A-02 | Substrate index | 2 | Contradicted | Major | Medium |
| A-03 | Extraction of the Faraday angle | 2 | Partially Supported | Major | Medium |
| A-04 | Origin of the ripples | 1 | Unsupported | Minor | Low |
| B-01 | Node-separation formula | 1 | Contradicted | Minor | High |
| B-02 | Node separation of the chosen parameters | 1 | Supported | none | High |
| B-03 | Hall response is interband | 1 | Supported | none | High |
| B-04 | Interband part of σxx | 1 | Supported | none | High |
| B-05 | Azimuthal integrals | 1 | Partially Supported | Cosmetic | High |
| B-06 | µ(T) formula | 1 | Supported | none | High |
| B-07 | Use of the linear-node µ(T) | 1 | Supported | none | High |
| B-08 | Node energy from ab initio work | 1 | Supported | none | High |
| B-09 | Separation from earlier work | 1 | Supported | none | High |
| C-01 | Measured longitudinal conductivity | 2 | Partially Supported | Major | Medium |
| C-02 | Agreement of model and data in σxx | 2 | Partially Supported | Minor | High |
| C-03 | Pair counting | 2 | Partially Supported | Major | High |
| C-04 | Choice of chemical potential | 1 | Partially Supported | Minor | Medium |
| C-05 | What drives the temperature dependence | 2 | Partially Supported | Minor | High |
| C-06 | Scaling with chemical potential | 1 | Contradicted | Minor | High |
| D-01 | dc Hall conductivity of the model | 2 | Contradicted | Major | High |
| D-02 | Resonance near 2µ in the model | 1 | Supported | none | High |
| D-03 | Imaginary part above 2µ | 1 | Supported | none | High |
| D-04 | Agreement with measured optical Hall spectra | 2 | Contradicted | Major | High |
| D-05 | Best-fit node separation | 2 | Unsupported | Major | High |
| E-01 | Measured Faraday rotation | 2 | Partially Supported | Major | Medium |
| E-02 | Simplified expression | 1 | Partially Supported | Minor | High |
| E-03 | Temperature trend of θF | 2 | Partially Supported | Minor | High |
| E-04 | Origin of the non-uniform temperature dependence | 2 | Partially Supported | Minor | Medium |
| E-05 | Dependence on µ | 1 | Supported | none | High |
| E-06 | Dependence on b | 1 | Supported | none | High |
| E-07 | Both dependences needed | 2 | Unsupported | Minor | Medium |
| F-01 | Systematic study | 2 | Partially Supported | Major | Medium |
| F-02 | Explanation by node separation | 2 | Partially Supported | Major | High |
| F-03 | Model reproduces the data | 2 | Partially Supported | Major | High |
| F-04 | Stringent constraints | 2 | Unsupported | Critical | High |
| F-05 | Sign reversal and decrease above 2µ | 2 | Partially Supported | Major | High |
| F-06 | Temperature-dependent µ used | 1 | Supported | none | High |
| F-07 | Gap in low-energy experiments | 1 | Supported | none | Medium |
| F-08 | At least two nodes | 1 | Supported | none | High |
| F-09 | AHE proportional to separation | 1 | Supported | none | High |
| F-10 | Giant AHE observed | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Burkov and Balents, PRL 107, 127205 (2011); read as arXiv:1105.5138v2 | full_text | confirmed |
| C-002 | Okamura et al., Nat. Commun. 11, 4619 (2020) | full_text | confirmed |
| C-003 | E. Liu et al., Nat. Phys. 14, 1125 (2018); read as arXiv:1712.06722v3 | full_text | confirmed |
| C-004 | Q. Wang et al., Nat. Commun. 9, 3681 (2018) | full_text | confirmed |
| C-005 | Kühne et al., arXiv:1712.05283v1 | full_text | confirmed |

## Appendix C: Limits of this review

- Phase 7 was done in a separate context; its check recomputed the model by direct diagonalization.
- Supplementary information of Ref. 22 was not opened; Refs. 3 and 14 were read as preprints.
- Checklist items P-11 and P-12 have no verified benchmark and are judgement; the core-card benchmarks were not opened.
- Values read from plots carry the stated reading uncertainties. No raw data or author code was available.
- The g = 2 finding is inferred from reproducing the plots; the paper does not state g.
- No systematic search for other THz studies of Co3Sn2S2 was made.
