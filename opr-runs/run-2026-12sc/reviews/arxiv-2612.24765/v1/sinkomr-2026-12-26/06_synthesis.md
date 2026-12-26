# Review of "Limits on Sub-GeV Dark Matter-Nucleus Electromagnetic Interactions with the BULLKID detector operated on surface"

| | |
|---|---|
| Paper | arXiv:2612.24765v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium (Phases 0-6 and, in a separate context, Phase 7) |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses 290 hours of surface data from two dice of the BULLKID silicon detector to set 90% confidence limits on five electromagnetic interactions of dark matter with nuclei. The limits at 1 GeV/c2 and above hold up well: an independent recalculation from the spectrum in Fig. 2 agrees with them to within about 13% at 1 GeV/c2 and 20% up to 10 GeV/c2. Two things need narrowing. The claim of first constraints from a silicon target is too broad, because a paper in the reference list already shows silicon bounds on two of the five interactions at higher masses. The 155 eV threshold is applied but not demonstrated: there is no efficiency curve there, the two dice disagree in the lowest bin, and the earlier analysis of the same data stopped at 225 eV. No finding is Critical.

**In plain language.** The team looked for dark matter bumping into silicon nuclei and found no reason to claim it, so they state how strong the interaction could be at most. Those upper limits check out, though they are far weaker than limits from large experiments at higher masses. The statement about being first is partly overstated, and the lowest energies used need more testing.

## 2. What the paper establishes

- Upper limits at 1 GeV/c2 (D-01), reproduced independently from the plotted data.
- Reach to 0.55 GeV/c2, where the silicon recoil endpoint meets the threshold (D-02), with the plotted curves no stronger than a simple recalculation gives.
- A consistent exposure of 3.79 g days (A-02, A-09).
- A clear rise below 600 eV that the simulation does not reproduce, kept as signal candidates, which is the conservative choice (B-03, B-04).
- Correct kinematic and isotope statements and coefficients (C-01, C-02, D-04 to D-07).
- The optimum-interval method, suited to an unmodelled background (C-04).
- First above-ground and first data-derived limits of this kind at these masses, as far as a limited search shows (E-02, E-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The silicon-target priority claim is too broad (E-01)

The abstract says these are, to the authors' knowledge, the first constraints on photon-mediated interactions from a silicon target, and the Fig. 3 caption repeats it without the hedge. Del Nobile et al. 2014, reference [14] of the paper, show 90% CL bounds from CDMS-II silicon data on anapole and magnetic-dipole dark matter (their Fig. 2) [C-002]. Those are recasts by others, at masses of several GeV/c2. The abstract sentence can be read as claiming only the first with all three listed properties together; the Fig. 3 caption states the silicon priority on its own. A narrower statement survives: first at sub-GeV masses and first from a silicon experiment's own analysis. Saying which is meant and citing the earlier bounds would resolve it.

#### I-2: The 155 eV threshold is not demonstrated (A-08)

The new multi-channel filter improves resolution to about 31 eV, but part of the fall from 225 eV in the earlier analysis of the same data [C-001] to 155 eV comes from a changed criterion (most of it, on the paper's 9%): the earlier one required noise triggers not to be comparable with real ones, the new one takes about five resolutions and subtracts noise. No efficiency curve is shown. The earlier paper's LED efficiency is flat down to about 0.23 keV, under the earlier filter, and shows nothing lower [C-001]. The data were triggered online at 4.5 times the noise of a single-channel filter [C-001], about 150 eV for one die, so efficiency is expected to be changing at 155 eV. After subtraction the first bin is (3.0 ± 0.8) x 10^6 DRU on one die and (-0.5 ± 0.6) x 10^6 on the other. Every point in Fig. 2, the first included, is a count times one common factor, so no energy-dependent efficiency correction appears there. The effect on the limits is modest at 1 GeV/c2 and larger near 0.55 GeV/c2. Efficiency measured from 100 to 600 eV and per-die trigger spectra of both signs would settle it.

## 4. Minor and cosmetic points

- A-05: the new filter is implemented and improves resolution, but how much of the lower threshold it accounts for is not isolated.
- A-04: the energy scale carries about 10% uncertainty in the source paper; none is quoted or propagated. A ±10% shift moves limits by about 15-20% at 1 GeV/c2 and up to about 40% near 0.55.
- A-06: ±0.05 eV on the resolution cannot include calibration.
- A-07: the 9% improvement cannot be reproduced from the cited paper (Cannot Evaluate).
- A-10: how the noise subtraction relates to the unbinned limit is not stated.
- B-01: the Fig. 2 points average (6.1 ± 0.3) x 10^4 DRU above 600 eV, not the captioned 6.8, which is the earlier analysis; 0.6-1 keV is higher than 1-2 keV.
- C-03: the dmdd cross-check is asserted, not shown.
- D-03: DEAP-3600 ends near 14 GeV/c2 in Fig. 3, not 3-5.
- Not tied to a claim: no data or code statement; Eq. 4 needs the pre-efficiency exposure, which is not printed; reference [40] lacks a volume; the CRESST-III data behind the recast have no reference of their own; millicharged particles may be expelled from the disk [C-006], and the limit assumes they are not.

## 6. References

The source paper for the data [21] supports the run conditions, background and calibration method but not performance at 155 eV or the 9% figure. Reference [14] bears against the silicon priority claim. [19] and [34] support their use; [33] supports the filter method on a different detector. Heavy-target limit papers [25]-[27] and [44], [45] had their records checked and were not read in depth.

## 7. Methods

Limit setting is sound and reproducible from the figure to within about 20% from 1 to 10 GeV/c2; near the low-mass end the paper's curves are 2-3 times weaker than the recalculation, on the conservative side. The energy scale and the threshold performance are the two gaps. An order-of-magnitude estimate finds that overburden does not block the particles at the quoted limits; for millicharge, the flux arriving through the Earth could be partly slowed. Data and code are not offered.

## 8. What would settle the open questions

1. Trigger and selection efficiency versus energy, 100-600 eV, under the new filter (I-2).
2. Per-die positive- and negative-trigger spectra near threshold, and the event list used in the limit (I-2, A-10).
3. A scoped priority statement with the earlier silicon bounds cited (I-1).
4. Energy-scale uncertainty and a band on Fig. 3 (A-04).

No finding is Critical; items 1 and 3 resolve the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: limits at 1 GeV/c2 | established |
| D-02: reach to 0.55 GeV/c2 | established |
| A-08: 155 eV threshold | established in part |
| A-09: exposure 3.79 g days | established |
| E-01: first from a silicon target | established in part |
| E-02: first from above ground | established |
| E-03: first directly from data to 0.55 GeV/c2 | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Segmented detector | 1 | Supported | none | High |
| A-02 | Exposure inputs | 1 | Supported | none | High |
| A-03 | Quoted background level | 1 | Supported | none | High |
| A-04 | Energy calibration | 1 | Partially Supported | Minor | High |
| A-05 | New filter lowers the threshold | 2 | Partially Supported | Minor | High |
| A-06 | Baseline resolution values | 1 | Partially Supported | Minor | Medium |
| A-07 | Size of the improvement | 1 | Cannot Evaluate | Minor | High |
| A-08 | 155 eV threshold | 2 | Partially Supported | Major | Medium |
| A-09 | Exposure | 2 | Supported | none | Medium |
| A-10 | Noise subtraction | 1 | Partially Supported | Minor | Medium |
| B-01 | Flat level in Fig. 2 | 1 | Partially Supported | Minor | High |
| B-02 | Simulated components | 1 | Supported | none | Medium |
| B-03 | Low-energy rise | 1 | Supported | none | High |
| B-04 | Difference from the low-energy excess | 1 | Supported | none | High |
| C-01 | Operators and coefficients | 1 | Supported | none | Medium |
| C-02 | Isotope effect | 1 | Supported | none | Medium |
| C-03 | dmdd cross-check | 1 | Unsupported | Minor | Medium |
| C-04 | Limit method | 1 | Supported | none | Medium |
| D-01 | Limits at 1 GeV | 2 | Supported | none | High |
| D-02 | Reach to 0.55 GeV | 2 | Supported | none | Medium |
| D-03 | Where heavy targets lose reach | 1 | Partially Supported | Minor | High |
| D-04 | Only nuclear-recoil curves at the lowest masses | 1 | Supported | none | High |
| D-05 | Gap to the recast limits | 1 | Supported | none | Medium |
| D-06 | Silicon against argon | 1 | Supported | none | High |
| D-07 | Only charge-coupled terms in silicon | 1 | Supported | none | High |
| E-01 | First silicon-target constraints | 2 | Partially Supported | Major | Medium |
| E-02 | First from above ground | 2 | Supported | none | Low |
| E-03 | First direct limits to 0.55 GeV | 2 | Supported | none | Low |
| E-04 | Potential of the technology | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Delicato et al., arXiv:2605.02468 | full_text | confirmed |
| C-002 | Del Nobile et al., arXiv:1401.4508 | full_text | confirmed |
| C-003 | Ibarra, Reichard, Tomar, arXiv:2408.15760 | full_text | confirmed |
| C-004 | Cappelli et al., arXiv:2603.28276 | full_text | confirmed |
| C-005 | Delicato et al., arXiv:2308.14399 | full_text | confirmed |
| C-006 | McDermott, Yu, Zurek, arXiv:1011.2907 | full_text | confirmed |
| C-007 | Yellin, arXiv:physics/0203002 | abstract | confirmed |
| C-008 | Baxter et al., arXiv:2105.00599 | full_text | corrected |
| C-009 | Emken and Kouvaris, arXiv:1802.04764 | abstract | confirmed |
| C-010 | arXiv abstract page of the reviewed paper | abstract | confirmed |
| C-011 | Ibarra, Reichard, Nagai, arXiv:2207.01014 | full_text | confirmed |

## Appendix C: Limits of this review

- "Full text" sources were opened in full-text form and read in the passages relevant to each use, not cover to cover.
- The priority claims were checked by a limited web search; absence of a counterexample is not proof.
- The recalculation of limits used events rebuilt from Fig. 2, a flat efficiency and this review's own rate code; it is not the paper's analysis. The energy-scale and trigger-turn-on effects are approximate, from expected counts rather than a full rerun.
- The overburden estimate is an average energy-loss estimate, not a transport simulation.
- No supplementary material, event data or code was available.
- Heavy-target and CRESST/SuperCDMS limit papers were not read in depth; their curves were not checked against the originals.
