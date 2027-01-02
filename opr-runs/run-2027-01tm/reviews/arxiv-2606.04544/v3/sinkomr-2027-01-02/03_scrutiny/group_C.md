# Group C: Comparison with dc transport

### C-01: rf and transport agree

**Claim (verbatim).** "The transport and rf measurements agree reasonably well." (Sec. III, p. 4)

**Internal evidence.** Fig. 3c: the converted rf trace follows the dc trace. From the deposited files, coherence peaks are at −0.93 and +1.02 mV in rf against −0.87 and +0.96 mV in dc, with heights 0.159/0.160 against 0.177/0.166 (2e²/h) [C-001]. The paper gives only the qualitative statement. The bias axis carries a +0.24 mV offset applied in the plotting notebook and not mentioned.

**Literature.** Not applicable.

**Alternatives.** rf excitation amplitude would broaden the peaks; it is not stated.

**Standard practice.** P-14.

**Strongest reading.** Agreement to about 10% in peak height and 0.06 mV in position.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d; C-001
- **Summary:** Reasonable agreement, as worded; small broadening and an undisclosed bias offset.

### C-02: Order of magnitude faster than dc

**Claim (verbatim).** "(Fig. 3(b)) requires only 39 min, an order of magnitude faster than the traditional dc measurement." (Sec. III, p. 4)

**Internal evidence.** 39 min (rf data: 38 min of elapsed time) against about 400 min for 201 × 151 points. The dc file's time column adds to 315 min within rows, with gaps between rows not recorded [C-001]. The noise is not matched: second differences along bias give a rf-converted noise 4 to 6 times the dc noise (ratio of medians, or median of row ratios). The dc settings (300 ms time constant, about 0.6 s per point) are not shown to be the fastest that reach the rf noise.

**Literature.** Razmadze et al. quantify rf readout by SNR against integration time [C-004].

**Alternatives.** Part of the speed difference is the choice of dc time constant and the accepted noise. If the noise is white, matching dc noise would take roughly 16 to 36 times longer in rf and remove the advantage; low-frequency or digitization noise could make that scaling wrong either way.

**Standard practice.** P-13, P-15: a speed comparison is made at equal SNR, or the SNR of both is stated.

**Strongest reading.** At the settings used, the rf map took about a tenth (to an eighth) of the dc map's time, with visibly more noise in G.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-001
- **Would settle it:** Report SNR against integration time for both methods on the same line cut.
- **Summary:** The factor ten is at unequal noise: the converted rf data are about four to six times noisier.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
