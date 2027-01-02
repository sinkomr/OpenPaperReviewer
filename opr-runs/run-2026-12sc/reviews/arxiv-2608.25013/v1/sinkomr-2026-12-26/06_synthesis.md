# Review of "Advanced Time-Division Multiplexed Readout Chain for the BICEP Array 90/150 GHz Receiver"

| | |
|---|---|
| Paper | arXiv:2608.25013v1 |
| Notices on the paper | none found on the arXiv abstract page (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports bench measurements of the mux21 cryogenic TDM readout on a module without detectors, read through legacy electronics, ahead of deployment on BICEP Array. It shows that row-switching transients settle somewhat faster than in one current-system data set, that time-forward crosstalk is small and falls with row dwell time, and that two differential SSA designs give periodic transfer curves. The broader statements go further than these data. The "order of magnitude" crosstalk reduction is about 6–8 at BICEP3's actual row time of 1.8 µs and compares two different kinds of measurement. "As well as or better than" the fielded system rests on settling time and crosstalk only, with no noise measurement.

**In plain language.** The paper tests new electronics that read out many microwave detectors over shared wires. The new parts do settle a bit faster and leak less signal between channels in a laboratory test. They have not yet been shown to be as quiet as the old ones, or tried with detectors on the sky. The size of the improvement over the old system is less certain than the text suggests.

## 2. What the paper establishes

- Median settling times of all seven mux21 chips are below that of the current-system data, by 8–18 % (C-02).
- Time-forward crosstalk on the bare module is about 0.02 % above 2 µs and about 0.14 % at 1.24 µs, with a wide spread (D-02, D-03). The test has open rows as built-in nulls, sweeps row time, and its example time stream agrees with the summary plot (D-01).
- Two differential SSA designs were operated; the 3x2 design has the largest modulation depth, 9.9 mV (E-01).
- Hierarchical addressing needs 15 wire pairs instead of 50 for 50 rows (B-03).
- The design description, the cited background and the value r < 0.036 check out (A-03, A-05, A-06, B-01, B-02, B-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The factor of ten in crosstalk is not a like-for-like comparison (D-05)

The paper compares its result with BICEP3's 0.3 % "for equivalent BICEP3 trow" without stating that row time. BICEP3 used 1.8 µs (90 samples at 50 MHz) [C-001]. At 1.78 µs, Fig. 4 gives 0.038 % (16th–84th percentile 0.021–0.058 %). Against 0.3 % the ratio is 7.9. Against the downstream median in BICEP3's own Fig. 20, 0.227 %, it is 6.0 (range 3.9–11). A smooth curve through the neighbouring points would put mux21 near 0.03 % and the ratio at about 8–10, so the order of magnitude is not excluded. The larger difficulty is that BICEP3 measured total crosstalk on sky from cosmic-ray hits in detectors and found it mainly inductive [C-001], while this paper, which calls its own test a measurement of settling time crosstalk, drives a shorted input on a module without detectors and leaves the victim inputs open. That could remove some coupling paths (hypothesis; it would be ruled out if a same-test measurement on a current chip reproduced about 0.23–0.3 %).

#### I-2: Overall parity and systematics mitigation rest on two quantities (F-01, F-02)

The abstract says the cryogenic chain performs as well as or better than the fielded system and mitigates readout-induced systematics. Only settling time and crosstalk are measured. There is no noise spectrum, input-referred noise, aliasing, yield or dynamic-range measurement, and no detectors. The narrower statement that holds is that these two quantities improve on the bench. Input-referred noise at the operating row time, on both systems, would resolve it.

#### I-3: Higher gain and more bandwidth are not measured for the chain (B-05, C-03)

Of the two differential SSAs, the 2x3 has lower modulation depth than the single-ended one (6.5 against 8.0 mV) and the 3x2 higher (9.9 mV); neither is selected, and no SQ1 gain is shown. Shorter settling through the same legacy electronics is a proxy for bandwidth, but no frequency response is given, and the chips, SSA and wiring behind the current-system points are not described, so the SQUID design is not isolated as the cause.

#### I-4: "First operation of fully differential SSAs" (E-04)

Sec. 2.3 limits the priority to CMB readout; the conclusion does not. Reference [10] already reports measurements with a series array with differential input coils, built with X-IFU and CMB-S4 in view [C-003, abstract only]. It may differ from "fully differential" as meant here; the paper should say how.

## 4. Minor and cosmetic points

- Sec. 2.2 gives the transient time constant as set by the SQ1 input-coil inductance. The switched loop is the SQ1 output into the SSA input coil; the SQ1 input coil is in the TES bias circuit (B-08) [C-002].
- No settling criterion is given. The Fig. 1 "representative" channel settles at 0.8 µs, below every chip median, and is still about 4 % (±2) of the transient depth from its late level (C-01).
- The 1.24 µs minimal row time uses the median settling time, so about half the components are not settled; an 84th-percentile choice gives about 1.46 µs (D-04).
- The 10 % figure: the paper's own numbers give (1.19 − 1.04)/1.19 = 12.6 %, chip medians give 10.9 %; no uncertainty is quoted (C-02).
- The bandwidth statements on 2x3 against 3x2 are design intent, not measurement (E-02); noise reduction from higher gain is not measured (E-03).
- "Set primarily by the cryogenic components" and the expected further gain are untested (B-06, C-04).
- The sign of the neighbour signal in Fig. 3 is opposite to the target; a sentence on why would help.
- The limit r < 0.036 is no longer the tightest: a later reanalysis gives r < 0.032 [C-006] (A-04). The systematics motivation carries no citation (A-01, A-02).
- Heat load and chip cost are not quantified (B-04). Plans for warm electronics and on-sky performance cannot yet be judged (F-03, F-04).

## 6. References

Refs. 3, 4, 5, 6, 7, 8, 10 and 11 support the use made of them; ref. 9 supports it in part (abstract only). Refs. 9, 10 and 11 were read as abstracts, with no open copy found. Ref. 12 and refs. 1 and 2 were checked as records only. The paper does not cite Durkin et al. 2024 on neighbour crosstalk in TDM arrays [C-012], which bears on I-1.

## 7. Methods

The settling and crosstalk measurements show raw traces or time streams, per-component points and percentile spreads, and the crosstalk test has built-in nulls. Using the legacy electronics is a reasonable way to compare cryogenic parts. The gaps are the settling criterion, the description of the comparison data, unit counts, the crosstalk amplitude estimator, any noise or bandwidth measurement, and a data statement.

## 8. What would settle the open questions

1. The same square-wave crosstalk test on a current-generation chip and a mux21 chip at 1.8 µs (I-1).
2. Input-referred noise spectra of both systems at the operating row time (I-2).
3. Frequency response and input-referred gain of the chain with each SSA, against the current chain (I-3).
4. A statement of what is new relative to ref. [10] (I-4).
5. The settling criterion, the hardware behind the current points and the unit counts.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: 15 wire pairs instead of 50 | established |
| B-05: higher TES signal amplification | established in part |
| C-02: 10 % shorter settling | established |
| C-03: more bandwidth through faster SQUIDs | established in part |
| D-05: order of magnitude less crosstalk | established in part |
| E-04: first operation of differential SSAs | established in part |
| F-01: as good as or better than the current system | established in part |
| F-02: mitigates readout systematics | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Systematics emerging above map noise | 2 | Cannot Evaluate | Minor | Medium |
| A-02 | Systematics handled in analysis | 2 | Cannot Evaluate | Minor | Medium |
| A-03 | Joint limit on r | 1 | Supported | none | High |
| A-04 | World-leading constraint | 2 | Partially Supported | Minor | Medium |
| A-05 | BICEP3 map depth | 2 | Supported | none | Medium |
| A-06 | TES and TDM proven | 1 | Supported | none | High |
| B-01 | mux21 design features | 1 | Supported | none | Medium |
| B-02 | Differential paths reject RF | 1 | Supported | none | Medium |
| B-03 | Fewer row-address pairs | 1 | Supported | none | High |
| B-04 | Lower heat load and cost | 2 | Partially Supported | Minor | Medium |
| B-05 | Higher signal amplification | 2 | Partially Supported | Major | Medium |
| B-06 | What sets row dwell | 2 | Partially Supported | Minor | Medium |
| B-07 | Aliased-noise scaling | 1 | Supported | none | High |
| B-08 | Time constant of the transient | 1 | Contradicted | Minor | Medium |
| C-01 | Representative settling transient | 1 | Partially Supported | Minor | High |
| C-02 | 10 % shorter settling | 2 | Supported | none | Medium |
| C-03 | Faster SQUIDs, more bandwidth | 2 | Partially Supported | Major | Medium |
| C-04 | Expected further gain | 2 | Unsupported | Minor | Medium |
| D-01 | Crosstalk measurement design | 1 | Supported | none | Medium |
| D-02 | Crosstalk at long row times | 1 | Supported | none | High |
| D-03 | Crosstalk at 1.24 µs | 2 | Supported | none | High |
| D-04 | Minimal row dwell | 2 | Partially Supported | Minor | Medium |
| D-05 | Order of magnitude less crosstalk | 2 | Partially Supported | Major | Medium |
| E-01 | 3x2 has the deepest modulation | 1 | Supported | none | High |
| E-02 | Gain–bandwidth trade-off | 2 | Unsupported | Minor | High |
| E-03 | Gain lowers referred noise | 2 | Partially Supported | Minor | Medium |
| E-04 | First differential SSA operation | 2 | Partially Supported | Major | Medium |
| F-01 | As good as or better than current TDM | 2 | Partially Supported | Major | High |
| F-02 | Mitigates readout systematics | 2 | Partially Supported | Major | Medium |
| F-03 | Planned warm electronics | 2 | Cannot Evaluate | Minor | Medium |
| F-04 | Future architecture | 2 | Cannot Evaluate | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | BICEP/Keck XV (BICEP3 instrument) | full_text | confirmed |
| C-002 | Doriese et al. 2016 | full_text | confirmed |
| C-003 | Durkin et al. 2025 | abstract | confirmed |
| C-004 | Durkin et al. 2023 | abstract | confirmed |
| C-005 | Dawson et al. 2019 | abstract | confirmed |
| C-006 | Tristram et al., arXiv:2112.07961 | full_text | confirmed |
| C-007 | BICEP/Keck XIII | abstract | confirmed |
| C-008 | Hui et al. 2018 | full_text | confirmed |
| C-009 | Thornton et al. 2016 | full_text | confirmed |
| C-010 | Gualtieri et al. 2018 | full_text | confirmed |
| C-011 | Essinger-Hileman et al. 2014 | full_text | confirmed |
| C-012 | Durkin et al. 2024 | abstract | confirmed |
| C-013 | Linde 1982 (paper's ref. 1) | metadata | unverified |
| C-014 | Planck 2018 X (paper's ref. 2) | metadata | unverified |
| C-015 | Battistelli et al. 2008 (paper's ref. 12) | metadata | unverified |

## Appendix C: Limits of this review

- Citation verification is partial: the paper's refs. 1, 2 and 12 were checked as records only and not opened; no finding or verdict rests on them.
- Refs. 9, 10, 11 and Durkin 2024 were read as abstracts only; OpenAlex listed no open copy for 9–11, and the Springer copy of the 2024 paper returned a web page instead of the PDF.
- Refs. 4–8 were read as arXiv preprints.
- Doriese et al. was read through a page-fetching agent that returned short quotations.
- Figure values were read from rendered or embedded images; the paper provides no data.
- No supplementary material exists, and no noise data are available to judge noise performance.
