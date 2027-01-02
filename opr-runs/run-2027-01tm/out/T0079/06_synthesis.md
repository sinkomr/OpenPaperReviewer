# Review of "Defect-induced optical magnons and local magnetic correlations in MnSb2Te4"

| | |
|---|---|
| Paper | arXiv:2608.12505v1 |
| Notices on the paper | none found on the arXiv landing page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports inelastic neutron scattering on MnSb2Te4, a magnetic topological-insulator relative with many Mn/Sb antisite defects. The central physics stands: a gapless branch plus a broad gapped mode near 1.8 meV with the L dependence of an out-of-phase Mn-layer/antisite motion, an antiferromagnetic defect coupling several times the intrinsic exchange, and 30 K correlations along the second-neighbour Mn-Te-Mn bond. Two supporting analyses do not stand as written. The spin-dynamics simulations agree only qualitatively (ordered-state dispersion and the Néel temperature differ markedly), and the spin-stiffness formula is low by a factor of 2, so its stated agreement with experiment is not shown.

**In plain language.** Some manganese atoms in this crystal sit in the wrong layer, and they push their magnetic moments opposite to those in the main layer. Neutron measurements show this clearly. The computer simulation reproduces the broad picture but not the details, and one formula used to explain how fast the magnetic waves travel has an arithmetic error.

## 2. What the paper establishes

- Strong modulation along L with the period of the Mn-layer to Sb-layer spacing (B-01).
- A gapped mode near 1.8 meV above a gapless branch (B-02, B-03, B-05).
- AFM correlations between the layers that survive at 30 K (C-01), best matched by the second-neighbour, nearly 180° Mn-Te-Mn bond (C-02). A recalculation of three bond patterns for this review favours that bond.
- A defect coupling J′ of order 0.6–0.85 meV, roughly 7–10 times the in-plane ferromagnetic exchange (D-02, D-04), consistent with magnetization and with dimer spectroscopy in Sb2Te3.
- A spin-wave branch much stiffer than in MnBi2Te4 once MnBi2Te4's gap is allowed for (B-08).
- A second magnetic subsystem that dominates the energy scales in this compound (F-01).
- Done well: two orientations and two temperatures, stated integration ranges, an analytic tri-layer model whose dispersions reproduce, and simulations with explicit quenched disorder.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The stiffness formula is low by a factor of 2 (D-06)

The printed A/A0 = (3p² + 8pq|J′/J0|)/[6(p − 2q)] gives 0.5 for a defect-free layer, where it must give 1. Expanding the paper's own Eq. (C3) at small q gives a denominator of 3(p − 2q). With p = 0.588, q = 0.13 and |J′/J0| = 10 the ratio is 7.3, not 3.6, so the "good accordance" with an experimental ≈ 3, for which no method is given, is not shown. The authors could answer that A0 means measured MnBi2Te4, which its longer-range couplings (C-005) make stiffer than the nearest-neighbour A0; the corrected model is then about twice MnBi2Te4. That comparison is not the one the paper makes. The plotted curves of Fig. 4 follow Eq. (C3) and are not affected, and the expectation that J′ stiffens the branch survives. Resolving it needs a corrected expression, a defined A0 and stiffnesses extracted from data with a stated fit.

#### I-2: The simulations do not capture the excitations "accurately" (E-01, E-04)

In the ordered state the simulated low-energy ridge turns over near |K| ≈ 0.12 at about 0.7 meV, while the data rise to about 1.5 meV. The weak upper feature is near 1.4 meV against 1.8. The L modulation at 2 K is missing, and the order parameter vanishes near 12 K against 19 K. The 30 K maps agree better. The text's own wording, "reasonably good job", is closer to the figures than the abstract. Possible causes include the classical temperature and moment convention (my inference: an S(S+1)/S² factor of 1.4 would put TN near 17 K); the paper states no such settings.

![Fig. 1 panels (e)-(h): measured and simulated dispersions](figures/fig1_e-h.png)

*What to look at: top row data, bottom row simulation, same axes; compare how high the bright low-energy ridge rises. From Fig. 1 of Jaishi et al., arXiv:2608.12505v1; cropped to panels (e)-(h) and resized.*

## 4. Minor and cosmetic points

- The data-availability link is a placeholder, "[Link Here]" (A-04).
- 1 − p ≃ 3q is not pure antisite mixing, which requires 1 − p = 2q; the composition includes about 0.15 Mn vacancies per formula unit (A-03).
- The optic gap is 3J′S(p − 2q), not the field on the minority spin, which is 3J′pS = 3.3 meV (D-05).
- The gap is quoted as 1.5 and as 1.9 meV without definitions or errors (B-04).
- The attribution of the stiffening to defects rests on the model; the measured stiffnesses are not extracted (D-07).
- The simulation's larger stiffness is visible only by eye; none is extracted and J′ is not varied (E-04).
- Broadening is not compared with resolution (B-06); peff ≈ (2Hc)² has an unexplained factor (B-07).
- "Dimers are formed": the data show bond correlations and a continuum, not discrete dimer levels (C-03). Interstitial sites are not calculated (C-05).
- Fitted J0 and J′ carry statistical errors only (D-01).
- Simulated TN is not "comparable" (E-02); the upper branch in the simulation is weak and J′ is not scanned (E-03); the 2 K L cut does not show "good agreement" (E-05); the 30 K map is a consistency check of the assumed bond (E-07).
- Text swaps panels Fig. 1(c,d) and (e,f), and later calls (e,f) the simulation panels (B-09); the dimer factor should be 1 − cos(Q·R) (C-04); "J′ = 10×J0" has the wrong sign (E-08).
- The paper does not say whether the INS crystals are from the batch whose composition it uses (A-02, noted).

## 5. Concerns raised at intake

None: standard review.

## 6. References

Eight cited works were opened. C-003 (Islam), C-004 (Vaknin), C-001 (Lai), C-002 (Liu) and C-008 (Murakami, via a fetch sub-agent) support their use. The MnBi2Te4 and MnBi4Te7 couplings (C-005, C-006, C-007) support "similar J0" in part: 0.09–0.11 meV against the fitted 0.075 meV. All were read as preprints or author manuscripts.

## 7. Methods

The neutron measurement and analytic model are broadly sound. Missing: energy resolution, background treatment, linewidths, composition of the measured crystals, simulation conventions and a data deposit.

## 8. What would settle the open questions

1. Corrected stiffness formula, a defined A0 and a stated fit of both measured stiffnesses (I-1).
2. Fitted dispersions and L cuts from simulation overlaid on data, with spin length, temperature and broadening conventions (I-2).
3. Constant-Q cuts with widths and resolution.
4. A quantitative fit of the Q map with several bond vectors.
5. Composition of the INS crystals and a working data link.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: disordered sublattices and strong AFM coupling give an optical magnon | established |
| B-03: optical magnon branch observed | established |
| C-01: AFM correlations persist above TN | established |
| C-02: linear Mn-Te-Mn bonds mediate the coupling | established |
| D-02: defect exchange nearly ten times intrinsic | established |
| E-01: simulations accurately capture excitations | established in part |
| F-01: defects form a dominant second magnetic subsystem | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | A-type order, TN = 19 K | 1 | Supported | none | High |
| A-02 | Composition of the AFM sample | 1 | Supported | none | High |
| A-03 | "Pure antisite mixing with 1 − p ≃ 3q" | 1 | Contradicted | Minor | High |
| A-04 | Data openly available | 1 | Contradicted | Minor | High |
| B-01 | Modulation along L | 1 | Supported | none | High |
| B-02 | Disordered sublattices, strong AFM coupling, optical magnon | 2 | Supported | none | Medium |
| B-03 | Optical magnon branch observed | 2 | Supported | none | Medium |
| B-04 | Gap value | 1 | Partially Supported | Minor | High |
| B-05 | Gapless branch broadening above Hc ≈ 0.2 | 1 | Supported | none | Medium |
| B-06 | Crossover to disorder-dominated excitations | 2 | Partially Supported | Minor | Medium |
| B-07 | Effective spin concentration 0.16 | 2 | Unsupported | Minor | Medium |
| B-08 | MBT much less stiff, large gap | 2 | Supported | none | Medium |
| B-09 | Panel assignment of the L− cut | 1 | Contradicted | Cosmetic | High |
| C-01 | AFM correlations persist above TN | 1 | Supported | none | High |
| C-02 | Linear Mn-Te-Mn bond identified | 2 | Supported | none | Medium |
| C-03 | Isolated-dimer language | 2 | Partially Supported | Minor | High |
| C-04 | Dimer structure-factor formula | 1 | Contradicted | Cosmetic | High |
| C-05 | Defects on the Sb site | 1 | Partially Supported | Minor | Medium |
| C-06 | No discrete dimer levels | 1 | Supported | none | Medium |
| D-01 | Fitted J0 and J′ | 2 | Partially Supported | Minor | Medium |
| D-02 | Defect exchange nearly ten times the intrinsic one | 2 | Supported | none | Medium |
| D-03 | J0 similar to MBT and MnBi4Te7 | 1 | Supported | none | Medium |
| D-04 | J′ agrees with other determinations | 1 | Supported | none | Medium |
| D-05 | What the optic gap is | 1 | Contradicted | Minor | High |
| D-06 | Stiffness ratio agrees with experiment | 2 | Contradicted | Major | Medium |
| D-07 | Stiffening driven by defects | 2 | Partially Supported | Minor | Medium |
| E-01 | LLD accurately captures the excitations | 2 | Partially Supported | Major | High |
| E-02 | Simulated TN comparable with measurement | 1 | Contradicted | Minor | High |
| E-03 | LLD captures the optical branch and requires J′ = 0.75 | 2 | Partially Supported | Minor | Medium |
| E-04 | LLD shows a larger stiffness than MBT | 2 | Partially Supported | Minor | Medium |
| E-05 | Good agreement along (0,0,L) at 2 K | 2 | Partially Supported | Minor | Medium |
| E-06 | 30 K correlations peak at L = 5.5 | 1 | Supported | none | Medium |
| E-07 | LLD supports dimer-like states | 2 | Partially Supported | Minor | Medium |
| E-08 | Simulation parameters | 1 | Contradicted | Cosmetic | High |
| F-01 | Second magnetic subsystem | 2 | Supported | none | Medium |
| F-02 | Linear-bond dimers in SnTe and Sb2Te3 | 1 | Supported | none | High |
| F-03 | Defect-induced interlayer coupling is FM | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lai et al., PRB 103, 184429 | full_text | confirmed |
| C-002 | Liu et al., PRX 11, 021033 | full_text | confirmed |
| C-003 | Islam et al., Adv. Mater. 35, 2209951 | full_text | confirmed |
| C-004 | Vaknin et al., PRB 101, 140406 | full_text | confirmed |
| C-005 | Li et al., PRB 104, L220402 | full_text | confirmed |
| C-006 | Li/Yan et al., PRL 124, 167204 | full_text | confirmed |
| C-007 | Li et al., PRB 111, 064418 | full_text | confirmed |
| C-008 | Murakami et al., PRB 100, 195103 | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data; values from figures are by eye or pixel reading (about ± 0.1–0.15 meV, ± 1 K). Colour saturation limits reading of the simulated maps.
- The MnBi2Te4 stiffness used for B-08, D-06 and E-04 is computed from the couplings of C-005, not fitted to this paper's data.
- Bond-pattern comparison is visual, with no fit; the Sb-layer height (0.092c) is taken from the paper's L = 11 minimum and typical structure parameters.
- Published versions of the cited works were not opened. C-008 was read through a web-fetch sub-agent whose model is not reported.
- The remark on classical temperature scaling is not checked against a source.
- No search for uncited related work was made.
