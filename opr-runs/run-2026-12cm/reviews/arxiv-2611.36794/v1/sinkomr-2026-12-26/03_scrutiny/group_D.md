# Group D: cluster persistence

### D-01: definition of τ̃char

**Claim (verbatim).** "a single characteristic relaxation time, τ̃char, where Φ(τ̃char) = e−1, which we used throughout as the scalar measure of cluster persistence." (p. 14)

**Internal evidence.** In Figs. S9-S14 many curves are already below 1/e = 0.368 at the first lag plotted (1), at most ratios for ε̃m ≥ 3. No crossing exists in the data there, yet Fig. 7 and the insets plot τ̃char = 1. Counting Fig. 7, 43 of its 90 points sit at 1 (57 % of the 75 points other than ãS = 0.50). These are upper limits, not times.

The time unit is also inconsistent. Configurations are saved every 4 τ (p. 8), so the shortest lag is 4 τ, but the lag axes start at 1 and end near 250, which matches counting saved frames of a 2000 τ run. If so, every τ̃char is a factor of 4 smaller than its value in τ.

**Literature.** None needed.

**Alternatives.** A finer saving interval than the one stated would explain the axis; the paper does not say so.

**Standard practice.** Report censored values as limits and sample finely enough to resolve the shortest time (P-7, P-16).

**Defence.** The persistence ordering the paper draws on at ε̃m = 1, and mostly at 2, is well above the floor (Fig. 7), and a floor value still ranks below the resolved times. Marking the floor points as upper limits and stating the lag unit leaves those conclusions standing; the high-field statements are judged separately (D-05, F-08).

**Strongest reading.** τ̃char is measured where Φ crosses 1/e after the first lag; elsewhere only τ̃char ≤ 1 lag unit is known.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8; Figs. 7, S9-S14
- **Would settle it:** re-saving the fast state points at short intervals and stating the lag unit.
- **Summary:** About half the plotted times are a floor value, not a 1/e crossing.

### D-02: monotonic decrease with ε̃m

**Check.** Figs. 7 and S9-S14 show τ̃char never increasing with ε̃m; it stays at the floor of 1 over two or three values of ε̃m in many series (D-01), so the decrease is only shown down to that floor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Would settle it:** finer sampling at high ε̃m.
- **Summary:** Non-increasing, with censored plateaus.

### D-03: nonmonotonic persistence, maximum at 2:1

**Claim (verbatim).** "Dynamic cluster persistence of the simulated model monolayers were also found to vary nonmonotonically with microsphere size ratio, with the slowest colloid exchange rates occurring at the same magic ratio." (p. 28)

**Internal evidence.** Read from Fig. 7 at ε̃m = 1, ratios 0.25-0.65: L3S1 140, 220, 110, 515, 80, 88; L2S2 35, 72, 16, 128, 22, 47; L1S3 11, 7, 3, 52, 7, 15. Fig. 7 omits 0.85; Fig. S14 gives about 73, 40 and 53 for it. So 0.50 is the maximum by a wide margin in L3S1 and L2S2; in L1S3 at ε̃m = 1 it ties with 0.85 (52 against 53, reading error about ±5 %). At ε̃m = 2 it exceeds 0.85 (about 3-5, Fig. S14) and every other ratio by a factor of several in all three compositions. The dependence is nonmonotonic even without 0.50.

All 0.50 values come from an earlier study (caption of Fig. 7; reference 37). No FSAC curves for 0.50 are shown here. At ε̃m = 4-5, 0.50 gives 2-8 while every other ratio, including 0.45 and 0.55, sits at the floor.

**Literature.** Only the abstract of reference 37 was readable; it does not give the protocol [C-003].

**Alternatives.** A difference in protocol (saving interval, lag unit, cluster cutoff, run length) between the two studies could raise the 0.50 series. Nothing shown excludes it. The smooth change of the pair wells between 0.45 and 0.55 (Fig. 2) makes a check worthwhile, though a real many-body effect of the S1 geometry is also possible (speculation either way).

**Standard practice.** One protocol for all points, all simulated ratios shown, and repeat runs with error bars (P-13, P-17). None of the last is given.

**Defence.** The paper states where the 0.50 series comes from (Fig. 7 caption), plots it beside the others, and it is the longest or tied longest at every composition and field strength (Figs. 7, S14). A protocol difference is possible but nothing shown indicates one. This answers the objection; the missing 0.50 curves and the omitted 0.85 series are notes. The phase 3 verdict (Partially Supported, Major) was lowered in Phase 7.

**Strongest reading.** The claim as written, within reading error.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, Fig. S14
- **Would settle it:** rerun ãS = 0.50 with the present pipeline, with repeats, and add 0.85 to Fig. 7.
- **Summary:** Longest or tied longest at 0.50 in Fig. 7; that series comes from earlier work.

### D-04: majority-L clusters most persistent and most field-sensitive at low ε̃m

**Check.** At ε̃m = 1, L3S1 has the longest τ̃char at every ratio in Fig. 7 and in Fig. S14, and it falls by the largest factor as ε̃m rises. The stated cause (LL depletion) is consistent with Fig. 2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches Figs. 7 and S14.

### D-05: S-rich least persistent at low ε̃m, most persistent at high ε̃m

**Check.** The first half holds for ratios 0.25-0.65, not for 0.85 (L1S3 53 exceeds L2S2 40). The second half is visible only for 0.50 (4, 3, 2 at ε̃m = 5); at the other ratios all three compositions sit at the floor of 1 and cannot be ordered.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 7, S14
- **Would settle it:** resolved times at ε̃m = 4-5 for all ratios.
- **Summary:** The high-field half rests on the 0.50 series alone.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
