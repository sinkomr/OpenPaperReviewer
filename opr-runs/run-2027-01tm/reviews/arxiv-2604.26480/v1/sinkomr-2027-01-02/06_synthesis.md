# Review of "Large magnetoresistance and weak-antilocalization in the nodal-line semimetal VP2"

| | |
|---|---|
| Paper | arXiv:2604.26480v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports VP2 crystals with a resistivity minimum, a magnetoresistance (MR) of about 170 % at 40 K and 9 T that is linear at high field, and DFT nodal lines, and reads the low-field data as weak antilocalization (WAL). The resistivity, susceptibility and MR measurements stand, as does the fit of the resistivity upturn. The WAL claim does not: the low-field effect is hundreds of times larger than quantum interference gives in a bulk conductor and is as strong at 40 K as at 2 K. In addition, the conductivity curves used for the WAL and two-carrier fits (Fig. 3(f)-(h)) do not follow from the plotted resistivities. The Hall data show multiband conduction but do not test the nodal-line topology, the simulated anisotropy is far weaker than measured, and the stated impurity fraction is ten times what the quoted Curie constant gives.

**In plain language.** The crystals were made and their electrical resistance rises strongly in a magnetic field; that part is well shown. The paper's explanation that a quantum-wave effect causes the low-field behaviour is not supported by its own data. Several numbers and graphs disagree with one another and need to be checked.

## 2. What the paper establishes

- Single crystals of VP2 with the expected structure and composition (A-02), with RRR about 2.1 (A-03).
- A resistivity minimum near 46 K (C-01), well described by the Kondo-type expression with the printed parameters (C-02), and a Curie tail in χ(T) with C and χ0 that reproduce the curve (C-05, C-06).
- Large, linear MR without saturation up to 9 T, about 172 % at 40 K (D-01, D-04, D-05), with a strong dependence on field direction (E-01).
- PBE calculations giving electron and hole pockets (B-01, B-05) and open nodal lines without spin-orbit coupling (B-03), consistent with the earlier catalogue entry (B-06).
- The method point that WAL can affect Hall data only with more than one carrier type (F-07).

## 3. Main problems

### 3.1 Critical

#### I-1: Weak antilocalization is not what the data show (F-02, G-02)

Fig. 3(g) has Δσ of about −1e3 S/cm at 1 T. Quantum interference in a 3D conductor is of order e²/(8π²ħ l_B) per channel, a few S/cm at 1 T; Eq. (5) of Lu and Shen [C-010] with unlimited phase length gives 0.4-1.4 S/cm per valley for mean free paths of 10-94 nm, and Salawu et al. [C-007] give the same N/l_B scaling. This calculation is the review's estimate; even one two-dimensional channel per 0.4-0.6 nm of thickness would give under 100 S/cm. The low-field effect also does not weaken on warming: MR at 1 T is about 25 % at both 2 and 40 K (Fig. 3(b)), and the Kohler curves coincide (Fig. 3(d)). The coexistence of moments and WAL (G-02) therefore has no basis. What would resolve it: Δσ(B,T) from corrected data with lϕ(T) and a channel count.

### 3.2 Major

#### I-2: Hall data are not evidence for a type-II nodal line (G-01)

Positive, slightly nonlinear ρyx (Fig. 3(e)) fits more than one carrier with holes dominant, as any electron-hole metal would. No Berry phase, tilt or pocket density is extracted. The abstract says the Hall measurements evidence a type-II nodal-line semimetal; the Conclusions attach them to the coexisting electron and hole pockets, and that narrower statement stands. Photoemission or quantum oscillations would test the topological one.

#### I-3: Conductivity tensor and two-carrier fit (F-01, F-08, F-09)

Fig. 3(f) gives σxx(2 K, 0 T) = 1.64e4 S/cm (61 µΩ cm); Figs. 2(a) and 3(a) give 101 µΩ cm. At 300 K the values are 84 and 213 µΩ cm. The Hall-angle tangent from Figs. 3(h)/3(f) at 2 K, 4 T is 0.19; from Figs. 3(e) and 3(a)-(c) it is about 0.04. The printed fit parameters give σ(0) of about 10^-38 S/cm; they match Fig. 3(f) only if the densities are of order 10^19 cm^-3 (not 10^-19) and the mobilities are in m²/(V s). The Hall nonlinearity is assigned to WAL without showing that an ordinary two-band fit fails. What would resolve it: the raw ρxx(B), ρyx(B) and refits.

#### I-4: The HLN fit (F-03, F-04, F-06)

A 2D formula is applied to a bulk conductivity. The prefactor printed in Eq. (4) is 2π times the usual one; the printed α = 1.7e9 and lϕ = 36 nm give about 1.8e5 S/m at 3 T against 2.8e5 S/m in Fig. 3(g). α then has units of inverse length, so comparing it with α ∼ 1 says nothing about channel number. The −ln B form is taken from a theory for torus-shaped Fermi surfaces [C-001] that the paper says does not apply; the precedents it cites in other materials do not show 2D diffusion here.

#### I-5: Simulations and the high-field mechanism (E-04, E-06, E-07)

Fig. 4(c) gives a 0°/90° ratio of about 1.2; the data give 3.5 (Fig. 4(b)) or 2.2 (Fig. 4(a)). A constant-τ calculation that misses the low-field shape does not identify another mechanism. The MR's angle dependence and the 2-40 K Kohler collapse do support an orbital, Lorentz-force part; that narrower statement stands.

#### I-6: "Type-II nodal-line semimetal" (B-02)

The nodal lines exist in the calculation without SOC; with SOC the paper says they are gapped. The tilt that defines type-II is not shown. Wang et al. [C-002] use "type-II" for surface Dirac cones in Nb and Ta compounds.

#### I-7: Impurity fraction and species (C-09, C-10)

C = 8.37e-4 emu K/mol divided by 0.375 emu K/mol for S = 1/2, g = 2 is 0.22 %, not 2.24 %. The same formula reproduces the 0.34 % of the group's VAs2 paper [C-003]. V4+, S = 1/2 and the interstitial site are assumed; a Curie tail does not identify them.

#### I-8: Kondo assignment (C-03)

The fit is good and moments are present. Temperature-dependent carrier density or mobility in a multiband metal is not excluded, and no measurement isolates spin scattering. The upturn is consistent with Kondo scattering; that is the supported form.

## 4. Minor and cosmetic points

- A-01: "high quality" is not quantified.
- A-04: reference [28], cited for the TaAs2 RRR, is a review on tendinopathy [C-005].
- B-04: the TCI state is carried over from Nb and Ta compounds.
- C-04: the VAs2 paper used a Hamann expression, not Eqs. (2)-(3).
- C-07: θ must be −13.6 K for the printed formula; it is not a "Curie temperature".
- C-08: 1/χ is curved, not linear.
- D-02: MR peaks (28-40 K) and the zero-field resistivity minimum (46 K) differ.
- D-03: normalized MR curves separate at high temperature; inset axis reads MR(T)/MR(2K).
- D-06: Fig. 3(d) abscissa is twice B/ρ0.
- D-07: the extended Kohler test is not shown.
- E-02: 90° MR differs between Fig. 4(a) (about 64 %) and 4(b) (40 %); 2 K and 10 K are both stated; a 60° curve is listed but absent.
- E-03, E-05: Fermi-surface geometry and calculated linearity are supported only qualitatively.
- F-05: √B is the 3D weak-localization law in [11], not antilocalization.
- G-03: RPtBi is a loose analogy. G-04: topological transport with impurities is not yet demonstrated.
- Fig. 1(c) EDS inset is labelled "As%"; Fig. 4(a) lower radial axis is at half scale.

## 6. References

Supported: [27], [33]; [45] and [44] for method (the latter from its abstract). In part: [13], [46]. Not supporting the use made: [28] (different subject), [20] for the Kondo model, [11] for the √B statement. Not read: [42]. Other references were not deep-read.

## 7. Methods

Growth and phase identification are adequate (number of crystals missing). The susceptibility fit reproduces the data but the conversion to concentration is wrong. The transport processing is the weakest point: panels disagree and symmetrization is not described. The band setup is described; the transport simulation lacks τ, SOC choice and chemical potential. Fit uncertainties and a data statement are missing.

## 8. What would settle the open questions

Smallest set for the Critical finding: items 1-2; item 3 settles I-2.

1. Raw ρxx(B), ρyx(B), geometry and crystal identity for every panel; regenerate Fig. 3(f)-(h).
2. Δσ(B,T) from 2 to 40 K with a 3D analysis, lϕ(T), channel count, and an ordinary multiband fit for comparison.
3. Photoemission or quantum-oscillation evidence for the band crossing, or removal of the Hall-evidence statement.
4. Calculated and measured MR(θ, B) on one scale, with τ, SOC and chemical potential.
5. M(H) at 2 K, trace analysis, and corrected impurity fraction.
6. Crystals with different moment content to test the Kondo assignment.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: type-II nodal-line semimetal from calculations | established in part |
| C-03: Kondo effect from magnetic impurities | established in part |
| C-10: V4+, S = 1/2 impurities | established in part |
| D-04: linear, non-saturating high-field MR | established |
| D-05: 170 % at 40 K, 9 T | established |
| E-07: orbital MR set by electronic structure, shown by anisotropy and simulation | established in part |
| F-02: weak antilocalization at low field | contradicted |
| G-01: Hall data evidence the nodal line | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | high-quality single crystals | 1 | Partially Supported | Minor | High |
| A-02 | structure and lattice parameters | 1 | Supported | none | Medium |
| A-03 | RRR and comparison | 1 | Supported | none | Medium |
| A-04 | TaAs2 RRR cited to [28] | 1 | Unsupported | Minor | High |
| B-01 | Fermi-surface pockets | 1 | Supported | none | Medium |
| B-02 | type-II nodal-line semimetal from calculations | 2 | Partially Supported | Major | Medium |
| B-03 | nodal-line geometry without SOC | 2 | Supported | none | Medium |
| B-04 | SOC gaps the lines and gives a TCI | 2 | Partially Supported | Minor | Medium |
| B-05 | semimetal with electron and hole pockets | 1 | Supported | none | Medium |
| B-06 | initial prediction cited to [27] | 1 | Supported | none | High |
| C-01 | resistivity minimum | 1 | Supported | none | High |
| C-02 | Kondo-model fit | 1 | Supported | none | High |
| C-03 | Kondo effect in ρxx(T) | 2 | Partially Supported | Major | Medium |
| C-04 | model as used for VAs2 | 1 | Contradicted | Minor | High |
| C-05 | no transition, χ upturn | 1 | Supported | none | High |
| C-06 | Curie constant and χ0 | 1 | Supported | none | High |
| C-07 | θ = +13.6 K | 1 | Contradicted | Minor | High |
| C-08 | linear 1/χ | 1 | Contradicted | Minor | High |
| C-09 | impurity fraction 2.24 % | 2 | Contradicted | Major | High |
| C-10 | V4+, S = 1/2 interstitial species | 2 | Partially Supported | Major | High |
| D-01 | field dependence of ρ(T) | 1 | Supported | none | High |
| D-02 | MR maximum at the resistivity minimum | 1 | Partially Supported | Minor | High |
| D-03 | same temperature dependence above 1 T | 1 | Partially Supported | Minor | High |
| D-04 | linear, non-saturating high-field MR | 1 | Supported | none | High |
| D-05 | 170 % at 40 K, 9 T | 1 | Supported | none | High |
| D-06 | Kohler's rule fails | 1 | Partially Supported | Minor | High |
| D-07 | extended Kohler fails and implies another mechanism | 1 | Unsupported | Minor | Medium |
| E-01 | twofold angular symmetry | 1 | Supported | none | High |
| E-02 | 140 % and 40 % at 0° and 90° | 1 | Partially Supported | Minor | Medium |
| E-03 | high-field transport set by FS geometry | 2 | Partially Supported | Minor | Medium |
| E-04 | calculated anisotropy agrees well | 2 | Contradicted | Major | High |
| E-05 | calculated MR linear at high field | 2 | Partially Supported | Minor | Medium |
| E-06 | low-field mismatch confirms another mechanism | 2 | Unsupported | Major | Medium |
| E-07 | high-field MR is orbital and set by electronic structure | 2 | Partially Supported | Major | Medium |
| F-01 | conductivity tensor from the data | 1 | Contradicted | Major | High |
| F-02 | low-field conductivity shows weak antilocalization | 2 | Contradicted | Critical | High |
| F-03 | HLN fit values | 2 | Contradicted | Major | High |
| F-04 | large α means many bulk channels | 2 | Unsupported | Major | High |
| F-05 | what Chen et al. predict | 1 | Contradicted | Minor | High |
| F-06 | using −ln B for VP2 | 2 | Unsupported | Major | Medium |
| F-07 | WAL affects Hall data only with more than one carrier | 1 | Supported | none | Medium |
| F-08 | two-carrier fit parameters | 1 | Contradicted | Major | High |
| F-09 | Hall nonlinearity is due to WAL | 2 | Unsupported | Major | High |
| G-01 | Hall data evidence the type-II nodal line | 2 | Partially Supported | Major | Medium |
| G-02 | moments and WAL coexist | 2 | Unsupported | Major | High |
| G-03 | RPtBi support | 1 | Partially Supported | Minor | Medium |
| G-04 | platform for topology with magnetic impurities | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | W. Chen et al. (doi:10.1103/PhysRevLett.122.196603) | full_text | confirmed |
| C-002 | B. Wang et al. (doi:10.1103/PhysRevB.100.205118) | full_text | confirmed |
| C-003 | S. Chen et al. (doi:10.1088/0256-307X/38/1/017202) | full_text | confirmed |
| C-004 | T. Zhang et al. (doi:10.1038/s41586-019-0944-6) | full_text | confirmed |
| C-005 | D. Challoumas et al. (doi:10.12703/b/9-16) | abstract | confirmed |
| C-006 | D. Goldhaber-Gordon et al. (doi:10.1103/PhysRevLett.81.5225) | full_text | confirmed |
| C-007 | Y. A. Salawu et al. (doi:10.1038/s41598-022-06776-6) | full_text | confirmed |
| C-008 | D. M. Vu et al. (doi:10.1103/PhysRevB.100.125162) | abstract | confirmed |
| C-009 | J. Chen et al. (doi:10.1063/1.5143990) | abstract | confirmed |
| C-010 | H.-Z. Lu and S.-Q. Shen et al. (doi:10.1103/PhysRevB.92.035203) | full_text | confirmed |
| C-011 | S. Hikami et al. (doi:10.1143/PTP.63.707) | metadata | unverified |
| C-012 | J. Xu et al. (doi:10.1103/PhysRevX.11.041029) | abstract | confirmed |
| C-013 | JCGM (doi:10.59161/JCGM100-2008E) | metadata | unverified |
| C-014 | M. D. Wilkinson et al. (doi:10.1038/sdata.2016.18) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material exists; no raw data were available. Values from figures carry reading uncertainties of a few percent.
- Most sources were read as arXiv versions. [28], [44], [46] were read as abstracts; [42] was not opened; [38] only in its opening.
- The F-02 size argument is an order-of-magnitude estimate from a Weyl-semimetal formula, not a calculation for VP2.
- The number of crystals is unknown; panels may come from different crystals.
- References not on the reading list were at most checked by record.
