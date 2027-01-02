# Review of "Magnetically tunable symmetry-enforced nodal lines producing huge anomalous Hall conductivity in altermagnetic α-MnTe"

| | |
|---|---|
| Paper | arXiv:2608.02416v2 |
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

The paper calculates loops of band crossings (nodal lines) in the valence bands of the altermagnet α-MnTe, says they cause its large anomalous Hall conductivity (AHC), and reports a signature of them in dichroic photoemission (ARPES). The crossings at kz = π/c in the model and the sensitivity of the calculated AHC to spin canting can be taken as results of that model. The two central conclusions do not stand. The loops lie 1.5–1.7 eV below the top of the valence band, where couplings between two occupied bands cancel in the Hall response at the Fermi level, and the measured AHC is small, not huge. In the ARPES figure the dotted nodal-line outline is drawn at about half the calculated momentum and encloses no signal above the noise.

**In plain language.** The paper proposes that special crossing points of electron energy levels explain an electrical effect in a magnetic material, and that light-based measurements see those crossings. The crossings in the calculation sit too deep in energy to produce the effect, and the effect measured in experiments is far smaller than the calculated one. The measurement does not show the predicted shapes.

## 2. What the paper establishes

- Within the calculation, the two highest valence bands at kz = π/c have hat-like dispersions that cross along six loops, inequivalent in pairs of two and four (A-03; A-04 for NL1). The mirror perpendicular to c can protect such crossings (A-01 in part).
- A staggered out-of-plane canting breaks that mirror and should gap the loops (B-04).
- Within the model, |σxy| at 0.1 eV below the band top falls sharply as the canting grows from 0 to 0.1° (C-06), and its part even in the magnetization dominates below about 0.001° (C-07 in part). The accuracy of these numbers cannot be judged (C-01).
- ARPES difference maps near the A plane show energy-dependent structure, with an inner sign reversal at −2.0 eV (D-01 in part). The geometry is shown, and the paper states that the samples are multidomain and that resolution limits the assignment.

## 3. Main problems

### 3.1 Critical

#### I-1: The loops cannot be the source of the Hall effect at the Fermi level (C-03, E-02, E-01, C-05)

The intrinsic Hall conductivity weights each pair of bands by the difference of their occupations ([Nagaosa et al.](https://arxiv.org/abs/0904.4154), Eq. 1.2). At the loops (−1.50 to −1.72 eV, Fig. 2b) both crossing bands are filled when the Fermi level is at −0.1 eV (Fig. 4b) or at the about 20 meV below the band top inferred for [measured films](https://arxiv.org/abs/2112.06805). Their mutual contribution therefore cancels. No k-resolved Berry curvature is shown, and no kz- or energy-resolved decomposition supports "the largest contribution to the AHC is provided by NL1".

The size also disagrees. Fig. 4b gives about −1680 Ω⁻¹cm⁻¹ at θ = 0. The measured films show at most about 0.10 S/cm saturated and 0.026 S/cm spontaneous, and the same work finds a calculation with the Fermi level near the band edge reproduces that scale. The calculation here is more than 10⁴ times larger at −0.1 eV, and still about 10³ times larger at −0.02 eV (about −150 Ω⁻¹cm⁻¹, Fig. 3). The conclusion that the paper "establishes" this mechanism, and the statement that the line "strongly affects the transport", inherit the problem. What would resolve it: Berry curvature resolved in band and k at the experimental Fermi level, converged, set beside the measured value.

#### I-2: The ARPES data do not show the nodal line (D-02, D-03, D-01)

![Fig. 5d with the momenta of the calculated loops of Fig. 2b marked](figures/fig5d_vs_fig2_positions.png)

*What to look at: the grey dotted triangles are the paper's overlay; the green circles, added here, mark the loop positions read from its Fig. 2b. The overlay is at about half the radius and off-centre in ky, and the colour inside it is near white. From Fig. 5d of Benny et al., arXiv:2608.02416v2; cropped, circles added.*

In Fig. 2b the loops sit at a radius of about 0.33 Å⁻¹; the dotted triangles of Fig. 5d sit at about 0.16–0.17 Å⁻¹ and are centred at ky ≈ +0.035 Å⁻¹. The mean map value inside each triangle (−0.03 to +0.04, on a red-minus-blue scale of the image) is within the pixel noise of about 0.03–0.05. The maps are antisymmetric under kx → −kx to rendering precision, so opposite colours on left and right are built in; the [method paper followed](https://arxiv.org/abs/2402.10031) defines dichroism as I(kx) − I(−kx). The broader "abrupt modulations" moving toward A are not demonstrated either: there is energy-dependent structure, chiefly at −2.0 eV, but no concentric motion can be followed. The abstract's "signature" and the conclusion's "was observed experimentally" therefore do not stand. What would resolve it: raw maps with noise estimates, the calculated loops at their own momenta, a photon-energy series and photoemission calculations.

### 3.2 Major

#### I-3: The lines are not symmetry-enforced (A-01)

The protecting symmetry is also misidentified (A-02, minor). In P63/mmc the mirror perpendicular to c is {Mz|0,0,c/2}, a mirror at z = c/4 and not a glide; there is no second, translation-free Mz. A [symmetry analysis of MnTe](https://arxiv.org/abs/2503.07951) lists only {m0001|1/2}. The same operation leaves both kz = 0 and kz = π/c invariant. The paper's own angle dependence (NL2 absent when collinear; NL1 gone by about 20° although the mirror survives uniform canting) shows the lines are protected accidental crossings, not symmetry-enforced ones. Only kz = π/c is plotted.

#### I-4: The canting dependence is inconsistent with its explanation (B-05, C-09, C-07)

The part of σxy even in the magnetization falls from about −1440 to about 0 between 0.001° and 0.01° (Fig. 4b). NL1 survives to 10–20° (Figs. 2c, 4b), so its disappearance cannot be the cause. The nodal lines are not strongly modified by small canting, although the calculated AHC is. "Altermagnetic part dominates at small angles" holds only up to about 0.001° (a range p. 4 gives but the abstract drops); at the 0.01° of [one cited calculation](https://arxiv.org/abs/2505.08675) that part is already zero.

#### I-5: The calculated peaks described in the text are not in the figures (C-02, C-01)

The text places the NL1 peak at 1.6 eV and another at 0.9 eV below the band top. Fig. 3 ends at −0.54 eV and its main peak is near −0.21 eV. Figs. 3 and 4b differ at θ = 0 (about −1470 against −1680 at −0.1 eV). No mesh, broadening or convergence information is given.

#### I-6: "Huge" AHC up to room temperature (C-04)

An anomalous Hall signal below the Néel temperature is established; the [first report](https://arxiv.org/abs/2112.06805) gives σxy of order 0.01–0.1 S/cm, near zero at 300 K.

#### I-7: The energy correspondence between calculation and data is not given (D-06)

The calculated loops are at −1.5 to −1.72 eV and the overlay is on the −2.25 eV cut, an offset of 0.5–0.75 eV. The shift and the calibration are only in the missing supplement.

## 4. Minor and cosmetic points

- The protecting operation is one mirror, {Mz|0,0,c/2}, not a mirror plus a glide; with that corrected the protection stands (A-02).
- NL2 is never plotted, so its C2 symmetry is not shown (A-04).
- The type-II and type-III assignment has no velocities or band cuts (A-05).
- The U-dependence is only in the supplement (A-06).
- The canting range has no unit; in degrees it roughly matches the sources (B-01).
- Only the 10° loop map is shown for the two persistence thresholds (B-02); the appearance of NL2 is asserted (B-03).
- The accuracy of the model method cannot be checked (C-08).
- Sixfold symmetry of the features and the hidden-orbital explanation are asserted (D-04, D-05).
- The "experimental value of the Fermi level" of 0.1 eV attributed to ref. [49] is not in the preprint version of that work; the published version was not opened.

## 6. References

[42] supports an anomalous Hall effect but not a huge one. [49]: could not access the cited statement (preprint lacks it). [50] gives a calculated canting of 0.01°, not a measured one. [82] supports the dichroic method only with evidence this paper lacks. [30] lists one mirror perpendicular to c, not two elements. [2] supports Eq. (1).

## 7. Methods

The main text gives no DFT settings or k-meshes, no convergence tests, and the supplement is not posted. The ARPES processing definition, raw maps, colour scale, resolution, temperature and sample count are absent. The decomposition into even and odd parts is standard. See `05_methods.md`.

## 8. What would settle the open questions

The smallest set for the Critical findings is items 1 and 2.

1. k- and band-resolved Berry curvature and σxy at the measured hole density, converged, compared with transport.
2. Raw and processed ARPES maps with noise estimates, the calculated loops overlaid at their own momenta, and a stated energy shift.
3. A photon-energy (kz) series and one-step photoemission calculations.
4. Mirror eigenvalues at kz = 0 and π/c, with plots of NL2.
5. A fine θ grid from 0.001° to 0.1°.
6. Posting of the supplement, code and data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: two symmetry-enforced sets of nodal lines | established in part |
| A-03: hat-like bands with crossings | established |
| B-05: small canting strongly modifies lines and AHC | established in part |
| C-03: nodal lines give rise to the observed AHC | contradicted |
| C-04: huge AHC up to room temperature | established in part |
| C-07: altermagnetic part dominates at small canting | established in part |
| D-01: abrupt modulations moving toward A | established in part |
| D-02: six triangles match NL1 | contradicted |
| D-03: experimental signature of the nodal line | not established |
| E-02: mechanism and control knob established | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | two symmetry-enforced sets of nodal lines | 2 | Partially Supported | Major | High |
| A-02 | mirror and glide as distinct protecting symmetries | 1 | Contradicted | Minor | High |
| A-03 | Mexican-hat dispersions and crossing | 2 | Supported | none | Medium |
| A-04 | approximate C6, exact C2 | 1 | Partially Supported | Minor | High |
| A-05 | type-II and type-III lines | 2 | Unsupported | Minor | High |
| A-06 | robustness against U | 1 | Cannot Evaluate | Minor | High |
| B-01 | experimental canting range | 1 | Partially Supported | Minor | Medium |
| B-02 | persistence of NL1 with canting | 2 | Partially Supported | Minor | Medium |
| B-03 | NL2 appears only when canted | 2 | Unsupported | Minor | High |
| B-04 | single-sublattice canting removes NL1 | 1 | Supported | none | Medium |
| B-05 | small canting modifies nodal lines and AHC | 2 | Partially Supported | Major | High |
| C-01 | calculated σxy(E, θ) | 3 | Cannot Evaluate | Major | Medium |
| C-02 | which peak is NL1 | 2 | Unsupported | Major | High |
| C-03 | nodal lines cause the observed AHC | 3 | Contradicted | Critical | High |
| C-04 | huge AHC up to room temperature | 3 | Partially Supported | Major | High |
| C-05 | NL1 dominates, kz = 0 negligible | 2 | Unsupported | Major | High |
| C-06 | AHC falls with increasing magnetization | 2 | Supported | none | Medium |
| C-09 | the fall is caused by NL1 disappearing | 2 | Contradicted | Major | High |
| C-07 | altermagnetic against ferromagnetic part | 2 | Partially Supported | Major | Medium |
| C-08 | numerically stable, DFT-accurate method | 2 | Cannot Evaluate | Minor | High |
| D-01 | modulations that move toward A | 3 | Partially Supported | Major | Medium |
| D-02 | six triangles match NL1 | 3 | Contradicted | Critical | High |
| D-03 | experimental signature of the nodal line | 3 | Unsupported | Critical | High |
| D-04 | domains and sixfold symmetry | 1 | Unsupported | Minor | Medium |
| D-05 | hidden orbital polarization | 2 | Unsupported | Minor | Medium |
| D-06 | agreement after revising EF | 2 | Cannot Evaluate | Major | Medium |
| E-01 | nodal line affects transport | 2 | Contradicted | Major | High |
| E-02 | mechanism established | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gonzalez Betancourt et al. 2023 | full text (arXiv) | confirmed |
| C-002 | Kluczyk et al. 2024 | full text (arXiv preprint) | confirmed |
| C-003 | Chen Ye et al. 2026 | full text (arXiv) | confirmed |
| C-004 | Figgemeier et al. 2025 | full text (arXiv) | confirmed |
| C-005 | Takahashi et al. 2025 | full text (arXiv) | confirmed |
| C-006 | Šmejkal et al. 2020 | full text (arXiv) | confirmed |
| C-007 | Nagaosa et al. 2010 | full text (arXiv) | confirmed |
| C-008 | W. Chen et al. 2026 | full text (arXiv) | confirmed |
| C-009 | Ren et al. 2026 | full text (arXiv) | confirmed |

## Appendix C: Limits of this review

- The Supplementary Materials were not available (none on arXiv; no published version found), so the model, the LD definition, the EF calibration and the U dependence were not checked. The code [74] has no URL.
- Sources were read as arXiv versions; published versions were not opened. Only the passages relevant to each verdict were read in several of them.
- Map values were measured from the colour images in the PDF (no colour bar), so they are relative.
- The comparison with experiment reads the calculated value from the figures; no calculation at the measured hole density is shown.
- The occupied-band argument concerns the coupling between the two crossing bands; it does not say what does produce the calculated values near the band top, which this review cannot determine.
- Ref. [73] and refs. [90], [91] were not opened.
- Benchmark sources of the core checklist cards were not opened and no finding rests on them.
