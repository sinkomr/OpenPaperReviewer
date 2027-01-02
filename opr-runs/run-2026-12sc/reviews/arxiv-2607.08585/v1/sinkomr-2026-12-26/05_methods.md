# Methods

## Topic 1: Vortex sensing and state assignment

**What the paper does.** Infers vortex states from Fraunhofer shifts and V levels at B* = 2 mT, I* = 4 nA (Figs. 1–5).

**What standard practice requires.** A demonstrated sensor response [C-001] [C-006] and a test that separates vortex events from other two-state noise.

**Assessment.** Sound for the sensing principle and for the reversal of the assignment at 45 mK, which leaves rates continuous. Gap: the slow state is not tied independently to a vortex, and Fig. 4 and Fig. 3 give different voltages at 2 mT.

**Claims affected.** A-01, C-03, C-04, C-05.

**What would close it.** Field-history or cooldown tests of the slow state; V(B) from the same run as the traces.

## Topic 2: Waiting-time analysis and bandwidth

**What the paper does.** Filters (661 Hz notch, 200 Hz low-pass), digitises, histograms with manual adjustments, fits bi-exponentials, corrects for Γdet (App. C).

**What standard practice requires.** A correction matched to the fitted statistic and a detector rate consistent with the filter chain [C-004].

**Assessment.** The steps are listed in useful detail and the clusters are well separated. Gaps: event counts, manual adjustments, correction formula against tail fits, 200 Hz filter against the quoted 1.1 kHz.

**Claims affected.** C-07, C-08, C-09.

**What would close it.** Event counts per temperature; rates from maximum likelihood with the detection model; a filter-cutoff variation.

## Topic 3: Activation and tunneling analysis

**What the paper does.** Arrhenius fits (not plotted) and S = ħ ln(ν0/Γ) (Fig. 6).

**What standard practice requires.** A shown fit with range and uncertainty; for tunneling, thermalization plus a dependence that noise would not mimic (unverified judgement; thermalization check as in [C-002]).

**Assessment.** The exit-rate fits reproduce. Gaps: range, uncertainties, entry rates, ν0 in the plot differs from the caption, no current or field dependence.

**Claims affected.** D-01 to D-06.

**What would close it.** Rates against I* and B*; an ln Γ against 1/T figure.

## Topic 4: Uncertainties and statistics

**What the paper does.** Error bars from least-squares fits, propagated linearly (App. C); none on U, ν0, λL, ξ, R□.

**What standard practice requires.** Counting uncertainty and drift included; derived quantities carry uncertainties.

**Assessment.** Gap: point-to-point scatter exceeds the plotted bars (Fig. 6a).

**Claims affected.** D-02, D-03, D-07, D-09.

**What would close it.** Repeat runs or block-resampled uncertainties.

## Topic 5: Data and code availability

**What the paper does.** Gives a repository DOI.

**What standard practice requires.** A resolving identifier.

**Assessment.** Gap: the DOI did not resolve on 2026-12-26 [C-007].

**Claims affected.** E-03.

**What would close it.** Publish the deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code identifier | departs | E-03; Topic 5 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 2 |
| P-3 | Propagated uncertainties | departs | D-02, D-07; Topic 4 |
| P-4 | Control or predicted change | complies | C-04 |
| P-5 | Alternatives tested | departs | B-03, C-03 |
| P-6 | Robust to processing | not enough detail to tell | Topic 2 |
| P-7 | Conclusions match results | departs | E-01 |
| P-8 | Text, figure, caption agree | departs | C-02, C-05, D-05 |
| P-9 | Derived numbers recompute | departs | A-04, D-06, D-09 |
| P-10 | Counts and scatter | departs | Topic 4 |
| P-11 | More than one line of evidence | complies | A-01 |
| P-12 | Correction fits statistic | departs | C-08 |
| P-13 | Detector rate and filters | departs | C-09 |
| P-14 | Thermalization shown | complies | D-04 (Fig. 2) |
| P-15 | Tunneling tested by I or B | departs | D-04 |
| P-16 | Arrhenius range shown | departs | D-01 |
| P-17 | Sensing principle shown | complies | A-01 |

## Effect on verdicts

No verdict changed.
