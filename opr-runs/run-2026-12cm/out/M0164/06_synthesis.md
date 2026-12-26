# Review of "Structural and Magnetic Properties of the Quasi-Two-Dimensional Cu-Based Square-Lattice Compound (CsCl)2Cu(VO3)2"

| | |
|---|---|
| Paper | arXiv:2612.24050, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that (CsCl)2Cu(VO3)2 is a layered Cu2+ magnet with ferromagnetic in-plane interactions, a tetragonal-to-orthorhombic transition near 146 K, and two magnetic transitions, with A-type antiferromagnetic order of 0.82 µB at 50 mK. The structural transition, the net ferromagnetic exchange, correlations developing on a scale of about 8 K, the low-temperature A-type order and the existence of a second transition inside an ordered state hold. Two points matter most. The orbital assignment conflicts with the paper's own bond lengths and g-factors: read from those data, the Cu hole orbitals stand perpendicular to the layers, apparently in alternation, which is a natural explanation of the ferromagnetism that the paper does not use. And the onset of long-range order at 2.8 K is not shown by the neutron and muon data cited for it.

**In plain language.** The material does behave like a stack of weakly coupled magnetic sheets whose neighbouring sheets point in opposite directions at very low temperature. Some of the temperatures and microscopic explanations given for this are less secure than stated. One description of how the copper electrons are arranged appears to be the wrong way round.

## 2. What the paper establishes

- A structural transition near 140-150 K that makes two kinds of Cu layer (A-01, A-02), seen in peak splitting, heat capacity and THz spectra (A-09).
- Net ferromagnetic exchange with θCW ≈ 7-8 K, supported by susceptibility, saturation and ESR intensity (B-01 to B-03, D-08).
- Short-range correlations and slowing spin fluctuations developing gradually on a scale of about 8 K: zero-field Cm, low-field ESR linewidth and µSR relaxation (C-02, G-01).
- Two low-field anomalies suppressed by about 2 kOe (B-05, B-06), a λ peak at 1.5 K (C-01) and broad magnetic heat capacity above it (C-02).
- At 50 mK, A-type order with a moment of about 0.8 µB per Cu (E-02, E-04, G-06), and a second transition inside a state that already has static k = 0 order (E-06, E-07).
- Methods done well: the multi-technique coverage on the same compound, single-exponential 133Cs recovery curves over about two decades, a temperature series of neutron data down to 50 mK, and the paper's own caution that the Bessel line shape and order-parameter fits are phenomenological.

## 3. Main problems

No finding is Critical.

### 3.2 Major

#### I-1: The orbital picture is inconsistent with the paper's own structure and g-factors (D-07, with A-04)

The paper describes nearly planar CuCl4 units in the layer (supp. I) and places the dx2−y2 orbital in that plane (supp. VII). From Table I, each Cu has two O at 1.92 Å along ±c, two Cl at 2.26-2.31 Å and two Cl at 3.19-3.52 Å, the last four in the layer (Fig. S2d gives the same pattern). The short-bonded square is CuO2Cl2, perpendicular to the layer. The ESR g-factors, g∥c = 2.035 and g⊥c = 2.208 (Fig. S9c), have the smallest value along c, whereas a dx2−y2 hole in the layer would give the largest. Long axes alternating between two in-plane directions would give g∥c ≈ 2.04 and, after exchange averaging, a long-axis g of about 2.38. The square-lattice ferromagnet K2CuF4 shows the same pattern, g = 2.08 normal to the layer and 2.30 in it [C-004], and the paper's own Ref. [11] attributes ferromagnetism in its CuCl4 layers to alternating long and short bonds at neighbouring Cu sites [C-002]. The headline results do not use the assignment, but it fixes the exchange paths behind the paper's central question of why this Cu square net is ferromagnetic. **Resolve with:** the orbital assignment restated from the bond lengths, angle-dependent ESR, and a DFT+U orbital occupation.

#### I-2: The onset of long-range order at 2.8 K is not shown by the probes named (E-05)

Neutron data stop at 2.2 K (≈0.3 µB) and resume at 4 K (zero); Fig. 10 marks the gap "putative" and draws TN1 near 2.56 K. µSR frequencies above about 2.1 K are consistent with zero within their error bars (Fig. 12). Heat capacity has no feature at 2.8 K (C-03). Only the 50 Oe susceptibility marks 2.8 K. What holds: antiferromagnetically stacked Bragg intensity up to at least 2.2 K and static fields below about 2.3-2.6 K. **Resolve with:** powder neutron points and transverse-field µSR volume fraction between 2.2 and 3 K.

## 4. Minor and cosmetic points

- A-04: the Cl-bridged quasi-square net stands, but each Cu has two short and two long Cu-Cl bonds, so the units are not planar CuCl4 squares (see I-1).
- A-10: the EDS table does not support the stoichiometry (Cu 15.82 at.% against 7.69 nominal; Cu/Cs = 1.01 against 0.5). Diffraction and a saturation moment near g/2 per Cu support the composition, so other conclusions stand; a WDS or ICP measurement is needed.
- D-02: the departure from K-χ linearity is what saturation at the NMR field predicts (about 1.8 % and 3.1 % with demagnetization, against 1.9 % and 3.2 % observed; low-field χ would give 8 % and 15 %). Plot K against M/H at the NMR field.
- D-03: the 1/T1 suppression is measured at 64 kOe, where gµBH/kB ≈ 9 K, and an activated field gap fits it; it is not independent evidence of zero-field correlations.
- E-03: the b-axis direction rests on two of four irreducible representations (χ² 4.13 against 4.36); ferromagnetic layers and A-type stacking do not depend on it.
- A-03: distortion values of Fig. 2c are not reproduced from the quoted distances; the ≈6 % distortion already exists above Ts.
- A-05: angle-distance pairing in Sec. III A is inverted; the 3.315 Å bond does not close the triangle (coordinates give 3.19 Å).
- A-07: Ts is given as 146 K and as 140 K.
- A-08: the release of the Cu1 distortion rests on scattered points.
- A-12: Tables I and II carry identical refinement statistics.
- A-13: layer spacing is c/4 = 8.68 Å, not 9.14 Å as labelled.
- B-04: the Fig. 3b inset shows split branches; magnet remanence is one possible cause.
- B-07: ZFC/FC stops at 1.8 K, above TN2.
- C-03: the broad heat-capacity maximum is at 3.5 K, not 2.8 K.
- C-04: entropy (89 %) depends strongly on the lattice model; changing θE2 by its quoted ±2 K alone shifts it by ±8-9 % of R ln 2.
- C-05: the T^1.8 law spans less than a factor of 2 in T.
- D-01: shift sign convention differs between Eq. 2, Fig. S7 and Eq. 4.
- D-04: an activated form competes with the quoted power laws.
- D-06: the ESR line splits in two; platelet demagnetization can give the field shifts.
- E-08: the constant background in the order-parameter fit absorbs the upper phase.
- F-01: the 2.6 K onset is not resolved by fitted frequencies.
- F-02: f1 is not monotonic below 1.1 K.
- F-03: Fig. 12c fits points that supp. IX says were excluded; β = 0.4 for f1 does not agree with NPD.
- F-06: the source-limit explanation of the low-temperature frequencies is untested.
- G-04: Ref. [11] gives ordering at around 10 K; 7 K is its χT peak [C-002].
- Cosmetic, without claim ids: "Figure Sx(b)"; "sim2.6 K"; "8,K"; "asigned assigned"; "Cl-Cu-Cl" for Cu-Cl-Cu in supp. I.

## 6. References

[10] supports the general covalency mechanism, for chain geometries (C-001). [11] reports ferromagnetic order at around 10 K, not the 7 K the paper quotes; it also gives alternating long and short bonds as the ferromagnetic route (C-002). [12] supports prior synthesis at abstract level (C-003). The paper does not discuss the alternating-orbital ferromagnetism known from K2CuF4 (C-004) and named in its own Ref. [11], which bears directly on its mechanism. Other records match; [22] carries two corrections, not relevant to the use made of it.

## 7. Methods

Structure: transition well shown; refinement statistics and EDS need repair. Magnetometry: sound for θ and saturation; platelet demagnetization untreated. Heat capacity: magnetic part is a small difference from a large model lattice term near 15 K. NMR and ESR: good data, field effects not separated from correlation effects. Neutrons: A-type order secure, direction and onset not. µSR: static fields shown, no volume fraction or parameter table. No data or code statement beyond the neutron data DOI.

## 8. What would settle the open questions

1. Restate the orbital assignment from the bond lengths; DFT+U and angular ESR (smallest set for I-1; no new sample needed for DFT).
2. Neutron and transverse-field µSR points at 2.2-3 K (I-2).
3. Replot K against M/H at the NMR field, and measure 1/T1 at ≤10 kOe.
4. All irreducible representations refined (existing data).
5. WDS or ICP composition.
6. CIF files, per-dataset refinement statistics, lattice-model spread for the entropy.

There are no Critical findings; items 1 and 2 address the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: transition near 146 K | established |
| A-02: two inequivalent Cu networks | established |
| B-01: ferromagnetic interactions, θCW ≈ 7.7 K | established |
| E-04: A-type order, 0.82 µB at 50 mK | established |
| E-05: long-range order sets in at 2.8 K | established in part |
| E-07: order-order transition at 1.5 K | established |
| G-01: correlations and slow dynamics from about 8 K | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Structural transition | 1 | Supported |  | High |
| A-02 | Two inequivalent Cu layers | 1 | Supported |  | High |
| A-03 | Size of the Cu-net distortion | 2 | Partially Supported | Minor | High |
| A-04 | CuCl4 square-planar description | 2 | Partially Supported | Minor | High |
| A-05 | Bridge angles and distances | 1 | Partially Supported | Minor | High |
| A-06 | Orthorhombicity | 1 | Supported |  | High |
| A-07 | Transition temperature in the body text | 1 | Partially Supported | Minor | High |
| A-08 | Cu1 net distortion released | 2 | Partially Supported | Minor | Medium |
| A-09 | THz modes | 1 | Supported |  | Medium |
| A-10 | EDS stoichiometry | 1 | Contradicted | Minor | High |
| A-11 | Crystal faces | 1 | Supported |  | High |
| A-12 | Rietveld refinements | 1 | Partially Supported | Minor | High |
| A-13 | Interlayer spacing and 2D character | 1 | Partially Supported | Minor | High |
| B-01 | Ferromagnetic interactions, θCW | 1 | Supported |  | High |
| B-02 | Effective moments | 1 | Supported |  | High |
| B-03 | Saturation at 2 K | 1 | Supported |  | High |
| B-04 | Absence of hysteresis | 1 | Contradicted | Minor | Medium |
| B-05 | Two anomalies | 1 | Supported |  | High |
| B-06 | Field suppression | 1 | Supported |  | High |
| B-07 | No spin freezing | 1 | Partially Supported | Minor | High |
| C-01 | λ anomaly | 1 | Supported |  | High |
| C-02 | Broad magnetic heat capacity | 2 | Supported |  | Medium |
| C-03 | Feature at TN1 | 1 | Contradicted | Minor | High |
| C-04 | Entropy recovery | 2 | Partially Supported | Minor | Medium |
| C-05 | T^1.8 law | 2 | Unsupported | Minor | High |
| D-01 | Hyperfine couplings | 1 | Partially Supported | Minor | High |
| D-02 | Deviation from K-χ linearity | 2 | Unsupported | Minor | High |
| D-03 | 8 K scale from 1/T1 | 2 | Partially Supported | Minor | High |
| D-04 | Power-law exponents | 2 | Partially Supported | Minor | Medium |
| D-05 | No anomaly at TN in NMR | 1 | Supported |  | Medium |
| D-06 | ESR line shape below 8 K | 2 | Partially Supported | Minor | Medium |
| D-07 | Orbital ground state from g-factors | 2 | Contradicted | Major | High |
| D-08 | ESR Curie-Weiss temperature | 1 | Supported |  | Medium |
| E-01 | 4 K nuclear refinement | 1 | Supported |  | Medium |
| E-02 | k = 0 indexing | 1 | Supported |  | Medium |
| E-03 | Moment direction b | 2 | Partially Supported | Minor | Medium |
| E-04 | Low-temperature structure and moment | 2 | Supported |  | Medium |
| E-05 | Onset of long-range order at TN1 | 2 | Partially Supported | Major | High |
| E-06 | Moment plateau above TN2 | 1 | Supported |  | Medium |
| E-07 | Order-order transition at TN2 | 2 | Supported |  | Medium |
| E-08 | Order-parameter fit | 1 | Partially Supported | Minor | High |
| F-01 | µSR static fields | 2 | Partially Supported | Minor | Medium |
| F-02 | Frequencies decrease continuously | 1 | Partially Supported | Minor | High |
| F-03 | f2 exponent agrees with NPD | 2 | Unsupported | Minor | High |
| F-04 | Slow fluctuations near TN1 | 1 | Supported |  | Medium |
| F-05 | Nuclear dipolar regime | 1 | Supported |  | High |
| F-06 | Low-temperature frequencies attributed to the source | 2 | Unsupported | Minor | Medium |
| G-01 | 8 K correlation onset and slow dynamics | 2 | Supported |  | Medium |
| G-02 | Mechanism of ferromagnetism | 2 | Supported |  | Medium |
| G-03 | Covalency mechanism from Ref. 10 | 1 | Supported |  | High |
| G-04 | (3-FbaH)2CuCl4 ordering below 7 K | 1 | Partially Supported | Minor | High |
| G-05 | Rarity of ferromagnetic Cu square lattices | 1 | Supported |  | Low |
| G-06 | Weak interlayer AFM coupling | 1 | Supported |  | High |
| G-07 | Outlook on tunability | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Lebernegg et al., Magnetism of CuX2 frustrated chains (X = F, Cl, Br): Role of covalency, Phys. Rev. B 87, 155111 (2013) | full_text | confirmed |
| C-002 | C. Han et al., Polar Ferromagnet Induced by Fluorine Positioning in Isomeric Layered Copper Halide Perovskites, Inorg. Chem. 61, 3230 (2022) | full_text | confirmed |
| C-003 | W. Queen et al., The versatile chemistry and noncentrosymmetric crystal structures of salt-inclusion vanadate hybrids, Angew. Chem. 120, 3851 (2008) | abstract | confirmed |
| C-004 | I. Sánchez-Movellán, G. Santamaría-Fernández, P. García-Fernández, J. A. Aramburu, M. Moreno, Understanding the local structure, magnetism and optical properties in layered compounds with d9 ions: Insight into silver fluorides and K2CuF4, arXiv (2023) | full_text | confirmed |
| C-005 | J. Rodríguez-Carvajal, Recent advances in magnetic structure determination by neutron powder diffraction, Physica B 192, 55 (1993) | metadata | unverified |
| C-006 | M.-A. Vachon et al., 133Cs NMR investigation of 2D frustrated Heisenberg antiferromagnet, Cs2CuCl4, arXiv (2006) | full_text | confirmed |
| C-007 | A. T. Savici et al., Muon spin relaxation studies of incommensurate magnetism and superconductivity in stage-4 La2CuO4.11 and La1.88Sr0.12CuO4, Phys. Rev. B 66, 014524 (2002) | full_text | confirmed |
| C-008 | L. Stödter et al., Competing Ordering Modes in the Distorted Quantum Kagome Material Clinoatacamite Cu2Cl(OH)3, Phys. Rev. Lett. 137, 116701 (2026) | abstract | confirmed |

## Appendix C: Limits of this review

- Values from figures were read by eye from rendered pages; no raw data are available.
- The geometry was recomputed from the rounded coordinates of Tables I and II; no CIF was supplied.
- The lattice-heat-capacity and relaxation-fit sensitivities are this review's own calculations, not refits of the authors' data.
- [12] read as an abstract only; some hosts were refused by the session's network policy.
- The neutron data DOI [15] was not checked beyond the Crossref lookup, which has no record of it.
- C-005 is a record only.
- No person has checked this review.
