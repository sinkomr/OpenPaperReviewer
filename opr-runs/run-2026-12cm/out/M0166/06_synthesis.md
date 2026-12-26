# Review of "Machine-Learning-Assisted Rapid Raman Mapping for Stacking Evaluation in Trilayer Graphene"

| | |
|---|---|
| Paper | arXiv:2612.23727, version v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper trains convolutional networks to predict a skewness of the Raman 2D band of trilayer graphene from spectra acquired about ten times faster, and tests them on separately measured flakes. The error reductions against direct calculation (28.9% and 34.4%) and from adding neighbouring spectra (15.5% and 9.4%) are supported. What is not yet shown is that this gets ABA and ABC stacking right: the skewness of Eq. 1 is never checked against an independent stacking assignment, the reference cited for skewness computes a different statistic, and for the displayed encapsulated stack, at tenfold shorter acquisition, a uniform map scores about the same mean absolute error as the networks. The result is best read as faster, more accurate estimation of a line-shape number, convincing as a map for the displayed bare flake and unproven for stacking decisions on stacks.

**In plain language.** The authors use machine learning to get usable Raman maps of three-layer graphene with much shorter exposures. The computer's predictions are closer to the slow measurement than a direct calculation is. It has not been shown that the quantity being predicted reliably tells the two atomic stacking patterns apart, especially once the graphene is wrapped in boron nitride.

## 2. What the paper establishes

- Under added Gaussian noise, networks with neighbouring spectra have lower error than the single-spectrum network from moderate noise upward, and a 5×5 patch gives no consistent further gain (C-01 to C-04).
- On measured short-acquisition spectra of 11 flakes of each type, C1 has lower mean error than direct calculation, for every flake at about 10× (D-01, D-02, G-01).
- C3 lowers the mean error further at all six conditions; at about 10× it does so for 11 of 11 bare flakes and 9 of 11 stacks (E-01, E-02). The paper itself notes that slopes do not consistently improve (E-04).
- Replacement experiments show that C3 depends on channels near the peak and on neighbouring spectra (F-02, F-03, F-05).
- C3's mean errors are 1.15 and 1.21 times those between repeated high-S/N maps, as stated (E-03); what that implies for stacks is taken up under I-2.
- Done well: whole-flake hold-out with training-only statistics (B-02), testing on real short exposures and not only simulated noise, paired per-flake counts, and raw spectra shown beside the maps.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The predicted quantity is not validated as a stacking measure (A-05, B-01)

Eq. 1 is an intensity-weighted skewness in Raman shift of the top 30% of the 2D band. The paper supports its use by saying skewness "has been used to distinguish" the stackings, citing [25]. The version of [25] read here (arXiv:2605.22282v1) uses the third standardized moment of the intensity values in a 2500–3000 cm-1 window, on graphite and thicker flakes: a different quantity with values of about 1.6–2.4. No independent assignment of ABA and ABC regions, threshold or classification error appears in the main text. A line-shape moment is physically plausible as a marker, since the two stackings have distinct 2D shapes (Lui et al.), and the bare flake shows domain-like patches. What would resolve it: Eq. 1 evaluated on independently identified domains, with an ROC curve. The supplement was not available and was not said, in the main text, to contain such a test.

#### I-2: Low mean absolute error does not show that the maps can verify ABC regions on stacks (G-02; caveat to E-03 and D-04)

No ABA/ABC decision is scored anywhere. The ratios to repeatability (1.15 and 1.21) recompute, but I decoded the displayed maps of Fig. 4 and found that for the stack flake a map set everywhere to the reference mean has error 0.0079, against 0.0085 (C1) and 0.0076 (C3) at about 10×. On its interior pixels the constant does better than both (0.0057 against 0.0078 and 0.0065), and pixel-level agreement owes much to the edges. For the bare flake the constant gives 0.0176 and C3 0.0078, so there the network carries real spatial information. The stack flake is not blank: after 3×3 averaging the correlation with the reference is about 0.7, and its extreme corner is retained. It may simply have little contrast, in which case it cannot show either way whether converted regions would be found. These numbers are approximate, concern one displayed flake of each type, and use the evaluated flake's own mean as the constant; they do not show what happens on the other ten.

![Fig. 4b stack maps](figures/fig4b_stack_maps.png)

*The C3 map at 75.8× is nearly uniform apart from the upper-right corner and a few left-edge pixels. From Fig. 4b of Itoh et al., arXiv:2612.23727v1; cropped.*

What would resolve it: a constant-predictor error, a correlation or overlap score and, best, ABC classification accuracy for all 22 validation flakes, plus wall-clock mapping times.

## 4. Minor and cosmetic points

- D-04: high-skewness locations at about 75× survive clearly on the displayed bare flake, but on the displayed stack mainly at the extreme corner (top-fifth overlap 0.18 pixel for pixel, 0.36 after 3×3 averaging; chance 0.20). The paper's wording is cautious; it should say the stacks are weaker.
- C-05: the explanation for C3 against C5 is offered without a test.
- F-01: sensitivity near the peak does not show that asymmetry in particular is used.
- B-04, B-05, F-04: the reference-condition choice, the smoothing window and the stack sensitivity results rest on the missing supplement. A 61-point window for inputs and the Direct baseline against 11 points for the target deserves a scan.
- A spatially averaged Direct map is an obvious baseline; on the displayed bare flake it gives error about 0.010 at 10×, against 0.0079 for C3 on the same pixels.
- State the fraction of pixels excluded by the intensity, S/N and FWHM screen, and how the displayed flakes were chosen.
- Say plainly that the 11 validation flakes were never in the development set (p. 7 reads ambiguously).
- The abstract on the arXiv listing is worded differently from the abstract in the PDF.

## 6. References

Records of all 29 match apart from two formatting flags. [14], [15], [16], [17] and [22] support their use; [19] does on its abstract; [24] supports in part (monolayer). [25] supports in part, with a differently defined skewness. [28] could not be judged: only its abstract was reached and it does not mention a Raman background; the background is visible in the paper's own spectra.

## 7. Methods

The split design and the measured-noise test are sound. The gaps are the unvalidated descriptor, missing null and simple-filter baselines, one unscored example per type, no spread on repeatability, and no deposited data or code.

## 8. What would settle the open questions

1. ABA/ABC classification accuracy of Eq. 1, and of the predictions, against an independent assignment on encapsulated stacks containing both.
2. Constant-predictor and spatial-average baselines, with correlation or overlap scores, for all 22 flakes.
3. A smoothing-window scan for the Direct baseline.
4. The supplement, data and code.

Items 1 and 2 together address both Major issues.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: CNN estimates a stacking-sensitive skewness | established in part |
| C-02: neighbours help under simulated noise | established |
| C-03: 5×5 gives no consistent benefit | established |
| D-01: C1 lower error than Direct, bare | established |
| D-02: C1 lower error than Direct, stacks | established |
| E-02: C3 lower error again | established |
| E-03: C3 error close to repeatability | established |
| F-05: predictions depend on channels and neighbours | established |
| G-02: route to efficient verification of ABC regions | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | ABC graphene as a correlated platform | 1 | Supported | none | Medium |
| A-02 | Fabrication can alter stacking | 1 | Supported | none | High |
| A-03 | 2D line shape is stacking sensitive | 1 | Supported | none | High |
| A-04 | FWHM mixes stacking and strain | 1 | Supported | none | Medium |
| A-05 | Skewness has been used to separate stackings | 2 | Partially Supported | Major | High |
| A-06 | Prior ML work did not address this | 2 | Supported | none | Medium |
| A-07 | PDMS background in the stacks | 1 | Supported | none | Medium |
| B-01 | The predicted quantity is stacking sensitive | 2 | Partially Supported | Major | Medium |
| B-02 | Sample-wise LOSO with training-only statistics | 1 | Supported | none | Medium |
| B-03 | Measured validation uses separate samples | 1 | Supported | none | Medium |
| B-04 | Choice of high-S/N reference conditions | 1 | Cannot Evaluate | Minor | High |
| B-05 | Choice of smoothing window | 1 | Cannot Evaluate | Minor | High |
| C-01 | Noise-free: C1 best | 1 | Supported | none | High |
| C-02 | Neighbours help under simulated noise | 2 | Supported | none | High |
| C-03 | 5×5 gives no consistent benefit | 2 | Supported | none | High |
| C-04 | C3 is a favourable balance | 1 | Supported | none | High |
| C-05 | Why C3 does better than C5 | 2 | Unsupported | Minor | High |
| D-01 | C1 beats direct calculation on bare TLG | 2 | Supported | none | High |
| D-02 | C1 beats direct calculation on stacks | 2 | Supported | none | High |
| D-03 | C1 reproduces spatial features better | 2 | Supported | none | Medium |
| D-04 | High-skewness locations survive at 75× | 2 | Partially Supported | Minor | Medium |
| E-01 | C3 lower at all six conditions | 1 | Supported | none | High |
| E-02 | C3 reduces MAE further at 10× | 2 | Supported | none | High |
| E-03 | C3 error is close to repeatability | 2 | Supported | none | High |
| E-04 | Slope gains are not consistent | 1 | Supported | none | High |
| F-01 | Sensitive channels indicate use of asymmetry | 2 | Unsupported | Minor | High |
| F-02 | High-sensitivity channels matter more | 1 | Supported | none | High |
| F-03 | Neighbours contribute | 1 | Supported | none | High |
| F-04 | Same behaviour for stacks | 1 | Cannot Evaluate | Minor | High |
| F-05 | Predictions depend on selected features and neighbours | 2 | Supported | none | High |
| G-01 | Feasibility of skewness estimation on measured spectra | 2 | Supported | none | High |
| G-02 | Route to efficient verification of ABC regions | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lui et al. 2011 | full_text (preprint) | confirmed |
| C-002 | Cong et al. 2011 | abstract | confirmed |
| C-003 | Neumann et al. 2015 | full_text (preprint) | confirmed |
| C-004 | Chen et al. 2019 | full_text (preprint) | confirmed |
| C-005 | Yang et al. 2019 | full_text (preprint) | confirmed |
| C-006 | Geisenhof et al. 2019 | full_text (preprint) | confirmed |
| C-007 | Márity et al. 2026 | full_text | confirmed |
| C-008 | Solís-Fernández and Ago 2022 | full_text (preprint) | confirmed |
| C-009 | Wang and Burke 2013 | abstract | unverified |
| C-010 | Kapoor and Narayanan 2022 | full_text | confirmed |

Sources of the core checklist cards are cited by card only; no finding rests on them.

## Appendix C: Limits of this review

- The Supporting Information (Sections S1–S3, Table S1, Figures S2–S4) was not available.
- Data and code are not public; nothing was re-run. The map reanalysis uses colours in the published figures, for two flakes only.
- References [1]–[13], [18], [20], [21], [23], [26], [27], [29] were checked for their records only. [19] and [28] were read as abstracts; hosts holding other copies were not reachable. Preprint versions were read for [14]–[17], [22], [24].
- The search for earlier work (A-06) was brief.
