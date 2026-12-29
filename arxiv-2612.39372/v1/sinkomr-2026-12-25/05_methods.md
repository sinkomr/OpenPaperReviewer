# Phase 5: Methods deep-dive

## Topic 1: Operating-margin measurement

**What the paper does.** Symmetric AC clock, 4.2 K, 100 kHz, patterned input, seven taps (Sec. IV.A–B, Figs. 5, 6); input bias 500 µA, converter bias set per tap.

**What standard practice requires.** Margins against register length with stated conditions, as in earlier work on these registers [C-001].

**Assessment.** Sound for one chip. Gap: amplitude step, test pattern length, uncertainty and the second chip's data are not given.

**Claims affected.** B-01, B-03, B-07.

**What would close it.** A table of margins per tap for both chips, with the step and pattern.

## Topic 2: Thermal-cycling protocol and pass criterion

**What the paper does.** 180 cycles at about 1 µT, warm to 12 K, cool at 0.1 K/s, amplitude 2–5 mA in 0.25 mA steps, taps 936 and 3276 (Sec. IV.C).

**What standard practice requires.** Stated field, cooling rate and number of cooldowns, and the fraction fully operational [C-002]; sweeps that bracket both thresholds.

**Assessment.** Sound in stating field, rate and number. Gaps: the criterion for "operated correctly" is not given; the lower threshold is not reached; the upper threshold is often not reached; one field value.

**Claims affected.** C-02, C-04, D-03.

**What would close it.** A stated pattern and error criterion, and a sweep from below 1.9 mA to beyond the last passing step.

## Topic 3: Exclusions and statistics

**What the paper does.** Sets aside six cooldowns for the headline bound, and also gives the rate with them counted (pp. 4–5).

**What standard practice requires.** Exclusion on an observed fault, with the rule stated.

**Assessment.** The two exact binomial numbers and the clustering probability recompute. Gap: the exclusion was made after the fact and the fault is not observed.

**Claims affected.** C-06, C-07, D-04.

**What would close it.** Logs of temperature, field and wiring for the dead cycles.

## Topic 4: Controls for moats and openings

**What the paper does.** One layout with both features, one field.

**What standard practice requires.** A field dependence or a variant layout, or cell-resolved thresholds, to locate trapped flux [C-002] [C-005].

**Assessment.** Gap. Function at one field shows tolerance, not where flux went.

**Claims affected.** D-01, D-02, D-05.

**What would close it.** Failure probability against field for layouts with and without moats and openings.

## Topic 5: Geometry and consistency of reporting

**What the paper does.** Table I, Fig. 3 and Sec. II.C describe the layout.

**What standard practice requires.** One set of dimensions throughout.

**Assessment.** Density and counts are consistent. Gap: moat row pitch (16 µm in text, 8 µm in Table I and Fig. 3), cells per moat (four or six) and moat area fraction.

**Claims affected.** A-08, A-09.

**What would close it.** Drawn dimensions of moat, bridge and pitch.

## Topic 6: Availability

**What the paper does.** No data or code statement. Figs. 7 and 8 are complete enough to recover the per-cooldown pass/fail record.

**What standard practice requires.** A statement of where data are.

**Assessment.** Gap, without effect on a verdict.

**Claims affected.** none.

**What would close it.** Deposit the margin and cycling records.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Stated uncertainties | departs | Topic 1; claim C-01 |
| P-3 | Instruments and calibration described | not enough detail to tell | Topic 2 |
| P-4 | Control for moats and openings | departs | Topic 4; D-01 |
| P-5 | Alternatives tested | departs | D-02, D-04 |
| P-6 | Pass/fail processing described | departs | Topic 2 |
| P-7 | Conclusions matched to evidence | departs | D-03, D-05 |
| P-8 | Internal agreement | departs | Topic 5; A-04, C-04 |
| P-9 | Derived numbers recompute | departs | A-09; others recompute |
| P-10 | Figures match text | departs | A-08, C-04 |
| P-11 | Chips and replication stated | complies | B-01 (two tested, one shown) |
| P-12 | Exclusion rules | departs | Topic 3 |
| P-13 | Margins per length with conditions | complies | Topic 1 (one chip) |
| P-14 | Cycling conditions stated | complies | Topic 2; C-02 |
| P-15 | Moat trapping told apart from other trapping | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
