# Review of "Superconducting Hydride Mg2RhH6 Experimentally Achieved at Lower Pressure"

| | |
|---|---|
| Paper | arXiv:2608.15745, v3 |
| Notices on the paper | none found (arXiv listing; Crossref record of the JACS version) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary material (Figs. S1-S9, Tables SI-SIII) was not available.

## 1. Summary

The paper reports that laser-heating a Mg2RhH5 precursor with ammonia borane in a diamond anvil cell at 30-74 GPa gives Mg2RhH6, superconducting with onsets up to 29 K. The transport data do show superconductivity: zero resistance at 55 GPa, suppression by magnetic field, and onsets recurring in nine samples. What is not established is which phase superconducts. Hydrogen content is not measured, the diffraction sample is not one of the transport samples, and the cited work does not report the Raman mode used as a fingerprint. Several abstract statements are stronger than the results: the 29 K transition is broad and has no field data in the main text, the structural transition occurs without added hydrogen in the paper's own data, thermodynamic stability is not shown, and MgB2 already exceeds 30 K at ambient pressure.

**In plain language.** The researchers made a material under very high pressure that loses its electrical resistance when cold. That effect looks real. Whether the material is exactly the compound named in the title is likely enough to be worth testing, but it has not been shown.

## 2. What the paper establishes

- A tetragonal Mg2RhH5 precursor is made and identified at ambient pressure (A-01).
- On compression it shows a volume step between 27 and 32 GPa (A-03) and then an approximately cubic metal lattice to 129 GPa (A-04, with a caveat on one reflection).
- After heating, Sample 4 reaches zero resistance within noise at 55 GPa (C-01) and its transition moves down steadily in a magnetic field (C-02).
- Re-heating raises the onset (C-11), and Sample 4 then shows a metallic normal state with a 29 K onset (C-06).
- The cited calculations on the H-mode share of the coupling and the predicted Tc range are reported fairly (E-04, E-05), as is the Mg-Ir analogue result (F-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The superconducting phase is not identified as Mg2RhH6 (B-01, B-02, C-09)

No measurement fixes the hydrogen content. The 2.4 Å3 per formula unit volume excess depends on a baseline fit whose pattern has an offset (200) peak, and on a lattice constant that differs from what Fig. 1c plots. In the Mg-Ir analogue an expanded cubic lattice made the same way was the insulating heptahydride [C-001]. XRD was done on Sample 10, transport on Samples 1-9 (p. 7). The metallic, superconducting state is evidence that something new formed, and Mg2RhH6 or a hydrogen-deficient form of it is a reasonable candidate. XRD and Raman on a superconducting sample, set against calculated V(P) and spectra for x = 5, 6, 7, would resolve it.

![Figure 1b and 1c of the paper](figures/fig1bc.png)

*In (b) the second peak lies to the left of its fitted position; in (c) there is no peak or calculated intensity at the second reflection mark. From Fig. 1 of Wu et al., arXiv:2608.15745v3; cropped and enlarged.*

#### I-2: The Raman comparison is not supported by the cited work (B-03)

The paper says a 423 cm-1 mode agrees with the T2g mode of [IrH6]4- reported in Ref. 32. Ref. 32 reports no 423 cm-1 mode and no measured spectrum of an [IrH6]4- compound: its product is insulating Mg2IrH7 with [IrH6]3-, with peaks at 343, 1174, 1523 and 2029 cm-1 [C-001]. It does say that calculated Mg2IrH6 modes resemble those of Mg2IrH7, which puts the T2g modes near 310 and 940 cm-1. Neither is a good match. The Raman line of evidence should be replaced by a comparison with calculated Mg2RhH6 modes.

#### I-3: The 29 K and 30 GPa statements exceed the transport data shown (C-07, C-08)

The 29 K transition (Fig. 4a) has steps and reaches near zero only around 2 K, so it is not sharp. The field data (Fig. 3b) are from the 18 K state. The 24 K at 30 GPa point is an onset plotted in Fig. 4b whose curve is in the supplement. R(T, H) for these states would settle both.

#### I-4: Stability on decompression and thermodynamic stability are not shown (D-04, D-05)

The only structural data on decompression described are at 0.66 GPa after full release, so decomposition "below 30 GPa" is not located structurally. Formation on heating and reversion at room temperature do not establish thermodynamic stability; the supporting calculation is in the supplement. Diffraction or Raman at pressure steps and a ternary convex hull at pressure would test this.

#### I-5: The mechanism wording runs ahead of the results (E-01, E-02)

The abstract says added hydrogen triggers the square-pyramid to octahedron change, but the Results show that change at about 30 GPa on compressing Mg2RhH5 without added hydrogen or heating. Electron filling of antibonding states is a reading of calculations for stoichiometric Mg2RhH6 [C-002], which depends on I-1.

#### I-6: The priority statement does not hold (F-01)

"First superconductor with a Tc of approximately 30 K at a readily accessible pressure" is not correct as written: MgB2 superconducts near 39 K at ambient pressure [C-008]. A narrower statement about this hydride family could be made.

## 4. Minor and cosmetic points

- ξ is given as 6.35-6.89 Å; the paper's own formula gives 6.35-6.89 nm (C-04).
- "LaBeH8 98 K at 185 GPa" appears transposed; the published abstract of Ref. 19 gives about 185 K, with thermodynamic stability above 98 GPa (its preprint: 191 K at 50 GPa) [C-005] (F-03).
- Fig. 1c reflection marks imply a ≈ 6.10 Å, the text 6.0697 Å (B-06). The two-point EoS cannot carry its quoted uncertainties (B-05).
- H positions and distances are modelled, not measured; quoted precisions should go (A-02, E-03). The 5/6 occupancy is assumed (A-05).
- The formula called GL is an empirical parabola; the GL form gives about 10 T (C-03).
- Tc scatter is ascribed to hydrogen deficiency without a measurement (C-12); the theory gap is not explained by the two factors named (E-06).
- "Gradually declines" hides a 6 K step between 53 and 50.5 GPa (D-01). "Insulator-to-metal" on p. 17 is presumably metal-to-insulator.
- Structural stability of measured samples is not shown (C-10); "pioneers" overstates the novelty of the route (F-02); the Fig. 1b (200) offset needs explaining (A-04, B-04).

## 6. References

Ref. 32 does not support the Raman statement, though it supports the Mg2IrH7 statement. Ref. 19 (preprint, and the published abstract) gives different numbers from those quoted. Ref. 26 supports its use. Refs. 24 and 25 (preprints) support the predicted Tc and bonding statements but place the Rh compound on the convex hull, not metastable as the paper says when citing them; Refs. 31 and 27 support their use as analogue results. Refs. 36, 37 and 38 were not read.

## 7. Methods

Transport is the strongest part: zero resistance in both sweep directions, field suppression, nine samples, re-heating and decompression series. The precursor identification and the long V(P) series are also solid. The gaps are composition (no constraint beyond volume and one Raman mode), no same-sample structure, incomplete high-pressure refinement reporting, broad transitions without stated criteria, and no data statement.

## 8. What would settle the open questions

Smallest set for the Major findings on identity (I-1, I-2):

1. XRD (with image and refinement) and Raman on a superconducting transport sample.
2. Calculated V(P) and Raman spectra for Mg2RhH5, H6 and H7 against those data.

Then:

3. R(T, H) on the 29 K state and on a 30 GPa sample.
4. XRD or Raman at steps during decompression.
5. A convex hull at 30-60 GPa.
6. A heated control without added hydrogen.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: first synthesis of Mg2RhH6 | established in part |
| C-07: 29 K, sharp drop, field suppression | established in part |
| C-08: superconductivity from 30 GPa at 24 K | established in part |
| D-05: thermodynamically stable above 30 GPa | established in part |
| E-01: added hydrogen triggers the structural transition | established in part |
| E-02: antibonding filling induces superconductivity | established in part |
| F-01: first ~30 K superconductor at accessible pressure | established in part |

For F-01 and E-01 the part that stands is narrow: the priority and trigger statements themselves do not.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Tetragonal indexing of the precursor | 1 | Supported | none | High |
| A-02 | Rh-H distances from powder XRD | 2 | Partially Supported | Minor | High |
| A-03 | First-order transition near 30 GPa | 2 | Supported | none | Medium |
| A-04 | Cubic Mg2RhH5 up to 130 GPa | 2 | Partially Supported | Minor | Medium |
| A-05 | 5/6 hydrogen occupancy in the cubic precursor | 2 | Partially Supported | Minor | Medium |
| A-06 | Cubic precursor stays semiconducting | 2 | Cannot Evaluate | Minor | High |
| B-01 | First synthesis of Mg2RhH6 | 3 | Partially Supported | Major | Medium |
| B-02 | Volume expansion implies the hexahydride | 3 | Partially Supported | Major | Medium |
| B-03 | Raman mode at 423 cm-1 | 2 | Contradicted | Major | Medium |
| B-04 | Indexing the heated sample as cubic Mg2RhHx | 2 | Partially Supported | Minor | Medium |
| B-05 | Equation of state of the new phase | 2 | Unsupported | Minor | High |
| B-06 | Lattice constant at 38.97 GPa | 1 | Contradicted | Minor | Medium |
| C-01 | Zero resistance at 55 GPa | 2 | Supported | none | High |
| C-02 | Suppression by magnetic field | 2 | Supported | none | High |
| C-03 | Upper critical field | 1 | Partially Supported | Minor | High |
| C-04 | Coherence length | 1 | Contradicted | Minor | High |
| C-05 | High-field value on Sample 9 | 1 | Cannot Evaluate | Minor | High |
| C-06 | Metallic normal state up to room temperature | 2 | Supported | none | High |
| C-07 | 29 K with sharp drop and field suppression | 2 | Partially Supported | Major | High |
| C-08 | Superconductivity emerges at about 30 GPa with 24 K | 2 | Partially Supported | Major | Low |
| C-09 | Intrinsic superconductivity of Mg2RhH6 across samples | 2 | Partially Supported | Major | Medium |
| C-10 | Reproducibility and structural stability | 2 | Partially Supported | Minor | High |
| C-11 | Heating cycles raise Tc | 1 | Supported | none | High |
| C-12 | Tc scatter from hydrogen deficiency | 2 | Unsupported | Minor | High |
| D-01 | Gradual decline of Tc on decompression | 1 | Partially Supported | Minor | Medium |
| D-02 | Insulating near ambient pressure | 2 | Cannot Evaluate | Minor | High |
| D-03 | Recovered product refines as cubic Mg2RhH5 | 1 | Cannot Evaluate | Minor | High |
| D-04 | Decomposition below 30 GPa confirmed | 2 | Unsupported | Major | Medium |
| D-05 | Thermodynamic stability above 30 GPa | 2 | Partially Supported | Major | Medium |
| E-01 | Hydrogen addition triggers the pyramid-to-octahedron transition | 2 | Partially Supported | Major | High |
| E-02 | Electron injection into antibonding orbitals induces superconductivity | 2 | Partially Supported | Major | Medium |
| E-03 | Covalent H-H interaction from distances | 2 | Partially Supported | Minor | Medium |
| E-04 | H modes provide two thirds of the coupling | 1 | Supported | none | High |
| E-05 | Predicted Tc of 45-59 K | 1 | Supported | none | High |
| E-06 | Reason for the theory-experiment gap | 2 | Unsupported | Minor | High |
| F-01 | First superconductor near 30 K at accessible pressure | 3 | Partially Supported | Major | High |
| F-02 | A promising pathway | 2 | Partially Supported | Minor | Medium |
| F-03 | LaBeH8 prediction | 1 | Contradicted | Minor | Medium |
| F-04 | Mg2IrH5 to Mg2IrH7 | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sinha et al., arXiv:2602.23675 | full_text | corrected |
| C-002 | Zheng et al., Mater. Today Phys. 42, 101374 | full_text | confirmed |
| C-003 | Sanna et al., npj Comput. Mater. 10, 44 | full_text | confirmed |
| C-004 | Cerqueira et al., Adv. Funct. Mater. 34, 2404043 | full_text | confirmed |
| C-005 | Zhang et al., Phys. Rev. Lett. 128, 047001 | full_text | confirmed |
| C-006 | Hansen et al., Phys. Rev. B 110, 214513 | full_text | confirmed |
| C-007 | Dolui et al., Phys. Rev. Lett. 132, 166001 | full_text | corrected |
| C-008 | Tissen et al., arXiv:cond-mat/0105475 | full_text | confirmed |
| C-009 | Chen et al., Nat. Commun. 14, 2660 | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary material not read: no copy in any arXiv version; the publisher refused automated access. A-06, C-05, D-02 and D-03 are Cannot Evaluate, and others depend partly on it.
- The published JACS version was not opened; this review is of v3.
- Refs. 19, 24, 25, 26, 27, 31 and Ref. 17 were read as preprints; F-03 rests on the preprint of Ref. 19 and the abstract of its published version.
- Not read: Refs. 36, 37, 38 and the background references.
- Values read from figures carry the stated reading uncertainties. The (200) intensity estimate assumes an untextured powder and neutral-atom form factors from memory (their sums at zero angle equal Z).
- The priority search was one round of web searches and is not exhaustive.
- No raw data were available.
