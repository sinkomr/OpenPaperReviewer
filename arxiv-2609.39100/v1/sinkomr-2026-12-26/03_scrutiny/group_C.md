# Phase 3: Group C, Channel yield

### C-01: Resonator and SQUID yield

**Claim (verbatim).** "We find that 93.1% of microwave resonators and 86.3% of SQUIDs are identified, with strong consistency across passbands." (§6.1; Fig. 9)

**Internal evidence.** Vector coordinates of Fig. 9 give 60,950/65,471 = 93.1% and 55,630/64,481 = 86.3%. These denominators equal the design counts with one UHF UFM removed. Passbands: resonators 92.6 to 95.1%, SQUIDs 83.5 to 87.9%. 'SQUIDs identified' means resonators that pass the 10 to 200 kHz tracking cut. Best-case selection per module (§6.1) is disclosed.

**Literature.** Not needed.

**Alternatives.** Selecting each module's best observation raises the values slightly relative to a typical one.

**Standard practice.** P-2: no spread across modules is given; optional for a census.

**Strongest reading.** As written, for 38 modules and the best-case observation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9; paper: §6.1
- **Summary:** Recomputed from Fig. 9's drawn levels; passband values lie within a few percent.

### C-02: 81.4% of optical bolometers

**Claim (verbatim).** "successful readout of 81.4% of its optically-coupled bolometers" (Abstract; §6.1; §7)

**Internal evidence.** Levels read from the vector drawing of Fig. 9 (±10 channels): designed 62,190 TES, measured 50,620, ratio 81.40%. 62,192 = 35 × 1,756 + 3 × 244, which includes 36 dark channels per MF/UHF UFM and 8 per LF UFM. Optically coupled design for the same modules is 35 × 1,720 + 708 = 60,908. The per-passband levels reproduce 80.9% only against 24 × 1,756 (MF) and 83.0% only against 11 × 1,756 (UHF), so the omitted module is UHF. §6.1 mentions the omission; the abstract and §7 do not. Counting that module's channels as not read out: 50,620 / 63,948 = 79.2%. 'Read out' means an I–V curve with a transition in each module's best observation, not simultaneous streaming.

**Literature.** Satterthwaite et al. [C-004] quote per-module yields by the same visible-transition criterion.

**Alternatives.** §6.1 itself says 81.4% of TES detectors, and dark channels are only 1,284 of the 62,192. On 38 modules the optical fraction therefore lies between 81.0% (all dark channels in the numerator) and 83.1% (none); if dark channels yield like the rest it equals 81.4%. So the dark channels alone would be a Minor matter. The omitted module matters more: over all 39, the optical fraction is between 78.8% and 80.8%, about 79%.

**Standard practice.** P-11: the denominator should be stated and match the quantity named.

**Strongest reading.** 81.4% of the TES-coupled channels, dark ones included, in 38 of 39 modules showed an I–V transition in each module's best analysed observation; the optically coupled fraction of those modules is 81 to 83%.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9; paper: §3; paper: §6.1
- **Would settle it:** Optically coupled counts, numerator and denominator, for all 39 UFMs, with dark channels tabulated separately.
- **Summary:** Fig. 9's denominator includes dark channels and omits one module; counting it gives 79.2%.

### C-03: Yield exceeds projections

**Claim (verbatim).** "which is in excess of the 70% and 80% criteria used for the baseline and goal projections, respectively, presented in Simons Observatory Collaboration (2019)." (§6.1; Abstract ("exceeds projections"))

**Internal evidence.** 81.4% exceeds 80% by 1.4 points, about 870 channels of 62,192; the omitted module alone holds 1,756. With it counted the value is 79.2% (optically coupled: 78.8 to 80.8%, depending on the dark channels). §6.1 itself says the count is not one of simultaneously biased detectors.

**Literature.** Harrington et al. [C-006] express the 70% (80%) baseline (goal) values as live detectors used for sensitivity; Satterthwaite et al. 2024 [C-004], by contrast, set a visible-transition yield against the same two values, as this paper does. The arXiv version of the 2019 forecast paper [C-003] says its noise levels include imperfect yield but the percentages were not found in it.

**Alternatives.** The margin over 80% can come from definition (transition seen once) and selection (best observation per module).

**Standard practice.** P-12: compare like with like.

**Strongest reading.** The transition-exhibiting fraction exceeds the 70% baseline figure by a wide margin and is within about a point of the 80% goal.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §6.1; paper: Fig. 9; C-006
- **Would settle it:** The fraction of optical detectors simultaneously biased (0.2 < R_frac < 0.8) and streaming, over all 39 modules, compared with 70% and 80%.
- **Summary:** Exceeding 70% is secure; exceeding 80% depends on leaving out a module and on a looser yield definition than operating detectors.

### C-04: LF yield improvement

**Claim (verbatim).** "The relatively lower fraction of LF TES detectors which exhibit a measured transition may be improved as we continue to optimize their parameters for I−V curve acquisition" (§6.1)

**Internal evidence.** LF: 95.1% resonators, 83.5% SQUIDs, 66.0% transitions, so the extra loss is at the TES stage. No data vary the acquisition settings.

**Literature.** None cited.

**Alternatives.** Failed wiring, bias lines or detector defects would give the same deficit.

**Standard practice.** One controlled variation would test it.

**Strongest reading.** LF yield is lower at the transition stage; bias-line heating is a candidate cause.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: §6.1
- **Would settle it:** LF I–V curves taken one bias line at a time, or with lower over-bias, compared for yield.
- **Summary:** The heating explanation is plausible but no test of it is shown.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
