# Phase 3: Group A, Wafer-scale resistance targeting and aging

### A-01: Wafer-scale resistance precision

**Claim (verbatim).** "a wafer-scale JJ resistance tuning precision of 𝜎 = 0.50 ± 0.05% can be achieved" (Abstract; Table II, Fig. 2(b))

**Internal evidence.** Table II gives 0.50 ± 0.05% over 14 parallel-ABAA wafers and 0.53 ± 0.06% over 10 serial ones; Fig. 2(b) shows every wafer (W#0–W#23). The single wafer of Table I gives 0.44%, consistent.

**Literature.** No outside source needed. The single-chip value of 0.34% in [28] [C-001] is smaller, as expected for a smaller area.

**Alternatives.** The number is a within-wafer standard deviation of screened, unshorted junctions, probed before long aging. It excludes the wafer-to-wafer offset (0.13 ± 0.38%), and grows to 0.94% after 14 weeks on the wafer of Table I. These limits are visible in the paper.

**Standard practice.** The meaning of ± (presumably wafer-to-wafer standard deviation) is not stated (P-3). Optional here. Including offsets, the error against target is about (0.50² + 0.13² + 0.38²)^½ ≈ 0.64%.

**Strongest reading.** As written, for within-wafer spread just after tuning.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table II, Fig. 2(b)
- **Summary:** Fourteen parallel-tuned wafers give a within-wafer spread of 0.50% just after tuning.

### A-02: Short-free component yield

**Claim (verbatim).** "alongside a short-free component yield of 98.8% among screened chiplets" (Abstract; Sec. II)

**Internal evidence.** 83 screened chiplets × 9 = 747 junctions; 9 shorts; 738/747 = 98.80%. Fig. 1(c) marks the shorted sites. The yield is from one wafer, while the 0.50% quoted in the same sentence is a 14-wafer mean; that wafer's own spread is 0.44% (Table I), so the two did occur together.

**Literature.** None needed.

**Alternatives.** Wafer-to-wafer variation: Fig. S2(b) shows short probabilities of roughly 0.2–1.8 × 10⁻⁵ per pulse on 23 wafers. With about 1.6 × 10⁶ / 747 ≈ 2100 pulses per junction, exp(−2100 p) gives about 96–99.6%, so 98.8% is within the range but not a fixed property of the process (reviewer's estimate).

**Standard practice.** A yield quoted as an achievable figure is better given with its wafer-to-wafer spread (P-3, P-14); the recipe and serial or parallel mode of this wafer are not stated. Screening removed 39% of chiplets, which the abstract acknowledges only with the word screened.

**Strongest reading.** As written: 98.8% was achieved among screened chiplets on the example wafer.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II, Fig. 1(c)
- **Summary:** 738 of 747 screened junctions survived on one wafer; the arithmetic and map agree.

### A-03: Projected short-free chiplet count

**Check.** 212 × 0.89 = 188.7 and 188 × 0.61 = 115: both reproduce. The projection counts tuning shorts and screening only, from one wafer, and the 212-chiplet capacity is assumed. It is not a yield of working modules.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II
- **Summary:** The arithmetic follows and the assumptions (one wafer, tuning shorts only) are stated.

### A-04: Short probability per pulse

**Check.** 9 / 1.6 × 10⁶ = 5.6 × 10⁻⁶. With 9 events the counting uncertainty is about ±33%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II
- **Summary:** 9 / 1.6e6 = 5.6e-6.

### A-05: Pulse-level short ratio independent of distance

**Claim (verbatim).** "the pulse-level short ratio is relatively independent of tuning-distance and targeting factors" (Sec. II)

**Internal evidence.** Stated once; no plot of hazard against tuning distance or target is given.

**Literature.** No source cited.

**Alternatives.** The hazard could rise with cumulative stress or resistance change, which a single pooled ratio cannot show.

**Standard practice.** A binned hazard rate would be expected (P-9).

**Strongest reading.** A pooled per-pulse ratio is a convenient metric; its independence is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II
- **Would settle it:** Shorts per pulse binned by cumulative tuning distance (or a survival curve against pulse number).
- **Summary:** No figure or number shows the short ratio against tuning distance or target.

### A-06: Aging of the tuned distribution

**Check.** 2.87 − 0.70 = 2.17% and 0.44 → 0.94%, matching Table I and Fig. 1(d). One wafer, nitrogen storage.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 1(d)
- **Summary:** Table I gives 0.70 to 2.87% in offset and 0.44 to 0.94% in spread.

### A-07: Aging as a major error source

**Claim (verbatim).** "This temporal broadening of the resistance spread constitutes a major source of error in the frequency-targeting workflow (see Section V)" (Sec. II)

**Internal evidence.** Sec. V says the measured error "is dominated by sources other than the tuned resistances", and App. A that the offset is "well beyond the post-ABAA aging calibrated in Fig. 1(d)". Yet Sec. V also lists control of the ABAA-to-cooldown interval first among steps against the dominant sources. On the processor the interval was about a week: chip-level spread growth adds at most about 5 MHz in quadrature to a 20 MHz within-chiplet spread (reviewer's estimate from Fig. 1(d)). Mean aging raises R, lowering f, so it cannot produce the positive offset.

**Literature.** None needed.

**Alternatives.** Over long storage the statement holds better: by week 14 the chip-level spread is about 13 MHz and the wafer-level spread 23 MHz (Sec. II), comparable to the measured spread.

**Standard practice.** An error budget with an aging term would settle the size (P-17).

**Strongest reading.** Aging is a significant error source after weeks to months of room-temperature storage; the paper's numbers do not show it was a major one for the processor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II; Sec. V; Appendix A; Fig. 1(d)
- **Would settle it:** A per-qubit error budget for the processor that includes the measured aging between last probe and cooldown.
- **Summary:** Aging matters over months of storage; after about a week, as for this processor, it adds little to the error.

### A-08: Wafer spread dominated by chip-to-chip offsets

**Check.** 0.44² − 0.25² gives a between-chip term of 0.36%, about two thirds of the total variance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(d)
- **Summary:** Variance decomposition of 0.44% total and 0.25% within supports it.

### A-09: Temporal stability of tuned wafer

**Claim (verbatim).** "Longitudinal tracking of an ABAA-tuned wafer reveals reasonable temporal stability, with wafer-level spread degradation constrained to a factor of ∼ 2 for up to 14 weeks post-tuning" (Conclusion)

**Internal evidence.** Spread 0.44 → 0.94% (factor 2.1) as stated. The mean drifts by 2.17% in the same period, which for f ∝ R^−½ is about −1.1%, or about −50 MHz at 4.68 GHz (reviewer's conversion). Sec. V does give this drift (about 0.5 MHz per day).

**Literature.** None.

**Alternatives.** A common drift cancels in neighbour detunings and could be reserved in the target, if reproducible across wafers; one wafer cannot show that.

**Standard practice.** Replication on a second wafer would be optional; reporting both moments together is needed for the word stability (P-10).

**Strongest reading.** The within-wafer spread grew about twofold in 14 weeks while the mean drifted 2.2%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; Sec. V
- **Would settle it:** State the mean drift beside the spread, or show it is removable by calibration.
- **Summary:** The spread statement holds; the larger mean drift of 2.2% (about 50 MHz) is left out here.

## Group A summary

- Verdicts: 6 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
