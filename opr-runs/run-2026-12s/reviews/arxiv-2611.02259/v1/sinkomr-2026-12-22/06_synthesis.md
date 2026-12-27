# Review of "Band Alignment of Grafted versus Directly Bonded Si/Ge Heterostructures"

| | |
|---|---|
| Paper | arXiv:2611.02259, v1 |
| Notices on the paper | none found (arXiv listing) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares XPS band offsets of one Al2O3-grafted and one directly bonded Si/Ge structure and reports type-I alignment with valence-band offsets (VBO) of 0.21 and 0.08 eV. The tabulated numbers follow from the figures, and a 0.13 eV difference between the two samples' core-level separations is measured. A modest positive VBO stands, but the type-I assignment is not established: no uncertainty is given, and the Ge core-to-valence-edge reference is about 0.35 eV below a precise literature value (an estimate from an abstract), enough to turn the grafted lineup staggered. The attribution of the difference to the interface-formation route is weakened by single samples, different process histories and separate measurement sessions.

**In plain language.** The authors joined silicon to germanium in two ways and measured the energy steps electrons would meet at the join. The two joins gave slightly different readings. The data do not yet show how large the steps are well enough to say what kind of junction this is, or that the way of joining caused the difference.

## 2. What the paper establishes

- Reference and interface core levels are measured and shown, consistent across figures and table (C-01, C-03), and the sputter profiles approach the interface (C-04) with a thin remaining Si layer (C-06).
- The bonded sample's Raman spectrum has extra intensity near 400 cm-1 that the other two lack (B-02); second-order Ge bands appear in all three (B-01).
- The grafted stack is made as described (A-01). With ideal affinities the textbook rule gives type II, as stated (D-05).
- A positive, modest valence-band offset at both interfaces (narrower form of C-08, C-09), and a 0.13 eV difference between the two samples (C-11, C-12).
- Sound practice: a pristine reference for each material, in situ cleaning, contamination spectra in the SI, profiles shown.

## 3. Main problems

### 3.1 Critical

#### I-1: The type-I lineup is not established (C-10)

With the paper's gaps (1.12 and 0.66 eV) type I needs 0 < VBO < 0.46 eV. The offsets rest on (core level - VBM) of 98.79 eV for Si and 28.97 eV for Ge from linear extrapolation (Fig. 2), with no uncertainty. Kraut et al. report Ge 3d to VBM of 29.55 ± 0.02 eV on Ge(110) with a precise valence-edge method [C-002; the model fit is described in C-005]. Estimate: 3d5/2 ≈ 29.32 eV (the same whether 29.55 is read as a doublet centroid or a half-height midpoint), giving VBO ≈ 0.56 and 0.43 eV and conduction-band offsets of about -0.10 and +0.03 eV: staggered for the grafted sample, marginal for the bonded one. The surface and method differ from the paper's, so the finding is that the lineup is unverified, not that it is shown wrong. The estimate would be falsified if a model-fit VBM on the same Ge returned 28.97 eV.

**Resolution.** Refit the Ge and Si valence edges with a density-of-states model, repeat on several samples, and quote propagated uncertainties.

### 3.2 Major

#### I-2: The offset values need uncertainties and a checked reference (C-08, C-09, C-12)

A positive, modest VBO stands for both samples, but 0.08 and 0.21 eV could be about 0.43 and 0.56 eV with the reference above, and the absolute conduction-band offsets move with them; only their 0.13 eV difference is independent of the references. In fairness to the paper, its two values agree with published XPS offsets for strained Si on Ge(100), 0.22 ± 0.13 and 0.17 ± 0.13 eV [C-003, C-004]; Ge on Si(100) gives 0.74 to 0.83 eV and the strain-averaged offset is 0.49 ± 0.13 eV [C-003]. The paper states no Si strain and makes no comparison.

#### I-3: The 0.13 eV difference is not isolated or reproduced (C-11, D-02, D-03)

The difference (Si 2p - Ge 3d: 70.03 against 69.90 eV) comes from one sample of each type, analysed at different times ("under identical conditions", p. 8) after about 570 and 360 s of sputtering (Figs. S5, S6), with different wet chemistry and anneals, and carbon detected on the grafted one. No uncertainty is given. A matched ALD-cycle series with replicates would settle it.

#### I-4: Mechanism and method-validation statements outrun the data (B-03, C-05, D-01)

The 400 cm-1 feature lies where Alonso and Winer place the Si-Ge mode in alloys [C-007], but no estimate shows an interface layer would give it, and the fit uses a different background from the comparison spectra. A stable Si 2p shape does not show the crystal survived ion milling. The Ge 3d shift is not separated from band bending or damage. Each needs its own measurement (cross-section TEM, common-background Raman fits, sputter-energy series).

## 4. Minor and cosmetic points

- Table 1 swaps the "Pristine Ge" and "Pristine Si-NM" rows; text gives Ge VBM 0.32 eV, figure and table 0.30 (C-02).
- The printed Kraut equation has a sign error (C-07). CBO appears as 0.24 and 0.25 eV (C-12).
- Equivalence of the liquid-undercut bond to vacuum wafer bonding is expected, not shown (A-03); the cited works do not compare the two [C-009], and the anneal source reports a 7 nm interfacial layer [C-008]. The paper states that the methods differ.
- The distorted-lattice and trap explanation is untested (D-04).
- SI text for Fig. S6 names the grafted interface although the figure is of the bonded sample.
- Fig. S1 is missing (A-05); 99.87 % relaxation and 0.17 % strain do not fit together (A-04).
- The C 1s peak on the grafted interface is strong, not weak (B-05); Al 2p does not show a resolved Al2O3 peak (B-06).
- O 1s on the bonded interface is weak but visible (A-02). Membrane equivalence is asserted (A-06).
- Passivation, trap reduction and Ge-O statements lack measurements here (B-07, B-08, B-09); the Raman absence does not show separation (B-04).
- The Si binding-energy shift of 0.03 eV is not significant as shown (C-13). Al2O3 charge is a hypothesis (D-06).
- Diode figures mix two devices and cite the wrong reference (E-03); the source anneals at 250 °C (E-04).
- Performance superlative and device outlook need date or demonstration (E-01, E-05, E-06).
- E-02, the statement of a gap in knowledge, stands with low confidence.

## 6. References

Refs 13 and 22 were read in full; refs 7, 8, 11, 17, 24, 26 and 27 as abstracts. Ref. 17, cited for the diode figures, is about Si/MgCdTe. Ref. 13 supports better grafted diodes but not the quoted pairing or the anneal. Refs 25 and 28 could not be read.

## 7. Methods

XPS: references, cleaning and line shapes are sound; uncertainties, VBM method and literature comparison are missing. Profiling: shown, but damage unbounded and depth unmatched. Raman: control included; backgrounds differ. Design: shared starting materials, but several variables change at once and there are no replicates. Reporting: several internal inconsistencies and a missing SI figure. Data only on request.

## 8. What would settle the open questions

1. **Smallest set for I-1 and I-2:** model-fit VBMs on the same Si and Ge, with propagated uncertainties.
2. Replicate samples measured in alternation at matched sputter depth.
3. An ALD-cycle series (0 included) through one process.
4. Offsets against sputter energy and residual Si thickness.
5. Cross-section TEM/EELS and D_it on both interfaces.
6. The full SI, corrected table and equation, deposited raw spectra.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-08: bonded VBO 0.08 eV | established in part |
| C-09: grafted VBO 0.21 eV | established in part |
| C-10: type I for both | not established |
| C-11: VBO increases from 0.08 to 0.21 eV | established in part |
| C-12: CBO falls from 0.38 to 0.25 eV | established in part |
| B-02: Raman distinguishes the two | established |
| D-02: sensitivity to bonding and electrostatics | established in part |
| D-03: pathway as a control parameter | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | grafted stack as described | 1 | Supported | — | Medium |
| A-02 | bonded interface free of impurities | 1 | Partially Supported | Minor | Medium |
| A-03 | equivalence to wafer bonding | 2 | Unsupported | Minor | Medium |
| A-04 | Ge relaxation and residual strain | 1 | Contradicted | Minor | Medium |
| A-05 | Ge surface roughness | 1 | Cannot Evaluate | Minor | High |
| A-06 | membranes leave chemistry unchanged | 1 | Unsupported | Minor | Medium |
| B-01 | second-order Ge features | 1 | Supported | — | High |
| B-02 | Raman distinguishes the interfaces | 1 | Supported | — | Medium |
| B-03 | 400 cm-1 mode confirms Si-Ge bonding | 2 | Unsupported | Major | Medium |
| B-04 | absence of mode shows separation | 1 | Unsupported | Minor | Medium |
| B-05 | minimal carbon at grafted interface | 1 | Unsupported | Minor | Medium |
| B-06 | Al2O3 dominates interface chemistry | 1 | Unsupported | Minor | Medium |
| B-07 | dangling bonds passivated by Si-O | 2 | Partially Supported | Minor | Medium |
| B-08 | traps greatly reduced | 2 | Unsupported | Minor | Medium |
| B-09 | no Ge-O because O prefers Si | 1 | Partially Supported | Minor | Low |
| C-01 | reference core levels | 1 | Supported | — | High |
| C-02 | reference VBM values | 1 | Contradicted | Minor | High |
| C-03 | interface core levels | 1 | Supported | — | High |
| C-04 | profiling approaches the interface | 1 | Supported | — | High |
| C-05 | crystallinity intact after milling | 2 | Unsupported | Major | Medium |
| C-06 | remaining Si below 10 nm | 1 | Supported | — | Medium |
| C-07 | Kraut equation as printed | 1 | Contradicted | Minor | High |
| C-08 | bonded VBO 0.08 eV | 2 | Partially Supported | Major | Medium |
| C-09 | grafted VBO 0.21 eV | 2 | Partially Supported | Major | Medium |
| C-10 | type-I alignment for both | 2 | Unsupported | Critical | Medium |
| C-11 | VBO increases with grafting | 2 | Partially Supported | Major | Medium |
| C-12 | conduction-band offset reduction | 2 | Partially Supported | Major | Medium |
| C-13 | core levels shift to higher binding energy | 2 | Partially Supported | Minor | Medium |
| D-01 | chemical shift from covalent bonds | 2 | Unsupported | Major | Medium |
| D-02 | sensitive to bonding and electrostatics | 2 | Partially Supported | Major | Medium |
| D-03 | pathway as a control parameter | 2 | Partially Supported | Major | Medium |
| D-04 | deviation due to distorted bonds and traps | 2 | Unsupported | Minor | Medium |
| D-05 | deviation from affinity rule | 1 | Supported | — | High |
| D-06 | Al2O3 charge and dipoles act on alignment | 2 | Unsupported | Minor | Medium |
| E-01 | grafted junctions outperform others | 2 | Partially Supported | Minor | Medium |
| E-02 | band alignment not previously understood | 1 | Supported | — | Low |
| E-03 | diode figures of merit | 1 | Contradicted | Minor | High |
| E-04 | same conditions as previous work | 1 | Contradicted | Minor | High |
| E-05 | bonded lineup better for diode | 2 | Unsupported | Minor | Medium |
| E-06 | grafting more versatile platform | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu et al., arXiv:1812.10225 | full text | confirmed |
| C-002 | Kraut et al. 1980 | abstract | confirmed |
| C-003 | Yu et al. 1990 | abstract | confirmed |
| C-004 | Schwartz et al. 1989 | abstract | confirmed |
| C-005 | Kraut et al. 1983 | abstract | confirmed |
| C-006 | Gity et al. 2012 | abstract | confirmed |
| C-007 | Alonso and Winer 1989 | abstract | confirmed |
| C-008 | Tseng et al. 2013 | full text | confirmed |
| C-009 | Kiefer et al. 2011 | abstract | confirmed |
| C-010 | Abbasi et al. 2025 | abstract | confirmed |
| C-011 | Simon et al. 2015 | abstract | confirmed |
| C-012 | Kondratenko et al. 2011 | metadata | unverified |
| C-013 | Liu et al. 2017 (ref. 11) | abstract | confirmed |
| C-014 | Zhang et al. 2023 (ref. 28) | metadata | unverified |

## Appendix C: Limits of this review

Fig. S1 and SI printed page 2 are absent from the PDF (SI p. 1 breaks off mid-sentence and the next page is numbered 3). Raw spectra were not available. Most outside sources were read as abstracts; the Kraut Ge value's component convention is inferred. Refs 25 and 28 were not read beyond their records; refs 11 and 27 as abstracts only. Records of refs 5 and 18 were not checked. Values from figures carry reading uncertainty of about 0.2 eV for broad features.
