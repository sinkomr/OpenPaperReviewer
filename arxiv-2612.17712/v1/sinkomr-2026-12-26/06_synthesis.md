# Review of "Mixed-metal rhenates with a layered structure"

| | |
|---|---|
| Paper | arXiv:2612.17712v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports new anhydrous mixed-metal rhenates, their average P-3m1 structures and their low-temperature magnetism and heat capacity. The synthesis and the structure type are supported by the diffraction data shown, and the high-field magnetization agrees well with the expected Fe2+/Fe3+ ratios. The interpretive claims go further than the evidence: separate Fe(II) and Fe(III) ordering, loss of long-range order caused by disorder, and unconventional or pseudospin physics are inferred from broad features without a direct probe. The most specific problem is in the heat capacity: the x = 0 curve plotted beside the new samples is on a per-Fe(ReO4)2 basis although labelled Fe2(ReO4)4, while the spin-entropy reference lines assume a formula twice that size, so the stated entropy deficit is not established. No finding is rated Critical.

**In plain language.** The authors made several new crystalline compounds in which two different metals share the same positions at random. The evidence that the compounds exist and have this layered structure is reasonable. The magnetic measurements are real, but the explanations offered for them are not yet tested. One set of heat measurements appears to mix two ways of counting the amount of material, which affects how much "missing" entropy there is.

## 2. What the paper establishes

- The compounds can be made below 450 °C in air (A-01), and no earlier report was found in a limited search (A-02).
- Their average structures are of the P-3m1 type with one mixed metal site (B-01, B-02); the reviewer's bond lengths from Table 1 are chemically reasonable. The a and c contrast is small (B-07).
- Magnetic samples show anomalies below 10 K with ZFC/FC splitting and hysteresis (C-01).
- The 9 T moments of the disordered Fe samples follow the nominal ionic mix within 3% (C-09, C-07), and LiCr is far from saturation (C-05).
- The mixed samples show broad heat-capacity features where the parents show sharp peaks (D-01). The LiCr feature is insensitive to 5 T (D-05); the Fe-series features are field sensitive (D-07).
- The LiCr θ/TA ratio is as stated (C-02), and the substitution route is demonstrated (E-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Mole basis of the heat capacity and the entropy deficit (D-02)

Fig. 5C, D label the x = 0 data Fe2(ReO4)4 and plot it "per formula". Its values (C(20 K) ≈ 34 J/mol/K; trapezoidal sum of the plotted Cmag/T ≈ 10 J/mol/K) are those of one mole of Fe(ReO4)2: the source paper has about 37 and 11-12 [C-001]. The green lines of Figs. 6 and 7 are R ln(2S+1) for the 4-Re formulas written in those panels. The natural reply is that the new samples are on that 4-Re basis and only the x = 0 label is wrong. Then the deficit holds (43-69% of the lines), but the x = 0 curves must be doubled and the comparison in D-04 reverses. If instead all curves share the 2-Re basis, the green lines are twice too high: the Fe series then recovers about 85-105% of its spin entropy over the measured range, and LiCr more than R ln 4 allows, which would point to the lattice subtraction. The 20 K values of the new samples (39-46 J/mol/K) fall between one and two times those of the 2-Re parents, so the plots do not settle it, and no molar masses are given. The statement that the entropy is "obviously lower" is therefore not yet established. Resolution: publish masses, molar masses, mole basis and the scaling of the LiSc(ReO4)4 reference.

![Fig. 5C and 5D: heat capacity and magnetic Cmag/T of the Fe series](figures/fig5cd.png)

*The black x = 0 curve is labelled Fe2(ReO4)4; compare its values with the per-Fe(ReO4)2 data of ref. 10. The x = 0.25 curve in (D) has a single maximum. From Fig. 5 of Ni et al., arXiv:2612.17712v1; cropped.*

#### I-2: Two transitions assigned to Fe(II) and Fe(III) (D-08, D-09)

Fig. 5D shows for x = 0.25 a smooth rise to one maximum at 8.8 K, with no feature at the 3.6 K listed in Table 2; for x = 0.75 the listed 2.1 K is the first data point. The paper also points to susceptibility: ZFC χ(T) of every mixed member peaks near 3.5 K (Figs. 4, 5A; Table 2), below the heat-capacity maximum. That is a second temperature scale, but such a peak also arises from one ordered or frozen state, and it does not identify the ion. What is shown is a 6-9 K feature plus low-temperature weight that grows with x. Assigning these to separate Fe(III) and Fe(II) orders on one randomly mixed lattice is not tested against a single broadened anomaly or a composition distribution. The paper reports that sealed-tube reannealing can broaden that distribution and says it heated in air instead (p. 2-3), but shows no homogeneity data in the supplied material. Peak heights follow the Fe2+ count only in trend. Temperature-dependent 57Fe Mössbauer spectra and heat capacity below 2 K would decide.

#### I-3: Disorder, disrupted order and unconventional physics (E-01, E-02)

The broad anomalies are shown (D-01). That long-range order is lost, and that disorder is the cause, is inferred without neutron, muon or ac-susceptibility data; spin-glass or cluster freezing and inhomogeneity remain open, and x = 0.25 keeps a large remanence. "Unconventional physical phenomena" has no stated test. The supported narrower statement: mixing on the M site coincides with broadened, composition-dependent magnetic behaviour.

## 4. Minor and cosmetic points

- A-03: EDX table not supplied; EDX cannot measure Li.
- A-04: composition drift on reannealing is asserted without data.
- B-03: occupancies were fixed, so "refined and confirmed" overstates.
- B-04: Le Bail confirms cell and symmetry, not the atomic model or phase fractions.
- B-05: Li2Zr c = 6.1826 Å is outside the quoted 6.12-6.16 Å.
- B-06: "Vegard" behaviour is not tested by a fit.
- C-03: positive θ indicates interactions, not ferromagnetic ordering.
- C-04: excess µeff is unexplained; spin-orbit coupling is not a likely cause for Cr3+ or high-spin Fe3+.
- C-06: LiCr hysteresis could be an impurity or freezing.
- C-08: "largest opening" holds for remanence, not coercive field.
- C-10: Fe(ReO4)2 reaches 4.7 µB per Fe, above the spin-only 4 µB.
- C-11: moments support mixed valence, not random occupancy.
- D-03: finite Cmag/T at 2 K is not entropy at 0 K.
- D-04: the parent-versus-mixed comparison depends on I-1.
- D-06: no ordered state is shown for LiCr.
- D-10: the upper feature moves from 8.8 to 6.6 K.
- E-03: "unconventional pseudospin physics" (p. 9) has no pseudospin or effective-spin analysis behind it and should be removed or shown; the conclusions do not rest on it.
- Wording: "Fe(ReO4)4" and "Fe2(ReO4)4" for Fe(ReO4)2; "Li2Zr(ReO4)4" in the Fig. 1 caption; site given as 1a in text and 1b in three Table 1 entries.

## 6. References

Ref. 10 (read as arXiv:2607.02848v1) supports the statements attributed to it, and its per-formula heat-capacity data expose the basis problem in I-1. All 15 reference records match their DOIs. The other references are background and were not read.

## 7. Methods

Sound: full M(H) loops and ZFC/FC curves; field-dependent heat capacity; seven single-crystal refinements with deposition numbers. Gaps: no Li assay, occupancies fixed, Le Bail only for bulk, no fit uncertainties, unspecified lattice subtraction and mole basis, data on request only.

## 8. What would settle the open questions

1. State the mole basis, molar masses and lattice scaling and release raw C(T) (I-1).
2. Heat capacity to below 1 K and 57Fe Mössbauer against temperature (I-2).
3. Neutron powder diffraction and ac susceptibility (I-3).
4. ICP-OES for composition, refined occupancies and Rietveld fits.

No finding is Critical, so no set is marked as required to resolve one; item 1 is the cheapest and most decisive.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: compounds synthesized below 450 °C | established |
| A-02: not previously reported | established |
| B-01: P-3m1, isostructural to the parents | established |
| B-02: disordered mixed M site | established |
| C-01: transitions, ZFC/FC splitting, hysteresis | established |
| D-08: two transitions in mixed-valence members | established in part |
| E-01: long-range order disrupted by disorder | established in part |
| E-02: complex, unconventional behaviour | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Synthesis of the new compounds | 2 | Supported | — | Medium |
| A-02 | Novelty of the compounds | 2 | Supported | — | Low |
| A-03 | EDX confirms composition | 1 | Cannot Evaluate | Minor | High |
| A-04 | Reannealing with transport agent raises Fe fraction | 1 | Unsupported | Minor | High |
| B-01 | P-3m1 structures isostructural to the parents | 2 | Supported | — | Medium |
| B-02 | Mixed disordered M site | 2 | Supported | — | Medium |
| B-03 | Disorder refined and confirmed by SCXRD | 2 | Partially Supported | Minor | High |
| B-04 | Bulk consistency by Le Bail | 1 | Partially Supported | Minor | High |
| B-05 | Intra- and inter-plane separations | 1 | Partially Supported | Cosmetic | High |
| B-06 | Vegard-like behaviour | 1 | Partially Supported | Minor | Medium |
| B-07 | Weak dimensionality contrast | 1 | Supported | — | Medium |
| C-01 | Transitions below 10 K with ZFC/FC splitting | 1 | Supported | — | High |
| C-02 | LiCr antiferromagnetic, small frustration | 1 | Supported | — | Medium |
| C-03 | Ferromagnetic ordering in the Fe series | 2 | Partially Supported | Minor | High |
| C-04 | Excess moment attributed to spin-orbit coupling | 2 | Unsupported | Minor | Medium |
| C-05 | LiCr unsaturated magnetization | 1 | Supported | — | High |
| C-06 | LiCr hysteresis and non-collinear interactions | 2 | Partially Supported | Minor | Medium |
| C-07 | LiFe saturates near 5 µB | 1 | Supported | — | High |
| C-08 | Li0.25 has the largest opening | 1 | Partially Supported | Cosmetic | High |
| C-09 | Saturation rises with Li | 2 | Supported | — | High |
| C-10 | Fe(ReO4)2 approaches spin-only saturation | 1 | Contradicted | Minor | Medium |
| C-11 | Magnetism confirms randomness and mixed valence | 2 | Partially Supported | Minor | Medium |
| D-01 | Broadened humps instead of λ peaks | 2 | Supported | — | High |
| D-02 | Recovered entropy far below R ln(2S+1) | 2 | Unsupported | Major | Medium |
| D-03 | Residual entropy at 0 K | 3 | Unsupported | Minor | High |
| D-04 | Parent has lower heat capacity | 2 | Unsupported | Minor | Medium |
| D-05 | LiCr hump independent of field | 1 | Supported | — | High |
| D-06 | LiCr has a more robust ordered state | 2 | Unsupported | Minor | Medium |
| D-07 | Fe-series humps are field sensitive | 1 | Supported | — | Medium |
| D-08 | Two transitions distinguished in mixed-valence members | 2 | Partially Supported | Major | Medium |
| D-09 | Separate Fe(II) and Fe(III) orders | 3 | Unsupported | Major | Medium |
| D-10 | Positions fixed, heights follow Fe ratio | 2 | Partially Supported | Minor | High |
| E-01 | Long-range order disrupted by disorder | 2 | Partially Supported | Major | Medium |
| E-02 | Atypical interactions and unconventional phenomena | 2 | Partially Supported | Major | Medium |
| E-03 | Pseudospin physics and exotic behaviour | 3 | Unsupported | Minor | High |
| E-04 | Route to functional quantum materials | 1 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ni et al., Phys. Rev. Materials 10, 094409 (2026), read as arXiv:2607.02848v1 | full_text | confirmed |

## Appendix C: Limits of this review

- Supporting Information (Tables S1-S3, Figs. S1-S10) and CCDC files were not available.
- Ref. 10 was read as a preprint; the published version was not opened.
- Refs. 1-9 and 11-15 were checked as records only; no verdict rests on their content.
- The novelty check was two web searches, not a structure-database search.
- Plot values were read from rendered figures; raw data are not public.
- Statements about crystal-field theory and standard practice are the reviewer's judgement and were not checked against sources.
