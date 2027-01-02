# Phase 3: Group C: Measured probabilities and agreement with the model

### C-01: Mean work and Jarzynski in compression

**Check.** For the 54 main-set compression runs: mean work −6.7% to +7.0%, estimator within 0.044. The statement sits in the duration section. The amplitude-scan runs (Fig. 4b) deviate by −8% to −16% and −0.045 to −0.081, which the paper does not say; see C-09.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV A; C-009
- **Summary:** Holds for the Fig. 3 runs; not for the amplitude scan.

### C-02: Shortest-duration values

**Check.** Data 0.592/0.596 against 0.597 (r=1.97) and 0.503/0.517 against 0.507 (r=3.89).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-009
- **Summary:** Within about 1 point.

### C-03: Majority at small amplitude

**Claim (verbatim).** "For r ≈ 2 the probability stays near 60% over the whole range, so free lunches are the majority outcome" (Sec. IV A, Fig. 3a)

**Analysis.** Recomputed from the works: 0.561–0.611. Still a majority with the per-run ratios.

**Checklist.** P-7.

**Strongest reading.** 0.56–0.61 in all 18 compression runs.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a; C-009
- **Summary:** 0.56–0.61 in all 18 compression runs.

### C-04: Duration trend depends on amplitude

**Check.** Recomputed table of P against duration shows the three trends within scatter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Visible in data and simulations.

### C-05: Beyond the measured range

**Claim (verbatim).** "the curves for r ≈ 4 move further above 1/2 and the linearprotocol curve for r ≈ 12 crosses it" (Sec. IV A, Fig. 3)

**Analysis.** Own simulation: r=3.89 linear 0.530 at 20 τR; r=11.96 linear 0.525 at 20 τR (0.492 at 2 τR).

**Strongest reading.** Independent simulation agrees.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Independent simulation agrees.

### C-06: Expansion minority and Crooks sum

**Claim (verbatim).** "Free lunches are a minority at every amplitude and duration." (Sec. IV A)

**Analysis.** All expansion runs are below 0.33; the largest matched sum PF+PR is 0.887.

**Strongest reading.** Maximum measured 0.33; largest PF+PR 0.89.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4b; C-009
- **Summary:** Maximum measured 0.33; largest PF+PR 0.89.

### C-07: Text on agreement, main sets

**Check.** Own recomputation: compression data minus simulation −1.8 to +0.6 (r=1.97), −2.9 to +1.3 (3.89), −1.6 to +2.0 (11.96) points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3; C-009
- **Summary:** True of the Fig. 3 runs.

### C-08: Jarzynski in expansion

**Check.** Own recomputation: max 0.114 for r≈4; 13 of 18 runs at r≈12 in 0.2–0.3; largest departure 0.57.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-009; C-010
- **Summary:** Recomputed.

### C-09: Overall agreement with simulation

**Claim (verbatim).** "agree with simulations without adjustable parameters over the measured range, except in expansion at large amplitude" (Sec. VI)

**Analysis.** Recomputed with an independent simulation. In the amplitude scan, the compression runs recorded only for the scan exceed the model by 3.4–3.8 points at r=3.2 and 1.9–3.7 points at r=5.4–10.9, with error bars of 0.7–1.2 points; six of these 14 runs exceed 3 points. Their mean work is 8–16% below the model. The scan points that belong to the main sets (r=3.89 and 11.96) agree within 2.1 points, so the excess does not grow with amplitude. With the per-run ratios it shrinks to 0.7–2.2 points. A single work-scale factor per run removes it (rms about 0.4 point): the data look like a work-scale error, whose origin is not established. Ref. [48] (Appendix A) reports that using the final-state instead of the initial-state amplification factor changes compression works by about 20% at Δλ=10λi, so calibration can plausibly reach compression runs. The main sets (Fig. 3) agree within 3 points in compression.

**Defence.** Sec. IV A accepts agreement "within three at the larger amplitudes", but that sentence follows Fig. 3; six scan runs exceed it, their mean work misses the model by more than the 7% quoted, and Secs. IV C and VI name only the expansion deficit.

**Checklist.** P-5, P-6, P-7.

**Strongest reading.** Agreement to within about 4 points in compression, with a larger deficit in expansion at large amplitude.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(b); C-009; C-011
- **Would settle it:** Correct or bound the position calibration for every run, or state that the intermediate-amplitude compression runs also disagree.
- **Summary:** Scan-only compression runs at r≈3–11 sit 2–4 points above simulation, well beyond their error bars; the paper names only the expansion deficit.

### C-10: Calibration as cause

**Claim (verbatim).** "The deviation grows with r, that is, with the laser power at the start of the expansion, as expected from the systematic error of the position calibration at high power caused by radiation pressure" (Sec. IV A)

**Analysis.** The tutorial reports the QPD amplification factor varying about 12% with laser power through radiation pressure, and that the initial-state value is used for the whole protocol. Own test: rescaling each run's works by one factor that matches the model mean reduces the expansion data−simulation rms from about 6 to 0.25 points at r≈12. This is a one-parameter consistency check, not an independent calibration; a stiffness error would look similar. Ref. [48] (arXiv:2209.05606v3, Appendix A), on the compression runs, reports the same radiation-pressure effect and a worst-case change of about 20% in work at Δλ=10λi.

**Checklist.** P-3, P-8.

**Strongest reading.** A per-run work-scale factor removes nearly all the deficit; tutorial reports the mechanism.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; C-011; C-009
- **Summary:** A per-run work-scale factor removes nearly all the deficit; tutorial reports the mechanism.

## Group C summary

- Verdicts: 9 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: 
- Registry changes made in this phase: none
