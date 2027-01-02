# Group D

### D-01: Held-out-batch accuracy

**Claim (verbatim).** "Using each recording’s initial-air reference, a frozen linear decoder achieved 94.2% balanced accuracy across held-out fabrication batches" (abstract)

**Internal evidence.** Fig. 4c–e and fig. S21: 16 devices, 8 pairs, 3 batches, 20,064 windows. Pooled confusion matrix gives (96.3 + 91.7)/2 = 94.0 %, consistent with the hierarchical 94.17 %. Model frozen; the current cutoff was changed after freezing, with 94.23 % under the old value (Table S5). Refits without unverified training windows change it by 0.001 points (Table S6).

**Literature.** None needed.

**Alternatives.** Schedule information: every run uses one timetable, so labels are predictable from time; time is not an input and recovery air is classified mostly correctly (fig. S21f), which a slow drift would not produce. Labels are gas commands. The paper states both limits.

**Standard practice.** P-8: frozen models and a held-out set are a strength. P-16: batch-level uncertainty rests on three batches; per-device spread is large (T87 recall 23–51 %, fig. S21e). How the 16 devices were chosen is not given in the text.

**Strongest reading.** 94.2 % for Air versus H2 (5,000–20,000 ppm) in these 16 devices under the shared schedule, with a per-run air reference.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c–e; fig. S21; Table S5
- **Summary:** Frozen test on held-out batches; scope is the shared schedule.

### D-02: Comparison with the conductance baseline

**Claim (verbatim).** "versus 78.5% using conductance level and its history" (abstract)

**Internal evidence.** Fig. 4c gives 78.5 % for eleven conductance columns (Methods S5.4) in the same frozen linear framework; Table S5 gives 80.6 % at the old cutoff. The number is what was measured for that feature set.

**Literature.** Fluctuation statistics have long been proposed as a sensing signal [C-001].

**Alternatives.** Part of the gap may come from encoding. (a) Activity features are thresholds in units of each run's initial-air increment noise; the conductance features follow the initial-air conductance level (Methods S5.4). (b) The classifier is linear, the listed change is "relative mean change" with no absolute value, and the net response can take both signs (Fig. 3a, device T15; signs for the decoder cohorts are not shown). Alarm models M0 and M1 used |r|; this decoder's list does not.

**Authors' best replies.** The baseline is broad (mean, change, slope, spread, drift, 60-s history). Continuous increments, for which Methods S5.4 states no noise normalization, already reach 88.0 %, so noise referencing cannot explain the whole gap. In the alarm task, M0, which includes |r|, detects under 30 % of exposures (fig. S24b). These support that increments help; the last is a different task, and none tests a matched conductance baseline for this decoder.

**Standard practice.** P-22: no baseline with noise-referenced, sign-independent level features, and no nonlinear baseline.

**Strongest reading.** Increment-based decoders beat this linear decoder on eleven conductance features (multithreshold by 15.7 points, interval 12.0–20.0). How far they would beat a matched conductance baseline is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods S5.3–S5.4; Fig. 3a
- **Would settle it:** Refit the baseline on development data with conductance changes divided by each run's initial-air conductance fluctuation, with their absolute values (and one nonlinear classifier), then score Stage and Final, labelled post hoc.
- **Summary:** The baseline is one linear encoding, not matched in normalization or sign handling.

### D-03: Where the gain comes from

**Check.** Arithmetic from Fig. 4c: 92.35 − 78.46 = 13.9 of 15.71 points with one threshold; 94.17 − 92.35 = 1.8. Continuous increments give 88.01. The statement is relative to the baseline tested, whose limits are under D-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Arithmetic holds relative to the tested baseline.

### D-04: Batch and device wins

**Check.** Fig. 4d,e: multithreshold above the baseline in all three Final batches and most devices; single threshold slightly higher in B2026_08, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the figure.

### D-05: Two readout chains

**Check.** fig. S18d: 91.87 and 98.56 % identical decisions. Increment correlation is only 0.29–0.34 and event matching (F1 about 0.87) is barely above time-shifted controls (about 0.75–0.85), so agreement is at the level of window statistics; the claim says so.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Window-level agreement shown; event-level agreement is weak.

### D-06: Every device higher in H2

**Check.** Fig. 4b (left) shows batch means, and its right panel shows the N8/N4 fraction, not rates per device. Per-device rates are not in the supplied material. T79 has 1–4 % H2 recall (fig. S20e), so its rise, if present, was too small for the decoder.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; fig. S20e
- **Would settle it:** A table of N4, N6 and N8 rates in initial air and H2 hold for the 26 devices.
- **Summary:** Per-device rates are not shown.

### D-07: Early detection

**Check.** fig. S24b and Fig. 4g: 121, 122 and 9 of 144 give 84.03, 84.72 and 6.25 %. Pre-existing alarms and misses count as failures. Retrospective, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputes; retrospective design stated.

### D-08: Alarm limits

**Check.** fig. S24c,d: M2 and M4 are under both limits in Stage and Final; M2 in Stage is near the alarm-rate limit (about 5.2 of 6).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown for all six models.

### D-09: Recovery behaviour

**Check.** Final late recovery 4.12 vs 22.19 alarms per device-hour (fig. S24f); worded as a suggestion. M0 and M1 are lower still but detect far less.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Hedged and shown.

## Group D summary

- Verdicts: 7 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
