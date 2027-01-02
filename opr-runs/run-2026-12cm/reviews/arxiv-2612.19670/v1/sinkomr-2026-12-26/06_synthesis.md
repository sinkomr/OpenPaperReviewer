# Review of "Subnanometer interlayer bridges phonons and enhances interfacial thermal conductance across bonded Si/diamond"

| | |
|---|---|
| Paper | arXiv:2612.19670, v1 |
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

The paper bonds Si to single-crystal diamond with only the Si side ion-activated, anneals at 1000 °C, and reports that the amorphous interlayer thins from 4.88 to 0.98 nm while the interfacial thermal conductance (ITC) rises from 69.9 to 200.7 MW m−2 K−1. The thinning and a large rise in ITC are supported by the main-text figures and stated uncertainties. The explanation is not established: the "new" vibrational mode is not separated from a subtraction artefact, the split between thinning and mode bridging rests on an estimate that leaves a remainder (the a-Si term is about 20–40 % of the drop for the paper’s own conductivity range) without identifying its cause, and the stronger Si–C bonding rests on a supplement that was not available. The claim of a record among non-epitaxial structures does not hold as written, on the abstract of a study the paper does not cite. The most important reason for caution is that the mechanism in the title rests on residuals of a two-spectrum fit that are not zero in bulk Si.

**In plain language.** Heating the bonded silicon–diamond joint made the glassy layer between them much thinner and let heat cross it about three times more easily. The paper's measurements show this reasonably well, though the final number is uncertain by about a quarter. Why it happens, beyond the layer getting thinner, has not been shown. The "record" claim is too broad.

## 2. What the paper establishes

- A SAB process with one-sided activation gives a bond with no visible voids and a Si-rich amorphous layer (A-01, A-02, A-05, A-08).
- Annealing thins that layer from about 5 nm to about 1 nm, recrystallizes it from the Si side and narrows the Si–C mixing zone, seen by HRTEM and EELS (A-04, A-06, A-07, B-02).
- TDTR gives 70 ± 11 and 201 ± 54 MW m−2 K−1, a rise of about threefold (C-02, C-04). The paper states these uncertainties, which is good practice.
- Vibrational modes in the as-bonded amorphous Si are about 5 meV softer and broader than in crystalline Si, and this is no longer resolved after annealing (D-01, D-03). Smaller shifts are seen in the plotted data (D-04, D-09).
- For the paper’s own conductivity range, bulk a-Si resistance is probably less than half of the resistance drop; what else changes is not identified (E-01, E-04).
- No SAB Si/diamond interlayer thinner than this one was found (F-04), and no earlier interfacial vibrational data for it (F-07); neither search was exhaustive.

## 3. Main problems

### 3.1 Critical

None. Each headline claim that fails as written survives in a narrower form.

### 3.2 Major

#### I-1: The new bridging mode is not separated from a fitting artefact (D-06, D-07, D-11)

The interfacial spectra are residuals after fitting bulk Si and bulk diamond spectra. They carry large negative lobes near 60 and 155–160 meV. In Fig. 4f the β2 (about 70 meV) and α2 (about 45 meV) features sit on either side of the negative lobe at the Si peak, are brightest near 8 nm (on the Si side of the marked region, which starts near 9.7 nm), and β2 with the negative band extends faintly into bulk Si, where a correct decomposition should leave nothing. A small mismatch in the width, position or weight of the Si reference would produce this pattern. Delocalized scattering from polar modes could spread interface signal into Si, but would not by itself explain the negative band at the Si peak, and the paper does not discuss either. α1 and γ1 are already present before annealing, so "new modes" rests mainly on β2. The resemblance to crystalline SiC holds for peak positions below 125 meV but not over the whole spectrum: in a reviewer digitization of Fig. 4g,h the correlation over 25–180 meV is 0.60 as-bonded and 0.41 annealed, while over 25–125 meV, where the α2, β2 and γ2 features the paper compares lie, with free amplitude the annealed shape fits better (D-08, Minor). No transport calculation connects any of these features to conductance. What is established is that the interface has vibrational weight that bulk Si plus bulk diamond does not describe.

![Residual map of the annealed interface](figures/fig4f_crop.png)

*Look at the band at about 70 meV (β2) and the blue band just below it: both continue to the left of the dashed lines into Si. From Fig. 4f of Yin et al., arXiv:2612.19670v1; panel cropped.*

Resolution: refit with free shift and width of the Si reference, show zero residual in bulk, show raw spectra, repeat on a second area.

#### I-2: The split between thinning and mode bridging does not follow from the estimate (E-02, E-03, E-04, E-05)

Resistances are 14.3 and 5.0 m2 K GW−1, a drop of 9.3 ± 2.7 from the stated uncertainties. The a-Si term t/κ is 2.2 (24 %) for t = 3.8 nm and κ = 1.7. It is:

| t (nm) | κ (W m−1 K−1) | t/κ (m2 K GW−1) | share of 9.3 | share of 6.7 (one sigma low) |
|---|---|---|---|---|
| 3.8 | 2.0 | 1.9 | 20 % | 28 % |
| 3.8 | 1.7 | 2.2 | 24 % | 33 % |
| 3.8 | 1.0 | 3.8 | 41 % | 57 % |

The range κ = 1–2 is the paper’s own (p. 4), and t = 3.8 nm is about the thickness removed. The authors can fairly reply that the remainder, more than half at central values, sits at the two boundaries of their series decomposition (p. 12), which is accepted (E-04, Partially Supported). It does not show which boundary property changed: removal of a boundary, better Si–C bonding, less disorder or TDTR input error would all serve. So the estimate does not identify vibrational bridging (E-02), and an upper bound set by new modes (E-05) is not shown. Resolution: a series that varies thickness and bonding separately, or atomistic transport on the measured structures.

#### I-3: Chemical assignment rests on unavailable or indirect evidence (B-03, B-04)

"Stronger Si–C bonds" is supported only by Fig. S4, which was not supplied and could not be found. "a-SiC-like" rests on a Si–C mixed zone, a plasmon fit using an a-SiC reference, and a vibrational comparison with crystalline SiC. Si–C mixing is established; its amorphous SiC character is not. Resolution: Si L2,3 and C K spectra of both states against a-SiC and 3C-SiC standards.

#### I-4: TDTR inputs are not reported, and sensitivity is offered as proof of reliability (C-01, C-03)

No value of Si thickness, Si or diamond conductivity, Al thickness or Al/Si conductance appears in the main text. In Fig. 3a a ±10 % change in G moves the ratio by about 3 % (as-bonded) and 1.4 % (annealed), almost independently of delay, so other amplitude-setting inputs can imitate it. As an illustration with assumed values (d = 0.8 µm, κ = 100 W m−1 K−1), the Si film alone is 8 m2 K GW−1, more than the annealed interface. The measured values and their stated uncertainties are accepted here (C-02), but a reader cannot check them. A tutorial on the method sets out the sensitivity analysis needed (arXiv:1807.01258, read). Resolution: input table, all sensitivity curves, and a joint confidence map.

#### I-5: The record claim is broader than the comparison made (F-01)

"Among non-epitaxial structures" includes, for example, diamond grown on Si through amorphous layers. Fig. 3b compares only metal-bonded, transfer-printed and SAB structures. Malakoutian et al. (doi:10.1002/aelm.202400146; abstract only read) report diamond/Si thermal boundary resistance below 2 m2 K GW−1 with an a-SiC interlayer, which is above 500 MW m−2 K−1; the abstract does not say whether this was measured or modelled. The narrower statement that 201 is the highest central value among the bonded and transferred structures shown does stand. The verdict is Partially Supported rather than Contradicted because that narrower form holds and only the abstract was read. Resolution: restrict the claim, or show why that result is not comparable.

## 4. Minor and cosmetic points

- A-03, B-05: evidence in missing Figs. S1 and S5.
- B-01: carbon enrichment is stated without a composition measurement.
- C-05: systematic uncertainties are not itemized.
- D-08: the resemblance to SiC holds for the compared features below 125 meV after amplitude scaling, not for the whole residual.
- E-01: the 23.7 % share is for one choice of inputs; give the range.
- D-02, D-05: interpretations of softening are untested.
- D-10: "atomically resolved" is not shown in Fig. 4a,b.
- F-02: the ranking above the 158.7 result is within overlapping uncertainties.
- F-05: the 16 nm and 5.6 nm literature values could not be checked.
- F-06: reference numbers for hydrophilic bonding and transfer printing are swapped (cosmetic).
- F-08: no data test an optimum thickness.
- Fig. 4 marks an annealed amorphous region about 1.5 nm wide; the text says 0.98 nm. State which definition applies.
- Units are printed as MW m−1 K−1 on pp. 3–4.
- Supplementary figure numbers differ between Results (S6–S8) and Methods (S7–S9).
- Ref. 54 has no venue or year; ref. 51 does not concern Si/diamond; refs 13/48, 14/49, 30/34 and 36/46 are duplicates.

## 6. References

Read at abstract level and consistent with their use: refs 28, 30/34, 42, 50, 52. Ref. 41 reports a 5 nm layer after 1000 °C. Ref. 49 is a transfer-printing paper, so its use for hydrophilic bonding does not hold, and ref. 51 does not support its use. Could not access for the statement at issue: refs 23, 27 (not opened), 31 and 44 (abstract lacks the value or feature). One tutorial (arXiv:1807.01258) was read in full text in part (the sensitivity section).

## 7. Methods

Imaging and elemental mapping are sound for the thickness change (Topic 4). TDTR reports totals of uncertainty but not inputs or components (Topics 1, 2). The residual analysis lacks a bulk null and raw spectra (Topic 3). Only two states were compared, so causes are not separated (Topic 5). Data are on request and the supplement is absent (Topic 6).

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Artefact test of the residual analysis (I-1). 
2. Partial-anneal or thickness series with TDTR and EELS, or atomistic transport (I-2).
3. Post the supplement, including Fig. S4 and a TDTR input table with sensitivities (I-3, I-4).
4. Restate the record claim (I-5).
5. Repeat on an independent bond.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: interlayer thins from 4.88 to 0.98 nm | established |
| B-03: stronger Si–C bonding | not established |
| B-04: annealed interlayer is a-SiC-like | established in part |
| C-02: ITC 69.9 and 200.7 | established |
| C-04: 2.9-fold increase | established |
| D-07: new modes bridge phonons | established in part |
| E-03: two contributions raise the ITC | established in part |
| F-01: record among non-epitaxial structures | established in part |

"Established" for C-02 means within the stated uncertainties, with fit inputs unchecked (I-4).

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Si sputtered onto diamond during activation | 1 | Supported |  | Medium |
| A-02 | No visible voids | 1 | Supported |  | Medium |
| A-03 | FIB-SEM: planar, void-free | 1 | Cannot Evaluate | Minor | High |
| A-04 | Interlayer thins from 4.88 to 0.98 nm | 2 | Supported |  | Medium |
| A-05 | 3.8 nm Si-rich amorphous layer before annealing | 2 | Supported |  | Medium |
| A-06 | Recrystallization and narrowing of the mixing zone | 2 | Supported |  | Medium |
| A-07 | Solid-phase epitaxial growth from the Si side | 1 | Supported |  | Medium |
| A-08 | Little amorphous carbon | 2 | Supported |  | Medium |
| B-01 | Carbon enrichment in the shrinking region | 2 | Unsupported | Minor | Medium |
| B-02 | Narrowing of the fitted intermediate component | 2 | Supported |  | Medium |
| B-03 | Stronger Si–C bonding by Si L2,3 | 2 | Cannot Evaluate | Major | High |
| B-04 | Annealed interlayer is a-SiC-like | 2 | Partially Supported | Major | Medium |
| B-05 | No oxygen detected | 1 | Cannot Evaluate | Minor | High |
| C-01 | Sensitivity confirms reliability | 2 | Partially Supported | Major | Medium |
| C-02 | ITC of 69.9 and 200.7 | 2 | Supported |  | Medium |
| C-03 | Independently measured inputs | 2 | Cannot Evaluate | Major | High |
| C-04 | 2.9-fold increase | 2 | Supported |  | Medium |
| C-05 | Uncertainty budget | 2 | Partially Supported | Minor | High |
| D-01 | Mode softening in amorphous Si | 2 | Supported |  | Medium |
| D-02 | Softening explains low thermal conductivity | 2 | Partially Supported | Minor | Medium |
| D-03 | Softening no longer resolved after annealing | 1 | Supported |  | Medium |
| D-04 | Diamond optical mode softens by ~2 meV | 2 | Supported |  | Low |
| D-05 | Softening reflects C–Si bonds | 2 | Partially Supported | Minor | Medium |
| D-06 | New β2 mode at about 70 meV | 3 | Unsupported | Major | Medium |
| D-07 | New modes bridge phonons | 3 | Partially Supported | Major | Medium |
| D-08 | Annealed features resemble crystalline SiC | 2 | Partially Supported | Minor | Medium |
| D-09 | Mode A weakens, α and γ shift up | 2 | Supported |  | Low |
| D-10 | Atomically resolved STEM-EELS | 1 | Partially Supported | Minor | Medium |
| D-11 | Residuals represent interfacial contributions | 2 | Partially Supported | Major | Medium |
| E-01 | a-Si resistance explains only ~23.7 % | 2 | Partially Supported | Minor | High |
| E-02 | Vibrational bridging must also contribute | 2 | Unsupported | Major | Medium |
| E-03 | Two main contributions to the increase | 2 | Partially Supported | Major | Medium |
| E-04 | Vibrational and bonding contributions likely dominant | 2 | Partially Supported | Major | Medium |
| E-05 | New modes set the upper bound | 2 | Unsupported | Major | High |
| E-06 | Quasi-ballistic below the decay length | 2 | Supported |  | Low |
| F-01 | Record ITC among non-epitaxial structures | 3 | Partially Supported | Major | Medium |
| F-02 | Highest among bonded and transferred | 3 | Partially Supported | Minor | Medium |
| F-03 | 1.5 times the best SAB value | 2 | Supported |  | Medium |
| F-04 | Smallest SAB interlayer reported | 2 | Supported |  | Low |
| F-05 | Literature interlayers stay at 16 nm after annealing | 1 | Cannot Evaluate | Minor | High |
| F-06 | Citation numbers for other bonding routes | 1 | Partially Supported | Cosmetic | High |
| F-07 | No prior interfacial vibrational data | 2 | Supported |  | Low |
| F-08 | Design guidance: keep a defined thickness | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Malakoutian et al. (doi:10.1002/aelm.202400146) | abstract | confirmed |
| C-002 | Jiang (doi:10.1063/1.5046944) | full_text | confirmed |
| C-003 | Zink (doi:10.1103/physrevlett.96.055902) | abstract | confirmed |
| C-004 | Woo et al. (doi:10.1109/iedm45741.2023.10413734) | abstract | confirmed |
| C-005 | He et al. (doi:10.26599/nr.2025.94908110) | abstract | confirmed |
| C-006 | Danner et al. (doi:10.35848/1347-4065/adc699) | abstract | confirmed |
| C-007 | Zhou et al. (doi:10.35848/1347-4065/ae51d7) | abstract | confirmed |
| C-008 | Liang (doi:10.1063/1.4978666) | abstract | confirmed |
| C-009 | Liang et al. (doi:10.7567/1882-0786/aaeedd) | abstract | confirmed |
| C-010 | Ohno et al. (doi:10.35848/1347-4065/ac5d11) | abstract | confirmed |
| C-011 | Qu et al. (doi:10.1016/j.rinp.2023.106827) | abstract | confirmed |
| C-012 | Adnan (doi:10.1103/84jf-svtg) | abstract | confirmed |
| C-013 | Yin et al. (doi:10.1021/acsami.5c21396) | abstract | confirmed |
| C-014 | Li et al. (doi:10.1016/j.apsusc.2026.167977) | metadata | unverified |
| C-015 | Liang et al. (doi:10.1016/j.diamond.2019.02.015) | metadata | unverified |
| C-017 | Yang et al. (doi:10.1038/s41928-022-00753-7) | abstract | confirmed |
| C-018 | Matsumae (doi:10.1016/j.scriptamat.2019.09.002) | metadata | unverified |
| C-019 | Matsumae (doi:10.1016/j.scriptamat.2020.09.006) | metadata | unverified |
| C-020 | Correction notice on paper ref. 37 (doi:10.1063/1.1505652) | metadata | unverified |
| C-021 | Mu et al. (doi:10.7567/apex.9.081302) | metadata | unverified |
| C-022 | Narayan and Holland (doi:10.1002/pssa.2210730129) | metadata | unverified |
| C-023 | Rudawski et al. (doi:10.1016/j.mser.2008.02.002) | metadata | unverified |
| C-024 | Hage et al. (doi:10.1126/science.aba1136) | metadata | unverified |
| C-025 | Chen et al. (doi:10.1103/revmodphys.94.025002) | metadata | unverified |

## Appendix C: Limits of this review

- Refs 38–40, 53, 57 and the correction notice on ref. 37 were checked as records only; no finding rests on them.
- Supplementary Figs. S1–S9 were not available (not on arXiv; no published version).
- Refs 23 and 27 were not read; repository and publisher hosts were blocked or refused. Ref. 31, 44, 50 and the Malakoutian study were read as abstracts only.
- The digitization of Fig. 4g,h is by trace colour from the rendered figure; treat correlations as approximate (about ±0.1).
- Positions read from Fig. 4f are approximate (about ±0.5 nm).
- No raw data were available. No TDTR forward model was run, because the fit inputs are not reported.
- Checklist items P-16 to P-18 are reviewer judgement without a verified benchmark.
- Two helper agents tried to fetch sources and obtained no text.
