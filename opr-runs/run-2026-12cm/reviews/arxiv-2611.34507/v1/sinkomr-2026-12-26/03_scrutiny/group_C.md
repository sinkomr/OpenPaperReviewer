# Phase 3: Group C

### C-01: gate CD grows with depth

**Claim (verbatim).** see registry (Sec. 3).

**Internal evidence.** Fig. 6b: monotonic in all five curves, about 18 nm at -5 nm to 53 nm at -300 nm (+-1 nm).

**Literature.** Tip convolution is the usual source of apparent widening [C-001].

**Alternatives.** Residual tip broadening: the applied correction is 5.5-7 nm and nearly independent of depth (Fig. 2), far smaller than the 35 nm change. Much of the change is corner rounding near the top. Below about -100 nm the wall slope is close to the probe's flank angle, so part of the deep increase could be tip-limited (hypothesis, see B-02). The rise from about 18 to 37 nm over the top 60 nm, where the probe has ample clearance, does not depend on this.

**Standard practice.** Reference cross-section (P-19), optional for the trend.

**Strongest reading.** Reconstructed gate width increases with depth in every region.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b
- **Summary:** A large monotonic trend in all curves.

### C-02: gate-only CD slightly larger at shallow depths

**Check.** Fig. 6b shows the gate-only curve about 1.5-2.3 nm above the others between -5 and -60 nm, shrinking below. The spread of CD there is 2.4-4 nm (Fig. 6d) and no standard error or repeat is given, so this is a statement about the plotted means.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b
- **Summary:** Visible in the plotted means.

### C-03: CD differences small in all regions

**Claim (verbatim).** see registry (Sec. 3).

**Internal evidence.** Fig. 6c shows on-NS/off-NS and dummy/device differences, mostly within +-1 nm, extremes -1.1 and +1.24 nm. It omits the gate-only region, which Fig. 6b and the text put 1.5-2.3 nm above the others at shallow depths (31.1 against 28.8-29.6 nm at -20 nm).

**Literature.** No outside source involved.

**Alternatives.** Differences share one tip, so tip-model error partly cancels, and at depth a tip-limited profile could itself make regions agree (hypothesis); repeatability is not given.

**Standard practice.** Include all regions, with uncertainties (P-13, P-15).

**Strongest reading.** Device and dummy, on and off nanosheets, agree to about 1 nm at most depths; gate-only differs by 1.5-2.3 nm near the top.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b, 6c
- **Would settle it:** The gate-only differences added to Fig. 6c.
- **Summary:** Holds for the pairs in Fig. 6c, not for the gate-only region.

### C-04: largest difference 1.24 nm

**Check.** Matches the blue point at -200 nm in Fig. 6c, the largest of the plotted pairs. It is a maximum over Fig. 6c only: gate-only against dummy reaches about 2.3 nm at -20 nm (Fig. 6b), which C-03 records. That depth is about 6 nm above the nanosheet top (205.7 +- 3.8 nm, Fig. 5), so junction rounding may contribute; no uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c
- **Summary:** Matches Fig. 6c.

### C-05: device CDU about 2 nm above dummy

**Claim (verbatim).** see registry (Sec. 3).

**Internal evidence.** Read from Fig. 6d (+-0.1 nm), device minus dummy: off-NS 0.8-1.6 nm (mean about 1.25) from -20 to -200 nm, 0.5 nm at -5 nm, up to 3.5 nm at -280 nm; on-NS 0.9-2.1 nm (mean 1.6). The device value is larger at every depth. Fig. 5 shows one dummy gate line (line 5) against four device lines; the paper does not say which lines enter Fig. 6.

**Literature.** No outside source involved.

**Alternatives.** Speculation: if CDU pools lines, offsets between the mean CDs of the four device lines enter the device value and cannot enter the dummy value. An offset spread of about sqrt(3.7^2 - 2.4^2) = 2.8 nm would account for the whole difference. The paper does not say how CDU was pooled.

**Standard practice.** Within-line and between-line variation reported separately, with line and sample counts (P-14, P-15).

**Strongest reading.** In the imaged field the plotted CD standard deviation is higher for the device lines than for the one dummy line, typically by about 1.25-1.6 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 6d
- **Would settle it:** Per-line CDU for each device line and several dummy lines in several fields.
- **Summary:** Device CDU is larger at every depth, but typically by about 1.5 nm, not 2, in one field; no later conclusion uses the figure.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
