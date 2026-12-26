# Review of "Effect of sintering temperature, post annealing and aging treatment on local functional and nano scratch behavior of spark plasma sintered NiTi alloy"

| | |
|---|---|
| Paper | arXiv:2612.29128v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper sinters NiTi powder at 900-1150 °C, anneals at 500 °C, ages at 350 °C under 15 MPa, and compares porosity, transformation behaviour, cyclic nanoindentation and scratch friction, partly against commercial NiTi. The clearest results are that annealing sharpens the DSC peaks and that aged specimens accumulate less unrecovered indentation depth and, on average, show lower scratch friction. Several headline statements do not follow from the paper's own data: no hardness was measured; the gain in compaction from annealing is not shown (no same-specimen comparison, and the optical images, which agree with it at 900 and 1150 °C, show the reverse at 1050 °C); annealed pores are not more spherical; the quoted percentage gains are those against commercial NiTi although the abstract says other SPS samples; and the conclusions assign the best properties to a different sample from the abstract. The most important reason for caution is that text, figures and conclusions disagree in several places, including one figure panel that shows the wrong samples and a recovery-ratio plot that cannot be obtained from the depth data.

**In plain language.** The authors made a shape-memory metal from powder and tested how well its surface springs back after being pressed or scratched. A final low-temperature heat treatment seems to leave less permanent dent. Some other statements, such as that an intermediate heat treatment softens the metal and closes its pores, are not shown by the measurements in the paper.

## 2. What the paper establishes

- As-sintered material is mainly the B2 (austenite) phase by XRD (A-01), with Ti2Ni-type particles at boundaries (A-06).
- The 500 °C anneal turns broad DSC peaks into sharp ones at every sintering temperature (A-02).
- Indent spacing is ample (C-01); recovered depth of as-sintered samples settles near 0.16 µm (C-02); SAA1150 has the largest mean recovered depth (C-04); aged specimens have the least accumulated unrecovered depth (C-06).
- Porosity falls markedly from 900 to 1100 °C, supported by CT ordering and optical images, although the values are not secure (B-01, B-03).
- Methods done well: a full matrix of four sintering temperatures through three treatment states, DSC on every state, 20 scratches per specimen with pre- and post-scratch topography, and 200-cycle indentation at 16 sites.

## 3. Main problems

### 3.1 Critical

#### I-1: No hardness data behind "lower hardness" (A-03)

The abstract says annealing gives lower hardness and Sec. 3.6 uses that to explain friction. There is no hardness method, value or figure. The paper's indentation depths at 20 mN do not fill the gap: first-cycle total depth is larger after annealing at 900 and 1050 °C and smaller at 1100 and 1150 °C (means 0.233 and 0.234 µm). Report indentation hardness with scatter.

#### I-2: Better compaction after annealing is not shown (B-04)

CT porosity is lower for each annealed condition (Fig. 10), but no coupon is shown to have been scanned before and after, and the optical images reverse the order at 1050 °C: dark-pixel fraction about 6-14 % for SA1050 against 1-2 % for S1050 (this review's measurement, threshold 0.55-0.8 of the panel median). The strongest case for the claim is real: CT is lower at all four temperatures and the images agree at 900 and 1150 °C. It shows that the specimens examined differ, not that the anneal caused it. The proposed diffusion mechanism (B-05) depends on the effect. A same-coupon CT before and after the anneal would settle it.

![Optical images of S1050 and SA1050](figures/fig6_b_f.png)

*Panel (f), annealed (SA1050), shows much more pore area than panel (b), as sintered (S1050), the reverse of Fig. 10. From Fig. 6 of Bhardwaj et al., arXiv:2612.29128v1; cropped to panels b and f, lower labels removed.*

### 3.2 Major

#### I-3: Annealed pores are not smaller and rounder (B-08)

Fig. 11 median sphericity (as sintered, annealed) is 0.81, 0.71; 0.78, 0.63; 0.87, 0.79; 0.73, 0.79 for 900 to 1150 °C. Median size falls only at 1050 and 1100 °C. The conclusion says the opposite for shape. The one clause of Sec. 4 on size and shape needs correcting; the abstract does not make it.

#### I-4: Pore statistics are below the stated resolution (B-01, B-03, B-06)

Median equivalent diameters of 3.4-4.6 µm are smaller than one voxel (10.8 µm equivalent diameter for the stated 8.735 µm pixel; 6.2 µm for the also-stated 5 µm). The 0.24 % value is about 130 voxels (8.735 µm) or 690 (5 µm) in the analysed volume. Quoted "ESD ~12, sphericity ~0.5" are tail values. State the true voxel size and check against Archimedes density.

#### I-5: Precipitate identity, coherency and matrix composition (A-04, A-05)

Ni-rich lenticular particles are shown in two aged samples, without diffraction, size statistics or coherency analysis, and the Ni-rich matrix they require is not measured (powder stated as 50 at% Ni; A-08). Figs. 12c-f do show particles appearing on aging at 900 °C. Plates larger than 2 µm are not expected after 30 min at 350 °C from cited work reporting nanoscale Ni4Ti3 [C-004, C-005]; they may predate aging (hypothesis).

#### I-6: What causes the functional gains is not isolated (C-05, C-09, C-15)

The AUD reduction is clear, but recovered depth falls for SAA900; aged samples have Af of 42.6-47.4 °C, above room temperature, so they are not shown to be superelastic in the test; the commercial reference was annealed at 900 °C, not 500 °C; there is no stress-free aging control; internal stress, offered as an explanation, was not measured (C-14). Test at matched T - Af with replicate coupons.

#### I-7: Headline numbers and sample labels conflict (C-10, C-11, C-12)

Recomputed from the figures, SAA1150 against commercial AA-350 gives about +17 % recovered depth, -43 % AUD and -15 % CoF, close to the quoted numbers, which is what Sec. 4 says; the abstract says against other SPS samples, where the margins over SAA1100 are about +6 %, -8 %, -1 %. Sec. 4 gives the abstract's best values to SAA1100 and quotes for it a porosity measured on SA1100 (Sec. 3.2 argues that aging does not change pores, and SAA1100 does beat the commercial samples, but SAA1150 is ahead of it on all three means). AUD reads 0.036 µm rather than 0.03 and CoF 0.19 rather than 0.18.

#### I-8: Precipitate mechanism for scratch resistance (D-07)

Sec. 3.6 says Ni4Ti3 precipitates reduce friction by hindering dislocations. No dislocation observation under the scratches is shown, and residual depths are similar across groups. The statement restates a headline cause (aging precipitates improve scratch behaviour), so it needs TEM under the grooves or wording as a hypothesis.

## 4. Minor and cosmetic points

- C-13: the recovery-ratio plot (Fig. 17) does not follow from the depth data. RD/(RD+UD) from Figs. 15 and 16 at cycle 1 gives 91-92 % for SA900, SA1050 and commercial A; Fig. 17 shows 70 %, 56 % and 61 %. The same formula reproduces S900. No formula is stated. No conclusion uses these curves, but the figure needs correcting.
- D-02, D-04: Fig. 19a, captioned as-sintered, plots the aged samples (same as 19c; the as-sintered traces are in Fig. A3). Fig. 20 group means are 0.253 (as sintered) and 0.255 (annealed), though annealing raises friction at three of four temperatures. Most as-sintered and annealed samples are above the bulk value of 0.23, contrary to Sec. 3.6.
- A-07: "Ni2Ti3" in all samples has no evidence. A-08: the Ni-rich overall composition is not measured. A-09: no Af for S1150 in Table 2. A-10: Fig. 1d shows Af 39.6 °C and disagrees with Table 2.
- B-02, B-05, C-14, D-06: gas swelling, diffusion-assisted shrinkage, internal stress and softening are offered as explanations without measurements; the conclusions do not rest on them. B-07: pore extremes quoted as values.
- C-03, C-07, C-08: trend wording is wider than Figs. 15-16 (commercial samples do not stabilise).
- D-01, D-03, D-05: small or non-uniform differences; CoF still rises after 10 µm. D-08, D-09: cited sources only partly carry the statements.
- E-01: reference [37] is a study of infant pain measurement. E-02: scratch behaviour after 350 °C treatment had been studied, as the introduction itself says. E-03: no dissipation data. E-04: no between-compact data. E-05: the Zenodo record is restricted [C-016].
- Also: two XRD descriptions; "SA050" label in Fig. 6f; "SA1050" twice in Fig. 19b legend; reference [61] has a published corrigendum [C-015, unverified: record only]; [8] and [9] share a DOI.

## 6. References

Records of 69 of 72 references matched; three have no identifier. [57], [20], [25] support their use; [49], [65], [23], [32], [69] support it in part; [37] does not; [21] (for Sec. 3.6) and [62] could not be judged from abstracts. Most other references were checked as records only.

## 7. Methods

Sound: experimental matrix, DSC coverage, indent spacing and cycle count, scratch repetition. Gaps: unit of replication and composition unreported; CT resolution; aged precipitates without diffraction; phase state at test temperature; undefined recovery ratio and error bars; unmatched commercial reference; restricted data (Topics 1-7 of 05_methods.md).

## 8. What would settle the open questions

Smallest set resolving the Critical findings: (1) hardness of S and SA; (2) same-coupon CT before and after annealing at sub-micrometre to few-micrometre voxels, with Archimedes density. Then: (3) re-derived pore statistics; (4) release per-cycle indentation data and the recovery formula; (5) composition and indexed SAED; (6) indentation at matched T - Af with replicate coupons and stress-free aging; (7) corrected Fig. 19a and sample labels.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: Sharper transformations after annealing | established |
| A-03: Annealing lowers hardness | not established |
| A-04: Aging precipitates Ni4Ti3 | established in part |
| B-01: Porosity minimum at 1100 °C | established in part |
| B-03: SA1100 best compaction, 0.24 % | established in part |
| B-04: Annealing improves compaction | not established |
| C-05: Aging improves functional properties | established in part |
| C-09: Superior to commercial alloys | established in part |
| C-10: Improvements over other SPS samples | established in part |
| C-11: SAA1150 best combination | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phases from XRD | 1 | Supported | none | Medium |
| A-02 | Sharper transformations after annealing | 1 | Supported | none | High |
| A-03 | Annealing lowers hardness | 2 | Unsupported | Critical | High |
| A-04 | Aging precipitates Ni4Ti3 | 1 | Partially Supported | Major | Medium |
| A-05 | Coherent precipitates in SAA1150 | 2 | Unsupported | Major | Medium |
| A-06 | Grain-boundary Ti2Ni-type phase | 1 | Supported | none | Medium |
| A-07 | Ni2Ti3 in all samples | 1 | Unsupported | Minor | High |
| A-08 | Sintered samples are Ni-rich | 2 | Unsupported | Minor | High |
| A-09 | Af visible in S1100 and S1150 | 1 | Partially Supported | Minor | High |
| A-10 | Powder DSC below room temperature | 1 | Partially Supported | Minor | High |
| B-01 | Porosity minimum at 1100 °C | 1 | Partially Supported | Major | Medium |
| B-02 | Pore swelling mechanism | 2 | Unsupported | Minor | Medium |
| B-03 | SA1100 best compaction, 0.24 % | 2 | Partially Supported | Major | Medium |
| B-04 | Annealing improves compaction | 2 | Unsupported | Critical | Medium |
| B-05 | Diffusion-assisted shrinkage | 2 | Unsupported | Minor | Medium |
| B-06 | Pore size and sphericity in SA1100/SA1150 | 2 | Unsupported | Major | High |
| B-07 | S900 versus SA900 pore extremes | 1 | Partially Supported | Minor | Medium |
| B-08 | Annealed pores smaller and rounder | 2 | Contradicted | Major | High |
| C-01 | Non-interfering indents | 1 | Supported | none | High |
| C-02 | SPS recovered depth ~0.16 µm | 1 | Supported | none | High |
| C-03 | Annealing raises recovered depth | 1 | Partially Supported | Minor | High |
| C-04 | SAA1150 largest recovered depth | 2 | Supported | none | Medium |
| C-05 | Aging improves functional properties | 2 | Partially Supported | Major | Medium |
| C-06 | Least AUD after aging | 2 | Supported | none | Medium |
| C-07 | AUD stabilises in all samples | 1 | Contradicted | Minor | High |
| C-08 | AUD falls with sintering temperature | 1 | Partially Supported | Minor | High |
| C-09 | Superior to commercial alloys | 2 | Partially Supported | Major | High |
| C-10 | Improvements over other SPS samples | 2 | Partially Supported | Major | High |
| C-11 | SAA1150 best combination | 2 | Partially Supported | Major | Medium |
| C-12 | Conclusions name SAA1100 as best | 2 | Contradicted | Major | Medium |
| C-13 | Recovery ratio of annealed and commercial samples | 2 | Contradicted | Minor | High |
| C-14 | Internal-stress explanation | 2 | Unsupported | Minor | High |
| C-15 | Precipitates enhance recovery | 2 | Partially Supported | Major | Medium |
| D-01 | Scratch depth ordering | 1 | Partially Supported | Minor | Medium |
| D-02 | SPS friction lower than annealed | 1 | Partially Supported | Minor | Medium |
| D-03 | Aged samples lowest friction | 1 | Partially Supported | Minor | High |
| D-04 | SPS friction below bulk | 2 | Contradicted | Minor | High |
| D-05 | Stable friction after 10 µm | 1 | Partially Supported | Minor | High |
| D-06 | Softening raises friction | 2 | Unsupported | Minor | High |
| D-07 | Precipitates block dislocations in scratching | 2 | Unsupported | Major | High |
| D-08 | Cited: annealing lowers hardness | 1 | Partially Supported | Minor | Medium |
| D-09 | Cited: Ni4Ti3 improves scratch resistance | 1 | Partially Supported | Minor | Medium |
| E-01 | Cited: surface densification | 1 | Unsupported | Minor | High |
| E-02 | Aging unexplored | 2 | Partially Supported | Minor | Medium |
| E-03 | Use for damping parts | 2 | Unsupported | Minor | High |
| E-04 | Five samples for reproducibility | 1 | Cannot Evaluate | Minor | High |
| E-05 | Data availability | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Salvetr et al. (2019) | full_text | confirmed |
| C-002 | Samal et al. (2021) | abstract | confirmed |
| C-003 | Ahn and Jun (2007) | abstract | confirmed |
| C-004 | Liu et al. (2021) | abstract | confirmed |
| C-005 | Kim (2004) | abstract | confirmed |
| C-006 | Wang et al. (2019) | abstract | confirmed |
| C-007 | Raffort et al. (2026) | abstract | confirmed |
| C-008 | Těhan et al. (2026) | abstract | confirmed |
| C-009 | Samal et al. (2021) | abstract | confirmed |
| C-010 | Kadeřávek et al. (2023) | abstract | confirmed |
| C-011 | Bhardwaj et al. (2026) | abstract | confirmed |
| C-012 | Furgiuele et al. (2023) | abstract | confirmed |
| C-013 | Beake (2013) | abstract | confirmed |
| C-014 | Bernardini et al. (2003) | abstract | removed |
| C-015 | Corrigendum to reference [61] (2026) | metadata | unverified |
| C-016 | Zenodo record 24006004 | abstract | confirmed |

## Appendix C: Limits of this review

- Publisher and repository hosts (MDPI, KU Leuven and others) were blocked by the network policy; only [49] was read in full. Other sources were read as abstracts.
- The Zenodo dataset is restricted, so no raw data were checked.
- The corrigendum to reference [61] was confirmed as a Crossref record only; its content was not read, and no finding rests on it.
- Plot values were read from 100-300 dpi renderings; uncertainties are given in 00_extraction.md.
- The optical pore-fraction estimate is a simple threshold on compressed figure panels, adequate for a several-fold difference only.
- The statement that 500 °C pressureless annealing should not remove most porosity is a judgement, not a calculation.
- Ad hoc checklist items on CT, DSC and TEM rest on unverified judgement.
