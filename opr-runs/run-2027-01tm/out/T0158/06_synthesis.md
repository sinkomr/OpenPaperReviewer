# Review of "Tunable competing optical excitation pathways in the topological surface states of Bi2Te3"

| | |
|---|---|
| Paper | arXiv:2605.26799, v2 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports two-photon photoemission on the surface state of Bi2Te3 near 3 eV photon energy: a local intensity minimum along the band that moves with photon energy, a maximum near the Fermi level that behaves like an intermediate-state resonance, its fading on heating as the bands move relative to the Fermi level, and the absence of a comparable effect in Bi2Se3. These observations largely hold. The central interpretation, that two coherent pathways compete, is not established: the paper's own decomposition reproduces the minimum by adding two intensities, and nothing measures interaction or phase. The temperature series does change the near-Fermi-level feature, but one series does not show that the band shift is the thermal shift of the chemical potential.

**In plain language.** Light knocks electrons out of a crystal in two steps, and the measured signal shows a dip at a particular energy. The authors say the dip appears because two routes work against each other. The data are also what two routes simply adding together would give, with a gap between their peaks. Heating does weaken one of the features, but the reason the energies move with temperature needs a further test.

## 2. What the paper establishes

- The signal is two-photon emission, and the 1PPE reference resolves the surface state (A-01, A-03).
- 2PPE shows a Dirac-like dispersion and, at 20 K, a local minimum along it whose position moves with photon energy with a kinetic-energy slope of 1.1 ± 0.1 (B-01, B-03, B-04, C-01). Three maps and about 22 plotted energies agree.
- The 2PPE peak positions depart from the occupied dispersion near the Fermi level (B-05), and part of the intensity there behaves as an intermediate-state feature (C-02, C-04).
- The Dirac point moves by about 50 meV between 20 and 130 K, and the near-Fermi-level feature and the minimum fade over 20 to 150 K, on both branches (D-01, D-03). A simple Fermi-edge estimate made for this review reproduces the loss of weight approximately (D-04). The shift empties initial states where the resonant feature dominates, so its effect is selective in that sense (D-08).
- The photon-energy and temperature data give insight into the excitation and a possible handle on it, as the abstract's hedged outlook says (F-03).
- The momentum asymmetry reverses with a 180° azimuthal rotation, and Bi2Se3 at two photon energies shows no comparable dependence (E-01, E-03). Both are useful controls.

## 3. Main problems

### 3.1 Critical

#### I-1: Competition and coherence are not shown (F-01, F-02)

The minimum is the main evidence for competition. In Fig. S1 it is fitted by a second-order polynomial plus a positive Voigt peak. That is a sum of two independent intensities: nowhere does it fall below the polynomial that represents the surface-state signal. A falling tail plus a second peak produces such a valley without any interaction. The same picture gives a position slope near 1, kinked peak positions in single-peak momentum fits, and loss of the valley when the peak is cut by the Fermi edge. This does not show that the pathways do not interfere; it shows that the data presented do not require it. Interference in 2PPE has been demonstrated elsewhere through asymmetric lineshapes and destructive interference tracked against photon energy (Eickhoff et al., PRL 107, 176804, abstract read) [C-003]. The paper also speaks of competition as one pathway dominating below the minimum and the other above it; that is separation in energy, not the interaction and coherent coupling it announces on p. 2. No phase- or delay-resolved measurement is reported, so "coherent pathways" and "coherent control" are not measured properties here.

What would resolve it: the lineshape against photon energy fitted with and without an interference term, or interferometric 2PPE.

### 3.2 Major

#### I-2: The difference spectra only partly show paired enhancement and suppression (D-05)

The positive part, near 0.2 eV, is shown. The negative part is said to correspond to the node. Read from the inset of Fig. 4(d), the 20 K difference is lowest, about −0.011, near E − EDP = 0.11 eV and only about −0.003 at the node (0.16 eV). The 150 K curve lies above the 20 K curve from about 0.07 eV. The difference is negative at the node, but the negative lobe follows at least partly from a different tail in the reference spectrum, so it does not by itself show a suppression paired with the enhancement.

![Fig. 4(d): EDCs against temperature and their differences from 150 K](figures/fig4d.png)

*What to look at: in the inset the blue (20 K) curve is lowest near 0.11 eV, left of the green arrow that marks the node; in the main panel the black 150 K curve is above the blue one well below the node. From Fig. 4(d) of Yokoyama et al., arXiv:2605.26799v2; cropped.*

What would resolve it: the difference over the whole range after allowing for the temperature dependence of the Dirac-point tail, with other reference spectra.

#### I-3: Temperature tuning through the chemical potential is shown only in part (D-02, D-07)

The bands do move relative to the Fermi level, and the near-Fermi-level feature does fade. That the movement is the thermal shift of μ is argued and not tested. No density of states, carrier density, return measurement or measurement order is given. A degenerate single-band estimate gives 0.1 to 0.8 meV at 50 K and 1 to 5 meV at 130 K for a Fermi energy of 20 to 100 meV, against about 15 and 49 meV read from Fig. 4(e); other band structures or impurity ionization can give more [C-009], so this does not rule a thermal origin out. Surface changes can also shift bands at low temperature [C-005].

What would resolve it: temperature cycling or a reversed series on a fresh cleave, and a change of μ at fixed temperature by surface dosing or gating.

#### I-4: The virtual-state assignment is not separated from a resonance (C-03)

Near the Fermi level an intermediate-state-like behaviour is supported. The other channel is called virtual because it follows the occupied band. The paper itself places a manifold of real unoccupied states 2.5 to 3.0 eV above the Fermi level; the Dirac point at −0.235 eV plus a 3.01 eV photon is 2.78 eV, inside it. Excitation into a continuum of real states would also follow the occupied band. Time-resolved data, or bands showing no state at that energy, would decide.

## 4. Minor and cosmetic points

- A-02: dephasing sensitivity belongs to phase- or time-resolved 2PPE.
- B-02: the "node" is a minimum of about 0.6 of the neighbouring maximum.
- D-06: both difference components fall with Δμ, but linearity is not established: a straight line fits the positive points poorly (χ² = 19 on the vertical bars, about 12 with the Δμ bars, 4 degrees of freedom, bars read as one standard deviation), and the negative bars of ±25 to ±33 points cannot test it.
- B-06: at 3.12 eV the fitted curve does not reach the node energy.
- D-10: the 130 K curve has no minimum, yet a node energy is marked and quoted at 130 K.
- D-09, F-04: gating and spin selectivity are untested extrapolations.
- E-02: a crystal-tied asymmetry need not come from the unoccupied states.
- E-04, E-05: the calculated bands cited from [43] could not be checked.
- F-05: the state of the literature was not surveyed.
- Consistency: the Bi2Se3 1PPE energy of 6.41 eV (Figs. S4, S5) is not given in the methods (6.34 eV); Fig. S3(b1) labelled 3.01 eV; "Above 130 K … no longer observed [Fig. 4(c)]" while Fig. 4(c) is at 130 K; the Fig. 3 inset stops at 3.09 eV.
- No data or code statement; error bars and EF, EDP determination are not described.
- Relevant work not cited: Niesner et al., arXiv:1210.3281, on unoccupied states of Bi2Te3 and Bi2Se3 [C-006].

## 6. References

[42] supports its use. [46] (full text), [47] (repository manuscript) and [48] (abstract) support the temperature dependence of μ in other materials or dopings, not its size here. [20] (abstract) supports that 2PPE pathways can interfere. [17] (abstract) supports sensitivity to dephasing for interferometric time-resolved 2PPE only. [43], the sole source for the unoccupied bulk states and the Bi2Se3 gap, could be read only as an abstract, which concerns image-potential states.

## 7. Methods

The photon-energy series, the branch-resolved temperature analysis, the azimuthal rotation and the Bi2Se3 comparison are sound elements. The gaps are that interaction between pathways is never tested against an incoherent model, the temperature series is a single one with an unstated order, the difference-spectrum reference is not varied, and uncertainties and calibration are thinly described.

## 8. What would settle the open questions

1. Fit the minimum against photon energy with and without interference (smallest set for I-1, with item 2).
2. Interferometric or delay-resolved 2PPE at the node and at the resonance.
3. Cycle the temperature and dose the surface at 20 K.
4. Redo the difference analysis with other references and a model of the Dirac-point tail.
5. Plot resonance and Dirac-point energies against photon energy.
6. Show the calculated unoccupied bands of both materials.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: two pathways, virtual and resonant | established in part |
| F-01: competition between two coherent pathways | not established |
| D-02: shift is a thermal change of μ | established in part |
| D-07: competition tunable by temperature-induced μ shifts | established in part |
| D-08: selective effect on the resonant channel | established |
| F-03: insight and potential for control | established |

For D-07, what stands is the temperature dependence of the near-Fermi-level feature, not a competition.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Signal is two-photon | 1 | Supported | none | High |
| A-02 | 2PPE sensitivity to coherence | 1 | Partially Supported | Minor | Medium |
| A-03 | Dirac cone and n-type | 1 | Supported | none | High |
| B-01 | Dirac-like 2PPE dispersion at 3.01 eV | 1 | Supported | none | High |
| B-02 | Intensity node | 2 | Partially Supported | Minor | High |
| B-03 | Node moves with photon energy | 2 | Supported | none | High |
| B-04 | Not explained by the occupied dispersion | 1 | Supported | none | High |
| B-05 | 2PPE dispersion deviates at 3.01 eV | 2 | Supported | none | High |
| B-06 | Deviations coincide with the node | 2 | Partially Supported | Minor | Medium |
| C-01 | Node slope 1.1 ± 0.1 | 2 | Supported | none | High |
| C-02 | Slope shows real intermediate states | 2 | Supported | none | Medium |
| C-03 | Two pathways, virtual and resonant | 2 | Partially Supported | Major | Medium |
| C-04 | Two-component fit reproduces the EDC | 1 | Supported | none | High |
| D-01 | Dirac point shifts by 50 meV | 2 | Supported | none | Medium |
| D-02 | Shift is a thermal change of μ | 2 | Partially Supported | Major | Medium |
| D-03 | Feature and node fade with temperature | 2 | Supported | none | High |
| D-04 | Suppression from loss of occupation | 2 | Supported | none | Medium |
| D-05 | Difference spectra show paired gain and loss | 2 | Partially Supported | Major | High |
| D-06 | Both components linear in Δμ | 2 | Partially Supported | Minor | Medium |
| D-07 | Competition tunable by temperature-induced μ shifts | 2 | Partially Supported | Major | Medium |
| D-08 | Selective effect on the resonant channel | 2 | Supported | none | Medium |
| D-09 | Gating could do the same | 1 | Partially Supported | Minor | Low |
| D-10 | Node shifts upward at 130 K | 2 | Unsupported | Minor | High |
| E-01 | Asymmetry reverses with azimuth | 1 | Supported | none | Medium |
| E-02 | Asymmetry reflects unoccupied states | 2 | Partially Supported | Minor | Medium |
| E-03 | No comparable effect in Bi2Se3 | 2 | Supported | none | Medium |
| E-04 | Bi2Te3 bulk states at 2.5-3.0 eV | 2 | Cannot Evaluate | Minor | Low |
| E-05 | Directional gap in Bi2Se3 | 2 | Cannot Evaluate | Minor | Low |
| F-01 | Competition between two coherent pathways | 2 | Unsupported | Critical | Medium |
| F-02 | Platform for coherent control | 2 | Unsupported | Major | High |
| F-03 | Insight and potential for control | 2 | Supported | none | Medium |
| F-04 | Route to spin-selective excitation | 2 | Partially Supported | Minor | Low |
| F-05 | Few coherent studies so far | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | F. Schöttke et al. (doi:10.1103/skxr-hb16) | abstract | confirmed |
| C-002 | S. Ogawa et al. (doi:10.1103/PhysRevLett.78.1339) | abstract | confirmed |
| C-003 | C. Eickhoff et al. (doi:10.1103/PhysRevLett.107.176804) | abstract | confirmed |
| C-004 | J. A. Sobota et al. (doi:10.1103/PhysRevLett.111.136802) | full_text | confirmed |
| C-005 | R. Jiang et al. (arXiv:1205.0032) | full_text | confirmed |
| C-006 | D. Niesner et al. (arXiv:1210.3281) | full_text | confirmed |
| C-007 | A. Yamamoto et al. (doi:10.2320/matertrans.E-M2011809) | abstract | confirmed |
| C-008 | V. Brouet et al. (doi:10.1103/PhysRevLett.110.167002) | full_text | confirmed |
| C-009 | W. Song et al. (doi:10.1103/PhysRevB.106.115124) | full_text | confirmed |
| C-010 | Joint Committee for Guides in Metrology (doi:10.59161/JCGM100-2008E) | full_text | confirmed |
| C-011 | N. Percie du Sert et al. (doi:10.1371/journal.pbio.3000410) | abstract | removed |
| C-012 | M. D. Wilkinson et al. (doi:10.1038/sdata.2016.18) | full_text | confirmed |

## Appendix C: Limits of this review

- [43] and [48] were read as abstracts only; [17] and [20] likewise. [43]'s publisher PDF refused the requests made, and [48]'s host is not reachable under this run's network settings.
- The uncertainty guide and the data principles [C-010, C-012] were opened and checked only for the statements used. A reporting guideline for animal research was dropped as a benchmark [C-011].
- Other cited works were checked as records, not read. [15] and [45] (books) were not read.
- Values read from plots carry the reading uncertainties given; no raw data are available.
- The Fermi-edge and μ estimates are the reviewer's simplified models.
- No systematic literature search for prior 2PPE work on these surfaces was made.
