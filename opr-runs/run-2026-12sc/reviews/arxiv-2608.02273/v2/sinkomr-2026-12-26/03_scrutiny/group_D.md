# Group D: Matching and frequency-spacing results

### D-01: match counts

**Claim (verbatim).** "Out of 921 identified resonances assumed to be yielded KIDs, 914 were assigned matches, of which 876 are classified as high-confidence matches." (Sec. 3)

**Internal evidence.** 914/921 = 99.2%, 876/921 = 95.1%, 921/1008 = 91.4%. The post-trim curve of Fig. 5 starts at about 932 (±5), about 11 more than 921, so some resonators were apparently not counted before trimming, probably merged pairs. The paper does not say (P-2). "High-confidence" has no stated criterion (P-10). The match between expected and measured post-trim spacings indirectly supports most assignments (B-01).

**Literature.** An LED-mapped array in another programme reports recovering merged resonances through the mapping [C-018].

**Alternatives.** The extra 11 could also be spurious dips or fit splits after trimming.

**Standard practice.** State the confidence criterion and reconcile counts before and after (P-14).

**Strongest reading.** The counts of identified, matched and self-classified matches as stated; 921 is a lower bound on the yielded KIDs.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3, Fig. 5
- **Summary:** Counts are consistent as stated; the post-trim excess of about 11 resonators is noted.

### D-02: trimmed pixels and laser shots

**Check.** 773 of 914 is 84.6%, and 1023 shots is 1.32 per trimmed KID. Internally consistent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Plain counts, consistent with the figures.

### D-03: spacing far more uniform

**Claim (verbatim).** "The final frequency schedule generally matches the targeted distribution well, with the resulting fractional frequency spacing (δx) between resonances much more uniform." (Sec. 3)

**Internal evidence.** Fig. 5 top shows an irregular comb becoming nearly even. Fig. 5 bottom (values in `00_extraction.md`): at δx = 3e-4 the count rises from 581 to 908, at 8e-4 from 287 to 842, and the measured curve lies mostly between the σ = 0 and σ = 3e-4 expectations.

**Literature.** Comparable gains from trimming are reported for lithography [C-001] [C-002].

**Alternatives.** None plausible for a change of this size.

**Standard practice.** A histogram of measured minus target frequency would complete it (P-13).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Both panels of Fig. 5 show it.

### D-04: degree of tuning control

**Claim (verbatim).** "We demonstrate a high degree of frequency tuning control with this process" (Sec. 1)

**Internal evidence.** The measured spacing curve is bracketed, over most of its range, by scatter of 0 and 3e-4 (Fig. 5 bottom). No residual σ is fitted and no per-resonator error is shown (P-13), and the paper notes the true distribution is non-Gaussian.

**Literature.** Lithographic trimming has reached a residual standard deviation of 1.8e-4 on a 112-pixel array [C-002], a similar scale.

**Alternatives.** Not applicable.

**Standard practice.** Residual frequency errors with their tails.

**Strongest reading.** Effective spacing scatter of a few 1e-4 or less for the bulk of the array.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** The spacing curve sits within the stated bounding cases over most of its range.

### D-05: post-trim 90% spacing

**Check.** At δx = 8e-4 the curve reads about 842: 90.3% of 932 or 91.4% of 921.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Agrees with Fig. 5.

### D-06: pre-trim 90% spacing

**Check.** At δx = 8e-5 the curve reads about 818: 89.5% of 914, which is 90% within the reading uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Agrees with Fig. 5 within reading error.

### D-07: operating yield

**Claim (verbatim).** "This increases the operating yield by eliminating collided resonances" (Abstract)

**Internal evidence.** The paper states no collision criterion and no operating yield (P-11). Fig. 5 bottom nevertheless settles the direction and size: for any threshold from 1e-5 to about 1.5e-3 more resonators pass after trimming. With Q_r of order 1.6e4 (Fig. 2, a different frequency range, my estimate) a five-linewidth criterion is δx = 5/Q_r ≈ 3e-4: 581 pass before and 908 after, a gain of about 330. About 12 remain within 1e-4 of a neighbour, so "eliminating" means nearly all, not all.

**Literature.** Trimming raised collision-limited yield from 84% to 97% [C-001] and optical yield from 70.5% to 96.7% [C-002].

**Alternatives.** New losses could offset the gain; post-trim counts do not fall (932 against 914) and the noise data show no preferential loss of trimmed pixels (E-02).

**Standard practice.** Usable-pixel count under a named criterion, before and after.

**Strongest reading.** Trimming raises the number of collision-free resonators by a large margin and removes nearly all collisions.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5; C-001
- **Summary:** Fig. 5 shows a large gain for any reasonable collision threshold, though no yield number is quoted.

### D-08: reduced crosstalk

**Claim (verbatim).** "reduces crosstalk" (Abstract)

**Internal evidence.** No crosstalk measurement. The introduction limits the meaning to the component that arises from resonator frequency spacing on the readout line.

**Literature.** For two Lorentzian resonances the response of one channel to the other falls as about 1/(1 + 4 Q_r² δx²) (derivation), so larger δx means less of it. Electromagnetic coupling crosstalk is also worse for resonators close in real and frequency space [C-015].

**Alternatives.** Debris or cuts could change couplings; not expected to reverse the trend.

**Standard practice.** A per-pair crosstalk measurement, for example with the LED mapper (P-5).

**Strongest reading.** Spacing-related crosstalk is reduced, as follows from the measured spacing and resonator physics; its size is not measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-015
- **Summary:** Follows from the measured spacing by standard physics, though not measured directly.

### D-09: less sensitivity to drift

**Claim (verbatim).** "reduces the sensitivity to frequency drift over time" (Abstract)

**Internal evidence.** No drift measurement. The minimum spacing of 90% of resonators grows from about 8e-5 to about 8e-4 (Fig. 5), so a tenfold larger differential drift is needed to make neighbours collide or swap.

**Literature.** None needed; the drift itself is taken from A-05.

**Alternatives.** If differential drift is much smaller than both spacings, the benefit is immaterial; if much larger than 8e-4, it is insufficient.

**Standard practice.** A measured drift rate would size the benefit.

**Strongest reading.** As written: the margin against drift is larger.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** Larger spacing gives more margin whatever the drift rate, which is not measured.

## Group D summary

- Verdicts: 9 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
