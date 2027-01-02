# Review of "Intrinsic low-spin state and strain-tunable anomalous Hall scaling in high-quality SrRuO3 (111) films"

| | |
|---|---|
| Paper | arXiv:2602.15361, v1 |
| Notices on the paper | none found on arXiv; a published version exists (APL Materials 14, 051113) and was not compared |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports SrRuO3(111) films on SrTiO3(111) with a residual resistivity ratio of 45.5 at 60 nm, linear magnetoresistance, small magnetic moments, and an anomalous Hall scaling that it says is tuned by strain. The film quality, transport curves and SQUID moments hold. The strain result does not: in the paper's own Fig. 1(a) the two peaks of the "relaxed" 60 nm film straddle the substrate position, and their average equals the coherently strained lattice, not bulk SrRuO3. The Hall films being compared therefore have no demonstrated difference in average strain. Separately, the scaling law is applied to the Hall resistivity without dividing by magnetisation, unlike its source.

**In plain language.** The researchers grew very clean thin crystals of a magnetic metal. They say that squeezing the crystal changes how its electrical Hall signal arises. Their own X-ray data suggest the supposedly unsqueezed sample is still squeezed about as much as the others, so that conclusion does not follow.

## 2. What the paper establishes

- A 60 nm (111) film with RRR 45.5, above every (111) value found for this review (B-01), with T² resistivity at low temperature in the 10, 20 and 60 nm films (B-03) and smooth terraced surfaces (A-05).
- A coherently strained 20 nm film (A-02).
- Saturation moments of 1.18 and 1.38 μB, far below the high-spin reports (C-01), and a fair, hedged reading that those large moments were probably extrinsic (C-02).
- Near-linear, non-saturating magnetoresistance to 14 T (D-01) and the Hall line shapes (D-04, D-05).
- The 60 nm AHE curve differs modestly from the 10 and 20 nm curves (E-01).
- Both XMCD helicity and field reversal were used, and the O K-edge shapes agree between films (C-06).

## 3. Main problems

### 3.1 Critical

#### I-1: The strain comparison has no demonstrated strain difference (A-04, E-05)

Reading Fig. 1(a): substrate at qx = 6.273 1/nm; film peaks at (6.268, 8.741) and (6.279, 8.783) 1/nm. Their mean (6.2735, 8.762) matches the coherent prediction (6.273, 8.760). Bulk SrRuO3 (a = 3.93 Å) would be at (6.233, 8.814). The splitting shows two structural variants or tilts, not relaxation of the average lattice. One-direction relaxation along the unprobed in-plane axis would shift the mean q111 toward bulk, and it does not. The AHE difference between 60 nm and 10/20 nm may come from thickness, disorder (RRR 45.5 against 8-16), the two variants or magnetisation. The authors could answer that the peaks do leave the substrate position (by about ±0.1%) and that domains are a form of relaxation; that does not relieve the average strain that the comparison relies on. Resolution: quote lattice parameters for all three films from two azimuths, and compare films of one thickness at different measured strain.

![Fig. 1 of the paper, cropped](figures/fig1_rsm.png)

*The two 60 nm film peaks (a) lie on either side of the dashed substrate line. From Fig. 1 of Shiratani et al., arXiv:2602.15361v1; cropped.*

### 3.2 Major

#### I-2: The AHE decomposition does not isolate the mechanisms (E-02, E-03)

The source of Eq. (4) (Haham et al., read as arXiv:1111.6734v1) fits Rs = ρAHE/M⊥; this paper fits the remanent ρxy, which still carries M(T). With the quoted parameters the curve is +0.36 and +0.29 at ρ' = 1, where ρ'xy is zero by definition. Only a1/Δ², a2/Δ² and a3 are determined, and no uncertainties are given. A fit to digitised Fig. 8 data shows that adding a skew-scattering term fits better and largely removes the contrast in the Karplus-Luttinger to side-jump ratio between the two film groups (2.6 against 1.9 becomes between 4 and 5 for both). The source paper expects skew scattering to be weak at these conductivities, which the authors could argue; they do not. Resolution: fit ρAHE/M(T) with and without the extra term and report covariances.

#### I-3: The strain effect on the orbital moment is within error (C-05)

The orbital-to-spin ratios (0.013 against 0.002, each ±0.006) differ by about 1.3 combined standard errors, the moments themselves by about 2 to 2.5 on errors of unstated origin, with one film per condition, and the reference film is not relaxed. Resolution: repeated XMCD with integrals and a systematic error budget, on films of different measured strain.

#### I-4: The low-spin conclusion is narrower than stated and not new as a resolution (C-07, C-08)

Low spin holds for these films from the SQUID moments, but no relaxed (111) film is shown. An earlier L-edge XMCD study of (111) films had already concluded low spin with a nearly quenched orbital moment (Agrestini et al., read as arXiv:1501.06899v1). Resolution: narrow the wording and state the earlier result.

## 4. Minor and cosmetic points

- No 10 nm structural data, although coherent strain is said to be confirmed (A-03).
- After adding an assumed oxygen share, the XMCD totals (0.84, 0.81 μB) are closer to SQUID, as stated, but still 39% and 31% short (C-04). The low-spin result rests on the SQUID moments.
- Table 1 gives mspin 0.50 for 20 nm; the text total 0.57 and ratio 0.013 imply 0.56 (C-03). The XMCD values are three to four times below the L-edge values.
- p. 9 pairs 0.59/0.57 with "1.18 and 1.38 respectively", reversed against p. 7.
- "Maximum reported RRR ~9" is contradicted by an earlier report of about 19 (Ryu et al., arXiv:2002.04256) (B-02).
- The 152 K (001) value is a resistivity TC compared with a magnetisation TC; the paper's own resistivity TC is about 154.5 K (B-06).
- The 2 nm film's advantage is not traced to Ru vacancies (B-04); the RRR trend may be boundary scattering (B-05).
- Linear MR alone does not show Weyl transport at RRR 7.8 (D-02).
- The growth of the K-L term on cooling is built into the model (E-04).
- The Pbnm assignment rests on one projection (A-06). The device outlook is not tied to a figure of merit (E-06).
- Fig. 5 caption says 592.2 eV (evidently 529.2); the Fig. 1 axis is labelled q(-5 -2 7) although (114) has its in-plane part along (-1 -1 2); refs. 22 and 57 are the same paper.

## 6. References

Haham et al. supports the form of Eq. (4) only for ρAHE/M. Lee et al. support a value of 9 for their film, not a maximum. Agrestini et al. had already found low spin. Grutter (both), Rastogi, Kunkemöller, Okamoto, Kaneta-Takada and Wakabayashi (2021) support their uses (Wakabayashi's TC is by a different method); Le et al. support it in part. Ref. 23 had no open copy and was not used.

## 7. Methods

Transport, AFM, STEM of the 20 nm film and SQUID are sound. Gaps: strain metrology for 60 and 10 nm (Topic 1); XMCD systematics (Topic 3); the AHE fit (Topic 4); no isolation of strain from thickness (Topic 5); data only on request (Topic 6).

## 8. What would settle the open questions

Smallest set for the Critical findings:
1. Lattice parameters and relaxation degree for 10, 20, 60 nm from two azimuths.
2. If a relaxed film is obtained, AHE and XMCD on relaxed and coherent films of equal thickness.

Then:

3. Refit of ρAHE/M(T) with model comparison and covariances.
4. L-edge or high-field XMCD with systematics.
5. Correct Table 1 and the SQUID pairing.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: 60 nm film is strain-relaxed | contradicted |
| B-01: record RRR 45.5 | established |
| B-03: Fermi-liquid resistivity | established |
| C-02: high moments likely extrinsic | established |
| C-07: low-spin state, strained and relaxed | established in part |
| C-08: resolves prior ambiguities | established in part |
| D-01: linear non-saturating MR | established |
| E-03: separation of AHE mechanisms | established in part |
| E-05: strain tunes the AHE balance | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Growth optimisation | 1 | Supported | none | Medium |
| A-02 | 20 nm film coherent | 1 | Supported | none | High |
| A-03 | 10 nm film coherent | 1 | Cannot Evaluate | Minor | High |
| A-04 | 60 nm film called strain-relaxed | 2 | Contradicted | Critical | Medium |
| A-05 | Surface morphology | 1 | Supported | none | High |
| A-06 | STEM structure | 2 | Partially Supported | Minor | Medium |
| B-01 | Record RRR | 2 | Supported | none | Medium |
| B-02 | Previous maximum RRR of about 9 | 1 | Contradicted | Minor | High |
| B-03 | Fermi-liquid behaviour | 1 | Supported | none | Medium |
| B-04 | 2 nm film and growth quality | 2 | Partially Supported | Minor | Medium |
| B-05 | Interface disorder | 1 | Partially Supported | Minor | Medium |
| B-06 | TC unchanged by (111) strain | 2 | Partially Supported | Minor | High |
| B-07 | Curie temperatures | 1 | Supported | none | High |
| C-01 | SQUID moments | 2 | Supported | none | High |
| C-02 | High moments likely extrinsic | 2 | Supported | none | Medium |
| C-03 | XMCD sum-rule moments | 2 | Partially Supported | Minor | High |
| C-04 | Oxygen share brings XMCD closer to SQUID | 2 | Partially Supported | Minor | High |
| C-05 | Strain modulates orbital moment | 2 | Unsupported | Major | High |
| C-06 | O K-edge spectra identical | 1 | Supported | none | Medium |
| C-07 | Intrinsic low-spin ground state | 2 | Partially Supported | Major | High |
| C-08 | Resolves prior ambiguities | 2 | Partially Supported | Major | High |
| D-01 | Linear non-saturating MR | 1 | Supported | none | Medium |
| D-02 | Weyl transport more robust in (111) | 3 | Unsupported | Minor | High |
| D-03 | AMR features at coercive fields | 1 | Supported | none | Medium |
| D-04 | Nonlinear Hall at 60 nm | 1 | Supported | none | High |
| D-05 | Smaller AHE in thicker films | 1 | Supported | none | Medium |
| E-01 | Distinct scaling of relaxed film | 2 | Supported | none | Medium |
| E-02 | Scaling law reproduces data | 2 | Partially Supported | Major | High |
| E-03 | Separation of intrinsic and extrinsic AHE | 2 | Partially Supported | Major | Medium |
| E-04 | KL grows on cooling | 1 | Partially Supported | Minor | High |
| E-05 | Strain tunes the AHE balance | 2 | Unsupported | Critical | High |
| E-06 | Platform for devices | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Haham et al. 2011 | full_text | confirmed |
| C-002 | Grutter et al. 2010 | full_text | confirmed |
| C-003 | Grutter et al. 2012 | full_text | confirmed |
| C-004 | Lee et al. 2014 | full_text | confirmed |
| C-005 | Agrestini et al. 2015 | full_text | confirmed |
| C-006 | Ryu et al., arXiv:2002.04256 | full_text | confirmed |
| C-007 | Rastogi et al. 2019 | full_text | confirmed |
| C-008 | Kunkemöller et al. 2019 | full_text | confirmed |
| C-009 | Okamoto et al. 2007 | full_text | confirmed |
| C-010 | Kaneta-Takada et al. 2021 | full_text | confirmed |
| C-011 | Wakabayashi et al. 2021 | full_text | confirmed |
| C-012 | Le et al. 2021 | full_text | confirmed |

## Appendix C: Limits of this review

- Published version not compared; several sources read as preprint or repository versions (C-001, C-002, C-003, C-005, C-008 to C-011).
- Plot values were read from figures; the Fig. 8 refit uses digitised points, not the authors' data.
- Not opened: refs. 18, 23, 39, 43, 45-48, 61 and most background references.
- The search for higher prior (111) RRR values was one web search plus the sources opened.
- Raw data are available only on request.
