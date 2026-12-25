# Group C: Minigap statistics

### C-01: Gap distributions peak at bulk value

**Check.** Every histogram has its main peak at 1.50-1.56 meV.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4, 8, 10, 12; Table II
- **Summary:** Every histogram has its main peak at 1.50-1.56 meV.

### C-02: 15-29% minigaps on EP

**Claim (verbatim).** "regions exhibiting strongly suppressed gaps (minigaps) are observed in 15–29% of junctions on EP samples" (Abstract)

**Internal evidence.** Table II: EP 200 µm 29%, EP 100 µm 14%, EP 200 µm after two-step 15%. The abstract's lower bound 15% is not an EP-only value; p.12 says 14-29%. p.5 gives 32% before and 14% after for the Fig. 3 scans; Table II has 29% and 15%. Counting the bars below 1.3 meV in Fig. 3a gives about 23 of 71 (32%) and in Fig. 3c about 10 of 72 (14%), ±2 counts, agreeing with p.5. The large EP scan gives 23%. About six junctions in Fig. 3a sit at Δ ≈ 0, which are normal spectra, not minigaps.

**Literature.** Broad low-gap tails on Nb cut-outs were reported with the same technique [C-005].

**Alternatives.** The PCT cooldown (B-02); tip-induced or oxide-related bad junctions; correlated neighbouring points (10 µm step, defects about 15 µm).

**Standard practice.** A stated threshold, counts with intervals, rejection rules for bad junctions (P-2, P-11). The threshold is only 'typically below 1.3 meV', and the minigap values come from Dynes fits the paper says cannot describe them (p.5).

**Strongest reading.** Two EP coupons, each scanned once at this scale, showed reduced-gap junctions at roughly 14-32%.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table II; pp.5, 9, 12; Fig. 3
- **Would settle it:** A table of junction counts per scan with the classification rule, and replicate EP coupons.
- **Summary:** The EP values in Table II are 29% and 14%; 15% is the baked EP 200 µm sample, and the counts differ between text and table.

### C-03: 6% after 120 °C bake

**Claim (verbatim).** "Their occurrence decreases to 6% after the 120 °C bake" (Abstract)

**Internal evidence.** Fig. 12 and Table II support 6% for one EP 100 µm + 120 °C coupon. The 'decrease' is relative to different coupons (EP 100 µm, 14%; EP 200 µm, 29%). The paper itself notes EP samples vary (p.9), but the Abstract and Conclusion state the decrease without that caveat; the two EP values differ by a factor of two. With about 100 junctions each, 14% against 6% is a difference that junction-independence statistics would give only moderate weight, and junctions are spatially correlated.

**Literature.** Sharper tunneling DOS after mild baking was reported in 2008 [C-004].

**Alternatives.** Coupon-to-coupon variation in hydrogen content or grain orientation; scan location.

**Standard practice.** Same coupon before and after, or several coupons per treatment (P-3).

**Strongest reading.** A single baked coupon showed fewer reduced-gap junctions than two unbaked ones.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table II; Fig. 12
- **Would settle it:** Before/after PCT on the same coupons, or at least three coupons per treatment.
- **Summary:** One baked coupon shows 6%, compared with other EP coupons, not with itself before baking.

### C-04: Only 1% after two-step

**Claim (verbatim).** "and to only 1% after the two-step treatment." (Abstract)

**Internal evidence.** Table II lists three two-step coupons: 15% (EP 200 µm), 1% (EP 100 µm) and 1% (with 800 °C history). The abstract and conclusion give only the 1% figure. p.8 attributes the 15% to hydride damage from an earlier slow cooldown, but that is a hypothesis (D-05), not a measured exclusion criterion.

**Literature.** No outside value bears on this count.

**Alternatives.** The spread 1-15% may be coupon or cooldown variability; then 6% after 120 °C is not distinguishable from the two-step result.

**Standard practice.** All coupons of a treatment reported together, exclusions stated with their rule (P-2).

**Strongest reading.** Two two-step coupons showed about 1%; one showed 15%.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table II; pp.5, 8
- **Would settle it:** Additional two-step coupons with controlled cooldown; report the 1-15% range in the abstract.
- **Summary:** 1% holds for two coupons; the third two-step coupon, EP 200 µm, shows 15% (18% over the large area) and is left out.

### C-05: Two-step reduces minigaps on one coupon

**Claim (verbatim).** "In both scales studied, the two-step baking reduces the number of minigap areas." (Sec. III.B, p.5)

**Internal evidence.** Fig. 3: 32% to 14% (p.5). Fig. 4: 23% to 18%, about 45 junctions per scan. Fisher exact test on approximate counts: p ≈ 0.6 for the large scan, p ≈ 0.01 for the small scan on the p.5 percentages (0.05 on Table II's 29 and 15%) if junctions were independent. The scanned areas differ (p.4).

**Literature.** Not needed.

**Alternatives.** Different scan locations.

**Standard practice.** Intervals on fractions (P-1).

**Strongest reading.** A reduction on this coupon at the 100 µm scale, suggestive only at the larger scale.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5; Figs. 3, 4
- **Would settle it:** Relocatable scans of the same area before and after baking.
- **Summary:** The direction holds at both scales, but only the 100 µm change is large; 23% to 18% on about 45 junctions is not resolved.

### C-06: Minigaps vanish on EP 100 µm two-step coupon

**Check.** Fig. 8c and g show a narrow gap distribution with at most about 1% below 1.3 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8; Table II
- **Summary:** Fig. 8c and g show a narrow gap distribution with at most about 1% below 1.3 meV.

### C-07: Defect size about 15 µm

**Claim (verbatim).** "we conducted a scan with smaller step size through one of the defects (Fig. 5), from which we estimate a size of approximately ∼15 µm." (Sec. III.B, p.5)

**Internal evidence.** Fig. 5 shows zero or reduced gaps from about 0.5 to 16 µm, interleaved with near-bulk points, and no points between about 5 and 10 µm.

**Literature.** Q-disease hydrides have 1-10 µm lateral size [C-008].

**Alternatives.** Two separate small patches; point-contact footprint and tip deformation.

**Standard practice.** A dense two-dimensional map of one defect.

**Strongest reading.** One reduced region of order 10 µm along one line.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** A 1 µm step two-dimensional map over several defects.
- **Summary:** One line cut, with a data gap between 5 and 10 µm, shows reduced values over a range up to about 15 µm.

### C-08: Third sample reproduces the gap statistics

**Check.** Both coupons give 1.51 ± 0.04 meV and 1%, with Γ/Δ near 2% against 7%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 8, 10; Table II
- **Summary:** Both coupons give 1.51 ± 0.04 meV and 1%, with Γ/Δ near 2% against 7%.

### C-09: Two-step better than 120 °C

**Claim (verbatim).** "Our analysis indicates that baking mitigates the formation of regions with reduced superconducting gaps, with the two-step treatment yielding an improvement over the conventional 120 °C bake." (Sec. III.B, p.12)

**Internal evidence.** Baking: fractions on baked coupons are mostly lower than on EP ones (see F-01). Ranking: two-step 1%, 1%, 15%; 120 °C 6%. For 6/100 against 1/100 the two-sided Fisher p is 0.12, before allowing for spatial correlation. p.11 calls the 120 °C distributions similar to the two-step ones.

**Literature.** RF results favour two-step baking [C-006]; that does not measure minigaps.

**Alternatives.** Coupon variability; scan location.

**Standard practice.** Replicates per treatment (P-3).

**Strongest reading.** Baked coupons mostly showed fewer reduced-gap junctions than unbaked ones; no ranking of the two bakes is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table II; p.9
- **Would settle it:** Several coupons per bake from one EP batch.
- **Summary:** A reduction on baking is indicated, but the two-step over 120 °C ranking compares 6% with 1%, 1% and 15% on single coupons and is not shown.

## Group C summary

- Verdicts: 3 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03, C-04
- Registry changes made in this phase: none
