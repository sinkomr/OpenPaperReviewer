# Review of "Disentangling octahedral distortion and symmetry breaking in the ordered double perovskite SrLaCoNbO6"

| | |
|---|---|
| Paper | arXiv:2609.37835 v1 (published version Phys. Rev. B 114, 254102, not read) |
| Notices on the paper | none found on the arXiv page or in the Crossref record of the published version |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports temperature-dependent Raman spectroscopy (21-800 °C) and laboratory powder XRD (25-900 °C) on SrLaCoNbO6. The XRD case for a P21/n to I2/m transition between 700 and 800 °C holds: weak h+k+l odd reflections disappear and a monoclinic splitting remains. The claim of an octahedral distortion that vanishes near 300 °C does not hold as shown. It rests on oxygen positions refined from powder XRD where the cell is metrically cubic, and the same refinement procedure returns unequal in-plane bond lengths above 750 °C where the assigned space group requires them to be equal. That single internal test is the most important reason.

**In plain language.** The material changes its crystal symmetry at high temperature, and the X-ray data show this well. The paper also says that the small oxygen cages around the metal atoms become almost regular at about 300 °C. The X-ray method used cannot locate the light oxygen atoms well enough there to show it. Neutron measurements would settle the point.

## 2. What the paper establishes

- A B-site ordered P21/n phase at room temperature (A-01, A-02, A-04, A-05).
- Weak h+k+l odd reflections fade steadily and vanish between 700 and 800 °C (C-03); the 900 °C cell is monoclinic and I2/m describes the splitting better than I4/m (C-05, E-02).
- The a and b parameters cross near 300 °C with no change of reflection conditions (C-06).
- The P10, P11 and P13 Raman frequencies turn over near 350 °C (part of B-02); the P13 result rests on a strong band.
- Comparison temperatures quoted for related compounds cover the value found (F-02); no earlier high-temperature study was found (E-05).

## 3. Main problems

### 3.1 Critical

#### I-1: The octahedral distortion minimum and bond inversion are not established (D-01, D-02, D-03, D-05)

The bond lengths, the in-plane inversion and Δ → 0 come from oxygen coordinates refined from powder XRD. Δ recomputed from Table I matches Fig. 10 at 25 °C, so the arithmetic is right. Four things undermine the inputs.

1. Above 750 °C the P21/n refinement gives Co-O1 2.006 and Co-O2 2.077 Å, and Nb-O1 2.133 and Nb-O2 2.007 Å (Fig. 10, 900 °C). In the paper's assigned I2/m these pairs are one distance each. The procedure therefore produces splittings of 0.07-0.13 Å that symmetry forbids, comparable to or larger than the inversion being claimed.
2. At 300 °C a = b = 5.661 Å, c/√2 = 5.659 Å and β = 89.95° (Fig. 9): the metric is cubic within reading error, although the Co-O-Nb angles stay at 156-160°. Pseudo-cubic cells are a known obstacle to structure determination in related compounds [C-003].
3. An earlier refinement of the same composition gives mean Co-O 2.00 and Nb-O 2.07 Å at room temperature [C-001]; this paper gives 2.05 and 2.02 Å.
4. EXAFS on the compound at 300 K gives the two axial Co-O near 2.14 Å and four equatorial near 2.025 Å [C-002]; here the apical bond is the shortest, 2.02 Å.

The smooth trends and small esds do not answer this, since least-squares errors describe the minimum found and do not cover false minima or model error. The paper says neutrons would be desirable (p. 11) but the abstract and conclusion state the result without that limit. Resolution: neutron powder diffraction at several temperatures through 300 °C.

### 3.2 Major

#### I-2: Nature and temperature of the lower anomaly (E-01, E-06)

An anomaly without symmetry change is indicated by the Raman frequency turnover, but at 350 °C, not the headline 300±25 °C, which corresponds to the crossing of a and b. Two different expansion coefficients can give that crossing without a structural anomaly. At 750 °C the evidence is XRD extinction, not phonon renormalization.

#### I-3: Raman evidence for the high-temperature transition (B-05)

One spectrum lies above 750 °C, and the Results section itself says higher temperatures are needed, yet the conclusion cites abrupt Raman changes, with the XRD extinctions, as confirmation. The XRD half stands; the abrupt Raman change is not shown. Resolution: spectra every 25 °C from 650 to 900 °C.

#### I-4: The method is not validated for quantifying distortion (E-04)

Laboratory XRD finds the symmetry change. It has not been shown to quantify the octahedral distortion: no reference measurement, and the internal test of I-1 fails.

## 4. Minor and cosmetic points

- D-04: the bond-length steps at 750 °C contradict the paper's own I2/m refinement. Table I at 900 °C gives Co-O 1.995 (four) and 2.038 Å (two) and Nb-O 2.123 (four) and 1.990 Å (two), apical Co-O-Nb 176°; Figs. 10 and 11 differ by up to 0.12 Å and 10°. Quote distances above T_PT from I2/m. The transition itself does not depend on them.
- C-01: the XRD peak-height maximum is largely what overlap gives when a = b (simple simulation: 9-21% for the strongest group, 30-50% near 56°), so it is not separate evidence; show integrated intensities.
- B-03: loss of P10 and P11 is broadening under a rising background, and both remain allowed in I2/m.
- B-06: P4 has almost no fitted area at 750-800 °C, so Raman mode counting does not exclude I4/m or R-3c; the XRD comparison (Fig. 6) does that work.
- B-01: Raman areas peak near 350 °C in most modes together; a change in collection efficiency is not excluded.
- B-02: P13 linewidth shows no visible anomaly. B-04: the sensitivity argument for bending modes is asserted.
- C-02: the "new reflections" above 400 °C are splitting of existing ones; the later text partly says so.
- C-07: bond lengths jump while second-order character is inferred from the cell. C-09: K0 assumes N = 10 for a 20-atom cell.
- C-10: longer wavelength does not by itself raise oxygen sensitivity. C-12: plotted high-temperature peaks sit about 0.1° from Table I positions; state the displacement treatment.
- C-04: test R-3, not R-3c. E-03: no group-subgroup analysis is shown. Table I site letters should be 4i and 8j.
- D-06: the O1 angle bends away from 180° above 300 °C. D-08, E-07: reasonable suggestions, not tests.
- A-06, C-08, C-11, D-07, F-01: the evidence was not available (supplement or full text).
- A-03 (cosmetic): 33 infrared-active modes, not 36.
- [35] and [63] are the same paper. The Δ panels of Fig. 10 are labelled (b) and (d) against (c) and (d) in the caption. Eqs. 3 and 4 are not the measures defined by Robinson et al. [C-010], cited for them.

## 6. References

Deep-dives: [53] and [55] support what they are cited for; [57] is cited only for low-temperature anomalies, but its EXAFS distances disagree with this paper; [33] supports the need for care; [62] and [63] support mode assignments in part; the 1.93 Å threshold attributed to [46] could not be checked. Howard et al. [C-004], the standard group-theory reference for this assignment, is not cited.

## 7. Methods

Sound: two radiations, air against vacuum comparison described, β constrained from the higher-Q data, extinction analysis, direct comparison of candidate models at 900 °C. Gaps: oxygen positions at a pseudo-cubic metric; P21/n distances reported above T_PT; displacement and temperature calibration not described; no agreement factors for rejected models; coarse and short Raman series above 700 °C; no data statement in v1.

## 8. What would settle the open questions

1. Neutron powder diffraction at about 25, 300, 500 and 850 °C (smallest set that resolves the Critical findings).
2. Without neutrons: refine above T_PT in I2/m, report correlation matrices, starting-value and restraint tests, and esds from those tests.
3. Integrated XRD intensities and widths against temperature.
4. Raman every 25 °C from 650 to 900 °C, with an intensity reference and a repeat heating run.
5. Deposit raw patterns, spectra and CIFs, and state displacement parameters.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-06: two anomalies at 300±25 and 750±25 °C | established in part |
| E-01: low-temperature anomaly is an isostructural octahedral distortion | established in part |
| D-02: inversion of the in-plane bond hierarchy | not established |
| D-03: radial and angular distortion go to near zero | not established |
| E-02: P21/n to I2/m transition | established |
| E-04: laboratory approach disentangles the two without neutrons | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Room-temperature space group | 1 | Supported | none | High |
| A-02 | B-site order | 1 | Supported | none | Medium |
| A-03 | Zone-centre mode count | 1 | Contradicted | Cosmetic | High |
| A-04 | Element distribution | 1 | Supported | none | Medium |
| A-05 | SAED superlattice spots | 1 | Supported | none | Medium |
| A-06 | Lorentzian line shape | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Intensity anomaly near 300 °C | 2 | Partially Supported | Minor | Medium |
| B-02 | Self-energy anomalies of P10, P11, P13 | 2 | Partially Supported | Minor | High |
| B-03 | P10/P11 disappearance | 2 | Unsupported | Minor | Medium |
| B-04 | Bending and translational modes | 2 | Partially Supported | Minor | Medium |
| B-05 | Raman change at the 750 °C transition | 2 | Partially Supported | Major | High |
| B-06 | Raman exclusion of R-3c and I4/m | 2 | Unsupported | Minor | Medium |
| C-01 | XRD intensity maximum near 300 °C | 2 | Partially Supported | Minor | High |
| C-02 | New reflections above 400 °C | 2 | Contradicted | Minor | High |
| C-03 | Extinctions fix T_PT | 2 | Supported | none | High |
| C-04 | Cubic and rhombohedral models rejected | 2 | Partially Supported | Minor | High |
| C-05 | I2/m fits better than I4/m | 2 | Supported | none | Medium |
| C-06 | Lattice parameters cross near 300 °C | 2 | Supported | none | Medium |
| C-07 | Continuity and order of the transitions | 2 | Partially Supported | Minor | Medium |
| C-08 | No DSC latent heat | 1 | Cannot Evaluate | Minor | High |
| C-09 | Debye-Grüneisen fit | 1 | Partially Supported | Minor | High |
| C-10 | Radiation choice for oxygen | 1 | Unsupported | Minor | Medium |
| C-11 | Vacuum and air give the same patterns | 1 | Cannot Evaluate | Minor | High |
| C-12 | Refinement parameters | 1 | Partially Supported | Minor | Medium |
| D-01 | Bond lengths converge at 300 °C | 2 | Unsupported | Major | High |
| D-02 | Inversion of in-plane bond hierarchy | 2 | Unsupported | Critical | High |
| D-03 | Distortion minimum at T_OD | 2 | Unsupported | Critical | High |
| D-04 | Step changes at T_PT | 2 | Contradicted | Minor | High |
| D-05 | Bond inversion explains Raman turnover | 2 | Unsupported | Major | Medium |
| D-06 | Tilt angles straighten steadily | 2 | Partially Supported | Minor | High |
| D-07 | Angular distortion tracks radial | 2 | Cannot Evaluate | Minor | High |
| D-08 | Low-energy modes couple to tilts and A cations | 2 | Partially Supported | Minor | Medium |
| E-01 | Low-temperature anomaly is isostructural | 2 | Partially Supported | Major | Medium |
| E-02 | High-temperature transition is P21/n to I2/m | 2 | Supported | none | Medium |
| E-03 | Group theory and Rietveld confirmation | 2 | Partially Supported | Minor | High |
| E-04 | Laboratory method disentangles the two effects | 2 | Partially Supported | Major | High |
| E-05 | Novelty | 1 | Supported | none | Medium |
| E-06 | Two anomalies and their temperatures | 2 | Partially Supported | Major | High |
| E-07 | Structural origin, not spin state or vacancies | 2 | Partially Supported | Minor | Medium |
| F-01 | Co-O length criterion | 1 | Cannot Evaluate | Minor | Medium |
| F-02 | Comparison transition temperatures | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. Kumar and R. S. Dhaka, Unraveling magnetic interactions and the spin state in insulating Sr2-xLaxCoNbO6, Phys. Rev. B 105, 245155 (2022); arXiv:2003.04312 | full_text | confirmed |
| C-002 | A. Kumar, C. Ulrich, R. S. Dhaka, Lattice dynamics and structural correlations in antiferromagnet SrLaCoNbO6 double perovskite, arXiv:2607.07630 (2026) | full_text | confirmed |
| C-003 | P. W. Barnes, M. W. Lufaso, P. M. Woodward, Structure determination of A2M3+TaO6 and A2M3+NbO6 ordered perovskites: octahedral tilting and pseudosymmetry, Acta Cryst. B62, 384 (2006) | abstract | confirmed |
| C-004 | C. J. Howard, B. J. Kennedy, P. M. Woodward, Ordered double perovskites - a group-theoretical analysis, Acta Cryst. B59, 463 (2003) | abstract | confirmed |
| C-005 | J.-M. Chen et al., A complete high-to-low spin state transition of trivalent cobalt ion in octahedral symmetry in SrCo0.5Ru0.5O3-d, J. Am. Chem. Soc. 136, 1514 (2014) | abstract | confirmed |
| C-006 | J.-W. G. Bos and J. P. Attfield, Magnetic frustration in (LaA)CoNbO6 (A = Ca, Sr, and Ba) double perovskites, Phys. Rev. B 70, 174434 (2004) | abstract | confirmed |
| C-007 | M. N. Iliev et al., Raman spectroscopy of ordered double perovskite La2CoMnO6 thin films, Phys. Rev. B 75, 104118 (2007) | abstract | confirmed |
| C-008 | R. Ray et al., Effects of octahedral tilting on the electronic structure and optical properties of d0 double perovskites A2ScSbO6 (A = Sr, Ca), arXiv:1310.4853 | full_text | confirmed |
| C-009 | R. L. Andrews, A. M. Heyns, P. M. Woodward, Raman studies of A2MWO6 tungstate double perovskites, Dalton Trans. 44, 10700 (2015) | abstract | confirmed |
| C-010 | K. Robinson, G. V. Gibbs, P. H. Ribbe, Quadratic elongation: a quantitative measure of distortion in coordination polyhedra, Science 172, 567 (1971) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary material (Table S1, Figs. S1-S17) was not obtained: the publisher page refused automated access and the dataset host is blocked. Five claims are Cannot Evaluate and several others are only partly checkable.
- The published version was not read; findings apply to arXiv v1.
- No raw data or CIFs. No refinement was repeated; distances were recomputed from Table I only.
- Values from figures were read from rendered images. The Δ values between 400 and 700 °C read from Fig. 10 could not be matched better than about a factor of 1.5 by eye-read distances; the end points match.
- [55] was read as an abstract only, so its neutron bond lengths were not compared.
- References other than those listed in Appendix B were not opened; where a source was read as an abstract only, the access column says so.
- The continuity of the P21/n to I2/m step in the group-subgroup scheme is reviewer knowledge; only the abstract of [C-004] was read.
- The statement that relative oxygen sensitivity is wavelength-independent and the assignment of 4i and 8j sites are textbook knowledge, not checked against a source here.
