# Review of "Searching for Axion Dark Matter via Superconductor-Spin Hybrid Magnetometers"

| | |
|---|---|
| Paper | arXiv:2610.27764v1 (published as Phys. Rev. Lett. 137, 191001; the published text was not opened) |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reads a MnZn-ferrite flux concentrator with a SQUID at 7 mK and searches for axion dark matter coupled to electrons from 5 to 60 kHz over ten days. The measured noise floor below 100 aT/√Hz at about 20–30 kHz and a limit roughly an order of magnitude below the earlier fifth-force bound largely hold. Four things need work: the limit is called the most stringent terrestrial one although solar-axion detectors are far stronger; the candidate veto would reject a real signal at the quoted sensitivity and leaves persistent excesses unexplained; the gain calibration plot does not match its label; and the projected "more than 4 orders of magnitude" is not supported. The field normalization also differs from the paper's own Lagrangian by 2√2, in the direction that would make the quoted limits conservative.

**In plain language.** The team built a very quiet magnetic sensor and used it to look for a hypothetical dark-matter particle. It found nothing, and can rule out stronger interactions than earlier laboratory searches could in this frequency range. The exact size of that exclusion is uncertain by a factor of two or more, probably in the cautious direction. The forecast of a ten-thousand-fold future improvement is much too optimistic on the evidence given.

## 2. What the paper establishes

- A working SQUID-read ferrite concentrator (A-04, A-05, A-03) with transfer efficiency 7.7 % (B-01) and readout gain 0.71 V/Φ0 (B-05).
- A noise floor near 75–80 aT/√Hz at 20–30 kHz, conditional on the modelled gain (C-01). Substitution measurements show the floor is set by the readout SQUID (C-05), and peaks mostly enter through the input circuit (C-04). This is a well-made noise budget.
- A baseline limit about 19 times below the fifth-force line at its best frequencies (E-02), covering a band where the earlier dark-matter search was far weaker (E-04). The level follows from the stated noise and 54000 spectra.
- Ten repeated runs, daily-modulation weighting and a calibration under the search's own temperature and shielding are sound elements of the design (D-01, B-03).

## 3. Main problems

No finding is Critical.

### 3.2 Major

#### I-1: What the limit is best among (E-01)

"Most stringent terrestrial" is too broad. LZ, a terrestrial detector, reports g_ae < 2.35e-12 from solar axions [C-006], valid at these masses and about 170 times below this work. The paper separates bounds from stellar sources (p. 2; p. 4), but does not say that "terrestrial" excludes detectors on Earth that use solar axions, and its own reference [22] lists XENONnT among laboratory searches [C-009]. The claim that stands is the best bound among searches that do not rely on axion production in stars. A few narrow spikes also reach the fifth-force line.

#### I-2: Candidate veto and persistent excesses (D-04, D-05)

A candidate is rejected once it falls below 3σ in any run. For a signal at the quoted 95 % limit, the chance of exceeding 3σ in one run is 0.9 % (equal runs, Gaussian noise, steady signal), so it would be rejected almost surely; surviving all ten runs with 95 % probability needs g_aee about 3 times the limit. Thresholds should follow from the false-negative rate [C-002].

Run 1 has 1728 candidates where unit Gaussian noise gives 1121. Many persist: noise alone would leave about 4 in Run 2, while at least about 50 are visible; 8 reach the seventh run, and one of them, near 22 kHz, the eighth. These are not noise fluctuations. They are probably interference lines (hypothesis), but no test is shown, and the combined ten-run significance is not reported. This does not invalidate the per-bin upper limits, which are computed from the combined runs (App. G) and grow where there is excess; it is the statement that no axion signal remains that lacks support.

![Surviving hypotheses by run index, with vertical chains up to index 8](figures/fig16b.png)

*What to look at: the vertical chains near 10, 20, 22, 30, 33, 44, 51 and 57 kHz. From Fig. 16b of Kang et al., arXiv:2610.27764v1; CC BY 4.0; cropped.*

#### I-3: Gain calibration does not close as described (B-04)

The curve labelled GAη in Fig. 9c is 12–23 % below G·A·η computed from the stated values and matches (G−1)·A·η. Against GAη the measured points are about 1.5 times high at 5 kHz and 0.66 at 40 kHz. The calibration needs a finite-element correction ζ of 0.14–0.23 with no uncertainty, and the field formula lacks the factor 1/2 of a loop's on-axis field. The sensitivity and limit rest on the modelled G. Between about 15 and 30 kHz the data lie within about 20 % of GAη, and the order-of-magnitude gain over the fifth-force bound survives an error of this size; but this is the only end-to-end check of the gain, and it does not fix it. At 20–30 kHz the effect on the floor is within about 20 %; near 40 kHz the measured transfer would put the floor near 120 aT/√Hz. Redraw Fig. 9c with residuals and give the uncertainty of G.

#### I-4: Projected improvement (F-03, F-01, F-02)

The abstract says more than 4 orders of magnitude; the body says several thousand, and Fig. 4's dashed line is about 5700 times (3.8 orders) below the floor. The line matches 13 (η to 1) × 100 (sensors, linear) × 1.8 (fridges) × 2.5 (time). With the present pickup inductance, matching the input coil raises η only from 7.7 % to about 14 %; η near 1 needs a pickup coil of far lower inductance, which is not shown. Sensors sharing a SQUID add inductance, so signal grows at best as √N. The simulated ferrite noise is only about 10–14 times below the present floor. With the same sensor, SQUID and coil, the stated numbers give about two orders of magnitude; even granting η = 1, under three. A design with a different SQUID, coil or core could do better, and needs to be shown.

## 4. Minor and cosmetic points

- A-02: Eq. 2 gives 80 aT at g_aee = 7e-9. The paper's Eq. 1 with the electron Zeeman term gives B_ps = g_aee v_a √(2ρ_DM)/e = 225 aT for ρ_DM = 0.4 GeV/cm³ and v_a = 230 km/s (my assumed values; the paper states none), which is 2√2 larger. Gao et al. use the same form without the factor [C-007]; QUAX writes the field with a 1/2 [C-010]. My estimate of the limit indicates the analysis used the 80 aT scale. If so, the limits are conservative by up to 2.8, and no conclusion weakens. State B_aee with all inputs and republish the curve with an uncertainty.
- A-06: the concentrator principle was proposed earlier [C-005, C-007]; cite and state what is new.
- A-07: reference [16] concerns a dark photon, not an axion contribution to g−2.
- B-02: the period in Fig. 8b is 1.35 µA, not 1.1 µA (1.35 gives the quoted 1.5 nH).
- C-02: 66 aT is the bottom of the noise band; 150/66 = 2.3, "nearly three-fold" overstates it.
- C-03: "never been achieved" needs a survey.
- C-06: ferrite loss data for the noise simulation are missing.
- D-02: SG window and order, lineshape, excluded bins and injection efficiency are missing.
- D-06: daily-modulation geometry and velocity dispersion are not treated.
- D-07: prior unstated; G1–G3 mix g and g²; G2 has a square-root typo.
- D-08: Appendix F says 1–60 kHz; data cover 5–60 kHz.
- E-03: "previous best terrestrial" should say laboratory source.
- E-05: screening is not a new weakening of the 2020 red-giant bound.
- Reference form: [30] still reads "url"; [38] prints page 30, the record gives 127–132.

## 6. References

Gramolin et al. support the 150 aT/√Hz figure and the circuit model but not a three-fold ratio. Kimball et al. support the shielding statement and anticipate the concentrator idea. Palken et al. describe reject-on-miss procedures but tie thresholds to the miss rate. Terrano 2015 supports a laboratory bound of about 7.4e-9. Cazzaniga et al. do not support the g−2 sentence, and the abstracts of [14] and [15] do not mention it. Raffelt 1986 was read as an abstract only. [17], [34], [38] and [39] were not read, and no verdict rests on them.

## 7. Methods

SQUID noise budget: sound. Gain calibration: gap (no closure or uncertainty). Signal normalization: gap (factor, inputs). Spectral processing: conventional, but parameters, injection test, miss-rate thresholds and candidate identification are missing. Projection: no formula. No data or code statement.

## 8. What would settle the open questions

Most decisive first. Items 1–4 cover the Major findings; there are no Critical ones.

1. Derive B_ps with ρ_DM, v_a and geometry; give the B_aee used; restate the comparison class.
2. Inject synthetic signals through the full pipeline; set thresholds from the miss rate; report combined-spectrum significance and identify the persistent bins (input disconnected, ferrite removed, axis rotated).
3. Redraw Fig. 9c, preferably with a coil giving a near-uniform field (ζ near 1), and propagate gain uncertainty to the limit.
4. Give the projection formula with SQUID and coil inductances and the ferrite noise floor.
5. Publish the limit curve and combined spectrum.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: below 100 aT/√Hz at tens of kHz | established |
| E-01: most stringent terrestrial limits, 5–60 kHz | established in part |
| E-02: one order of magnitude beyond previous results | established |
| F-04: demonstrates potential | established |

The abstract's forecast of more than 4 orders of magnitude (F-03) is an outlook rather than a result, so it is not listed as a headline claim; it is judged Contradicted (I-4).

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Pseudofield allows searches | 1 | Supported | none | High |
| A-02 | Eq. 2, 80 aT | 2 | Contradicted | Minor | Medium |
| A-03 | SQUIDs insensitive | 1 | Supported | none | High |
| A-04 | B_a = (G−1)B_ps | 2 | Supported | none | High |
| A-05 | Shields do not screen | 1 | Supported | none | High |
| A-06 | Novel magnetometer | 2 | Partially Supported | Minor | Medium |
| A-07 | g−2 citation | 1 | Unsupported | Minor | Medium |
| B-01 | η = 7.7 % | 1 | Supported | none | High |
| B-02 | 1.1 µA period | 1 | Contradicted | Minor | High |
| B-03 | μ_r, G from M_c | 1 | Supported | none | Medium |
| B-04 | Calibration matches model | 2 | Partially Supported | Major | Medium |
| B-05 | 0.71 V/Φ0 | 1 | Supported | none | High |
| C-01 | Sub-100 aT/√Hz | 3 | Supported | none | Medium |
| C-02 | 66 aT, three-fold | 2 | Partially Supported | Minor | High |
| C-03 | Never achieved | 3 | Unsupported | Minor | Medium |
| C-04 | Peaks from environment | 1 | Supported | none | Medium |
| C-05 | SQUID-limited floor | 2 | Supported | none | High |
| C-06 | Simulated ferrite noise | 2 | Cannot Evaluate | Minor | High |
| D-01 | Ten runs | 1 | Supported | none | High |
| D-02 | Processing pipeline | 2 | Partially Supported | Minor | High |
| D-03 | 1728 candidates | 1 | Supported | none | High |
| D-04 | Any-run veto | 2 | Unsupported | Major | High |
| D-05 | All rejected, bounds follow | 2 | Partially Supported | Major | Medium |
| D-06 | Modulation normalization | 2 | Partially Supported | Minor | Medium |
| D-07 | Bayesian limit | 2 | Partially Supported | Minor | High |
| D-08 | 1–60 kHz | 1 | Contradicted | Cosmetic | High |
| E-01 | Most stringent terrestrial | 3 | Partially Supported | Major | Medium |
| E-02 | One order of magnitude | 2 | Supported | none | Medium |
| E-03 | Fifth force previous best | 2 | Partially Supported | Minor | Medium |
| E-04 | Fills frequency gap | 2 | Supported | none | Medium |
| E-05 | Astro bounds weakened | 2 | Partially Supported | Minor | Medium |
| F-01 | Near-unit efficiency | 3 | Unsupported | Major | Medium |
| F-02 | Several thousand times | 3 | Unsupported | Major | Medium |
| F-03 | More than 4 orders | 3 | Contradicted | Major | High |
| F-04 | Demonstrates potential | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gramolin et al. 2021 | full_text | confirmed |
| C-002 | Palken et al. 2020 | full_text | confirmed |
| C-003 | Terrano et al. 2015 | full_text | confirmed |
| C-004 | Cazzaniga et al. 2021 | full_text | confirmed |
| C-005 | Kimball et al. 2016 | full_text | confirmed |
| C-006 | LZ, arXiv:2307.15753 | full_text | confirmed |
| C-007 | Gao et al., arXiv:2509.24553 | full_text | confirmed |
| C-008 | Terrano et al. 2019 | full_text | confirmed |
| C-009 | Crescini, arXiv:2311.16364 | full_text | confirmed |
| C-010 | Crescini et al. 2020 | full_text | confirmed |
| C-011 | Raffelt 1986 | abstract | confirmed |
| C-012 | Capozzi and Raffelt 2020 | full_text | corrected |
| C-013 | Storm et al., arXiv:1708.08382 | full_text | confirmed |
| C-014 | Jain and Mandal 2006 | full_text | confirmed |
| C-015 | Lee and Romalis 2008 | full_text | confirmed |
| C-016 | Peccei and Quinn, Phys. Rev. Lett. 38 | abstract | confirmed |
| C-017 | Peccei and Quinn, Phys. Rev. D 16 | abstract | confirmed |

"full_text" means the text was retrieved and the sections bearing on the point were read.

## Appendix C: Limits of this review

- The published PRL version and its supplement were not opened (the publisher refused the automated request); v1 appendices served as the supplement.
- Published versions of sources were not opened where an arXiv copy was read.
- References [17], [34], [38], [39] and most background references were not read; their records were checked where they have identifiers.
- Plot values were read from rendered or embedded images; marker counts in Fig. 16b are by eye and pixel grouping, and are lower bounds where markers overlap.
- No data or code were available; the veto, normalization, inductance and scaling results are this review's derivations with the stated assumptions.
- The search for stronger magnetometers and competing limits was brief.
