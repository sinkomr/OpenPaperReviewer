# Review of "Crystallographic imperfections and exotic superconductivity of UBe13"

| | |
|---|---|
| Paper | arXiv:2609.19678, v1 |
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

The paper studies arc-melted, Al-free UBe13 and reports that Tc varies from 0.65 to 0.88 K at a nearly constant lattice parameter, and it attributes this to removal of less than 0.1 % of the Be atoms. The Tc spread is well shown by bulk specific heat and by resistivity of focused-ion-beam devices. The attribution is not: no Be content was measured, the "below 0.1 %" figure has no derivation, the microscopy compares two differently processed images without simulation, and trace impurities were not measured in the samples. The paper's own Fig. 1 also shows Be vacancies in a crystal with a higher Tc (0.94 K) than any Al-free sample.

**In plain language.** The authors show that different batches of the same superconductor become superconducting at noticeably different temperatures. They propose that a tiny number of missing beryllium atoms is the reason. The batches do differ, but the paper does not measure how many atoms are missing, so the proposed reason remains a hypothesis.

## 2. What the paper establishes

- Tc spreads over 0.65–0.88 K among arc-melted samples (B-01), with single transitions in the curves shown (B-02), while the lattice parameter changes very little (A-03, in part).
- FIB devices isolate inclusion-free UBe13 and their Tc follows the bulk values within about 30 mK (A-02, B-03 in part). This is a useful method for two-phase material.
- Strain from U or Be inclusions cannot account for the whole spread (B-05): samples with the same minority phase differ, and devices follow the bulk.
- Flux-grown crystals contain Al (C-06); Hc2 exceeds the Pauli estimate (E-01); the one Al-free micro-device shows a weak upturn (E-05).

## 3. Main problems

### 3.1 Critical

#### I-1: The Be deficiency is neither identified firmly nor quantified, so it is not shown to cause the Tc spread (C-01, C-03, C-04, C-02)

- **Identification.** Fig. 3e (0.73 K) is a noisy, streaked image; Fig. 3f (0.87 K) is smooth on a flat background. Imaging mode, thickness, processing, number of regions and simulations are not given. Be next to U scatters weakly. Scan noise, thickness, preparation damage or filtering are not excluded. The images also compare samples that differ by 16 % in Tc, not 30 %.
- **Amount.** "Below 0.1 %" is not derived; p. 3 argues by analogy with UTe2 and also says "less than 1 out of 24 Be atoms (average observed by TEM)".
- **Negative result.** Finding no defects in images of the 0.87 K sample (C-02, Major) cannot establish full occupancy at the sub-percent level.
- **Link to Tc.** There is no series of measured defect content against Tc. Fig. 1 places a "Be vacancies" image on an Al-flux crystal at 0.94 K. That crystal differs in history and possibly residual Al, but on the paper's own presentation such vacancies do not by themselves give a low Tc.

![Images used to compare imperfect and perfect material](figures/fig3ef.png)

*Compare the raw-looking top panel with the smoothed bottom panel. From Fig. 3e, f of Leithe-Jasper et al., arXiv:2609.19678v1; cropped and downscaled.*

**Resolution:** measured Be occupancy (neutron diffraction, ⁹Be NMR, or simulated and quantified STEM) and impurity content for all samples, plotted against Tc.

### 3.2 Major

#### I-2: The summary conflicts with the paper's own high-Tc sample (C-05)

"High-Tc samples from both growth methods share a small amount of Be vacancies", while the highest-Tc arc-melted sample is labelled "fully occupied Be" (Fig. 1) and said to show no defects (p. 6).

#### I-3: The critical-field trend and its explanation do not hold as stated (E-02, E-03, E-04, E-06)

- A polycrystal with Tc = 765 mK shows the Hc2 upturn (Radovan et al., cond-mat/0306451, C-002), against "lower-Tc samples do not".
- The paper measured one Al-free device (≈0.90 K); the other Al-free curve in Fig. 4 is literature data (≈0.93 K). Neither is low-Tc, so the trend, and its likeness to UBe13-xAlx, is not established on the Al-free side.
- The large Hc2 differences in Fig. 4 are between crystals whose Al content differs; "minuscule imperfections" as their cause is not shown.
- The A1u/Eu explanation is not fitted or calculated.

#### I-4: The susceptibility does not support a uranium-valence mechanism (D-02)

Fitted moments reach 4.5 µB/U, above the 5f² and 5f³ free-ion values (3.58, 3.62 µB). Literature on a single crystal gives 3.56 µB (C-004). The moment does not follow Tc (correlation about −0.5 over eight points, the largest at 0.82 K). Secondary-phase subtraction is the obvious thing to check. No valence probe was used.

#### I-5: "Unprecedented" sensitivity is not shown (F-01)

The defect content is unmeasured, and Sr2RuO4 loses superconductivity entirely with small amounts of non-magnetic disorder (Mackenzie et al. 1998, abstract only, C-008).

## 4. Minor and cosmetic points

- Al, Ga and Th are implausible causes (synthesis, stock purity, near-constant a), but no trace analysis of the samples was done; another group's arc-melted UBe13 held about 0.2 wt% Th (Volz et al. 2018, C-005) (A-04).
- "Lowest (red) Tc": the lowest-Tc marker is black; red is 0.73/0.76 K (A-03). Fig. 3d's "ΔTc/Tc = 28 %" equals the ratio of the error-bar extremes (B-01).
- Fig. 1 shows 13 UBe13-x points against eight listed samples, and none at the 10.2594 Å of Fig. 3d.
- The strain estimate's 4 K per unit strain suits uniaxial stress; with the hydrostatic slope (~0.016 K/kbar, C-003) isotropic strain gives ~52 K, so ~0.19 %, not 2.5 %, would give 100 mK (B-04). The conclusion B-05 survives.
- No Tc criterion; composition of each sample not given; Fig. 3d has no horizontal scale.
- Homogeneity inferred from four samples (B-03); purity claim "cleanest" lacks trace analysis (A-01).
- The 160 K feature is listed for the stoichiometric sample too, against "only ... U-excess" (D-04); the green moment is smallest by a small margin (D-01).
- "Two single crystals" (p. 5) against three in Fig. 4 and the SI; the Fig. 4 caption calls literature data (red circles) current work; no curves in Fig. S7 for the 2.5 and 9.5 T points.
- A comparably wide Tc spread was known (F-02); the uranium-valence conjecture (D-03) and the gap-symmetry outlook (F-04) have no measurement behind them.
- The YBCO 0.5 % number could not be checked (F-03).
- "Fig. S2[? ]" unresolved; Fig. S3 caption names uranium for the inset where beryllium is meant.
- 30 of 109 DOI hyperlinks in the PDF are unregistered or point to another work (refs. 38, 48, 59, 60, 67, 70, 72 point elsewhere); most printed references exist under other DOIs.

## 5. Concerns raised at intake

None; standard review.

## 6. References

Ref. [8] supports the Al and vacancy statements. Ref. [104] supports the two-component model for one material under pressure, not its disorder dependence. Ref. [6] supplies a pressure slope that bears on the strain estimate. Ref. [32] could not be read. Refs. [15] and [37] were reached as abstracts only and the specific numbers 0.09 % and 0.5 % (YBCO) could not be checked.

## 7. Methods

Sound: two independent Tc measurements and inclusion-free FIB devices. Gaps: microscopy without simulation or stated processing; no trace analysis; no sample table or Tc criterion; no low-Tc Al-free Hc2 sample; unexplained large moments; data only on request.

## 8. What would settle the open questions

1. **(Resolves the Critical findings)** Measured Be occupancy for low- and high-Tc samples, with uncertainty.
2. **(Resolves the Critical findings)** ICP-MS or GD-MS of the same samples.
3. TEM of both samples under identical conditions with simulation and column statistics.
4. A sample table with composition, anneal, a, Tc (stated criterion) and width.
5. Hc2 of Al-free samples across the Tc range.
6. Susceptibility subtraction details; U L3-edge spectroscopy.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Tc varies by nearly 30 % | established |
| C-01: TEM shows the Be content varies | not established |
| C-02: no defects in the highest-Tc sample | established in part |
| C-03: deficiency below 0.1 % | not established |
| C-04: < 0.1 % Be removal lowers Tc by ~30 % | not established |
| E-04: minuscule imperfections drastically affect Tc and Hc2 | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | cleanest UBe13 so far | 2 | Partially Supported | Minor | Medium |
| A-02 | FIB devices give intrinsic resistivity | 1 | Supported | none | High |
| A-03 | Δa/a 0.006 % between extremes | 1 | Partially Supported | Minor | High |
| A-04 | minority components not the cause | 2 | Partially Supported | Minor | Medium |
| B-01 | Tc 0.65–0.88 K | 2 | Supported | none | High |
| B-02 | one anomaly per sample | 1 | Supported | none | Medium |
| B-03 | grains share composition | 2 | Partially Supported | Minor | Medium |
| B-04 | 2.5 % strain needed | 1 | Partially Supported | Minor | Medium |
| B-05 | strain not the full cause | 2 | Supported | none | Medium |
| C-01 | TEM shows Be varies | 2 | Unsupported | Critical | Medium |
| C-02 | no defects at highest Tc | 2 | Partially Supported | Major | Medium |
| C-03 | deficiency below 0.1 % | 2 | Unsupported | Critical | High |
| C-04 | Be removal lowers Tc 30 % | 3 | Unsupported | Critical | Medium |
| C-05 | high-Tc samples share vacancies | 2 | Contradicted | Major | High |
| C-06 | flux crystals contain Al | 1 | Supported | none | High |
| D-01 | smallest moment at highest Tc | 1 | Partially Supported | Minor | Medium |
| D-02 | susceptibility supports valence scenario | 2 | Unsupported | Major | High |
| D-03 | valence conjecture | 2 | Unsupported | Minor | High |
| D-04 | 160 K only with U excess | 1 | Partially Supported | Minor | Medium |
| E-01 | Hc2 above Pauli limit | 1 | Supported | none | Medium |
| E-02 | upturn only at high Tc | 2 | Contradicted | Major | High |
| E-03 | same trend with and without Al | 2 | Unsupported | Major | High |
| E-04 | minuscule imperfections, drastic effects | 2 | Partially Supported | Major | Medium |
| E-05 | micro curve in between, small upturn | 1 | Supported | none | Medium |
| E-06 | A1u/Eu explains trends | 2 | Unsupported | Major | Medium |
| F-01 | unprecedented relation | 3 | Unsupported | Major | Medium |
| F-02 | unexpected Tc variation | 2 | Partially Supported | Minor | High |
| F-03 | YBCO 0.5 % | 1 | Cannot Evaluate | Minor | Medium |
| F-04 | way to identify gap symmetry | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Amon et al. 2018 | full_text | confirmed |
| C-002 | Radovan et al. 2003 | full_text | confirmed |
| C-003 | Stewart 2019 (arXiv) | full_text | confirmed |
| C-004 | Shimizu et al. 2025 (arXiv) | full_text | confirmed |
| C-005 | Volz et al. 2018 (manuscript) | full_text | confirmed |
| C-006 | Shimizu et al. 2019 | abstract | confirmed |
| C-007 | Svanidze et al. 2025 | abstract | confirmed |
| C-008 | Mackenzie et al. 1998 | abstract | confirmed |
| C-009 | Schweiss et al. 1994 | abstract | confirmed |
| C-010 | Langhammer et al. 1998 | metadata | unverified |

## Appendix C: Limits of this review

- Ref. [32] (Langhammer) was not read; no open copy.
- Refs. [104], [15], [37] and Mackenzie were read as abstracts only.
- Ref. [6], Ref. [31] and two other sources were read as preprints or manuscripts.
- The pressure slope used in B-04 is quoted second-hand through Ref. [6] and is for U1-xThxBe13 at small x.
- Values from plots carry the reading uncertainties stated; raw data were not available.
- The microscopy judgement rests on the published images; an electron-microscopy expert should check it.
- Other references were checked for records only, not content.
