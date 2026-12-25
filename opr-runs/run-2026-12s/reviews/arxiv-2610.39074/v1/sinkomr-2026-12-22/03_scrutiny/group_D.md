# Group D: Offline replay

### D-01: A better fan from every model

**Claim (verbatim).** "each of six models designed a better fan with the full corpus than with the ablated corpus" (Sec. V)

**Internal evidence.** At 8 h all six means are higher with the full corpus (Fig. 4a), and at 6 h and with no cutoff (Table S6). Fable 5 is -0.02 at 12 h (pre-registered) and -0.13 at 9 h; Methods and the Table S6 caption state both and explain the dependence. 59 of 178 full-corpus replays ended without a fan against 2 of 122 ablated (Table S1). Counting those as zero, using Fig. 4a means (± 0.02): Fable 5 0.445×20/36 = 0.25 against 0.35; Opus 5.5 0.98×20/25 = 0.78 against 0.80. The Opus 5.5 reversal is small but follows from Table S6: with a gain of +0.18, the full-corpus mean times 20/25 falls below the ablated mean whenever the latter exceeds 0.72, and it reads 0.80. The other four stay positive, and the pooled gain is 0.23, the low end of the paper's stated 0.23 to 0.45. Fable 5's 95% intervals overlap widely.

**Literature.** No outside source bears on it.

**Alternatives.** A model that chose another spot check did not necessarily design badly, so scoring it zero is one convention; dropping it conditions the full-corpus arm on a choice the corpus itself changes.

**Strongest reply.** Methods disclose Fable 5's cutoff dependence and report that with no-fan replays as zero the pooled gain stays positive; a replay that chose another spot check is not a bad fan. This answers the pooled result. It does not answer the unqualified 'each model' in the abstract and Sec. V, and the per-model values with all replays are not given.

**Standard practice.** Per-model claims should survive the paper's own sensitivity choices (P-10, P-18).

**Strongest reading.** The pooled gain is positive in every variant reported, and for submitted fans all six models gain at 6 and 8 h; 'each model' does not survive every cutoff, or counting every replay.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table S6; Table S1; Fig. 4a
- **Would settle it:** Per-model results with every replay counted, under each cutoff.
- **Summary:** It holds for mean P(call) of submitted fans at 8 h; for Fable 5 it reverses at 9 and 12 h, and with no-fan replays as zero two models reverse.

### D-02: Shorter acquisition

**Claim (verbatim).** "the designs made with the full corpus required less acquisition time" (Sec. V)

**Internal evidence.** Pooled median 4.4 h against 5.5 h, and 29 against 15 fans over 8 h. Methods: eleven of Fable 5's twenty full-corpus fans take 9.4 to 20.4 h, so its median is at least 9.4 h; its ablated median is not given.

**Literature.** None needed.

**Alternatives.** Pooling hides model differences.

**Standard practice.** Per-model medians are needed for a per-model reading (P-18).

**Strongest reading.** Across the pooled fans, full-corpus designs were shorter.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V; Methods, Replay benchmark
- **Would settle it:** Median acquisition time per model and corpus.
- **Summary:** True of the pooled median (4.4 against 5.5 h); Fable 5's full-corpus median is at least 9.4 h.

### D-03: Significance of the pooled gain

**Check.** Unadjusted p = 0.0001 (Table S6) times four is 0.0004. It refers to replays from one archived state on one device, not to new devices or questions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Methods, Replay benchmark
- **Summary:** A within-model permutation test with 10 000 shuffles and Holm over four metrics gives this floor value.

### D-04: Cutoff independence

**Check.** Table S6 pooled gains are +0.49, +0.43, +0.35 and +0.39.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Table S6
- **Would settle it:** Rewording to 'stays positive'.
- **Summary:** Its sign does not depend on cutoff; its size runs from +0.35 to +0.49.

### D-05: Offline gap as a lower bound

**Claim (verbatim).** "so the gap between the corpora offline is a lower bound on the gap in live sessions" (Methods, Replay benchmark)

**Internal evidence.** The argument is that both arms inherit spot checks the full corpus prompted.

**Literature.** None needed.

**Alternatives.** Live ablated agents could recover by later measurements, shrinking the gap; the shared notes could also move either arm in either direction.

**Standard practice.** A bound needs a comparison of offline and live quantities (P-13); the two are not measured in the same units.

**Strongest reading.** The shared starting state probably helps the ablated arm on this step.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods, Replay benchmark
- **Would settle it:** Live sessions paired with replays for the same model and corpus.
- **Summary:** Sharing spot checks does not bound how one design step relates to whole live sessions.

### D-06: What P(call) estimates

**Claim (verbatim).** "P (call) estimates whether a fan would discriminate between multilayer graphene stacking orders." (Fig. 4 caption)

**Internal evidence.** The detection range was set from three HERA fans and the current penalty from two; four metrics were chosen from about twenty by how well they separated the corpora on development fans; detections are assumed independent, which Methods say overestimates at low current. Methods also say the metrics tend to favour the uniform 1/B grid the corpus prescribes, and that 21 ablated fans using it averaged 0.97.

**Literature.** The Bernal frequencies come from ref. 42 [C-005], a recent preprint on Bernal tetralayer SdH.

**Alternatives.** The corpus effect on this score may largely be one instruction, sample uniformly in 1/B, which the grader rewards. Pre-registration before production replays protects against later tuning, not against selection on development data.

**Strongest reply.** Methods state the calibration, the grid preference and the low-current overestimate, the metrics were frozen before production replays, and 21 ablated fans with a uniform 1/B grid scored 0.97, so the grader does not mark down the ablated corpus as such. The score was also calibrated on three measured fans (detection) and two (signal to noise). None of this tests it independently, and the abstract and Sec. V speak of better fans without these limits.

**Standard practice.** A surrogate outcome should be validated against the outcome (P-5, P-8).

**Strongest reading.** P(call) is a frozen, deterministic design heuristic for one device and one pair of orders.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods, Replay benchmark
- **Would settle it:** Measure a sample of replayed designs, spanning low and high P(call), and compare call success with the score.
- **Summary:** A heuristic score for tetralayer ABCA against ABAB, calibrated on a few fans and chosen partly for corpus separation, with no independent test against measured outcomes.

### D-07: Sampling rate and coverage

**Check.** Read from the enlarged Fig. 4c: every arrow moves right; coverage rises for five models and is about level (1.5 to 1.4 bins) for GPT-6 Astra.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Summary:** The arrows in Fig. 4c show this.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-06
- Registry changes made in this phase: none
