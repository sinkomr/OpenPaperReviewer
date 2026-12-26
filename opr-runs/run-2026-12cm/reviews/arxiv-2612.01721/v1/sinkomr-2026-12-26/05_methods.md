# Phase 5: Methods deep-dive

## Topic 1: Read schemes and controls

**What the paper does.** Compares BW-UR with BW-BR, and four UW-BR read orders (Figs. 4, 5, S3).

**What standard practice requires.** A control where the artifact is absent, and a same-device switch between read schemes; delay-dependent loss of switching is documented [C-001].

**Assessment.** Sound for the unipolar-write read-order test (Fig. 4d-o). Gap for bipolar cycling: no agreeing pair, no same-device recovery, no switched charge.

**Claims affected.** C-02, C-03, C-04, C-06, F-02, F-04

**What would close it.** Interleaved reads and switched-charge measurement on one device.

## Topic 2: Data reuse between figures

**What the paper does.** Several figures draw on the same runs without saying so.

**What standard practice requires.** Separate panels labelled as separate measurements show different data, or reuse is stated.

**Assessment.** Gap. Fig. 8 (1 us), Fig. 10 (TW) and Fig. S5 (50 ns) are one data set (Fig. 10 runs on to about 2x10^9). The Fig. S3 bipolar trace is the Fig. S5 500 ns trace (71 points within 0.008 V). Fig. 7a is the Fig. 10 bulk trace, though captioned as Fig. 3. The first two reuses are consistent with stated conditions; together they mean fewer independent runs than the figure count suggests.

**Claims affected.** D-02, E-10

**What would close it.** State reuse; correct the Fig. 7 caption; state Fig. S3 conditions.

## Topic 3: Replication and device history

**What the paper does.** States at least three devices per configuration (p.21). One device serves several conditions in Figs. 8, S4, S5.

**What standard practice requires.** Replicates with spread; fresh devices or stated, randomized order.

**Assessment.** Gap. No replicate, spread or endurance table; order not stated on reused devices cycled to as many as 10^9.

**Claims affected.** A-04, C-08, E-02, E-09

**What would close it.** Per-device endurance values and run order.

## Topic 4: VT extraction and sweep limits

**What the paper does.** VT at 1e-7 A, sweep to 1.5-2 V, compliance 1e-6 A (p.22).

**What standard practice requires.** One criterion throughout, and values within the measured range or flagged.

**Assessment.** Partly sound. Full curves are shown. Fig. 4 draws its VT level near 2e-7 A, not 1e-7. Fig. 3a reaches about 2.25 V, above the stated sweep limit. Figs. 7a and S4 plateau at 1.96-2.0 V for both states, which looks like the sweep end, so closure there means both VT left the window of measurement.

**Claims affected.** A-01, D-01, D-02, C-08

**What would close it.** State the criterion per figure and mark censored points.

## Topic 5: Subthreshold swing

**What the paper does.** SS over 1e-8 to 1e-6 A, used qualitatively (Sec. S3).

**What standard practice requires.** Tabulated SS against cycles at matched ranges.

**Assessment.** Sound as a qualitative indicator, as the paper says. Gap where used to exclude degradation: unequal cycle ranges (C-07).

**Claims affected.** A-02, A-03, B-04, C-06, C-07

**What would close it.** Plot SS against cycles for each scheme.

## Topic 6: Unstated conditions and availability

**What the paper does.** Data on request; no code.

**What standard practice requires.** Conditions for every figure; data deposit.

**Assessment.** Gap. Figs. 3, 7, S3 lack conditions; Fig. 9 lacks tD; TW body connection not stated.

**Claims affected.** E-07, F-01

**What would close it.** A conditions table and deposited traces.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Conditions match across places | departs | Topics 4, 6; D-02 |
| P-3 | Ratios recompute from plots | departs | E-02 (about 3.5 orders), E-08 |
| P-4 | Separate panels, separate data | departs | Topic 2 |
| P-5 | Control with artifact absent | departs | C-04 |
| P-6 | Alternatives tested by measurement | departs | C-02, E-04, F-01 |
| P-7 | Run order on reused devices | departs | Topic 3 |
| P-8 | Independent evidence of partial switching | departs | Topic 1 |
| P-9 | Conclusions match results | departs | E-07, F-04 |
| P-10 | Values beyond instrument limits | departs | Topic 4 |
| P-11 | Uniform VT and endurance definition | departs | Topic 4 |
| P-12 | Replicates and spread | departs | Topic 3; A-04 |
| P-13 | VT uncertainty stated | departs | Topic 3 |
| P-14 | Switching probed directly | departs | C-05, C-06 |
| P-15 | TW body connection stated | not enough detail to tell | F-01 |
| P-16 | Uni- versus bipolar cycling compared | complies | B-01, Fig. 4 |
| P-17 | Detrapping time constants measured | departs | C-03, F-01 |
| P-18 | SS tabulated | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
