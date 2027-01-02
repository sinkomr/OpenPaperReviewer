# Review of "Pressure-induced superconductivity in topological insulator Ge2Bi2Te5 and the evolution with Mn doping"

| | |
|---|---|
| Paper | arXiv:2601.16831v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary figures were not available.

## 1. Summary

The paper reports resistivity of (Ge1−xMnx)2Bi2Te5 crystals (x = 0, 0.25, 0.49) in a diamond anvil cell. The central experimental results hold: x = 0 becomes superconducting under pressure with zero resistance and a dome reaching an onset of about 7.6 K near 23 GPa; x = 0.25 superconducts near 2.3 K; x = 0.49 shows no transition down to about 1.8 K. The interpretation goes further than the data: magnetic order is measured only at ambient pressure, structure under pressure is not measured, and the doped crystals differ from the parent in more than Mn content. "Magnetism competes with superconductivity" is therefore a reasonable hypothesis and not a demonstration. Separately, the x = 0 points of the summary phase diagram (Fig. 4) are not those of the curves in Fig. 2, and several literature statements need correction.

**In plain language.** Squeezing this crystal very hard makes it conduct electricity with no resistance at a few degrees above absolute zero, and adding manganese weakens or removes that. The paper shows this well. It does not show that magnetism is the reason.

## 2. What the paper establishes

- Pressure induces resistive superconductivity in Ge2Bi2Te5, with zero resistance from 11.1 to 57.8 GPa and suppression by field (B-01, B-03, B-07).
- In sample 1 the onset Tc traces a dome with about 7.6 K near 23 GPa (B-04). All three fitted Hc2(0) values lie far below the Pauli field (B-10).
- Mn-doped crystals order antiferromagnetically at ambient pressure, with features in resistivity near TN (A-07, A-10).
- x = 0.25 goes from an antiferromagnet at ambient pressure to a superconductor under pressure (D-04). This does not show that the superconducting state is magnetic.
- Mn substitution strongly weakens the superconductivity: a plateau near 2.3 K from about 20 to 61 GPa at x = 0.25, and no transition to 65 GPa at x = 0.49 (C-02, C-05, C-08).
- The crystals are c-axis oriented and the c parameter falls with x, as recomputed from the (009) positions (A-03, A-04).
- The x = 0.25 points of Fig. 4 agree with Fig. 3b.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Competition between magnetism and superconductivity is not isolated (D-01, D-02)

The evidence is a three-point doping series (Figs. 2-4). AFM order is established only at ambient pressure, while superconductivity at x = 0.25 begins near 19.5 GPa. In MnSb4Te7, the paper's own comparison compound, AFM order is suppressed above about 8 GPa and superconductivity appears only near 30 GPa [C-002]; pressure also suppresses the order in MnBi2Te4 [C-005]. So "AFM order and SC are competitive" has no data at a common pressure. The doped crystals also differ from the parent in growth method (CVT against flux) and cation content (Sec. II, III; [C-001]), and x = 0.49 in resistivity; these can affect Tc. At x = 0.25 the normal-state resistivity under pressure is comparable with the parent's, which weighs against extra scattering as the whole cause there but does not exclude the other differences. What stands: Mn substitution suppresses superconductivity, consistent with pair breaking by Mn moments. To resolve: a non-magnetic substitution control grown the same way, and TN or a local magnetic probe and structure under pressure.

#### I-2: The link to topology is untested (E-06)

No structural, electronic or topological information is given above ambient pressure. Related compounds pass through structural transitions and disordered phases in this range [C-003, C-008], so the superconducting solid may not be the topological insulator measured at ambient pressure. The paper shows a family in which pressure induces superconductivity and Mn adds magnetism; whether band topology takes part is open. To resolve: diffraction or Raman under pressure, then band calculations for the structure found.

## 4. Minor and cosmetic points

- **Fig. 4 does not match Fig. 2 (B-05).** The x = 0 series has 12 pressures between about 5 and 60 GPa against 14 superconducting pressures from 3.8 to 57.8 GPa in Fig. 2b. Near 19 GPa it shows zero resistance at 6.3 K, where the 18.5 GPa curve reaches zero at 3.8 K, and its onset maximum is near 19 GPa, not 23 GPa. It may show the second sample; neither figure nor text says. This should be fixed or explained before the diagram is reused.

![Tc against pressure from Fig. 2b and from Fig. 4](figures/fig4_vs_fig2.png)

*Compare the red squares (Fig. 4, x = 0) with the blue circles (read from the Fig. 2b curves). Redrawn from Figs. 2b and 4 of Tian et al., arXiv:2601.16831v1; values digitized by this review (Fig. 2b from vector data with 99 % and 1 % criteria chosen here; Fig. 4 from a 600 dpi render, about ±0.1 K).*

- The Pauli-field range should be about 9.2-12.8 T, not 9.15-11.05 T (B-09).
- MnSb4Te7 has TN = 14.8 K, not comparable with 6.0 K (D-03).
- Pressure-induced superconductivity in Ge2Sb2Te5, also a 2AX·B2X3 compound, was reported in 2021 [C-003], against the "first observation" statement (E-02; abstract of that work read only).
- Table I: Sb2Te3 reaches about 7.3 K, above the 6.3 K listed [C-004] (E-03); the MnBi6Te10 "×" cites a study limited to 3.5 GPa [C-012] (E-05); the GeBi4Te7 reference is printed as "[? ]".
- The smaller-Mn-ion explanation of the c contraction is given without radii or source and needs checking; recalled tabulated radii [C-013, unverified] suggest the opposite ordering (A-05).
- Composition: the measured Bi excess points to Bi on Ge sites, but the text prints Ge_Bi (Ge on Bi sites); the cited study also found large Ge vacancies [C-001] (A-02).
- TN at x = 0.49 is 11.8 K in the text and 11.0 K in Fig. 4; no criterion (A-08).
- The parent crystal's positive, upturning susceptibility is not explained (A-11).
- Only a 2.4 % resistance drop is seen at 3.8 GPa; zero resistance starts at 11.1 GPa (B-02).
- Hc2(0) errors omit model dependence: a WHH estimate gives about 1.6-2.1 T against fits of 2.3-3.1 T (B-08). Relative to Tc, Hc2(0) at x = 0.25 is not clearly reduced (C-04).
- P-3m1 is trigonal, not "rhombohedral" (A-06, cosmetic).
- Second-sample and x = 0.25 field data could not be judged (B-06, C-03, C-07).
- Methods omissions: pressure medium, Tc criteria, pressure uncertainty, field direction.
- Reference 13 and reference 43 are the same work.

## 6. References

Refs. 45, 59, 58 (in part), 55, 53 and 67 support their use. Ref. 60 supports it in part (also reports vacancies). Ref. 70 supports it in part. Ref. 68 does not support the MnBi6Te10 null. An uncited 2021 study of Ge2Sb2Te5 bears on the priority claim.

## 7. Methods

The resistive evidence for superconductivity is sound (zero resistance, field suppression, wide pressure range). Gaps: no Tc criteria; no pressure medium or uncertainty; parent and doped crystals not matched; no magnetism or structure under pressure; Hc2 extrapolation spread understated; supplement and data not available.

## 8. What would settle the open questions

1. **(Smallest set for the Major issues.)** TN or a local magnetic probe against pressure on x = 0.25, through the superconducting range.
2. **(Same set.)** XRD or Raman to 60 GPa for x = 0 and 0.25.
3. **(Same set.)** A non-magnetic substitution series grown like the Mn crystals, with Hall density and residual resistivity.
4. State which sample and criterion Fig. 4 uses, and post the supplement.
5. Tc criteria, pressure medium, and low-temperature Hc2 data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: pressure induces superconductivity | established |
| B-04: dome, maximum 7.6 K at 23 GPa | established |
| A-07: Mn introduces AFM order | established |
| C-08: Mn weakens the superconductivity | established |
| D-01: magnetism and superconductivity compete | established in part |
| E-06: platform for topology, magnetism, superconductivity | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | EDX compositions | 1 | Supported | none | Medium |
| A-02 | Antisite defects | 1 | Partially Supported | Minor | Medium |
| A-03 | c-axis orientation | 1 | Supported | none | High |
| A-04 | c-axis values | 1 | Supported | none | High |
| A-05 | Ionic-size explanation | 1 | Unsupported | Minor | Medium |
| A-06 | Structure type | 1 | Partially Supported | Cosmetic | High |
| A-07 | AFM order with Mn | 1 | Supported | none | High |
| A-08 | TN values | 1 | Partially Supported | Minor | High |
| A-09 | Metallic behaviour | 1 | Supported | none | Medium |
| A-10 | Kinks near TN | 1 | Supported | none | High |
| A-11 | Paramagnetic parent | 1 | Partially Supported | Minor | Medium |
| A-12 | TI status | 2 | Supported | none | Medium |
| B-01 | Pressure induces SC | 2 | Supported | none | High |
| B-02 | Onset pressure | 1 | Partially Supported | Minor | High |
| B-03 | Zero resistance at 11.1 GPa | 1 | Supported | none | High |
| B-04 | Dome and maximum | 2 | Supported | none | High |
| B-05 | Fig. 4 phase diagram | 1 | Contradicted | Minor | High |
| B-06 | Second sample | 1 | Cannot Evaluate | Minor | High |
| B-07 | Field suppression | 1 | Supported | none | High |
| B-08 | Hc2(0) values | 1 | Partially Supported | Minor | Medium |
| B-09 | Pauli-field range | 1 | Contradicted | Minor | High |
| B-10 | Orbital limiting | 1 | Supported | none | Medium |
| C-01 | Normal state, x = 0.25 | 1 | Supported | none | High |
| C-02 | SC plateau, x = 0.25 | 2 | Supported | none | High |
| C-03 | Field data, x = 0.25 | 1 | Cannot Evaluate | Minor | High |
| C-04 | Hc2 reduction with Mn | 1 | Partially Supported | Minor | Medium |
| C-05 | No SC at x = 0.49 | 2 | Supported | none | High |
| C-06 | Resistivity fall, x = 0.49 | 1 | Supported | none | High |
| C-07 | Mn-sample reproducibility | 1 | Cannot Evaluate | Minor | High |
| C-08 | Mn weakens SC | 2 | Supported | none | High |
| D-01 | Magnetism competes with SC | 2 | Partially Supported | Major | High |
| D-02 | AFM order competes | 2 | Unsupported | Major | High |
| D-03 | Comparable TN | 1 | Contradicted | Minor | High |
| D-04 | AFM-to-SC member | 2 | Supported | none | Medium |
| D-05 | Family-wide pattern | 2 | Supported | none | Medium |
| E-01 | Only magnetic member so far | 1 | Supported | none | Medium |
| E-02 | First 2AX·B2X3 superconductor | 2 | Contradicted | Minor | Medium |
| E-03 | Range of maximum Tc | 1 | Partially Supported | Minor | Medium |
| E-04 | Common mechanism | 2 | Supported | none | Medium |
| E-05 | Table I null entry | 1 | Partially Supported | Minor | High |
| E-06 | New platform | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Qian, Hu, Green, Feng, Cao, Ni, Single crystal growth, chemical defects, magnetic and transport properties of antiferromagnetic topological insulators (Ge1-δ-xMnx)2Bi2Te5, Phys. Rev. Mater. 8, 084203 (2024) (doi:10.1103/PhysRevMaterials.8.084203) | full_text | confirmed |
| C-002 | Pei et al., Pressure-induced superconductivity in magnetic topological insulator candidate MnSb4Te7, Phys. Rev. Materials 6, L101801 (2022) (doi:10.1103/PhysRevMaterials.6.L101801) | full_text | confirmed |
| C-003 | Huang et al., Memory of pressure-induced superconductivity in a phase-change alloy, Phys. Rev. B 103, 174515 (2021) (doi:10.1103/PhysRevB.103.174515) | abstract | confirmed |
| C-004 | Zhu et al., Superconductivity in topological insulator Sb2Te3 induced by pressure, Sci. Rep. 3, 2016 (2013) (doi:10.1038/srep02016) | full_text | confirmed |
| C-005 | Pei et al., Pressure-induced topological and structural phase transitions in an antiferromagnetic topological insulator, Chin. Phys. Lett. 37, 066401 (2020) (doi:10.1088/0256-307X/37/6/066401) | full_text | confirmed |
| C-006 | Kim, Kim, Kim, Jhi, Topological phase transition in the interaction of surface Dirac fermions in heterostructures, Phys. Rev. Lett. 109, 146601 (2012) (doi:10.1103/PhysRevLett.109.146601) | full_text | confirmed |
| C-007 | Tian et al., Three-dimensional topological insulator feature of ternary chalcogenide Ge2Bi2Te5, arXiv:2601.11339 (2026) (arXiv:2601.11339) | full_text | confirmed |
| C-008 | Zhou et al., Multiple superconducting phases driven by pressure in the topological insulator GeSb4Te7, Phys. Rev. B 108, 184504 (2023) (doi:10.1103/PhysRevB.108.184504) | full_text | confirmed |
| C-009 | Huang et al., Pressure-driven superconductivity in the topological insulator GeBi4Te7, Phys. Rev. B 112, 014515 (2025) (arXiv:2503.03281) | full_text | confirmed |
| C-010 | Kirshenbaum et al., Pressure-induced unconventional superconducting phase in the topological insulator Bi2Se3, Phys. Rev. Lett. 111, 087001 (2013) (doi:10.1103/PhysRevLett.111.087001) | full_text | confirmed |
| C-011 | Zhang et al., Pressure-induced superconductivity in topological parent compound Bi2Te3, PNAS 108, 24 (2011) (doi:10.1073/pnas.1014085108) | full_text | confirmed |
| C-012 | Shao et al., Pressure-tuned intralayer exchange in superlattice-like MnBi2Te4/(Bi2Te3)n topological insulators, Nano Lett. 21, 5874 (2021) (doi:10.1021/acs.nanolett.1c01874) | full_text | confirmed |
| C-013 | Shannon, Acta Crystallogr. A 32, 751 (1976) (doi:10.1107/S0567739476001551) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Figs. S1-S6 were not available (none in the arXiv listing).
- Sources read as arXiv preprints, not published versions: C-001, C-002, C-004, C-005, C-006, C-008 to C-012. C-003 was read as an abstract only.
- Ionic radii could not be checked: the hosts holding the tables were blocked. The values mentioned in the A-05 block [C-013] are recollection and unverified, and no verdict rests on them.
- The expectation of a diamagnetic parent (A-11) is recollection, unverified.
- The search for other magnetic superconductors in the family and for other 2AX·B2X3 reports was brief.
- Figure values were digitized by the review; no numerical data are available.
