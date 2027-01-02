# Review of "Field manipulation of Weyl modes in an ideal Dirac semimetal"

| | |
|---|---|
| Paper | arXiv:2512.08236v1 (published as Nat. Commun. 16, 10785 (2025); the arXiv version was reviewed) |
| Notices on the paper | none found (arXiv listing, publisher page, Crossref) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The Supplementary Information was not read (the network settings of the session refused its host), so claims resting only on it are marked Cannot Evaluate.

## 1. Summary

The paper reports magnetotransport, ARPES and calculations on Bi4(Br0.27I0.73)4 and concludes that a magnetic field switches one Dirac point between a gapped Weyl mode (seen as a stepped anomalous Hall effect), a Weyl nodal ring (seen as negative longitudinal magnetoresistance through the chiral anomaly) and annihilated nodes (seen as loss of that magnetoresistance at high field). The transport observations are clear in the figures: a two-plateau Hall signal, a large negative magnetoresistance only for field along the current, and a turnover at 21.5 T (41 T at 50 K). The three topological identifications are not established. The single most important reason is that each link from data to mechanism either is inconsistent within the paper (a Fermi level that does not fit the quantum-oscillation pocket; a Hall calculation at a different Fermi level that covers at most a small, poorly determined part of the signal), or is fixed by fitting the quantity that is then compared (g factor and node separation), and the ordinary causes of these transport features are not tested.

**In plain language.** The measurements show unusual electrical behaviour of a crystal in strong magnetic fields. The authors' explanation in terms of exotic particle-like states may be right, but these data do not show it. Simpler effects, such as the current bunching inside the sample or ordinary behaviour of a very small number of electrons, have not been ruled out.

## 2. What the paper establishes

- A stepped Hall resistivity that follows the field component normal to the cleaved plane (B-01, B-02).
- Quantum oscillations at about 2.9 T for field along the chain, with the quantum limit near 2.6 T (C-01, C-03).
- Negative magnetoresistance only for field along the current, starting after the last oscillation, and a low-field antilocalization cusp (D-01, D-07, D-09).
- A turnover of the longitudinal conductivity at a temperature-dependent field B1 (E-01).
- Zeeman-model calculations with gapped crossings for one field direction and a mirror-protected ring for the other (B-11, D-03). The paper states plainly that Landau levels are not in these calculations.
- The strong directionality argues against a disorder (charge-puddle) origin of the kind reported in ref. 54 (D-02).

## 3. Main problems

### 3.1 Critical

#### I-1: The stepped Hall effect is not shown to come from Berry curvature (B-09, B-10, B-06, B-07, B-03)

The calculation offered as support (Figs. 3d,e) puts E_F 0.02 eV from the crossings although Fig. 2c puts the node 0.14 eV below E_F. It gives about 140 S/cm at 4 T. The paper can reply that this is to be compared only with its scattering-independent term, ~169 S/cm, and the two do match in size. But that term has the opposite sign to the signal in Fig. 3c and is not fixed by the data (below), and taking it at face value leaves about nine tenths of the 1850 S/cm at 20 K, and hence most of the step, to a hopping part that is not calculated. Only two fields are computed, so no step is reproduced, and the assignment of stage I to a Landau band crossing E_F cannot be shown by a calculation without Landau bands. The effect of doping level is treated in Supplementary Note 10 and Fig. S12, not read here.

The scaling analysis does not help: the exponent is fixed at 1.6, and the curve in Fig. 3c meets σyy = 0 at a negative value, opposite in sign to the data. Refitting points read from the figure (calculation by this review):

| Fit | Constant term (S/cm) | Unweighted rms residual (S/cm) |
|---|---|---|
| σ^1.6 + c | about -200 | 24 |
| σ^1.92 + c (best) | about -40 | 9 |
| σ^2.0 + c | about -5 | 11 |

So "~169 S/cm scattering-independent contribution" is not determined by these data. The multi-band alternative is addressed only in the unread supplement, and a constant-density two-band fit would be expected to fail above the quantum limit anyway.

What would resolve it: a Landau-level calculation at the measured carrier density with an independently measured g_z that reproduces plateau fields and heights, and Hall data across samples of different density.

#### I-2: The negative magnetoresistance does not identify a chiral anomaly, and the ring is not shown to carry chirality (D-05, D-06, D-04)

The electrodes drawn across the full width in Fig. 3a would reduce current jetting, but the drawing is schematic and the contacts are on the top face. Longitudinal negative magnetoresistance also arises from current jetting, which needs a direct test [C-014, C-015], and, in the quantum limit the paper says it is in, from ionized-impurity scattering in an ordinary metal, which gives σ ∝ B^2 [C-016]: the form fitted in Fig. 5a. The paper's own Eq. (2) is linear in B, and the difference is put down to an unmeasured field dependence of the relaxation time. A narrow angular window (Fig. S13, unread) would not separate jetting from the anomaly.

The anomaly is then assigned to a Weyl nodal ring by treating opposite sides of the ring as Weyl pairs of opposite chirality. A mirror-protected line node carries a winding (Berry-phase) invariant [C-012]; point-like monopole charges are a different thing [C-013], and no Chern number or Landau spectrum is computed. By the paper's own magnetic-length criterion the two sides of the ring (about 0.003 A^-1 apart) are mixed above about 0.6 T.

What would resolve it: a squeeze test on several crystals and contact layouts; focused-ion-beam bars; a Landau-level calculation for the ring.

#### I-3: Node annihilation by magnetic tunnelling is not shown (E-08, E-02, E-03, E-04, E-05, E-06)

- The activated formula is fitted to single-temperature field sweeps with an unspecified Δ_T(B). The cited work obtains the gap from the temperature dependence at fixed field [C-006, C-007].
- The fitted gaps are 0.6, 2.2 and 4.4 meV at 4.2, 20 and 50 K, that is Δ_T/kBT = 1.7, 1.3, 1.0. A band gap set by the field should not track temperature (at 4.2 and 20 K, B1 is the same and Δ_T still rises nearly fourfold); a single-temperature exponential fit returns Δ of order kBT by construction.
- The node separation taken from B1 changes from 0.018 to 0.025 A^-1 between 4.2 and 50 K.
- The g factor (88.4) is chosen so that the calculated separation equals 0.018 A^-1, and the later statement that the calculation "also" gives 0.018 A^-1 at 22 T returns that input.
- The calculations have only a Zeeman term and cannot produce a tunnelling gap; the overlapping density-of-states humps in Figs. 5d,e are drawn.

What would resolve it: activated temperature dependence at fixed B above B1 with a temperature-independent Δ(B), and an orbital-field calculation with an independently calibrated g.

### 3.2 Major

#### I-4: Which Fermi level does the transport see? (A-02, A-03, A-04)

Calculation (this review): a 2.94 T frequency is an extremal area of 2.8e-4 A^-2. A node 0.14 eV below E_F with a velocity no larger than about 3.3 eV A gives at least 5.6e-3 A^-2, or 58 T, about 20 times more. The estimate assumes a roughly particle-hole-symmetric cone and velocities read from Fig. 2c to about 30%; a factor of 2 in velocity does not remove the gap. The ARPES surface may differ from the bulk, but then the statement that the transport probes "only Dirac bands" at that Fermi level is not shown. The statement that E_F moves toward the node with field has no calculation or data behind it.

#### I-5: The synthesis is stated more strongly than the parts (F-01, F-02)

"Realization of multiple Weyl modes" and "excellent coincidence" between theory and data summarise I-1 to I-4. The narrower statement that stands is that a Zeeman model predicts direction-dependent band features and the transport is strongly direction dependent.

## 4. Minor and cosmetic points

- A-01, A-05: the gapless point at x = 0.73 is not resolved in Fig. 2c; Methods puts the calculated gap closing at x = 0.78, not at the crystal's composition.
- B-05: no magnetization measurement on the crystals.
- B-08: the 20.8° "anomalous Hall angle" is σxy/σyy(0); ρyx/ρ from Fig. 3b and σyy of Fig. 3c would give a much larger deflection angle unless ρ along a differs strongly. State the inversion.
- C-02, C-06: Berry phase from three low Landau indices, with a convention ambiguity and a very large g.
- C-04: reference 43 (nonlinear Hall effect in WTe2) contains no Landau-index analysis.
- C-05: for B along b the cyclotron orbit lies in the plane normal to b, so the along-chain mass does not explain why oscillations appear only there.
- D-08: Eq. (2) omits the Fermi velocity.
- E-07: the mixing scale at 4 T is 0.008 A^-1, not 0.018 A^-1.
- E-09: the phase diagram rests on three temperatures.
- F-03: no remanent state is shown to support "non-volatile storage".
- Also: Figs. 4c and 5c give different WP2 separations at 4 T (about 0.118 and 0.140 A^-1; D-03). Methods writes V↓ = V↓ + B_ext with the same sign as V↑.

## 6. References

Record lookup: 58 of 61 references (those with a DOI on the publisher page) match, with no notices; 12, 30 and 36 were not checked. Read as arXiv copies: ref. 54 supports its use; refs. 9, 10, 18-21, 41, 42 support narrower or differently-conditioned statements; ref. 43 does not support the sentence on the 0.5 intercept; ref. 55 treats point Weyl nodes split from a Dirac node and does not support treating a line node as Weyl pairs. Ref. 36 (the origin of the n-type doping) [C-017] was not opened and stays unverified. Relevant work not cited: tests for current jetting [C-014, C-015].

## 7. Methods

- Sound: crystal growth and structural characterization are described; ARPES conditions and DFT settings are stated; the omission of Landau levels in the calculation is disclosed.
- Gaps: no carrier density or Fermi-surface consistency check; no current-distribution test; Hall subtraction, tensor inversion and the Δ_T(B) function not described; g calibrated on the compared quantity; crystal used for each figure not stated; data on request only.

## 8. What would settle the open questions

Smallest set for the Critical findings (first three):

1. Squeeze test and geometry variation for the longitudinal magnetoresistance, on several crystals.
2. Temperature-activated gap at fixed field above B1.
3. Hall density and angle-resolved quantum oscillations, then a Landau-level calculation at that E_F with independently measured g.
4. Doping or thickness series to test the AHE scaling over a decade in σ.
5. A computed Chern number or Landau spectrum for the ring.
6. Raw ρ tensors and fit parameters deposited.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: ideal Dirac semimetal with only Dirac bands at E_F | established in part |
| B-09: stepped Hall effect from Berry curvature of a gapped Weyl mode | not established |
| D-05: negative magnetoresistance is the chiral anomaly of a Weyl nodal ring | not established |
| E-08: its disappearance is annihilation of the Weyl nodes | not established |
| F-01: realization of multiple field-tuned Weyl modes | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Dirac phase at 73% I | 2 | Partially Supported | Minor | Medium |
| A-02 | Ideal Dirac semimetal | 2 | Partially Supported | Major | Medium |
| A-03 | Dirac point 0.14 eV below E_F | 2 | Partially Supported | Major | Medium |
| A-04 | E_F approaches the Dirac point with field | 2 | Unsupported | Major | High |
| A-05 | Calculated gap closing | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Two-stage Hall resistivity | 2 | Supported | none | Medium |
| B-02 | Collapse against Bz | 1 | Supported | none | High |
| B-03 | Multi-band origin excluded | 2 | Cannot Evaluate | Major | Low |
| B-04 | Steps persist to 300 K and 57 T | 3 | Cannot Evaluate | Minor | Low |
| B-05 | No magnetic domains | 1 | Partially Supported | Minor | Medium |
| B-06 | Steps come from hopping plus Berry terms | 2 | Unsupported | Major | High |
| B-07 | 169 S/cm scattering-independent part | 3 | Unsupported | Major | High |
| B-08 | Anomalous Hall angle 20.8° | 2 | Partially Supported | Minor | Medium |
| B-09 | Steps are Berry curvature of a gapped Weyl mode | 3 | Unsupported | Critical | Medium |
| B-10 | Stage I and II assigned from calculated AHC | 2 | Unsupported | Major | Medium |
| B-11 | Calculated gapped Weyl bands | 1 | Supported | none | Medium |
| C-01 | SdH frequency 2.94 T | 1 | Supported | none | Medium |
| C-02 | Non-trivial Berry phase | 2 | Partially Supported | Minor | Medium |
| C-03 | Quantum limit near 2.6 T | 1 | Supported | none | Medium |
| C-04 | Citation for 0.5 intercept | 1 | Unsupported | Minor | High |
| C-05 | SdH only for B∥b explained by chain-direction mass | 2 | Unsupported | Minor | High |
| C-06 | Berry phase from Dirac fermions at E_F | 2 | Partially Supported | Minor | Medium |
| D-01 | NMR only for B along the chain | 2 | Supported | none | High |
| D-02 | Charge puddles excluded | 2 | Supported | none | Medium |
| D-03 | Calculated nodal ring | 1 | Supported | none | Medium |
| D-04 | Ring points act as Weyl pairs | 3 | Unsupported | Major | Medium |
| D-05 | NMR is the chiral anomaly of the ring | 3 | Unsupported | Critical | Medium |
| D-06 | Anisotropy shows NMR is intrinsic | 2 | Cannot Evaluate | Major | Low |
| D-07 | NMR onset follows the quantum limit | 2 | Supported | none | Medium |
| D-08 | Linear-in-B law for the quantum limit | 1 | Partially Supported | Minor | High |
| D-09 | Low-field cusp is weak antilocalization | 1 | Supported | none | Medium |
| E-01 | Conductivity turns over at B1 | 2 | Supported | none | High |
| E-02 | Activated form reproduces data above B1 | 2 | Partially Supported | Major | High |
| E-03 | Fitted gaps support an opened gap | 3 | Unsupported | Major | High |
| E-04 | Node separation 0.018 A^-1 from B1 | 2 | Partially Supported | Major | High |
| E-05 | Calculated separation at 22 T matches | 3 | Unsupported | Major | High |
| E-06 | Effective g factor 88.4 and consistency | 2 | Unsupported | Major | High |
| E-07 | Only WP2 contributes | 2 | Partially Supported | Minor | Medium |
| E-08 | Loss of NMR is node annihilation | 3 | Unsupported | Critical | Medium |
| E-09 | Reversible phase diagram | 2 | Partially Supported | Minor | High |
| F-01 | Multiple Weyl modes realised | 3 | Partially Supported | Major | Medium |
| F-02 | Excellent theory-experiment coincidence | 2 | Unsupported | Major | High |
| F-03 | Device and spintronics outlook | 2 | Unsupported | Minor | Medium |
| F-04 | Scarcity of switchable Weyl modes | 1 | Supported | none | Low |
| F-05 | Weyl states from broken symmetry | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | D. T. Son and B. Z. Spivak, Chiral anomaly and classical negative magnetoresistance of Weyl metals, Phys. Rev. B 88, 104412 (2013) | full_text | confirmed |
| C-002 | S. Onoda, N. Sugimoto and N. Nagaosa, Intrinsic versus extrinsic anomalous Hall effect in ferromagnets, Phys. Rev. Lett. 97, 126602 (2006) | full_text | confirmed |
| C-003 | T. Miyasato et al., Crossover behavior of the anomalous Hall effect and anomalous Nernst effect in itinerant ferromagnets, Phys. Rev. Lett. 99, 086602 (2007) | full_text | confirmed |
| C-004 | Q. Ma et al., Observation of the nonlinear Hall effect under time-reversal-symmetric conditions, Nature 565, 337 (2019) | full_text | confirmed |
| C-005 | P. Kim, J. H. Ryoo and C.-H. Park, Breakdown of the chiral anomaly in Weyl semimetals in a strong magnetic field, Phys. Rev. Lett. 119, 266401 (2017) | full_text | confirmed |
| C-006 | B. J. Ramshaw et al., Quantum limit transport and destruction of the Weyl nodes in TaAs, Nat. Commun. 9, 2217 (2018) | full_text | confirmed |
| C-007 | C.-L. Zhang et al., Magnetic-tunnelling-induced Weyl node annihilation in TaP, Nat. Phys. 13, 979 (2017) | full_text | confirmed |
| C-008 | D. Vu et al., Thermal chiral anomaly in the magnetic-field-induced ideal Weyl phase of Bi1-xSbx, Nat. Mater. 20, 1525 (2021) | full_text | confirmed |
| C-009 | O. Breunig et al., Gigantic negative magnetoresistance in the bulk of a disordered topological insulator, Nat. Commun. 8, 15545 (2017) | full_text | confirmed |
| C-010 | J. Zhong et al., Coalescence of multiple topological orders in quasi-one-dimensional bismuth halide chains, Nat. Commun. 16, 1163 (2025) | full_text | confirmed |
| C-011 | R. Singha et al., Large nonsaturating magnetoresistance and signature of nondegenerate Dirac nodes in ZrSiS, Proc. Natl. Acad. Sci. 114, 2468 (2017) | full_text | confirmed |
| C-012 | A. A. Burkov, M. D. Hook and L. Balents, Topological nodal semimetals, Phys. Rev. B 84, 235126 (2011) | full_text | confirmed |
| C-013 | C. Fang, H. Weng, X. Dai and Z. Fang, Topological nodal line semimetals, Chin. Phys. B 25, 117106 (2016) | full_text | confirmed |
| C-014 | S. Liang et al., Experimental tests of the chiral anomaly magnetoresistance in the Dirac-Weyl semimetals Na3Bi and GdPtBi, Phys. Rev. X 8, 031002 (2018) | full_text | confirmed |
| C-015 | F. Arnold et al., Negative magnetoresistance without well-defined chirality in the Weyl semimetal TaP, Nat. Commun. 7, 11615 (2016) | full_text | confirmed |
| C-016 | P. Goswami, J. H. Pixley and S. Das Sarma, Axial anomaly and longitudinal magnetoresistance of a generic three-dimensional metal, Phys. Rev. B 92, 075205 (2015) | full_text | confirmed |
| C-017 | Z. Gong et al., Br-vacancies induced variable ranging hopping conduction in high-order topological insulator Bi4Br4, Small Methods, 2400517 (2024) | none | unverified |

## Appendix C: Limits of this review

- Supplementary Information (Figs. S1-S14, Notes) not read; arXiv has no ancillary files and the publisher's file host was refused by the session's network settings. The publisher's peer-review file was deliberately not opened.
- All outside sources were read as arXiv copies, by searching for the relevant passages; published versions were not opened. Ref. 36 [C-017, unverified] and the Onsager relation (textbook) were not opened, so citation verification is partial.
- Values read from plots carry the stated reading uncertainties; the refit of Fig. 3c uses digitized points and approximate error bars.
- No raw data were available.
