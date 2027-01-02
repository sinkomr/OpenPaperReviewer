# Review of "Intertwined Spin Chirality and Weyl Topology Driven Giant Hall Responses in Nd4Sb3"

| | |
|---|---|
| Paper | arXiv:2611.20662v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that polycrystalline Nd4Sb3 orders ferromagnetically near 72 K, reorients near 42 K into a non-coplanar state, shows a topological Hall resistivity of about 3.9 µΩ cm and an anomalous Hall conductivity of about 1170 S/cm, and, from first-principles work, is a Weyl semimetal whose calculated conductivity matches experiment. The two magnetic anomalies and a large anomalous Hall conductivity of order 10^3 S/cm stand. The topological Hall effect and the chirality mechanism offered for it do not. The main reason is that the "topological" signal is the difference between a Hall curve and a scaled magnetization curve from a separate measurement, with no demagnetization correction stated, and one demagnetization-type field shift reproduces most of it at 50 K. The Weyl and conductivity calculations remain model results with open consistency problems.

**In plain language.** The material is a magnet in which an electric current is pushed strongly sideways, and that part is measured. The paper also reports a second, unusual sideways signal attributed to twisted arrangements of the atomic magnets. That second signal can be produced by an ordinary effect of sample shape that the paper does not say it corrected. The computer calculations suggest interesting electronic structure but do not yet prove it.

## 2. What the paper establishes

- The compound has the stated cubic structure with a small second phase (A-01), orders ferromagnetically near 72 K, shown by magnetization, ac susceptibility and heat capacity (A-02, A-08), and has a second magnetic anomaly near 42 K (A-03).
- It is a metal (B-01) with a large negative magnetoresistance above 40 K (B-03).
- The anomalous Hall conductivity reaches about 1.1-1.2×10^3 S/cm at 20-30 K (G-07), well above the value reported for Gd4Sb3 (G-15).
- The calculations give nearest-neighbour exchange couplings as plotted (D-07) and about 360 S/cm at the DFT Fermi level (E-05).
- To the extent of a non-exhaustive search, these properties of Nd4Sb3 had not been studied (F-02).

Done well: raw Hall and magnetization-based curves are plotted together, the calculated conductivity is shown against chemical potential, and the paper notes that its chirality calculation is not a direct evaluation of the Hall effect.

## 3. Main problems

### 3.1 Critical

#### I-1: The topological Hall resistivity is not established (G-09, G-10)

The residual is ρxy - R0H - RS M, with M from a vibrating-sample magnetometer and ρxy from a bar, with no shapes, orientation or demagnetization correction stated (pp. 2, 5-7). At 50 K µ0Ms is about 0.44 T, comparable to the field range of the residual. Reviewer calculation on values digitized from Fig. 6a: evaluating the M-based curve at H - ΔN µ0M with ΔN = 0.41 reproduces measured ρxy from 0.05 to 1 T to r.m.s. 0.2 and maximum 0.4 µΩ cm, against a residual of up to 3.9. ΔN is fitted, not measured, so this shows an untested ordinary explanation that fits, not that it is proven. The residual stays a nearly constant 0.32-0.41 of the anomalous Hall resistivity from 25 to 65 K and peaks at 50 K, above the 42 K reorientation, against the text's statement that it develops in the reoriented regime (Fig. 6b). Both comparison studies checked for this (Fe3Sn2 and MnSi) correct for demagnetization [C-001] [C-002].

![Measured and magnetization-based Hall curves at 50 K, with the latter sheared in field](figures/fig6a_shear.png)

*Compare the sheared curve with measured ρxy below 1 T. Redrawn from values digitized from Fig. 6a of Anu et al., arXiv:2611.20662v1; the sheared curve (ΔN = 0.41) is the reviewer's calculation.*

Resolution: measure M on the Hall bar in the same field direction, or correct both to internal field, and recompute.

#### I-2: The chirality state is not shown to cause any topological Hall effect (D-06)

The quoted chirality (values up to about 0.35 µB^3, that is |χ̃| ≈ 9.5×10^-3 normalized) is about 1 % of maximum, the drawn state has only two moment directions (Fig. S6c, inset of Fig. 11b), no net chirality or emergent field is computed, and about 26 T of emergent field per unit polarization would be needed for 3.9 µΩ cm (reviewer estimate from R0 at 50 K). It is a zero-temperature state offered to explain a signal that peaks at 50 K, and the signal itself is not established (I-1). The paper says on p. 10 that the calculation is not a direct evaluation of the Hall resistivity; the abstract and conclusion still present it as the route to the effect. Resolution: settle I-1; if a term survives, determine the spin texture and estimate its field.

### 3.2 Major

#### I-3: Non-coplanar magnetic order and the computed state behind it (A-04, D-04, D-05, D-01)

No measurement determines moment directions. The preferred state is the lowest of a few hand-chosen ones, and states that cubic symmetry makes identical (the three cube axes) differ by 3.3-4.9 meV/f.u. (Table S-I), comparable to the 13-19 meV margins. The stated easy axis is therefore not meaningful, and the canted state's chirality is near zero. Resolution: neutron diffraction; occupation-controlled calculations with tabulated moments.

#### I-4: Half metallicity and spin polarization (B-02, D-02)

A T^3 fit below 20 K with no uncertainty does not establish a half metal; the cited theory proposes it as a probe [C-008] and other processes give the same power. The polarization rests on a collinear calculation without spin-orbit coupling. Resolution: a point-contact Andreev measurement.

#### I-5: Intrinsic conductivity and its match with theory (G-05, E-06, E-07)

990 S/cm follows from the six plotted points but moves between about 900 and 1350 S/cm with the window. The calculated 983 S/cm is obtained after a rigid shift of 0.16-0.19 eV chosen from a single-band density that varies six-fold with temperature; one tensor component is compared although the sample is polycrystalline, and another component of about 500 S/cm accompanies it. The density is the input, so it is not a second agreement. Resolution: uncertainties and fit window; an independent Fermi level; an orientational average.

#### I-6: Weyl semimetal classification and the increase in Weyl pairs (E-01, E-03)

Nodes for the non-coplanar state are not listed, so 115 pairs cannot be checked, and the listed ferromagnetic set does not close under the magnetic two-fold symmetry (16 of 84 without a partner at 0.006 Å^-1, 3 meV). No spectroscopy tests the classification. Resolution: symmetry-complete node tables for both states; ARPES or quantum oscillations.

#### I-7: The intertwined-topology thesis (F-01)

The momentum-space half rests on a measured anomalous Hall effect plus calculations; the real-space half rests on I-1 and I-2. Resolution: as for I-1.

## 4. Minor and cosmetic points

- A-05 (Minor, Effective moment): The plotted inverse susceptibility gives about 3.75 µB, not 3.58.
- A-06 (Minor, Reduced saturation moment): Crystal-field reduction of the Nd moment would also give a low saturation value.
- A-07 (Minor, Weak spin-glass-like behaviour): Dispersion exists, but nothing identifies canonical spin-glass freezing.
- A-09 (Minor, Magnetic entropy): Fig. S3 shows about 12 J/mol-Nd-K at the transition; 16.6 is the 300 K value.
- A-10 (Minor, Density of states from γ): γ of a magnetic rare-earth compound is not purely electronic; DFT gives far less.
- B-04 (Minor, MR and non-coplanarity): No calculation of MR; many states give the same behaviour.
- G-01 (Minor, Carrier type): The sign change of R0 is shown; in a multiband metal it need not mean a carrier switch.
- G-02 (Minor, Carrier density): These are single-band effective densities that vary 6-fold with temperature.
- G-03 (Minor, Scaling exponent): β near 2 disfavours skew scattering but cannot separate intrinsic from side-jump.
- G-04 (Minor, Skew scattering): The skew term is small at 40 K but about half the signal at the lowest points.
- G-06 (Minor, Side jump negligible): The side-jump figure is an order-of-magnitude rule, not a measurement.
- G-08 (Minor, Scaling coefficient SH): Constancy over temperature does not test impurity dependence, and SH values are not tabulated.
- G-11 (Minor, Comparison with other materials): Holds for the opened values; the cited Fe5Sn3 paper is an anomalous Hall study.
- G-12 (Cosmetic, Anomalous Hall angle): The plot peaks near 10 % at 50 K.
- G-13 (Minor, Hall angle criterion): No such threshold is established by the examples listed.
- G-14 (Cosmetic, Quoted Hall angles): [48] as opened states no Hall angle; the Co2MnAl value is supported.
- D-03 (Minor, Moment validation): 3.58 µB is the paramagnetic effective moment; the ordered moment measured is about 2.1-2.3.
- D-08 (Minor, Interactions and canting): The spin Hamiltonian's ground state is never computed or compared.
- D-09 (Minor, Monte Carlo transition): 78 K depends on the reference state chosen and no size or convergence test is given.
- D-10 (Cosmetic, Orbital character): Nd-d dominates the projections; Sb-p is very small.
- E-02 (Minor, Weyl points, FM): The tables list 42 pairs, but the set does not close under the magnetic symmetry.
- E-04 (Minor, Surface states): No arc is traced between projected nodes of opposite chirality.
- E-08 (Minor, Which state fits): 983 against 968 S/cm cannot discriminate.

## 6. References

- Support their use: [39], [55] (comparisons), [13] (abstract), [38] (full text).
- Support in part: [32] (proposes T^3 as a probe), [48] (side-jump rule yes; no anomalous Hall angle in the text read), [14] (theoretical proposal), [44] (scaling cannot separate intrinsic from side jump), [53] (topological Hall value yes; Hall angle not in the preprint).
- Could not access: [15] (the prior neutron study; two repository hosts refused by this session's network settings), [40] (the preprint and abstract read give an anomalous Hall result only), [50] and [54] (abstracts give no number). [58] was not opened.

## 7. Methods

- Samples: refinement is sound; specimen shapes and identity are missing.
- Magnetometry and heat capacity: three probes support TC; derived moment, entropy and density of states are weak.
- Hall processing: no demagnetization treatment; the most consequential gap.
- Scaling and carriers: arithmetic reproduces; no window or uncertainty; single-band analysis.
- DFT: symmetry-equivalent states are not degenerate; moments not tabulated.
- Weyl and conductivity: node set not symmetry-complete; filling chosen from the measured density.
- No uncertainties on transport values and no data statement.

## 8. What would settle the open questions

The first two form the smallest set that addresses the Critical findings.

1. Magnetization on the Hall specimen, same field direction (or both on internal field), then the residual with uncertainties.
2. If a residual survives: neutron diffraction on this batch, then an emergent-field estimate for the texture found.
3. Samples of different residual resistivity and stated fit windows for the scaling.
4. Occupation-controlled DFT with tabulated moments and symmetry-complete Weyl node tables.
5. Andreev reflection for spin polarization; ARPES or quantum oscillations for the Fermi level and nodes.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: Ferromagnetic transition | established |
| A-03: Second transition near 42 K | established |
| A-04: Non-coplanar low-temperature state | established in part |
| G-05: Intrinsic anomalous Hall conductivity | established in part |
| G-07: Maximum anomalous Hall conductivity | established |
| G-09: Topological Hall resistivity | not established |
| D-02: High spin polarization | established in part |
| D-04: Preferred state | established in part |
| D-05: Scalar spin chirality | established in part |
| D-06: Route to the topological Hall effect | not established |
| E-01: Magnetic Weyl semimetal | established in part |
| E-03: Weyl-point increase | not established |
| E-06: AHC agreement | established in part |
| F-01: Intertwined topology | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal structure | 1 | Supported | none | High |
| A-02 | Ferromagnetic transition | 1 | Supported | none | High |
| A-03 | Second transition near 42 K | 2 | Supported | none | Medium |
| A-04 | Non-coplanar low-temperature state | 2 | Partially Supported | Major | Medium |
| A-05 | Effective moment | 1 | Partially Supported | Minor | Medium |
| A-06 | Reduced saturation moment | 1 | Partially Supported | Minor | Medium |
| A-07 | Weak spin-glass-like behaviour | 1 | Partially Supported | Minor | Medium |
| A-08 | Field dependence of Cp | 1 | Supported | none | High |
| A-09 | Magnetic entropy | 2 | Contradicted | Minor | High |
| A-10 | Density of states from γ | 2 | Partially Supported | Minor | Medium |
| B-01 | Metallic resistivity | 1 | Supported | none | High |
| B-02 | Half metal from T^3 | 3 | Unsupported | Major | Medium |
| B-03 | Magnetoresistance | 1 | Supported | none | High |
| B-04 | MR and non-coplanarity | 2 | Unsupported | Minor | Medium |
| G-01 | Carrier type | 1 | Partially Supported | Minor | Medium |
| G-02 | Carrier density | 2 | Partially Supported | Minor | Medium |
| G-03 | Scaling exponent | 2 | Partially Supported | Minor | Medium |
| G-04 | Skew scattering | 2 | Partially Supported | Minor | Medium |
| G-05 | Intrinsic anomalous Hall conductivity | 2 | Partially Supported | Major | Medium |
| G-06 | Side jump negligible | 2 | Partially Supported | Minor | Medium |
| G-07 | Maximum anomalous Hall conductivity | 2 | Supported | none | Medium |
| G-08 | Scaling coefficient SH | 2 | Unsupported | Minor | Low |
| G-09 | Topological Hall resistivity | 3 | Unsupported | Critical | Medium |
| G-10 | Temperature range of the residual | 2 | Contradicted | Major | High |
| G-11 | Comparison with other materials | 2 | Partially Supported | Minor | Medium |
| G-12 | Anomalous Hall angle | 1 | Partially Supported | Cosmetic | High |
| G-13 | Hall angle criterion | 2 | Unsupported | Minor | Medium |
| G-14 | Quoted Hall angles | 1 | Partially Supported | Cosmetic | Medium |
| G-15 | Comparison with Gd4Sb3 | 1 | Supported | none | Medium |
| D-01 | Easy axis | 2 | Contradicted | Major | High |
| D-02 | High spin polarization | 2 | Partially Supported | Major | Medium |
| D-03 | Moment validation | 1 | Partially Supported | Minor | Medium |
| D-04 | Preferred state | 2 | Partially Supported | Major | Medium |
| D-05 | Scalar spin chirality | 2 | Partially Supported | Major | Medium |
| D-06 | Route to the topological Hall effect | 3 | Unsupported | Critical | Medium |
| D-07 | Exchange parameters | 1 | Supported | none | Medium |
| D-08 | Interactions and canting | 2 | Unsupported | Minor | Medium |
| D-09 | Monte Carlo transition | 2 | Partially Supported | Minor | Medium |
| D-10 | Orbital character | 1 | Partially Supported | Cosmetic | Medium |
| E-01 | Magnetic Weyl semimetal | 2 | Partially Supported | Major | Medium |
| E-02 | Weyl points, FM | 2 | Partially Supported | Minor | High |
| E-03 | Weyl-point increase | 2 | Cannot Evaluate | Major | Medium |
| E-04 | Surface states | 2 | Partially Supported | Minor | Low |
| E-05 | AHC at the Fermi level | 1 | Supported | none | High |
| E-06 | AHC agreement | 2 | Partially Supported | Major | Medium |
| E-07 | Two independent quantities | 2 | Unsupported | Major | Medium |
| E-08 | Which state fits | 2 | Unsupported | Minor | High |
| F-01 | Intertwined topology | 3 | Partially Supported | Major | Medium |
| F-02 | Novelty | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li et al., Appl. Phys. Lett. 114, 192408 (2019) | full_text | confirmed |
| C-002 | Neubauer et al., Phys. Rev. Lett. 102, 186602 (2009) | full_text | confirmed |
| C-003 | You et al., Phys. Rev. B 100, 134441 (2019) | full_text | confirmed |
| C-004 | Li et al., Phys. Rev. B 101, 140409 (2020) | full_text | confirmed |
| C-005 | Kanazawa et al., Phys. Rev. Lett. 106, 156603 (2011) | abstract | confirmed |
| C-006 | Wang et al., Nat. Commun. 9, 3681 (2018) | full_text | confirmed |
| C-007 | Li et al., Nat. Commun. 11, 3476 (2020) | full_text | confirmed |
| C-008 | Furukawa, J. Phys. Soc. Jpn. 69, 1954 (2000) | full_text | confirmed |
| C-009 | Han et al., Phys. Rev. B 110, 144405 (2024) | abstract | confirmed |
| C-010 | He and Zhang, Phys. Rev. B 112, 075138 (2025) | full_text | confirmed |
| C-011 | Nagaosa et al., Rev. Mod. Phys. 82, 1539 (2010) | full_text | confirmed |
| C-012 | Ritter, J. Alloys Compd. 494, 28 (2010) | metadata | unverified |
| C-013 | Song et al., Appl. Phys. Lett. 119, 152405 (2021) | abstract | confirmed |
| C-014 | Legvold, in Ferromagnetic Materials Vol. 1, ed. Wohlfarth (1980) | none | unverified |
## Appendix C: Limits of this review

- [15], the one prior neutron study the magnetic interpretation leans on, was not read.
- [39], [40], [53], [55], [32], [14], [44] were read as preprints; [13], [50] and [54] as abstracts.
- The Weyl node table for the non-coplanar state is absent from the supplementary material.
- No data or code are available; values were read or digitized from figures, and the demagnetization test carries that error (of order 0.5 µΩ cm near the steep part).
- No DFT or Wannier calculation was repeated.
- [58] was not opened; no finding rests on it.
- The novelty search was not exhaustive.
