# Review of "Separating Measurement Artifacts from Endurance Degradation in HfOx-Based FeFETs"

| | |
|---|---|
| Paper | arXiv:2612.01721v1 |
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

The paper measures how the extracted endurance of 28 nm Si:HfO2 FeFETs depends on readout scheme, inter-pulse delay, pulse amplitude and edge time. The central observation holds: these choices change the cycle count at half memory window by factors from 10 to about 10^6 (E-01, C-01, E-06). The step from "depends on the protocol" to "this value is an artifact" is weaker. No condition is shown where the two read schemes agree, no device closed under one read is shown to recover under the other, and switched charge during cycling is never measured. Some sentences conflict with the paper's own plots: lower erase amplitude shortens rather than extends endurance in Fig. 9, and Fig. 7a is not the data its caption names.

**In plain language.** A memory transistor's measured lifetime depends a great deal on how it is tested, and the paper shows that clearly. It argues that some very long lifetimes are illusions, because the test pulses used for reading revive the device. That is a sensible explanation, but it has not been tested directly. Readers should treat the recommended checks as useful warnings rather than a proven way to find the true lifetime.

## 2. What the paper establishes

- Under bipolar cycling, both threshold voltages drift upward and the subthreshold slope degrades (A-01, A-02).
- The unipolar-cycling read-order study is well designed: the trapped-charge shift shows up in whichever state is read first without an opposite-polarity pulse (B-01 to B-05).
- Unipolar read closes the window far earlier than bipolar read under the bipolar-cycling conditions tried (C-01).
- A current-based window depends on the sampling VGS (D-01).
- Endurance depends strongly on delay, amplitude and edge time (E-01, E-06, E-09), and full transfer curves show more than one number does (F-03).

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Attribution to artifact is inferred, not tested (C-02, C-03, C-04, C-06, E-04, E-05, F-02, F-04)

The paper states that both schemes agree under optimized parameters, but shows no such case (Figs. 5, S3 disagree; Fig. S4 compares only two bipolar orders). Unipolar and bipolar reads are separate runs, so recovery of a closed window is assumed. Switched charge and detrapping times are not measured. The unipolar-read runs stop near 10^5 cycles, so SS comparisons with bipolar runs at 10^8-10^9 are not at matched cycles. The signature offered for artifacts (LVT up, HVT down) also appears, much more slowly, under unipolar cycling with no reversal during cycling (Fig. 4c); only the word "rapid" separates the two, with no rate given. Prior work on the same technology node reports delay-dependent loss and restoration of switching [C-001, abstract], so the explanation is plausible. **Resolution:** interleave both reads on one device, measure switched charge per pulse, and show one condition where the schemes agree.

#### I-2: The delay result rests on one reused device, and its extra evidence is not independent (E-02, E-03)

From the plot coordinates, half window comes at about 7x10^4 cycles (10 ms) and 2x10^8 (1 us): about 3.5 orders for four in delay, on one TW device with run order unstated. The "linear in readout number" argument adds nothing, because readout number is proportional to log(cycles) (about 9 per decade). **Resolution:** fresh devices per delay, and runs with different readout counts to the same cycle count.

#### I-3: Fig. 9 does not show low amplitude extending endurance (E-07)

At -3.5 V the half window is reached near 3x10^3 cycles; at -4 V near 3x10^4. The text introduces this figure as evaluating artificial extension by insufficient amplitude. Fig. 5 (-3.5 V) lasts to about 1-3x10^8, so the two figures differ by four to five orders at nominally the same voltages, on different device sizes, with tD unstated for Fig. 9. **Resolution:** an amplitude sweep at fixed tD and size.

#### I-4: The bulk versus triple-well difference is not explained by any measurement (F-01)

One run per structure at one condition; no detrapping transient, delay sweep on bulk or unipolar read, and no statement of the TW body connection, which prior work studies as a factor in switching [C-001, abstract]. **Resolution:** those measurements on both structures.

## 4. Minor and cosmetic points

- The bipolar read does not visibly restore the window in several data sets: HVT falls steadily in Figs. 5a, 9a (-3.5 V) and S3a, although Sec. 2.2 says the read pulses "still fully switch it". Sec. S6 itself says "partially restoring switching", which is the wording the data allow (C-05).
- The edge-time explanation in Sec. S6 is not shown (E-10). The bipolar trace of Fig. S3a is the same data as the 500 ns trace of Fig. S5a. Sec. S6 presents that condition as switching more effectively than 50 ns, while Fig. S3 pairs it with a unipolar read that closes by about 10^3 cycles, and LVT barely differs between the two edge times. State the Fig. S3 conditions and measure the switching. The measured endurance difference itself stands (E-09).

![Fig. S3a: unipolar and bipolar read](figures/fig_s3a.png)

*The red (LVT) and blue (HVT) bipolar-read points. From Fig. S3a of Zilberman et al., arXiv:2612.01721v1, CC BY 4.0; cropped.*

![Fig. S5a: 500 ns and 50 ns edges](figures/fig_s5a.png)

*The orange and magenta "500 ns" points repeat the red and blue points above. From Fig. S5a of Zilberman et al., arXiv:2612.01721v1, CC BY 4.0; cropped.*

- Fig. 7 caption names the Fig. 3 data; the points are the Fig. 10 bulk data, continued to 3x10^4 cycles (D-02).
- Fig. 5 caption says "same cycling range"; unipolar data stop near 4x10^5 (C-07).
- Fig. 8 (1 us), Fig. 10 (TW) and Fig. S5 (50 ns) are one data set, not stated.
- Fig. 4 draws the VT level near 2x10^-7 A, methods say 10^-7 A. Fig. 3a exceeds the stated sweep limit. Plateaus near 1.96-2.0 V in Figs. 7a and S4 look like the sweep end.
- SS-based exclusion of degradation is not tested by recovery (A-03).
- "No significant difference" between read orders hides VT differences up to about 0.5 V (C-08); the non-optimized PN/NP data are not shown (C-09).
- "Closes within ~10^4 cycles via symmetric HVT and LVT convergence" at -3.5 V: closure is near 10^6 and not symmetric (E-08).
- No replicate data despite "at least three devices" (A-04).
- Refs. [29] and [43] carry one DOI. "Figure 3Figure 3" and "Figure 8Figure 8" are duplicated field text.

## 6. References

[18] supports the mechanism in part, [22] supports the use made of it, [19] and [28] support in part (all from abstracts). For [20], [23] and [26] the abstracts do not settle the point and the full texts were not reached. [21] was confirmed as a record only.

## 7. Methods

Sound: full transfer curves are shown throughout, and the unipolar read-order comparison is a good control. Gaps: no same-device or switched-charge test, reused data sets not declared, no replicate spread or run order, VT sweep limits, qualitative SS, and unstated conditions for Figs. 3, 7, 9 (tD) and S3.

## 8. What would settle the open questions

1. Unipolar and bipolar reads interleaved on one device, with switched-charge measurement (smallest set, together with item 2).
2. One condition where the two schemes agree.
3. Delay and amplitude sweeps on fresh, replicated devices with stated order.
4. Recovery transients and body-connection statement for bulk and TW.
5. A conditions table, endurance values with spread, and corrected captions.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: Bipolar readout inflates endurance | established in part |
| C-06: Unipolar closure is not degradation | established in part |
| E-01: Endurance depends on conditions | established |
| E-02: Four orders in delay, four in endurance | established in part |
| E-05: Accelerate or extend | established in part |
| E-06: Amplitude matters | established |
| F-03: Full curves improve assessment | established |
| F-04: Framework and benchmarks | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Both states rise under bipolar cycling | 1 | Supported | none | Medium |
| A-02 | SS degrades with cycling | 1 | Supported | none | Medium |
| A-03 | SS as discriminator | 2 | Partially Supported | Minor | Medium |
| A-04 | Reproducibility on three devices | 1 | Cannot Evaluate | Minor | High |
| B-01 | UW-UR: states converge | 1 | Supported | none | High |
| B-02 | State order reverses | 1 | Supported | none | High |
| B-03 | Opposite-polarity read pulse hides unipolar shifts | 2 | Supported | none | Medium |
| B-04 | SS values under positive-pulse cycling | 1 | Supported | none | Medium |
| B-05 | First-read state carries the charge | 1 | Supported | none | Medium |
| C-01 | Unipolar readout closes early | 1 | Supported | none | High |
| C-02 | Bipolar readout inflates endurance | 2 | Partially Supported | Major | Medium |
| C-03 | Cause: incomplete relaxation | 2 | Partially Supported | Major | Medium |
| C-04 | Schemes agree when optimized | 2 | Unsupported | Major | High |
| C-05 | Read pulses restore full switching | 2 | Partially Supported | Minor | Medium |
| C-06 | Unipolar closure is not degradation | 2 | Partially Supported | Major | Medium |
| C-07 | Matched cycling range for SS | 1 | Contradicted | Minor | High |
| C-08 | Read order has no significant effect | 1 | Partially Supported | Minor | High |
| C-09 | Both orders inflate when non-optimized | 1 | Unsupported | Minor | High |
| D-01 | Current-read endurance depends on VGS | 1 | Supported | none | High |
| D-02 | Fig. 7 data provenance | 1 | Contradicted | Minor | High |
| E-01 | Endurance depends on conditions | 1 | Supported | none | High |
| E-02 | Four orders in delay, four in endurance | 2 | Partially Supported | Major | Medium |
| E-03 | Linear in readout number | 2 | Unsupported | Major | High |
| E-04 | Origin of the apparent improvement | 2 | Partially Supported | Major | Medium |
| E-05 | Accelerate or extend | 2 | Partially Supported | Major | Medium |
| E-06 | Amplitude matters | 1 | Supported | none | Medium |
| E-07 | Low amplitude extends endurance | 2 | Contradicted | Major | Medium |
| E-08 | Closure pattern at -3.5 V | 1 | Partially Supported | Minor | High |
| E-09 | Fast edges last longer | 1 | Supported | none | Medium |
| E-10 | Why slower edges switch better | 2 | Unsupported | Minor | Medium |
| F-01 | TW advantage is an artifact | 2 | Unsupported | Major | Medium |
| F-02 | Unipolar read as artifact diagnostic | 2 | Partially Supported | Major | Medium |
| F-03 | Full curves improve assessment | 1 | Supported | none | Medium |
| F-04 | Framework and benchmarks | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | O. Phadke et al. | abstract | confirmed |
| C-002 | D. Kleimaier et al. | abstract | confirmed |
| C-003 | N. Gong et al. | abstract | unverified |
| C-004 | S. Beyer et al. | abstract | confirmed |
| C-005 | E. Yurchuk et al. | abstract | unverified |
| C-006 | M. M. Dahan et al. | abstract | confirmed |
| C-007 | K.-T. Chen et al. | abstract | unverified |
| C-009 | G. Zilberman et al. | metadata | unverified |

## Appendix C: Limits of this review

No reference was read in full; sources were read as abstracts, after OpenAlex and arXiv searches found no open copy. References [1]-[17], [24], [25], [30]-[42] and [44]-[49] were not record-checked. Raw data were not available. Numbers from figures were taken from the PDF's vector coordinates with axes calibrated by eye (about 0.01 V and 5 % in cycle number) and re-extracted against the tick marks in Phase 7; half-window cycle counts of single noisy runs are good to a factor of about 3; SS re-extraction is good to about 20 %. No person has checked this review.
