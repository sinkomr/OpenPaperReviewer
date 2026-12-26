# Review of "picoMUX: microcontroller based time-domain multiplexing readout for kilopixel TES arrays"

| | |
|---|---|
| Paper | arXiv:2607.13004v1 |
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

The paper presents picoMUX, a warm readout for time-division multiplexed (TDM) transition-edge sensor arrays that uses RP2350 microcontrollers in place of an FPGA. The architecture is clearly described, the task timings fit under 1 us, and the lower power than the established system is consistent with an independent figure. The demonstration is narrower than the headline wording: the data are one SQ1 sweep and single-row, open-loop noise at 4 K. No data from more than one row are shown, no cost figure is given, and two specific statements (a 10 Hz noise knee and savings of hundreds of watts from the digital change alone) disagree with the paper's own figure and numbers.

**In plain language.** The authors built electronics that read many very sensitive detectors one after another using cheap, low-power microcontrollers. The design is sensible and early bench tests work. The tests have not yet shown it reading many detectors in turn at full speed, and some numbers in the text need correcting.

## 2. What the paper establishes

- A column-module architecture in which programmable I/O and DMA handle timed input and output and CPU cores run the servo and filter (B-01, B-02, B-04).
- Reported task times consistent with a digital row-time bound near 600 ns (C-02, A-03), below the dwell used by published bolometer TDM systems (C-03).
- Total power of about 1 W per column, about a factor of two or more below the MCE (C-07), with 50 mW in the microcontroller (C-04, as reported).
- The module can bias, sweep and lock on a SQUID chain (Fig. 4 left), and the SSA-plus-electronics continuum is a few nV/rtHz above 100 Hz (Fig. 4 right). Showing both the SSA-biased and SQ1-biased spectra is a useful separation, and the 4 K and interference limits are stated.
- The background statements on FPGA-based readout and aliasing (A-01, A-04, D-10).

## 3. Main problems

No finding is Critical.

### 3.2 Major

#### I-1: Multiplexed operation at the target speed is not shown (C-01, D-02, D-09, E-03)

No figure or number comes from two or more rows, although the text says the tuning sweep multiplexed all rows. Fig. 4 left is one SQ1; Fig. 4 right is a single row, open loop; Fig. 3 is a timing diagram with task durations and no row dwell at which the system was run. The statement that the tuning plot demonstrates multiplexing with concurrent flux-locked loops is not visible in the plot (D-02). "No evidence of excess noise" therefore comes from a test that does not exercise row switching, where the new digital timing acts (D-09). What is established is a working column module with a digital time budget under 1 us; kilopixel operation is projected (E-03). Resolve with multi-row closed-loop data at a stated dwell, with crosstalk and noise.

#### I-2: The noise results are not tied to stated expectations, and the knee disagrees with the plot (D-03, D-04, D-08)

No expected value is given for the SSA or SQ1 at 4 K. The one checkable number, a 1/f knee "at around 10 Hz", does not match Fig. 4: the SSA trace reads about 9 nV/rtHz at 10 Hz against about 3 nV/rtHz above 300 Hz, so the 1/f power there is about eight times the white power and the knee is near 40-80 Hz (above 30 Hz even if the white level is taken at 100 Hz). Resolve with a fit to the spectrum and a numerical noise budget.

#### I-3: Cost and complexity reductions are asserted, not quantified (E-01, E-02)

No price, parts list or complexity measure is given. The power part of the conclusion stands; a lower processor-part cost is plausible from general knowledge (not verified here).

## 4. Minor and cosmetic points

- Digital savings of "hundreds of watts" do not follow: with identical analog parts the saving is (500 - 50) mW x 192 = 86 W for the paper's own full-scale example. The system totals (under 200 W against about 500 W) still differ by hundreds of watts (C-06).
- "Tens of rows" holds for the floor above about 100 Hz (about 20 rows or more); at 10 Hz the SQ1-biased noise allows about 3 and at 1 Hz it exceeds the 50 nV/rtHz reference with one row. Sample rate and filtering are not stated (D-07).
- Ref. [6] used 33 rows at 15-25 kHz revisit; it does not give the factor of about 80 (A-02).
- Differential operation is claimed as fully exploited but not described (B-03).
- No measured data rate for the camera-style interface (B-05); ref. [7] and ref. [8] could not be read (B-06, C-05).
- "Under 200 W" for 192 columns leaves a 4 % margin on "roughly 1 W" with no budget (C-08).
- Tuning "under a minute" has no array size (D-01).
- The NIST elevated-temperature comparison has no reference (D-06).
- The origin of the SQ1-biased excess is not tested (D-05).
- "Uniquely well suited" is not shown (D-11).
- "Validated" should be limited to single-row functions (E-04).
- Fig. 4 caption: "discusion".

## 6. References

Refs. [1], [2], [3], [9], [10] and [11] support their uses ([3], [10] and [11] read as abstracts only). Ref. [6] supports its sentence only in part. Refs. [5], [7] and [8] could not be opened from this session.

## 7. Methods

The separation of timed I/O from arithmetic is a sound design, and the two bias states in the noise figure are informative. Gaps: no multi-row test, no noise expectation or processing settings, no measurement method for timing and power, no parts cost, no data or firmware availability statement.

## 8. What would settle the open questions

1. Multiplex tens of rows, closed loop, at a stated dwell below 1 us: waveforms, crosstalk against dwell, noise (I-1).
2. State SSA and SQ1 expected noise, fit the knee, refer spectra to TES current (I-2, I-3).
3. Give a measured per-card power budget and a parts cost (I-3).
4. Same cold hardware read with the MCE as a control (I-1).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: microcontrollers replace the FPGA | established |
| C-01: sub-us row dwell achieved | established in part |
| C-07: about 1 W per column, factor of 2 saving | established |
| D-08: noise consistent with expectations | established in part |
| D-09: no evidence of excess noise | established in part |
| E-01: cost and power savings | established in part |
| E-02: significant reduction in complexity | established in part |
| E-03: enables simpler low-power low-cost kilopixel readout | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Existing TDM warm readout systems tackle the timing complexi… | 1 | Supported | none | High |
| A-02 | Typical bolometric applications require the revisit rate to … | 1 | Partially Supported | Minor | High |
| A-03 | Even at switching frequencies above 1 MHz, the corresponding… | 1 | Supported | none | Medium |
| A-04 | there are few viable low-power TDM systems available for str… | 1 | Supported | none | Medium |
| B-01 | We present picoMUX, a new TDM readout electronics architectu… | 2 | Supported | none | High |
| B-02 | These 1-16 multiplexers can be used to either drive a modern… | 1 | Supported | none | Medium |
| B-03 | Designed around the current generation NIST multiplexer, it … | 2 | Unsupported | Minor | Medium |
| B-04 | In fact, all timing critical tasks are performed using PIO a… | 1 | Supported | none | Medium |
| B-05 | To support this mode, picoMUX uses an additional PIO block t… | 1 | Unsupported | Minor | Medium |
| B-06 | A row-select multiplexer, while not used by the MCEs, has be… | 1 | Cannot Evaluate | Minor | Low |
| C-01 | The system achieves the desired timing metrics (sub µs row d… | 2 | Partially Supported | Major | Medium |
| C-02 | The feedback computation run on the processor core is the li… | 2 | Supported | none | Medium |
| C-03 | since the obtained switching time is well within the bounds … | 1 | Supported | none | Medium |
| C-04 | The main processor of the column module, the RP2350, consume… | 2 | Supported | none | Medium |
| C-05 | the digital section of the MCE system requires roughly ≈500 … | 2 | Cannot Evaluate | Minor | Low |
| C-06 | While keeping all analog components identical, switching fro… | 2 | Contradicted | Minor | High |
| C-07 | The picoMUX system consumes roughly 1 W per readout column, … | 2 | Supported | none | Medium |
| C-08 | A full scale deployment such as Taurus, composed of 192 colu… | 2 | Partially Supported | Minor | Medium |
| D-01 | A set of automated scripts has been developed for picoMUX to… | 2 | Unsupported | Minor | High |
| D-02 | The presented SQ1 tuning plot therefore not only demonstrate… | 2 | Partially Supported | Major | High |
| D-03 | The baseline SSA power spectrum shows performance roughly in… | 2 | Unsupported | Major | High |
| D-04 | The 1/f knee at around 10 Hz is in line with the expectation… | 2 | Contradicted | Major | High |
| D-05 | The clean SSA-biased power spectrum suggests that the additi… | 2 | Partially Supported | Minor | Medium |
| D-06 | similar tests at elevated temperature performed at NIST show… | 2 | Unsupported | Minor | High |
| D-07 | the noise measurements show that the √Nrow noise penalty wou… | 2 | Partially Supported | Minor | Medium |
| D-08 | Preliminary noise measurements are consistent with expectati… | 2 | Partially Supported | Major | High |
| D-09 | show no evidence that the novel architecture introduces exce… | 2 | Partially Supported | Major | Medium |
| D-10 | since multiplexing increases the noise floor by aliasing, th… | 1 | Supported | none | Medium |
| D-11 | picoMUX’s architecture is uniquely well suited to attempt ne… | 2 | Unsupported | Minor | Medium |
| E-01 | For TDM, switching to an FPGA-free architecture results in c… | 2 | Partially Supported | Major | Medium |
| E-02 | as well as a significant reduction in complexity. | 2 | Partially Supported | Major | Medium |
| E-03 | picoMUX demonstrates how recent advances in microcontrollers… | 2 | Partially Supported | Major | High |
| E-04 | The heart of the picoMUX system, the column module and front… | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Abitbol et al. (CMB-S4 Collaboration), CMB-S4 Technology Book, First Edition (2017) | full_text | corrected |
| C-002 | BICEP2 Collaboration, BICEP2 II: experiment and three-year data set, A | full_text | confirmed |
| C-003 | Henderson et al., Readout of two-kilopixel transition-edge sensor arra | full_text | confirmed |
| C-004 | May et al., Instrument overview of Taurus: a balloon-borne CMB and dus | full_text | confirmed |
| C-005 | Cantrall et al., Advanced time-division multiplexed readout chain for  | full_text | confirmed |
| C-006 | Sakai et al., 1/f Noise Reduction With Noise Modulation in Time-Divisi | abstract | confirmed |
| C-007 | Durkin et al., Symmetric Time-Division-Multiplexed SQUID Readout With  | abstract | confirmed |
| C-008 | Reintsema et al., High-Throughput, DC-Parametric Evaluation of Flux-Ac | abstract | confirmed |
| C-009 | Battistelli et al., Functional Description of Read-out Electronics for | metadata | unverified |
| C-010 | Sakai et al., Developments of Laboratory-Based Transition-Edge Sensor  | metadata | unverified |
| C-011 | MCE Lab, MCE Wiki Power Calculator (web page) | none | unverified |
| C-012 | Barron et al., Conceptual Design of the Modular Detector and Readout System for CMB-S4 (2022) | abstract | confirmed |

## Appendix C: Limits of this review

- The MCE wiki calculator (ref. [8]) and refs. [5] and [7] could not be reached (network policy or paywall); refs. [3], [4], [10], [11] were read as abstracts only.
- Refs. [1], [2], [6], [9] were read as arXiv versions.
- Fig. 4 values were read from a rendered figure, about +/-10 %. No raw data or firmware were available.
- Cantrall et al. (C-005) postdates the paper and is used only as a benchmark.
