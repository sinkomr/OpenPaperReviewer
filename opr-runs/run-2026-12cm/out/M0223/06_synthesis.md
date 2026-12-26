# Review of "Extensibility-enriched constant shear viscosity polymer solutions with distinct pinching dynamics and extensional rheology"

| | |
|---|---|
| Paper | arXiv:2612.17842v1 (with ancillary Supplementary Information) |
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

The paper blends 600 kDa and 5000 kDa PEO at nominally matched overlap to make water-thin solutions of nearly equal shear viscosity whose capillary-thinning behaviour changes strongly with the high-molecular-weight fraction. That central observation holds: within each series viscosity changes by at most 1.3 times while the relaxation time changes 9 to 30 times, visibly in the raw radius traces. The main problem is that the lower-concentration series is inconsistent with the paper's own neat 5000 kDa data by about 4 times, and the conclusion that short chains strongly enhance the relaxation time rests largely on that gap. The argument that extensibility sets the increase is not established; its terminal-viscosity expression also omits the blend weights, a correction that changes no measured result.

**In plain language.** Adding a little very long polymer to a watery solution barely changes how thick it feels but makes it much more stringy; the data show this well. One of the two sets of samples, however, disagrees with the authors' own reference samples, so some numbers and one explanation built on them are doubtful. The explanation in terms of how far the chains can stretch has not been tested separately from the other things that changed at the same time.

## 2. What the paper establishes

- Within each series the shear viscosity is nearly constant (A-04), and the Zimm estimate shows the shear data probe weak deformation (A-09).
- All solutions show an inertiocapillary then elastocapillary sequence (B-01); λE, tf and ηE rise strongly and in order with the high-molecular-weight fraction (B-02); bead onset is delayed (B-04); the viscocapillary crossover is far below the optical resolution (B-05).
- The transition rate changes about 2 times while the elastocapillary rate changes 9 to 29 times (D-02); the rate ratio tracks the normalised maximum viscosity (D-06).
- tf is about 6 to 13 times λE (C-06); λE follows roughly cu^0.6 (E-04), falls with total concentration in the blends (E-01) and rises up to about 8 times below 50 ppm (E-02).
- Less total polymer at comparable viscosity gives longer times (G-01).

Methods done well: the two-stock design isolates the change in composition at nearly fixed viscosity; neat-stock references, image sequences, radius traces and full result tables are shown, which is what made the checks below possible.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 0.5c* series conflicts with the neat 5000 kDa data, and the short-chain argument rests on it (E-06, E-03)

At 175 ppm, the 0.5c* solution with ru = 100% is nominally neat 5000 kDa PEO. Table 2 gives λE = 3.7 ms. The neat 5000 kDa series in Fig. 6b interpolates to about 16 ms (±15%), and the c* blend with 0.09 wt% short chains gives 21 ms. In SF4 neat 5000 kDa at only 53 ppm thins for about 60 ms after the transition, twice the whole 31 ms lifespan of the 175 ppm solution. Its ηsp (0.28) is also below the neat trend (about 0.4). The paper reads the 4-6 times gap between series as short chains enhancing λE through concentration-dependent drag, but neither series contains short chains at ru = 100%. Against the neat data, the c* blends are higher by only about 1.1-1.4 times at equal cu. Neat solutions with no short chains also exceed the 0.5c* blends at lower cu (35 ppm: 5.9 against 1.3 ms). The 9-fold enhancement quoted for 0.5c* uses the same endpoint. Possible causes (stock degradation, dilution, labelling, measurement conditions) cannot be told apart from the paper. Remaking that stock and repeating the series with the neat reference would resolve it.

![Fig. 6b with the two values at 175 ppm marked](figures/fig6b_annotated.png)

*What to look at. The open blue 175 ppm point against the neat 5000 kDa diamonds. From Fig. 6b of Slykas et al., arXiv:2612.17842v1; cropped, with two circles (lower: Table 2 value; upper: interpolated neat value), a line and a label added.*

#### I-2: The extensibility argument is not established (C-04, E-05)

The paper sets ηE∞/ηs ≈ Σ 2 Bei LEi² and states that Be = 0.5 implies Σ LEi². With Bei = ci[η]i, each term carries its blend fraction: the sum is 2 Be Σ ri LEi². Without ri a 0.5% blend and a 99% blend would be equal. The series also sit at Be ≈ 0.37 and 0.74, as Fig. 6c,d show. This is a correction that changes no measured result (C-04, Minor). The step from this expression to "extensibility dictates the increase in λE" passes through a correlation that is partly definitional, and extensibility is never varied apart from molecular weight, relaxation time and concentration. A blend series varying extensibility at matched Zimm time would test it.

#### I-3: The mechanisms offered for the two rates are untested (D-03, D-04)

The peak rate is attributed to nearly unperturbed high-extensibility chains, although it is largest, and differs between the series, with none present. The rate ratio is identified with stretch-coil over coil-stretch times and a drag-coefficient ratio, none measured or computed. Selection of molecular weights by summed elastic stress, proposed in the cited work of Calabrese et al. (read as a preprint), is an alternative. A model with and without conformation-dependent drag, or a viscous-solvent repeat, would discriminate. The rate-ratio identification (D-04) is Minor: the measured ratios and the conclusions do not depend on it.

#### I-4: "No measurable elasticity on a torsional rheometer" is not shown (A-08)

Only steady shear viscosity is reported; there are no N1, G' or stress-relaxation data. The statement is very probably true of such fluids, but what is shown is the absence of a shear-thinning signature. Oscillatory and normal-stress data against the instrument floor, or a reworded sentence, would settle it.

#### I-5: "Under 10% dominates" holds for one series only (B-03)

In the c* series 7% of the 5000 kDa solution raises λE from 1.0 to 4.9 ms. In the 0.5c* series 5% raises it from 0.41 to 0.67 ms and 10% to 1.0 ms. The sentence should be limited to the c* series or given a criterion. The weak response at 0.5c* may itself reflect the problem in I-1.

## 4. Minor and cosmetic points

- A-01, A-06: the blending rule and matched ηsp hold only approximately; ηsp falls from 0.57 to 0.28 in the 0.5c* series.
- A-02: c* for 600 kDa is extrapolated; that solution has ηsp = 1.3.
- A-03: the high-fraction c* blends thin by roughly 15-20%.
- A-05: no surface tension or density is given, so ηE cannot be reproduced.
- A-07: neat ηsp exceeds Be by 20-40%.
- C-01, D-01: the elastocapillary rate is not constant for the weakest blends; the sharp step may be partly from piecewise rate laws.
- C-02: a terminal plateau is not evident; ηE∞ exceeds ηEmax at cu = 0 in SF7.
- C-03: the tenfold rise below 100 ppm holds for c* only (sixfold for 0.5c*).
- C-04: the blend weights are missing from the terminal-viscosity sum.
- D-04: the drag-ratio reading of the rate ratio is untested.
- C-05: measured ηEmax exceeds the paper's own terminal estimate, so the ratio of 20 does not diagnose the distribution.
- C-07, C-08: ηEmax-λE is partly definitional and sublinear at c*; the span is about 60 times, not clearly two orders.
- D-05: the sharp rise in rate ratio at 35 ppm is about 5 times at c*, 2 times at 0.5c*.
- E-07: the high-Mw chains set λE; the hydrodynamic mechanism is not isolated.
- F-01, F-02: the cited size-dependence study reports the effect at modest sizes and argues against gravity.
- F-03: the Calabrese preprint model includes extensibility; it omits conformation-dependent drag.
- F-04: whether the 2011 attribution is wrong could not be checked.
- G-02, G-03: no flow-instability, spray or spinning test.
- Consistency: Table 3 ru = 7% against 3 in Figs. 1 and 3 (23/350 implies about 6.6%); tf 9 against 7.4 ms; Fig. 4a maximum about 32 against 23 Pa·s; εH 8 against 7.5; 172 against 175 ppm; the SF4 inset's two lowest c/c* values (0.3, 0.5) do not match its legend (53, 106 ppm).

## 6. References

Calabrese et al. (preprint) supports the two-rate observation and offers a different account of concentration dependence. Gaillard et al. (preprint) reports size dependence but argues against the gravity reading. Warwaruk et al. does credit the 2011 paper. Stelter et al. was not opened. Pincus et al. is summarised consistently. Tirtaatmadja et al. and Palangetic et al. could not be opened (network policy); no finding rests on them. Bazilevsky et al. (2011) was not opened. Most of the reference list was not checked.

## 7. Methods

Sound: the blending design, neat-stock references, high-speed imaging with long exponential branches for most blends, steady shear viscometry, and tabulated results. Gaps: no replicates or uncertainties, no fit windows, no surface tension, ill-defined terminal viscosity, several table-figure mismatches, and no data or code.

## 8. What would settle the open questions

1. Remake the 0.5c* 5000 kDa stock; repeat the series with neat 5000 kDa at 175 ppm (I-1, I-5).
2. Report λE with replicates, fit windows and surface tension.
3. Rewrite the terminal-viscosity expression with blend weights and compare it with data (I-2).
4. Vary extensibility at matched Zimm time and concentration (I-2).
5. Model the two rates with and without conformation-dependent drag, or repeat in a viscous solvent (I-3).
6. Show SAOS and N1 data (I-4).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: nearly constant shear viscosity within a series | established |
| A-08: no measurable torsional elasticity, yet EC pinching | established in part |
| B-02: tf, λE, ηE enhanced and tunable | established |
| B-03: under 10% of LEu solution dominates | established in part |
| D-02: transition rate depends weakly on the fraction | established |
| G-01: less polymer, longer times at comparable viscosity | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Dilute blending rule | 1 | Partially Supported | Minor | High |
| A-02 | Overlap concentrations | 1 | Partially Supported | Minor | High |
| A-03 | Shear-rate independence | 1 | Partially Supported | Minor | Medium |
| A-04 | Nearly constant viscosity within a series | 1 | Supported | none | High |
| A-05 | Constant density and surface tension | 1 | Unsupported | Minor | High |
| A-06 | Matched specific viscosities | 1 | Partially Supported | Minor | High |
| A-07 | Neat solutions linear in Be | 1 | Partially Supported | Minor | Medium |
| A-08 | No elasticity in torsional rheometry | 1 | Partially Supported | Major | High |
| A-09 | Shear measurements probe weak deformation | 1 | Supported | none | High |
| B-01 | IC then EC pinching | 1 | Supported | none | Medium |
| B-02 | Enhancement tunable with LEu fraction | 2 | Supported | none | High |
| B-03 | Under 10% dominates | 2 | Partially Supported | Major | High |
| B-04 | Bead onset time grows | 1 | Supported | none | High |
| B-05 | IC-VC size below resolution | 1 | Supported | none | High |
| C-01 | Constant EC extension rate | 1 | Partially Supported | Minor | High |
| C-02 | Terminal plateau at low cu | 2 | Unsupported | Minor | Medium |
| C-03 | Order-of-magnitude rise below 100 ppm | 1 | Partially Supported | Minor | High |
| C-04 | Extensibility-weighted terminal viscosity | 2 | Contradicted | Minor | High |
| C-05 | Inference of a higher-extensibility fraction | 2 | Unsupported | Minor | Medium |
| C-06 | Lifespan tracks relaxation time | 1 | Supported | none | High |
| C-07 | Maximum viscosity linear in relaxation time | 1 | Partially Supported | Minor | High |
| C-08 | Two orders of magnitude | 1 | Partially Supported | Minor | High |
| D-01 | Sharp IC-EC transition | 1 | Partially Supported | Minor | Medium |
| D-02 | Transition rate depends weakly on LEu | 2 | Supported | none | High |
| D-03 | Peak rate set by unperturbed LEu coils | 2 | Unsupported | Major | Medium |
| D-04 | Rate ratio reflects drag-coefficient ratio | 2 | Unsupported | Minor | Medium |
| D-05 | Ratio rises sharply at 35 ppm | 1 | Partially Supported | Minor | High |
| D-06 | Rate ratio tracks extensional viscosity | 1 | Supported | none | Medium |
| E-01 | Opposite trends of λE with total concentration | 1 | Supported | none | High |
| E-02 | Order-of-magnitude rise below 50 ppm | 1 | Supported | none | High |
| E-03 | Ninefold and thirtyfold at matched Be | 2 | Partially Supported | Major | High |
| E-04 | Power-law exponent | 1 | Supported | none | Medium |
| E-05 | Extensibility dictates the rise in λE | 2 | Unsupported | Major | High |
| E-06 | Shorter chains enhance λE strongly | 2 | Contradicted | Major | High |
| E-07 | Longest chains set the elastocapillary response | 2 | Partially Supported | Minor | Medium |
| F-01 | Agreement across techniques | 1 | Partially Supported | Minor | Medium |
| F-02 | Gravity explains size dependence | 1 | Unsupported | Minor | Medium |
| F-03 | Calabrese neglected extensibility | 1 | Partially Supported | Minor | Medium |
| F-04 | Attribution of first DoS illustration | 1 | Cannot Evaluate | Minor | Medium |
| G-01 | Less polymer, longer times | 1 | Supported | none | High |
| G-02 | Suitability for instability studies | 1 | Partially Supported | Minor | Medium |
| G-03 | Control over processing behaviour | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Calabrese V, Shen AQ, Haward SJ | full_text | confirmed |
| C-002 | Gaillard A, Herrada MA, Deblais A, Eggers J, Bonn D | full_text | confirmed |
| C-003 | Warwaruk L, Zinelis K, Ewoldt RH, Macosko CW, McKinley GH | full_text | corrected |
| C-004 | Pincus I, Calabrese V, Haward SJ, McKinley GH | full_text | corrected |
| C-006 | Palangetic L, Reddy NK, Srinivasan S, Cohen RE, McKinley GH, Clasen C | metadata | unverified |
| C-007 | Bazilevsky AV, Entov VM, Rozhkov AN | none | unverified |
| C-008 | Tirtaatmadja V, McKinley GH, Cooper-White JJ | metadata | unverified |
| C-009 | Stelter M, Brenn G, Yarin AL, Singh RP, Durst F | none | unverified |

## Appendix C: Limits of this review

- Calabrese et al. and Gaillard et al. were read as arXiv preprints.
- Palangetic et al. and Tirtaatmadja et al. were not opened (hosts refused by the session's network policy); Bazilevsky et al. (2011) and Stelter et al. were not opened.
- Most references were not checked, including those for the hysteresis argument.
- Raw data and code are not available; values from plots carry reading uncertainty of about 10%.
- Ad hoc item P-16 is unverified judgement.
