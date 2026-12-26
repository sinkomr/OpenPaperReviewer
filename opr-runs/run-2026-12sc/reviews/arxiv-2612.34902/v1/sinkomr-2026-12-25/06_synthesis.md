# Review of "Electronic evidence for intrinsic topological pairing in spin-triplet superconductor K2Cr3As3"

| | |
|---|---|
| Paper | arXiv:2612.34902v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium (all phases) |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports scanning tunneling spectroscopy of cleaved K2Cr3As3, with ARPES and µSR, and argues for Majorana zero modes and intrinsic topological pairing on quasi-one-dimensional electrons. A sharp full tunneling gap, a flux-quantized vortex lattice, an outward movement of the coherence-peak maxima with field and unsplit zero-bias features in some vortex cores are shown. The further steps are not established. The peak movement is what growing lifetime broadening alone would give; the spin contrast appears also away from the vortices; the level-shift analysis rests on one vortex of each kind; and nothing assigns the gap or the pairing to the quasi-1D electrons.

**In plain language.** The measurements on this hard-to-handle crystal show a clean superconducting gap and some promising signals inside magnetic vortices. Those signals do not yet show that the material hosts Majorana states, because simpler explanations have not been ruled out.

## 2. What the paper establishes

- A route to cleaving these needle crystals that gives a flat, striped surface (B-01, in part).
- Quasi-1D Fermi sheets in ARPES, in line with earlier work (B-02).
- A sharp, full gap at 30 mK that is absent at 6.1 K (C-01).
- A vortex lattice with one flux quantum per vortex, distorted from hexagonal (D-01, D-02).
- Coherence-peak maxima that move outward with field (D-03).
- An unsplit zero-bias feature along four directions in an example vortex, absent at zero field (E-02), seen also at higher fields (E-05), in a fraction of vortices that falls with field (E-06).
- Coherence lengths consistent with reported upper critical fields (E-01).

## 3. Main problems

### 3.1 Critical

#### I-1: Spin contrast is not isolated to vortex core states (E-08, E-10)

In Fig. 3i the stripe background and defects are stronger at −1 T as well as the vortices. A conversion of the rendered colours gives a median of about 1.4 nS at +1 T and 2.4 nS at −1 T; this is approximate. The vortices sit at different places in the two maps, no set-point or normalization is stated, and the nonmagnetic-tip control appears as two averages. That control (0.7 %) argues against a change in the sample itself, not against a different magnetic-tip condition at the two polarities. The benchmark study compared the core signal with a null away from it [C-012]. Normalized core and off-core spectra at both polarities on the same pinned vortices would settle it. The two-channel model also does not by itself predict a net polarization (p. 7).

![Zero-energy maps at +1 T and -1 T](figures/fig3i.png)

*What to look at: the horizontal streaks and small spots away from numbered vortices are brighter in the right panel. From Fig. 3i of Yan et al., arXiv:2612.34902; cropped and enlarged.*

#### I-2: Peak movement does not show weak pair breaking (D-05, D-06)

As field rises the peaks broaden and drop and zero-bias conductance reaches about 0.55. With a fixed gap of 0.8 meV, lifetime broadening (a measured tunneling effect [C-016]) of 0.05, 0.2 and 0.3 meV puts the density-of-states maximum at 0.83, 0.95 and 1.05 meV, computed for this review. The maximum position is therefore not a gap measurement. This is not a fit to the data; fits of each spectrum for gap and broadening would settle it.

#### I-3: The Majorana chain of evidence (E-11, E-03, E-07)

An unsplit zero-bias peak also occurs in trivial superconductors [C-014]. The half-integer shift is read from one vortex of each class. Marked positions repeat along each line cut, but higher levels rest on weak shoulders and no picking rule is stated. The paper's model ties the zero mode to vortex position, not field, and hybridization at 17 nm vortex spacing with ξ ≈ 3 nm should be far below resolution. Peak fits over a population of vortices, a stated criterion and controlled spin contrast would settle it.

#### I-4: Nothing places the gap or pairing on the quasi-1D electrons (C-02, G-01, G-02, G-03)

The gap is not momentum resolved and ARPES is above Tc. The 3D sheet carries most of the calculated density of states [C-005]; a later paper states, citing other work, that the quasi-1D sheets seem to contribute little to superconductivity [C-006]; ARPES finds them little renormalized [C-011]. The conclusions of intrinsic topological pairing and Kitaev chains inherit this and I-1 to I-3. A band-resolved gap measurement or zero modes at chain ends would settle it.

### 3.2 Major

#### I-5: The nodeless state and the p_z model (C-04, F-03)

The paper's µSR curve has no model fit, so it does not select a full gap. An earlier µSR study of polycrystals preferred a line-node fit [C-002], and penetration-depth work reports line nodes [C-003, C-004]. The p_z state the paper invokes has line nodes on the 3D sheet [C-008], which the comparison with the data does not address beyond the quasi-1D sheets.

#### I-6: The 3.8 meV Fermi energy (E-04)

The quasi-1D sheets have Fermi velocities of 1.3 to 2.8 eV Å and wavevectors of 0.23 to 0.37 Å⁻¹ [C-011], an energy scale of hundreds of meV. The value taken from the level spacing cannot belong to them without further argument, and the bump, the 44 K anomaly and the "10±23 meV" band edge do not test it.

#### I-7: Quasi-1D fingerprint in the core spectra (F-07)

Comparing weak side features with a schematic calculation does not verify dimensionality.

#### I-8: Theory not available (B-03, F-04)

The correlation calculation and the vortex model are only in the missing supplement; these are Cannot Evaluate, not judged wrong.

## 4. Minor and cosmetic points

- The works cited for triplet pairing include one concluding the opposite from upper critical fields [C-001] and others reporting nodes; the Knight-shift result the paper relies on [C-005] supports triplet pairing, but the dissent should be stated (A-01).
- Weak singlet admixture is argued from a pure-1D limit, while calculated spin-orbit splitting is about 60 meV [C-010] (A-03).
- Time-reversal symmetry: the data bound any change to about 2.5 ms⁻¹, as the paper states; a weaker spontaneous field was tentatively reported [C-002] (C-07).
- Stripe period in Fig. 1d reads about 7.2 Å; state it and identify the surface (B-01).
- No power-law fit behind the Luttinger-liquid reading (B-04).
- σ(T) saturation is not shown to be exponential (C-05).
- The K-covered region and the Uemura plot are in the supplement (C-03, C-06).
- Extraction rules for Fig. 2e literature points are not given (D-04).
- Fig. 3j bars give about 15 to 18 % against the quoted 14 %, with no definition stated; its axis starts at 5.3 nS; ref. [69] does not report MZM spin polarization [C-013] (E-09).
- Phase-sensitive preprint favours p wave, not specifically p_z (F-02); the p_x+ip_y and Fu-Kane exclusions are weaker than worded (F-06, F-01); field-induced spin mechanism unseen (F-05).
- Refs [23-26] are method papers, cited after an ARPES statement (cosmetic).

## 6. References

Refs [16], [18] and [38] support their use. [11], [12], [17], [27] and [60] support it in part. [9] concludes against triplet pairing. [69] does not support its use. [37] is cited only through the supplement and disagrees with several main-text statements.

## 7. Methods

Sound: cleaving route, millikelvin spectroscopy with small modulation, zero-field vortex control, the use of a nonmagnetic tip. Gaps: peak picking and selection rules, broadening analysis, spin-contrast normalization, µSR model fits, sample and set-point reporting, data availability.

## 8. What would settle the open questions

The first three are the smallest set bearing on the Critical findings.
1. Normalized spin-polarized spectra on and off the same vortices at ±1 T.
2. Objective level fits over many vortices with histograms of level ratios.
3. Band-resolved gap evidence, or zero modes at chain ends.
4. Gap and broadening fits of the in-field spectra.
5. µSR gap-model fits; the supplement; data deposit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: sharp full gap | established |
| C-02: gap from correlated quasi-1D states | not established |
| D-03: coherence peak moves outward | established |
| D-05: shift shows magnetic robustness | not established |
| E-02: unsplit zero-energy state | established |
| E-03: half-integer level sequence | established in part |
| E-06: zero-mode fraction falls | established |
| E-08: spin polarization of core states | not established |
| E-11: evidence for MZM | not established |
| G-01: consistent with intrinsic pairing on quasi-1D electrons | not established |
| G-02: evidence for intrinsic topological superconductivity | not established |
| G-03: Kitaev chains realized | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Triplet pairing as settled premise | 2 | Partially Supported | Minor | High |
| A-02 | Trivial quasi-1D bands | 1 | Supported | none | Medium |
| A-03 | Weak singlet-triplet mixing | 2 | Unsupported | Minor | Medium |
| B-01 | Atomically flat surface showing chain stripes | 2 | Partially Supported | Minor | Medium |
| B-02 | Quasi-1D Fermi surface in ARPES | 1 | Supported | none | High |
| B-03 | 3D sheet suppressed by correlations | 2 | Cannot Evaluate | Major | Medium |
| B-04 | Tomonaga-Luttinger suppression | 1 | Partially Supported | Minor | Medium |
| C-01 | Sharp fully opened gap | 2 | Supported | none | High |
| C-02 | Gap belongs to correlated quasi-1D states | 3 | Unsupported | Critical | Medium |
| C-03 | Homogeneous gap over K-covered regions | 1 | Cannot Evaluate | Minor | Medium |
| C-04 | µSR confirms the full gap | 2 | Unsupported | Major | High |
| C-05 | Exponential approach of σ | 2 | Unsupported | Minor | High |
| C-06 | Low superfluid density, cuprate-like ratio | 2 | Cannot Evaluate | Minor | Medium |
| C-07 | Time-reversal symmetry preserved | 2 | Partially Supported | Minor | Medium |
| D-01 | Flux-quantized vortex lattice | 1 | Supported | none | High |
| D-02 | Distorted quasi-hexagonal lattice | 1 | Supported | none | High |
| D-03 | Coherence peak moves outward with field | 2 | Supported | none | High |
| D-04 | Unlike other type-II superconductors | 2 | Cannot Evaluate | Minor | Low |
| D-05 | Shift shows weak magnetic pair breaking | 3 | Unsupported | Critical | High |
| D-06 | Consistent with triplet pairing | 2 | Unsupported | Minor | Medium |
| E-01 | Coherence lengths | 2 | Supported | none | Medium |
| E-02 | Non-splitting zero-energy state | 2 | Supported | none | Medium |
| E-03 | Half-integer-shifted level sequence | 3 | Partially Supported | Major | Medium |
| E-04 | Fermi energy of 3.8 meV | 3 | Unsupported | Major | Medium |
| E-05 | Zero mode seen at several fields | 2 | Supported | none | Medium |
| E-06 | Zero-mode fraction falls with field | 2 | Supported | none | Medium |
| E-07 | Fraction trend as evidence for MZM | 3 | Unsupported | Major | Medium |
| E-08 | Spin polarization of zero-energy states | 3 | Unsupported | Critical | Medium |
| E-09 | Averaged difference of 14 % | 2 | Partially Supported | Minor | Medium |
| E-10 | Confirms expected MZM spin polarization | 3 | Unsupported | Major | Medium |
| E-11 | Coherent chain of evidence for MZM | 3 | Unsupported | Critical | Medium |
| F-01 | Fu-Kane mechanism unlikely | 2 | Partially Supported | Minor | Medium |
| F-02 | Phase-sensitive support for p_z | 2 | Partially Supported | Minor | High |
| F-03 | p_z consistent with gap and µSR | 2 | Partially Supported | Major | Medium |
| F-04 | Crystalline-symmetry-protected MZMs at domain walls | 3 | Cannot Evaluate | Major | Medium |
| F-05 | Spin contrast from field-induced pairing | 3 | Cannot Evaluate | Minor | Medium |
| F-06 | p_x+ip_y excluded | 2 | Partially Supported | Minor | Medium |
| F-07 | Vortex spectra verify quasi-1D nature | 3 | Unsupported | Major | Medium |
| G-01 | Response consistent with intrinsic topological pairing | 3 | Unsupported | Critical | Medium |
| G-02 | Electronic evidence for intrinsic topological superconductivity | 3 | Unsupported | Critical | Medium |
| G-03 | Realizes Kitaev chains | 3 | Unsupported | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Balakirev et al., PRB 91, 220505 (2015), https://arxiv.org/abs/1505.05547 | full_text | confirmed |
| C-002 | Adroja et al., PRB 92, 134505 (2015), https://arxiv.org/abs/1505.05743 | full_text | confirmed |
| C-003 | Pang et al., PRB 91, 220502 (2015), https://doi.org/10.1103/PhysRevB.91.220502 | abstract | confirmed |
| C-004 | Pang et al., J. Magn. Magn. Mater. 400, 84 (2016), https://arxiv.org/abs/1508.04529 | full_text | confirmed |
| C-005 | Yang et al., Sci. Adv. 7, eabl4432 (2021), https://arxiv.org/abs/2109.01336 | full_text | confirmed |
| C-006 | Ogawa et al., PRL 137, 086003 (2026), https://arxiv.org/abs/2606.24108 | full_text | corrected |
| C-007 | Zhang et al., https://arxiv.org/abs/2408.07342 | full_text | confirmed |
| C-008 | Wu et al., PRB 92, 104511 (2015), https://arxiv.org/abs/1503.06707 | full_text | confirmed |
| C-009 | Zhou, Cao, Zhang, Sci. Bull. 62, 208 (2017), https://arxiv.org/abs/1502.03928 | full_text | confirmed |
| C-010 | Jiang, Cao, Cao, Sci. Rep. 5, 16054 (2015), https://doi.org/10.1038/srep16054 | abstract | confirmed |
| C-011 | Watson et al., PRL 118, 097002 (2017), https://arxiv.org/abs/1610.04157 | full_text | confirmed |
| C-012 | Sun et al., PRL 116, 257003 (2016), https://arxiv.org/abs/1603.02549 | full_text | confirmed |
| C-013 | Wang et al., PRL 126, 076802 (2021), https://arxiv.org/abs/2011.05470 | full_text | confirmed |
| C-014 | Kim et al., Appl. Phys. Rev. 8, 031417 (2021), https://arxiv.org/abs/2105.01354 | abstract | confirmed |
| C-015 | Kong et al., Nat. Phys. 15, 1181 (2019), https://arxiv.org/abs/1901.02293 (author correction doi:10.1038/s41567-020-0870-4) | abstract | confirmed |
| C-016 | Dynes, Narayanamurti, Garno, PRL 41, 1509 (1978), https://doi.org/10.1103/PhysRevLett.41.1509 | abstract | corrected |

## Appendix C: Limits of this review

Supplemental Material (methods, Figs. S2, S6, S7, S17, Table 1, Uemura plot, calculations) was not available. Raw data were not available; map values were estimated from rendered colours. References [22] and [44-52] behind Fig. 2e, and most other background references, were not opened. Several sources were read only as abstracts or in key passages. The novelty statement about field-enhanced peak energy was not tested beyond a brief search. Phase 7 verification was done separately; see 07_verification.md. Three sources (C-010, C-014, C-016) and parts of others were checked from abstracts only; the correction to C-015 was not read.
