# Phase 3: Group B, Measured quality factors

### B-01: Removal of neon improves performance

**Claim (verbatim).** "we show that depositing and subsequently removing a solid neon film can significantly improve device performance" (Abstract)

**Internal evidence.** The post-removal state is cooldown 3 before the second dose. Evaluating the paper's Eq. (5) with Tables II-IV reproduces Fig. 5a,b and gives Qi(after removal)/Qi(initial) for resonators 1-8 of 1.79, 1.33, 0.95, 1.85, 0.92, 1.36, 0.63, 0.46 at n=1 (mean 1.16, median 1.14) and 2.86, 1.82, 0.99, 3.19, 0.92, 1.83, 0.72, 0.48 at n=1e5 (mean 1.60, median 1.40). Four of eight improve; two lose a quarter to a half.

**Literature.** Ref. [22] [C-002] states that Qi gains persist after removal but shows no data for that state.

**Alternatives.** A warm-up and re-cooldown without neon (cooldown 1 to 2) left the one high-power value per resonator close to the initial one, which argues against warm-up alone; the cooldown 2 to 3 interval also included removal from the cell and about two months under neon, with no neon-free chip followed in parallel.

**Standard practice.** One device with power sweeps, one evaporation followed by measurement; a neon-free control through the same sequence is missing.

**Strongest reading.** After one deposit-and-remove cycle, resonators 1, 2, 4 and 6 of device A had higher Qi (1.3-1.9 times at single photon, 1.8-3.2 times at n=1e5) and 7 and 8 had lower Qi.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 5a, 5b; Tables II-IV
- **Would settle it:** Repeat on several chips with a neon-free control taken through identical warm-ups, ending with a measurement after neon removal.
- **Summary:** After removal only some resonators improve, by modest factors; the large gains were measured with neon on the chip.

### B-02: No change on first deposition

**Check.** At n=1e5 the ratios from Tables II-IV are 0.92-1.26. At n=1 they are 0.71-1.10, which the text does not claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 5b
- **Summary:** At n near 1e5 the ratios are 0.9-1.3.

### B-03: Which resonators improved after removal

**Claim (verbatim).** "Qi increased in resonators 1, 2, 4 and 6, with the others staying constant, or decreasing slightly." (Sec. III, p.4)

**Internal evidence.** Fig. 5a,b: resonators 1, 2, 4, 6 rise; 3 and 5 are level; 7 falls to 0.63 (n=1) and 0.72 (n=1e5); 8 falls to 0.46 and 0.48.

**Literature.** Not needed.

**Alternatives.** Cooldown-to-cooldown scatter of this size is known [C-004], so both rises and falls need a control.

**Standard practice.** Report the falls with their size (P-1).

**Strongest reading.** Four resonators rose, two stayed level, two fell substantially.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a,b
- **Would settle it:** State the decreases for resonators 7 and 8.
- **Summary:** Resonators 7 and 8 fell by 28-54%, which is not slight.

### B-04: Further gain with a second dose

**Check.** Figs. 5a,b show the fourth bar above the third for resonators 1, 2, 4 and 6. The second state has neon on the chip.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 5a,b
- **Summary:** Resonators 1, 2, 4 and 6 rise again with the second dose present.

### B-05: Average improvement factors

**Claim (verbatim).** "On average, resonators in device A improved to 4.3 times their initial Qi, while those in device B improved to 2.4 times their initial Qi." (Sec. III, p.4)

**Internal evidence.** Fig. 2b dots (read at 300 dpi) average about 3.3 in dQ/Q, giving 4.3; Table VI changes average 140.8%, giving 2.41. Both reproduce. The device A end point is cooldown 3 with neon (Fig. 2a). Its median is about 0.85 in dQ/Q (1.8 times), and without resonators 1 and 4 the mean is about 1.6 times. With the fitted values of Fig. 5b the mean is 3.7; after neon removal it is 1.6.

**Literature.** Not needed.

**Alternatives.** A mean of ratios of eight resonators is set by the largest one or two.

**Standard practice.** Report median, spread and the neon state (P-2, P-9). The device B neon state is not given.

**Strongest reading.** With neon on the chip and at n near 1e5, the arithmetic mean ratio of device A is 4.3 and the median about 1.8.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a,b; Fig. 5b; Table VI
- **Would settle it:** Quote median and range, separately for the neon-covered and neon-removed states and for both photon numbers.
- **Summary:** The device A mean is a with-neon, high-power figure dominated by two resonators; the median is about 1.8.

### B-06: Single-photon value of resonator 1

**Claim (verbatim).** "in the single photon regime (n=1), which is most applicable to quantum computing applications, Qi increased from 4.7×105 to 1.4×106 , an increase of ∼ 190%." (Sec. IV, p.4)

**Internal evidence.** Eq. (5) with Table II gives Qi(n=1, 20 mK) for resonator 1 of 6.28e5 (cooldown 1), 4.66e5 (cooldown 2, neon), 1.12e6 (cooldown 3, no neon) and 1.37e6 (cooldown 3, neon). Fig. 3a shows the same order, and Fig. 5a gives a final-to-initial ratio of 2.2. So 4.7e5 is not the initial value: 1.37e6/6.28e5 = 2.18, an increase of 118%, not 190%.

**Literature.** Not needed.

**Alternatives.** Measuring from the cooldown 2 state would compare two neon states, not the effect of the treatment from the start.

**Standard practice.** Baseline should be cooldown 1, as everywhere else in the paper (P-7).

**Strongest reading.** Resonator 1 single-photon Qi rose from about 6.3e5 to 1.4e6 (2.2 times) with the second dose present, and was 1.1e6 after the first removal.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a, Fig. 5a, Table II
- **Would settle it:** Replace 4.7×10^5 and 190% with the cooldown 1 value, or state which state is the baseline.
- **Summary:** 4.7e5 is the cooldown 2 with-neon value; the initial value is 6.3e5, so the gain is about 120%. No conclusion uses the 190%.

### B-07: Power dependence of resonator 1

**Check.** Fig. 3a and Fig. S4 show no plateau in the cooldown 3 curves.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, Fig. S4
- **Summary:** The improved states keep rising to the highest powers plotted.

### B-08: Resonator 5 sequence

**Check.** Fig. 3b: the cooldown 2 neon curve is highest; both cooldown 3 curves lie below cooldown 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** Fig. 3b shows exactly this order.

### B-09: Headline improvement factors

**Claim (verbatim).** "Improvements of almost a factor of 2 in the single photon regime and over an order of magnitude at higher powers are observed." (Sec. VI, p.5)

**Internal evidence.** Fig. 5a (fits): with-neon single-photon ratios have maximum 2.2, mean 1.36, median 1.25. Fig. 5b: maximum 10.7 (resonator 4), then 8.9; mean 3.7, median 1.9. The measured points of Fig. 2b put two resonators near 10 and 14 times. All with neon on the chip. After removal the fitted maxima are 1.85 ("almost 2" still holds) and 3.2 (no order of magnitude).

**Literature.** Not needed.

**Alternatives.** The best of eight resonators overstates what a user should expect.

**Standard practice.** State that the values are maxima and give the typical value (P-2).

**Strongest reading.** With neon present the best resonators reached about 2 times (single photon) and, at n=1e5, 9-11 times in the fits and 10-14 times in the measured points.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a,b; Fig. 2a,b
- **Would settle it:** Give medians and the neon-removed values beside the maxima.
- **Summary:** Best-resonator values, the order of magnitude only with neon on the chip; typical fitted gains are 1.25 and 1.9 times.

### B-10: Repeated freezing and evaporation

**Claim (verbatim).** "we have demonstrated that repeated freezing and evaporation of neon from the surface of a superconducting resonator increases the resonator’s internal quality factor." (Sec. VI, p.5)

**Internal evidence.** Table I lists two depositions (13 Feb-15 Apr; 21 May-2 Jun) and no measurement after the second neon was removed.

**Literature.** Not needed.

**Alternatives.** The further gain with the second dose may be an effect of the neon being present, which need not survive removal.

**Standard practice.** A cooldown after the second removal is needed to speak of repeated cycles.

**Strongest reading.** One freeze-evaporate cycle was followed by higher Qi in some resonators; a second dose raised it further while present.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 2a
- **Would settle it:** Measure after removing the second film, and after further cycles.
- **Summary:** Only one evaporation was followed by a measurement; the second dose was measured only while present.

### B-11: Device B count

**Check.** Table VI: resonators 1-6 rise, 7 and 8 fall. No uncertainties are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table VI
- **Summary:** Table VI lists six positive and two negative changes.

## Group B summary

- Verdicts: 5 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
