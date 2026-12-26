# Methods deep-dive

## Topic 1: Filter design and its model

**What the paper does.** 16-tap Blackman-windowed sinc, 16-bit truncated table (Secs. 3, 4.4).

**What standard practice requires.** Responses that a reader can rebuild (judgement).

**Assessment.** Sound. I rebuilt it: largest path sum 42 221 as stated; flat limits 0.8765 / 0.752 MHz; transitions 0.280 / 0.561 MHz; -75.3 / -39.4 dB at 1.25 MHz; noise bandwidth 1.94 MHz; limit 87.1 dB; model flank values -1.91, -6.02, -14.10, -28.37 dB.

**Claims affected.** A-03 to A-06, C-01.

**What would close it.** Nothing needed.

## Topic 2: Channel response and isolation measurement

**What the paper does.** One CW tone, two chains, coherent estimator (Secs. 6.2, 7.3, 7.4); response swept over 45 tones; leakage at one tone frequency, plus n = 2 to 5 with the tone centred.

**What standard practice requires.** Isolation over tone position, or the worst case (judgement, unverified).

**Assessment.** Response sweep sound; reference chain and periodogram cross-check are good practice. Gap: isolation at two tone positions only (one of them for four channels). In the rebuilt table, the largest leakage into any channel 1.875 MHz or more away, over 1001 tone offsets spanning one spacing (|n| <= 60), is -82.4 dB; 29% of offsets exceed -94 dB; the median worst channel is -96 dB.

**Claims affected.** D-01.

**What would close it.** Tone-offset sweep of the leakage.

## Topic 3: Operating states exercised on hardware

**What the paper does.** Pulse every microsecond; one of every two frames exported (Secs. 4.3, 4.4).

**What standard practice requires.** Each hardware state tested on the device (judgement, unverified).

**Assessment.** The second overlap state never reaches the output of the integrated system (Sec. 4.4); the alternation rests on RTL simulation (Secs. 6.4, 7.1). A limit on what the board data test, noted under A-08.

**Claims affected.** A-08.

**What would close it.** A 2 MS/s capture on an odd channel.

## Topic 4: Decimation to 1 MS/s

**What the paper does.** Drops alternate frames of a channel 2 MHz wide (Sec. 4.4).

**What standard practice requires.** Filtering before decimation [C-009] [C-004].

**Assessment.** Gap: noise and neighbouring signals alias into the series.

**Claims affected.** B-02.

**What would close it.** A second-stage filter or a two-tone test.

## Topic 5: Noise, SNR and calibration

**What the paper does.** sigma with source off; level through simulated counts-per-dBFS; Type A uncertainties (Secs. 6.2, 6.3).

**What standard practice requires.** Separate converter and arithmetic terms; SNR also with signal present; systematic terms stated.

**Assessment.** Definitions are stated openly. Gaps: no noise budget for truncation (32% of measured variance exceeds the data-sheet converter term); no independent level calibration; simulated sigma from 11 frames.

**Claims affected.** D-04, D-05.

**What would close it.** Bit-true noise budget; source-on noise; a power-calibrated level.

## Topic 6: Pulse emulation

**What the paper does.** Phase shifter stepped along a 15 us exponential; law measured on the set-up; bootstrap (Sec. 7.6).

**What standard practice requires.** Stated reference computation and fit window.

**Assessment.** Good: measured code-to-phase law used. Gap: expected values not reproducible; all three decay times low by 0.5-0.7%, beyond the quoted uncertainties.

**Claims affected.** E-01, E-02.

**What would close it.** Fit window, profiles, systematic term.

## Topic 7: Data and code availability

**What the paper does.** Available on request (p.16).

**What standard practice requires.** A repository or a reason.

**Assessment.** Gap with a stated reason (ongoing development). Packet sample word length is not stated (8214 bytes hold 16-bit, not 18-bit, components for 2048 samples of two components).

**Claims affected.** none.

**What would close it.** Deposit of captures and scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code obtainable | departs | Topic 7 |
| P-2 | Numbers agree and recompute | complies, except scaled decay times | E-02; Topic 1 |
| P-3 | Controls and nulls | complies, except noise budget | D-03, D-05 |
| P-4 | Conclusions match results | departs | D-01, D-05 (A-02 noted) |
| P-5 | Processing steps described | not enough detail (fit window) | E-02 |
| P-6 | Independent units stated | complies; one tone for leakage, one board | D-01, C-01 |
| P-7 | Systematic uncertainty, calibration | departs | E-01, Topic 5 |
| P-8 | Leakage over tone position | departs | D-01 |
| P-9 | Aliasing after decimation | departs | B-02 |
| P-10 | All hardware states tested | departs | A-08 |
| P-11 | Images separated from leakage | complies | D-03 |
| P-12 | SNR with signal present | departs | D-04 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
