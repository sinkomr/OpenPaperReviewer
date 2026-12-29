# Review of "Magnetic x-ray spectroscopy at the Fe L2,3 edges of amorphous YIG"

| | |
|---|---|
| Paper | arXiv:2611.38431v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses Fe L2,3 XMCD to compare amorphous and crystalline YIG films. The central observations stand: the amorphous film has a dichroism about ten times weaker, reversed in sign at the two Fe site energies, and a new low-energy feature appears on cooling. The interpretation of that feature as isolated, Curie-paramagnetic Fe2+ is not established. The most important reason is in the paper's own Fig. 5(b): the feature is about as large at 100 K and 50 K as at 10 K, whereas free S = 2 spins in 5 T would grow roughly fivefold from 50 K to 10 K. In addition, the multiplet calculation that selects a distorted site uses one field direction that an amorphous film does not select, and the Pt cap deposited after annealing is not excluded as the source of surface Fe2+.

**In plain language.** The measurements show that the amorphous material behaves magnetically quite differently from the crystal. The paper explains a new low-temperature signal as a small number of independent reduced iron atoms. Independent atoms should respond much more strongly at the coldest temperature, and the plotted data do not show that. So what causes the signal is still open.

## 2. What the paper establishes

- Films annealed below 600 °C show no crystalline YIG diffraction (A-01); substrate magnetism makes VSM unreliable here (A-03), which is a good reason to use XMCD.
- The crystalline film reproduces the expected garnet site ratio and lineshape (B-01, B-03, D-01).
- The a-YIG dichroism is an order of magnitude weaker and Oh-like in sign, with opposed moments at the two site energies, in the probed surface layer (B-04, B-05, D-04, G-01).
- A low-energy dichroic feature appears below about 200 K (D-05, D-08), differing in shape from magnetite (D-09).
- The Fe K pre-edge shows mainly Fe3+ through the film (C-01). Including a bulk-averaging probe beside the surface one is a strength.
- Recrystallisation at 650 °C restores the crystalline spectrum (F-02).
- The ligand-field argument for quenching along the axis is sound (E-04), and distorted Fe3+ calculations sit well above the feature in energy (E-03, E-07).

## 3. Main problems

### 3.1 Critical

#### I-1: The temperature dependence is not Curie-like (D-06, D-07, D-12)

The paper compares Brillouin values at 300 K (0.02) and 10 K (0.57), which recompute, and calls the growth consistent. It does not look at the three temperatures between. Areas between 706.2 and 708.3 eV read from Fig. 5(b), after subtracting the 300 K value, are 2, 115, 165 and 127 (arbitrary units) at 200, 100, 50 and 10 K. A free S = 2 paramagnet scaled to the 10 K value would give about 3, 10, 26 and 127. The depth at the minimum, and scaling each curve to its own Fe3+ peak, give the same conclusion. A zero-field splitting does not remove the discrepancy (in the reviewer's model the 10 K to 50 K ratio stays about 3, or 3.4 above the 300 K value). Fig. 5(b) therefore contradicts "Curie-paramagnetic" and "Curie-like", and with it the evidence that the ions are magnetically decoupled. The explanation that a minority dominates because free spins are strongly polarised (D-12) is weakened for the same reason: the feature is already large at 100 K. a-YIG prepared by other routes has been reported to order or freeze at 40–70 K [C-001, C-010], so a magnetic transition is a live alternative; the step seen here is higher, between 200 and 100 K, and an experimental cause (surface adsorption or reduction during cooling) is also possible.

![Fig. 5(b) areas compared with the Brillouin function](figures/fig5b_vs_brillouin.png)

*What to look at: the points stay near or above 1 between 100 and 10 K, while the free-spin curve falls steeply. Redrawn by the reviewer from values read off Fig. 5(b) of Cheshire et al., arXiv:2611.38431v1, plus a calculated Brillouin curve.*

Resolution: integrate the isolated feature against temperature and field, with repeats on warming.

### 3.2 Major

#### I-2: The site geometry is selected for one orientation only (E-02, E-05, E-01)

All calculations put the field along the local C4 axis. In an amorphous film the axes are randomly oriented. For the chosen site (F2-6) the dxz, dyz levels are only about 0.15 eV above dz2, so first-order spin–orbit theory gives an orbital moment of about 1 ħ for a field perpendicular to the axis, three times the value the paper calls only partly quenched. A powder average in a ⁵D-manifold model that reproduces the paper's axial values for F2-6 gives |L2/L3| ≈ 0.47, against ≈ 0.93 for the data and 0.96 quoted. Undistorted sites stay excluded (0.34). Compressed runs average to 0.52–0.79 and strongly elongated ones (F2-7, F2-8) to 0.83–0.85, so "compressed sites do not" is not shown, while a strongly elongated site may still be the best candidate. The model is simpler than CTM4XAS, gives no lineshapes and differs from table S1 by up to 0.12 for some runs, so these numbers carry about ±0.1; the direction of the effect follows from the perturbation estimate. Resolution: powder-averaged multiplet spectra for every run.

#### I-3: The Pt cap is not excluded as the origin of the Fe2+-like signal (D-10)

A 2 nm Pt layer was deposited by pulsed laser ablation after annealing, and electron yield sees only the top few nanometres. Surface reduction under the cap would explain an Fe2+-like XMCD signal that the bulk-averaging K edge does not show, and its presence after 200 and 400 °C anneals, which preceded the capping. The crystalline film was capped too and shows no growing low-energy feature (Fig. 5a), which argues against reduction by Pt deposition as such but not for the more open amorphous network. A thin Co overlayer is known to reduce surface Fe3+ on an iron oxide [C-004]; whether PLD Pt does so here is untested. The energy argument for Fe2+ itself is reasonable, though the Fe2+–Fe3+ shift it uses is cited to [39, 40], which were not opened (unverified). Resolution: an uncapped or bulk-sensitive measurement.

#### I-4: The a-YIG dichroism is not constant across anneals (F-01)

It remains weak and keeps its sign up to 400 °C, but Fig. 8 shows the depth near 707.5 eV rising from 38 to 57 to 70 px (as deposited, 200, 400 °C) and near 709.5 eV from 28 to about 55. "Stable" should be narrowed to "remains an order of magnitude below the crystalline value". Resolution: repeat films and integrated values with uncertainties.

#### I-5: The apical-vacancy picture is not shown to give dz2 lowest (E-06)

The statement is asserted. The source found for dz2 occupation is square-planar SrFeO2, with two oxygens missing, not one [C-003]; simple angular-overlap reasoning for a square pyramid leaves a t2g-like orbital lowest (reviewer's reasoning, not verified). Resolution: a cluster or DFT calculation.

## 4. Minor and cosmetic points

- A-02: the oxygen-defect origin of the YAG loop is untested.
- B-02: the comparison g-value from [26] is not quoted.
- B-06, B-07: the Fe3+-only fit, the fit without Fe2+ and the fractions are not shown.
- B-08: the accessible version of [10] gives the 10^4 Ω m resistivity and attributes non-local voltages to leakage; it proposes no Fe2+ hopping [C-001]. [31] is on crystalline YIG [C-002].
- C-02: the fitted areas behind the 20 % are not given.
- C-03: "much less than 13 %" rests on a comparison with silicate-glass data, with no standards [C-005].
- D-02: the crystalline amplitude doubles from 300 to 200 K with no M(T) to compare.
- D-03: the Fe3+ peak amplitude scatters by up to 1.6 times.
- D-11: Fig. S1 shows only the low-energy side of the edge.
- F-03: the cap was deposited after annealing, so the series cannot show that Fe2+ resists re-oxidation.
- G-02: the link to hopping conduction has no transport or vacancy data.

## 6. References

[9], [5], [11] and [12] support their uses at abstract level. [10] and [31], read as preprints, support the resistivity comparison only in part. [34], [6] and [26] were read only as abstracts, which do not settle the specific points. [38], [39], [40] and [29] were not opened; open copies of [38], [39] and [29] are listed but their hosts are blocked here.

## 7. Methods

Element-specific XMCD, normal incidence, a diamagnetic substrate, measurement of bare annealed substrates and a bulk K-edge check are sound choices. Gaps: no scan or film counts and no amplitude uncertainties; no uncapped control; no orientation average in the modelling; no valence standards at the K edge; no data or code statement.

## 8. What would settle the open questions

The first three form the smallest set addressing the Critical finding and the two main Major ones.

1. Low-energy XMCD amplitude against temperature (and field) at many points, on cooling and warming, with a second film.
2. Powder-averaged multiplet calculations for all parameter sets.
3. XMCD on an uncapped film, or with a different cap or a bulk-sensitive mode.
4. Integrated XMCD with uncertainties for the annealing series.
5. Fe K-edge standards and a two-valence fit with an upper limit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01: Fe environment differs from crystalline YIG | established |
| B-03: crystalline Td:Oh about 3:2 | established |
| B-04: a-YIG dichroism ten times weaker | established |
| B-05: a-YIG magnetism Oh-dominated | established |
| D-05: temperature-dependent low-energy signal | established |
| F-01: weak and stable to 400 °C | established in part |
| F-02: change on recrystallisation | established |
| C-01: mainly Fe3+ by K edge | established |
| D-10: signal from Fe2+ | established in part |
| D-07: Curie-paramagnetic, decoupled population | contradicted |
| D-12: minority dominates through strong polarisation | established in part |
| E-01: Fe2+ calculation reproduces the lineshape | established in part |
| E-02: undistorted or compressed sites do not | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | no crystalline YIG below 600 °C | 1 | Supported |  | High |
| A-02 | oxygen defects as the source of the YAG loop | 2 | Unsupported | Minor | Medium |
| A-03 | VSM background removal is error prone | 1 | Supported |  | High |
| A-04 | earlier reports disagree on the Fe environment | 1 | Supported |  | Medium |
| B-01 | g-factor from sum rules | 1 | Supported |  | High |
| B-02 | g slightly outside the YIG/GGG value | 1 | Cannot Evaluate | Minor | Medium |
| B-03 | crystalline Td:Oh of 62:38 | 1 | Supported |  | Medium |
| B-04 | a-YIG XMCD an order of magnitude weaker | 1 | Supported |  | High |
| B-05 | Oh-coordinated Fe dominates in a-YIG | 2 | Supported |  | Medium |
| B-06 | Fe3+-only calculations fail | 1 | Unsupported | Minor | High |
| B-07 | adding Oh Fe2+ improves the fit slightly | 2 | Unsupported | Minor | High |
| B-08 | hopping and resistivity attributed to [10], [31], [32] | 1 | Partially Supported | Minor | Medium |
| C-01 | dominant Fe3+, centroid 7114.4 eV | 1 | Supported |  | Medium |
| C-02 | Td weighting rises by about 20 % | 2 | Unsupported | Minor | Medium |
| C-03 | Fe2+ much less than 13 % | 2 | Unsupported | Minor | Medium |
| D-01 | crystalline lineshape unchanged with temperature | 1 | Supported |  | High |
| D-02 | crystalline XMCD scales with the magnetisation | 1 | Unsupported | Minor | Medium |
| D-03 | Fe3+ peaks insensitive to temperature | 1 | Partially Supported | Minor | High |
| D-04 | antiferromagnetic Oh–Td coupling persists | 2 | Supported |  | Medium |
| D-05 | a temperature-dependent low-energy signal appears | 2 | Supported |  | High |
| D-06 | the growth agrees with the Brillouin function | 2 | Contradicted | Critical | High |
| D-07 | Curie-paramagnetic, magnetically decoupled | 3 | Contradicted | Critical | High |
| D-08 | the feature lies below the Oh Fe3+ multiplet | 1 | Supported |  | Medium |
| D-09 | difference from magnetite | 1 | Supported |  | Medium |
| D-10 | the signal is from Fe2+ | 3 | Partially Supported | Major | Medium |
| D-11 | XAS difference shows wiggles, not an Fe2+ peak | 1 | Partially Supported | Minor | High |
| D-12 | the minority dominates because it is strongly polarised | 2 | Partially Supported | Major | Medium |
| E-01 | Fe2+ calculation reproduces the lineshape | 2 | Partially Supported | Major | Medium |
| E-02 | undistorted or compressed sites do not | 2 | Partially Supported | Major | Medium |
| E-03 | distorted Fe3+ peaks about 2 eV higher | 2 | Supported |  | Medium |
| E-04 | only dz2 lowest quenches the axial moment | 1 | Supported |  | High |
| E-05 | random ensemble stays close to spin-only | 2 | Unsupported | Major | Medium |
| E-06 | apical vacancy puts dz2 lowest | 2 | Unsupported | Major | Medium |
| E-07 | Fe3+ multiplet cannot change lineshape with temperature | 1 | Supported |  | Medium |
| F-01 | weak and stable up to 400 °C | 2 | Partially Supported | Major | High |
| F-02 | sign reverses on recrystallisation | 1 | Supported |  | High |
| F-03 | Fe2+ resists re-oxidation | 2 | Unsupported | Minor | High |
| G-01 | the Fe environment differs from crystalline YIG | 1 | Supported |  | High |
| G-02 | origin for hopping conduction and variation | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. M. Gomez-Perez et al., Absence of evidence of spin transport through amorphous Y3Fe5O12 | full_text | confirmed |
| C-002 | N. Thiery et al., Electrical properties of epitaxial yttrium iron garnet ultrathin films a | full_text | confirmed |
| C-003 | H. J. Xiang, S.-H. Wei, M.-H. Whangbo, Origin of the structural and magnetic anomaly of th | full_text | confirmed |
| C-004 | G. D. Soria et al., Influence of the growth conditions on the magnetism of SrFe12O19 thin  | full_text | confirmed |
| C-005 | A. J. Berry et al., XANES calibrations for the oxidation state of iron in a silicate glass | abstract | confirmed |
| C-006 | D. Cheshire et al., Absence of spin-mixed states in ferrimagnet yttrium iron garnet, J. Ap | abstract | confirmed |
| C-007 | R. Yu et al., Pure spin transport in YIG films with amorphous-to-crystalline transformatio | abstract | confirmed |
| C-008 | L. Yang et al., Absence of spin transport in amorphous YIG evidenced by nonlocal spin tran | abstract | confirmed |
| C-009 | D. M. Cheshire et al., Enhanced magnon transport through an amorphous magnetic insulator,  | abstract | confirmed |
| C-010 | E. M. Gyorgy et al., The magnetic properties of amorphous Y3Fe5O12, J. Appl. Phys. 50, 288 | abstract | confirmed |
| C-011 | Y. G. Chukalkin, V. R. Shtirts, B. N. Goshchitskii, The structure and magnetism of amorpho | abstract | confirmed |
| C-012 | C. Love et al., Phys. Rev. B 107, 064414 (2023) | metadata | unverified |
| C-013 | P. S. Miedema, F. M. F. de Groot, J. Electron Spectrosc. Relat. Phenom. 187, 32 (2013) | metadata | unverified |
| C-014 | P. A. van Aken, B. Liebscher, Phys. Chem. Miner. 29, 188 (2002) | metadata | unverified |
| C-015 | E. Stavitski, F. M. F. de Groot, Micron 41, 687 (2010) | metadata | unverified |

## Appendix C: Limits of this review

- Paywalled or blocked: [5], [6], [9], [11], [12], [26], [34] read as abstracts only; [29], [38], [39], [40] record only. [10] and [31] read as preprints. Other background references were not checked.
- Values from Figs. 5 and 8 were read from the rendered figures; no numerical data are available.
- The multiplet check is a reduced model, not CTM4XAS; it gives no spectra.
- Typical magnetisation behaviour of YIG (D-02), the Fe2+–Fe3+ K pre-edge separation (C-03) and the square-pyramid orbital order (E-06) are from the reviewer's knowledge, not verified here.
