# Review of "Shear Flows Induce a Motility Transition of Chlamydomonas at Surfaces"

| | |
|---|---|
| Paper | arXiv:2612.36691, v1 |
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

The paper tracks surface-attached *Chlamydomonas* in microfluidic shear flow. The population results hold: mean upstream drift appears with flow and levels off, and motion becomes modestly more transverse than longitudinal. The interpretation goes further than the evidence. The "walking gait" is shown in single examples at one flow speed, with no comparison without flow. The force scale is only good to an order of magnitude, the comparison with adhesion forces conflicts with the paper's own numbers, and the plotted velocity axis does not match the stated maximum flow speed.

**In plain language.** Flow past algae stuck on glass makes them creep, on average, against the current and often sideways. That is well shown. The paper's explanation, that the flow makes them "walk" with their two hair-like cilia, is plausible but has been illustrated rather than tested.

## 2. What the paper establishes

- Under flow, surface-attached cells drift upstream on average, with no drift across the flow and none at zero flow (B-01, B-04).
- The drift rises over roughly 10² to 10³ µm/s and then levels off, within large scatter (C-01).
- With increasing flow, about 60% of steps become transverse and about 58% upstream (B-05, B-06, B-07).
- The quoted gliding and beating forces match their sources (C-07).

Sound practice: zero-flow references, a wide channel with the side regions excluded, two channel heights, many flow settings, and bootstrap resampling over whole trajectories.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The flow-induced gait is illustrated, not demonstrated (D-01, D-03, D-04, E-02)

Fig. 4 shows one trajectory and two example cycles at ũ = 2×10³ µm/s. No count of cells or cycles is given, and no high-magnification observation without flow or below threshold. Gliding cells without flow are already reported to show transient flagellar detachment and reattachment, with reorientation (Till et al., read as arXiv:2108.03902v2) [C-003], so the cycle's appearance under flow does not show that flow induces it. Flow could instead select or rotate ordinary gliding cells, or change the rate of an existing reorientation; a ciliary mechanosensitive channel is one known route for shear responses (abstract only) [C-007]. The cooperative traction in the V shape is a geometric argument: simultaneous attachment and pulling are not measured. What stands: flow changes the direction statistics, and cells under flow can show an I-V cycle. Resolution: cycle counts per cell at zero, sub-threshold and high flow.

#### I-2: The force scale and its velocity axis (C-04, C-05; A-01, itself Minor)

- **Axis.** With Eqs. 2-3 and the stated maximum ū = 28 mm/s, ũ cannot exceed 7.8×10³ µm/s (H = 100 µm) or 2.8×10⁴ µm/s (H = 20 µm). Fig. 2A reaches about 1.15×10⁴ and 4.2×10⁴. Either the stated maximum or the abscissa is off by about 1.5; if the abscissa, the forces fall by the same factor. "A few tens of pN" (p. 3) would survive that, so the axis alone is a correction (A-01, Minor).
- **Drag.** 6πηRU gives 22 pN (mode, U = 238 µm/s) or 47 pN (mean threshold, 499 µm/s). The abstract quotes the smaller. For a sphere on a wall in shear the coefficient is about 1.7 times larger (contact value as given by Dunstan et al. [C-004]), so about 40 to 90 pN. Only "tens of pN" is secure.
- **Comparison.** The abstract says the load is comparable to "cilia-mediated surface adhesion". Page 3 says it is about 100 times smaller than measured ciliary detachment forces (1-3 nN; that source could not be opened [C-006]). What it matches is a gliding motor-force threshold of about 20 pN [C-002], and a beating force [C-001]. The Discussion's "adhesion during gliding [30]" does not remove the conflict: [30]'s 20 pN is a threshold for gliding motor force, not an adhesion strength.

![Fig. 2A with data extending beyond the velocity range the text allows](figures/fig2a_axis_range.png)

*What to look at: the right-most filled points (about 1.15×10⁴ µm/s) and open points (about 4.2×10⁴ µm/s). From Fig. 2A of Lagoin et al., arXiv:2612.36691v1; cropped and downscaled.*

#### I-3: "Enhanced locomotion" rests on one cell per condition (D-05)

Fig. 1C compares one cell with flow (about 1.15 µm/s) with one without (0.13-0.16 µm/s). The faster value is ordinary for gliding: about 0.9 µm/s during gliding events [C-002]. No population speed against flow is shown; the velocity distributions of Fig. 2B do not look broader at high flow. The rise of mean upstream drift (Fig. 2A) is new directed motion, not higher speed. The literature values were measured under blue light too but with other analyses and event selection, so this does not show that flow leaves speed unchanged, only that enhancement is not established. Resolution: speed distributions for all cells against ũ.

## 4. Minor and cosmetic points

- A-03: at ũ ≈ (1-5)×10³ µm/s the 20 µm channel points mostly lie above the 100 µm ones; not discussed.
- A-04: the before/after no-flow check is asserted without data.
- B-03: at 4x a 1 µm/s cell moves about 0.03 pixel per frame. The ±1 µm/s velocity distributions imply smoothing or averaging that is not described; Fig. 2B does not look like the same "instantaneous" velocities as Fig. 3.
- C-02: the transition is said to be centred near 10² µm/s; the paper's fit puts the midpoint near 440 µm/s.
- C-03: the fit does not state its data or weighting.
- C-06: the detachment-force source could not be opened.
- D-02: the two-phase cycle is not quantified.
- E-01: the load-triggered detachment idea is a hedged hypothesis; E-04: the ecological role is speculative.
- Cosmetic: "(REF)" placeholder; two wavelength tolerances; "P(θ) /°" looks like per radian; "Farez" for Fares; sample counts absent throughout.

## 6. References

Fares et al. [30] supports the ≈20 pN gliding threshold (the read version has a different title from the cited one). Böddeker et al. [19] supports 26 ± 5 pN (published abstract; the preprint gives 23 ± 5). Kreis et al. [28] could not be opened. Not cited but relevant to the mechanosensing question: Oshima et al., iScience 2023 [C-007].

## 7. Methods

Flow geometry and zero-flow references are sound. Gaps: velocity axis, undescribed velocity processing, no sample sizes, no no-flow reference for the ciliary imaging, drag without wall correction, data not yet deposited.

## 8. What would settle the open questions

1. 40x imaging at zero, sub-threshold and high flow, with I-V cycle counts per cell (I-1).
2. A table of flow rate, ū and ũ for every point (I-2).
3. Speed distributions against ũ for all cells, with sample sizes (I-3).
4. Drag with a near-wall coefficient and a stated threshold statistic.
5. Viscosity variation at fixed shear rate, to separate stress from flow-borne supply.
6. Localisation noise floor and processing description; deposit of tracks and code.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-03: walking gait with upstream motion under flow | established in part |
| C-01: threshold-like rise and plateau | established |
| C-04: load of about 20 pN | established in part |
| C-05: comparable to adhesion forces | established in part |
| B-06: predominantly transverse, upstream-biased | established |
| D-01: repeated I-V switching | established in part |
| D-04: cooperative traction in V | established in part |
| E-02: forces change locomotion by reorganisation | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | highest flow velocity | 1 | Contradicted | Minor | High |
| A-02 | velocity uniform across width | 1 | Supported | none | High |
| A-03 | effective velocity across confinements | 1 | Partially Supported | Minor | Medium |
| A-04 | no-flow references | 1 | Unsupported | Minor | Medium |
| B-01 | flow biases trajectories upstream | 2 | Supported | none | High |
| B-02 | tenfold faster cell | 1 | Supported | none | Medium |
| B-03 | instantaneous velocities | 1 | Cannot Evaluate | Minor | Medium |
| B-04 | no drift at zero flow | 1 | Supported | none | High |
| B-05 | asymmetry parameters | 2 | Supported | none | Medium |
| B-06 | predominantly transverse with upstream bias | 2 | Supported | none | Medium |
| B-07 | velocity PDFs | 1 | Supported | none | Medium |
| C-01 | threshold-like rise and plateau | 2 | Supported | none | Medium |
| C-02 | transition position | 1 | Contradicted | Minor | High |
| C-03 | population-model fit | 2 | Partially Supported | Minor | Medium |
| C-04 | characteristic load of about 20 pN | 2 | Partially Supported | Major | High |
| C-05 | comparable to adhesion forces | 2 | Partially Supported | Major | High |
| C-06 | far below detachment forces | 1 | Cannot Evaluate | Minor | Low |
| C-07 | comparable to gliding and swimming forces | 1 | Supported | none | High |
| D-01 | switching between I and V | 2 | Partially Supported | Major | Medium |
| D-02 | two-phase cycle | 2 | Partially Supported | Minor | Medium |
| D-03 | shear induces walking gait | 2 | Partially Supported | Major | Medium |
| D-04 | cooperative traction in V | 2 | Partially Supported | Major | Medium |
| D-05 | enhanced locomotion | 2 | Unsupported | Major | Medium |
| E-01 | load initiates walking | 2 | Unsupported | Minor | Medium |
| E-02 | external forces change locomotion | 2 | Partially Supported | Major | Medium |
| E-03 | effects of flow poorly understood | 1 | Supported | none | Medium |
| E-04 | ecological role | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Böddeker et al. 2020 | abstract | confirmed |
| C-002 | Fares et al., arXiv:2512.13209v2 | full_text | confirmed |
| C-003 | Till et al. 2022 | full_text | corrected |
| C-004 | Dunstan et al., arXiv:1111.1928 | full_text | confirmed |
| C-006 | Kreis et al. 2018 | metadata | unverified |
| C-007 | Oshima et al. 2023 | abstract | confirmed |
| C-008 | Goldman et al. 1967 (cited through C-004) | metadata | unverified |

## Appendix C: Limits of this review

- Kreis et al. could not be opened (publisher error, no open copy found).
- Till et al. was read as a preprint; Böddeker's published version as abstract only; Goldman et al. (1967), behind the drag coefficient, was not opened [C-008]; the coefficient is taken from Dunstan et al.'s statement of it.
- No raw data, movies or code are available. Values from plots were read from 600 dpi renders; Fig. 2B statistics are a rough pixel digitisation.
- The novelty search was limited to a few web searches.
