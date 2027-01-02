# Review of "Atomic-scale Josephson interference imaging for probing pairing symmetry in unconventional superconductors"

| | |
|---|---|
| Paper | arXiv:2612.19963v1 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper maps Josephson tunnelling with a superconducting Pb-coated tip inside the unit cell of Bi2Sr2CaCu2O8+δ (Bi2212), Li0.84Fe0.16OHFeSe and bulk FeSe. The observed patterns are well shown: zeros of the signal on the lines where a sign-changing d-type state requires them in the first two, and a finite, modulated signal in FeSe. The headline conclusions stand as worded. The main caveats concern FeSe: the analysis does not mention that it is orthorhombic (nematic) at the measurement temperature, although its own data disfavour a d-dominated response, and the calculation reproduces only the ordering of the site contrast, not its size. Some statements about site symmetry are wrong without affecting the conclusions. No finding is Critical or Major.

**In plain language.** A very sharp superconducting needle measures how easily paired electrons hop into a material, point by point between atoms. In two materials the hopping vanishes along particular lines, which is a fingerprint of a pairing wave that changes sign. In the third it does not vanish, which fits a different kind of pairing but does not pin it down, as the paper says.

## 2. What the paper establishes

- The Pb-tip setup gives Josephson signals on Pb with the expected form and size (A-02, A-03) and no lattice-periodic contrast there (A-05); it resolves contrast within a unit cell (A-01).
- Bi2212: signal at O sites, none detectable at Cu sites or along the plaquette diagonals, with unchanged gap (B-01, B-02), matching the published prediction (B-05). This supports predominantly d(x²−y²) pairing (F-02).
- Li0.84Fe0.16OHFeSe: maxima at Fe–Fe bond midpoints and no detectable signal on atoms or along two sets of lines, seen consistently in a map, site spectra and line cuts (C-01, C-02). This supports a fully gapped state that is odd under the crystal mirrors (F-04).
- Bulk FeSe: finite signal everywhere, largest at the upper Se (D-01 to D-03).
- The FeSe data exclude the pure B1g and B2g states considered and are consistent with A1g (F-05); the maximum on the upper Se also disfavours a response dominated by a d-like admixture.
- The nodal criterion from symmetry is correct (E-01, E-03), and the calculated nodal geometries follow from it (E-04, E-05). The link between zeros and pairing symmetry, and the usefulness of the method for constraining states, are supported where mirrors protect zeros (F-01, F-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None.

## 4. Minor and cosmetic points

- F-05 (a caveat; the claim stands): bulk FeSe is orthorhombic at 0.4 K, so its order parameter mixes s and d harmonics [C-002], and nematic order couples them linearly [C-003]. In the paper's one-Fe convention the d partner is the state it calls B1g, so "A1g" is not an exact label. A d-like part of I_c would vanish on Fe and Se sites and peak at Fe–Fe bond midpoints; the measured maximum is on the upper Se and the two midpoint orientations read alike (about 200 and 180 fA, approximate colour-scale reading of Fig. 4b). The paper should say this and bound the admixture.
- E-06: Fig. 5(j) has a colour range of 0.98–1, so the calculated |I_c| changes by 2 % across the cell. The measured I_max, which scales as I_c² (Eq. 2), is 0.42 pA at the upper Se and 0.12 pA at the lower Se (Fig. 4d), a factor 3.5, or about 1.9 in |I_c|. The ordering agrees; the size does not. The paper states that this distribution is sensitive to model details (Sec. V), and its FeSe conclusion does not rest on the size. A large tip height (z/a = 4.0), omitted Se orbitals, nematicity and setpoint effects are possible reasons; none is examined.

![Calculated FeSe critical-current map with a colour scale from 0.98 to 1](figures/fig5j_crop.png)

*Look at the colour-bar limits. From Fig. 5(j) of Wang et al., arXiv:2612.19963v1; cropped.*

- D-01: the Fig. 4(b) map is not fourfold symmetric (dark rows through the lower Se). A nematic distortion along Fe–Fe cannot produce this particular row–column difference, so tip asymmetry or a scan artefact should be checked.
- B-01: the Fig. 2(b) colour scale ends at 206 fA, but Fig. 2(d), under the same stated conditions, shows current maxima up to about 740 fA. One of the two needs correcting or explaining.
- A-04: no junction-resistance normalization is applied. The Bi2212 setpoint (10 mV) lies inside the gap, so relative amplitudes and spot shapes may carry tip-height variation; the zeros are not affected. V_p is assumed constant and not shown.
- E-02: C4 and S4 do not fix any line and the in-plane C2 axes fix none at the tip height; only the vertical mirrors protect nodal lines.
- E-07: a surface Fe–Fe bond midpoint has one mirror, not two, because the Se on either side are at different heights.
- F-03: the constraint on s or d+s admixtures has no number; from Fig. 2(d) this review estimates I_c(Cu)/I_c(O) below about 0.2, a ratio of Josephson amplitudes, not of gaps.
- B-04: the anisotropy ratio 1.35 rests on one O spot, without uncertainty or a tip-asymmetry test.
- B-03, C-04: Figs. S2 and S3 were not available.
- "B1g" for the Fe compounds is in one-Fe coordinates (B2g in crystal axes); saying so would help.
- Atomic-resolution Josephson STM was reported before [C-004]; citing it and earlier Josephson imaging of Bi2212 [C-005] would place the method correctly.
- The Fig. 3 caption says Se sites are labelled magenta in panel (e); the panel uses cyan.

## 6. References

Ref. [18] supports the Bi2212 prediction as cited [C-001]; it used a tip height of about 5 Å. Ref. [4] supports the background on candidate states, and also states the s–d mixing in nematic FeSe that the paper's analysis does not mention [C-002]. The four preprints in the note added exist and report similar results on related materials [C-006]–[C-009]. Ref. [38] supports the phase-diffusion picture [C-010]. Most other references carry no identifier in the paper and were not checked.

## 7. Methods

- **Strengths:** map, point spectra and line cuts agree for each material; gap spectra are shown at the same sites as the Josephson data; a Pb null map is given.
- **Normalization:** no R_N correction; matters for amplitudes in Bi2212 and the Li compound, little for FeSe.
- **Phase diffusion:** shown on Pb, assumed on the compounds.
- **Replication:** numbers of tips, crystals, fields of view, noise floor and uncertainties are not given.
- **Symmetry:** correct criterion; surface point group and FeSe distortion not discussed.
- **Model:** nodal geometry reproduced, FeSe contrast not.
- **Availability:** data on request; no code.

## 8. What would settle the open questions

1. An orthorhombic (s+d) analysis of FeSe, with maps on both nematic domains, giving a bound on the d fraction.
2. Calculated I_c² for FeSe against tip height and orbital basis, compared with Fig. 4 on the same scale.
3. R_N(r) and V_p(r) maps, or setpoints above the gap, for Bi2212 and the Li compound.
4. Release of Figs. S2, S3, grid spectra and code; counts of tips, samples and regions; correction of the Fig. 2 scale.

No finding in this review is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: atomic-scale SJTM with Pb tips | established |
| B-01: Bi2212 O-site maxima, Cu and diagonal zeros | established |
| C-01: Li compound bond-midpoint pattern | established |
| D-01: FeSe finite, modulated response | established |
| F-01: nodal structures tied to pairing symmetry | established |
| F-02: Bi2212 predominantly d(x²−y²) | established |
| F-04: Li compound nodeless d-wave (as "supporting") | established |
| F-05: FeSe incompatible with B1g/B2g, consistent with A1g | established |
| F-06: phase-sensitive approach for constraining states | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | SJTM with stable Pb tips | 1 | Supported | none | Medium |
| A-02 | two coherence-peak pairs on Pb | 1 | Supported | none | High |
| A-03 | IZ fit | 1 | Supported | none | High |
| A-04 | I_max and G0 as relative measures | 1 | Partially Supported | Minor | Medium |
| A-05 | Pb map without lattice modulation | 1 | Supported | none | High |
| B-01 | O-site maxima, suppression at Cu and along diagonals | 2 | Supported | none | Medium |
| B-02 | gap unchanged across sites | 1 | Supported | none | High |
| B-03 | same result under other barriers and regions | 1 | Cannot Evaluate | Minor | High |
| B-04 | anisotropy ratio 1.35 | 2 | Partially Supported | Minor | Medium |
| B-05 | agreement with theory | 1 | Supported | none | High |
| C-01 | bond-midpoint maxima and nodal lines | 2 | Supported | none | High |
| C-02 | two gap features | 1 | Supported | none | High |
| C-03 | elongated features | 1 | Supported | none | Low |
| C-04 | reproduction in other regions and barriers | 1 | Cannot Evaluate | Minor | High |
| D-01 | finite, modulated response | 2 | Supported | none | High |
| D-02 | strongest at Se-up | 2 | Supported | none | High |
| D-03 | same peak energies, varying intensity | 1 | Supported | none | High |
| E-01 | nodal criterion | 1 | Supported | none | High |
| E-02 | which operations protect nodal lines | 1 | Contradicted | Minor | High |
| E-03 | no protected nodes for A1g | 1 | Supported | none | High |
| E-04 | three distinct Bi2212 patterns | 1 | Supported | none | Medium |
| E-05 | nodeless d-wave calculation | 1 | Supported | none | Medium |
| E-06 | calculations consistent with observations | 2 | Partially Supported | Minor | High |
| E-07 | two mirrors at the Fe–Fe midpoint | 1 | Contradicted | Minor | High |
| F-01 | nodal structures connect to pairing symmetry | 2 | Supported | none | Medium |
| F-02 | Bi2212 predominantly d(x²−y²) | 1 | Supported | none | High |
| F-03 | constraint on s or d+s admixtures | 2 | Partially Supported | Minor | Medium |
| F-04 | nodeless d-wave in the Li compound | 3 | Supported | none | Medium |
| F-05 | FeSe incompatible with B1g/B2g, consistent with A1g | 2 | Supported | none | Medium |
| F-06 | phase-sensitive approach for constraining states | 2 | Supported | none | Medium |
| F-07 | four concurrent works | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Choubey and Hirschfeld 2024 | full_text (arXiv) | confirmed |
| C-002 | Kreisel et al. 2020 | full_text (arXiv) | confirmed |
| C-003 | Fernandes and Millis 2013 | full_text (arXiv) | confirmed |
| C-004 | Cho et al. 2019 | full_text (arXiv) | confirmed |
| C-005 | Hamidian et al. 2016 | full_text (arXiv) | confirmed |
| C-006 | Li et al. 2026 preprint | full_text | confirmed |
| C-007 | Wei et al. 2026 preprint | full_text | confirmed |
| C-008 | Yao et al. 2026 preprint | full_text | confirmed |
| C-009 | Liang et al. 2026 preprint | full_text | confirmed |
| C-010 | Naaman et al. 2001 | full_text (arXiv) | confirmed |

## Appendix C: Limits of this review

- The supplementary material (Figs. S1–S3, derivation and model parameters) was not supplied and is not among arXiv files.
- No raw data; values were read from figures (FeSe row averages by colour-bar inversion, so approximate).
- Published versions of C-001 to C-005 and C-010 were not opened; arXiv versions were read, by search and selected passages rather than end to end.
- References [34]–[36] and [52]–[55] were not opened, and most references without identifiers were not record-checked.
- The model calculations were not reproduced.
- The midpoint comparison used against a d-dominated FeSe response is a colour-scale reading of one map, and assumes tetragonal-like Wannier functions.
