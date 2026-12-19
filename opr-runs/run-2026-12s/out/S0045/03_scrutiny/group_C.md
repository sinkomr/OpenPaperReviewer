# Group C: Comparison of models with experiment

### C-01: Hill and FE homogenization reproduce the measured angular dependence

**Claim (verbatim).** "Classical Voigt–Reuss–Hill estimates and microstructure-resolved finite-element homogenization reproduce the measured angular dependence of the ZGV frequencies well for both states" (Abstract)

**Internal evidence.** RX (Fig. 9, read ±0.002 MHz mm): experiment 2.840 at 0° and 2.855 at 90°, a modulation of 0.015 (0.53 %); Hill 2.831 and 2.845, modulation 0.014 (0.49 %); FE extrapolated SUBC 2.827/2.842 (0.015), KUBC 2.846/2.859 (0.013). Experiment lies 0.3 % above Hill and inside the FE band at both angles, near its upper edge. FH (Fig. 10, recovered samples 3 and 4): experiment 2.781–2.794, modulation 0.012; Hill 0.009; FE stretch 1 0.011–0.0115. Experiment lies near Hill and in the lower half of the FE band (close to SUBC). So the shape of f·h(α) and its level are matched to ≈ 0.3–0.5 % for RX and for recovered FH. The experimental curve of Fig. 10 has fine structure of ±0.003 that no smooth model reproduces.

"Both states" must be read together with the next abstract sentence: as-received FH is not matched (D-01), and the figures labelled "experiment" for FH (Fig. 7, Fig. 10) show the recovered state (Fig. 7's caption does not say so).

**Literature.** Hill [8], Huet [11] (C-010, C-009, metadata only); Voigt–Reuss–Hill and FE homogenization for textured iron are standard.

**Alternatives.** Agreement within 0.3–0.5 % is of the size of the input uncertainties (single-crystal constants, alloying, thickness, ODF choice: B-02, B-03; A-06) and of the extrapolation correction (0.2–0.3 %, B-05). Voigt, Hill, KUBC and SUBC cannot be told apart by this test, as the paper itself says (the Hill average is "remarkably close"). Because the modulation (0.5 %) is also reproduced, the claim about the angular dependence, which is largely insensitive to a common scale error, is stronger than the claim about the absolute level.

**Standard practice.** Show model-input uncertainty beside the comparison (P-26) and state which state the "experiment" curve belongs to (P-16).

**Strongest reading.** For RX and for the recovered FH state, Hill and the FE bands reproduce f·h(α) in level to ≈ 0.3–0.5 % and in angular modulation to a few tenths of the modulation. The test does not discriminate between Hill and FE.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 9; Fig. 10; Fig. 7
- **Summary:** For RX and recovered FH, f·h(α) matches Hill and FE in level (≈ 0.3–0.5 %) and modulation (0.5 %); the abstract's next sentence qualifies the as-received FH.

### C-02: Experiment inside the FE bounds for both states

**Internal evidence.** RX: yes at all angles (Fig. 9). FH: for the recovered state yes (Fig. 10), but for the as-received state no. Fig. 5a as received (read) is 2.763 at 40° and 2.770–2.775 at 90°, against stretch-1 SUBC at 2.7765 and 2.788: 0.5–0.65 % below the lower FE bound. The sentence (p. 8) does not say it applies only to the recovered state; Sec. 4.3 says that the annealed material "remains within the FE bounds", which implies the as-received does not.

**Strongest reading.** Inside the bounds for RX and recovered FH; outside for as-received FH.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a, Fig. 10; Sec. 4.3 p. 9
- **Would settle it:** State in the sentence and the captions of Figs. 7 and 10 that "FH" experiments are the recovered samples.
- **Summary:** True for RX and recovered FH; the as-received FH curves lie 0.5–0.65 % below the lower bound (Fig. 5a, Fig. 10).

### C-03: RX measured about 0.3 % above Hill

**Check.** Fig. 9 (read ±0.002): (2.840 − 2.831)/2.831 = 0.32 % at 0°; (2.855 − 2.845)/2.845 = 0.35 % at 90°. Agrees (±0.1 %). Fig. 11 gives the same sign for c_L: LUS 6235 against Hill 6213 (+0.35 %).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed offset from Fig. 9 is 0.32–0.35 % (±0.1 %), as stated; c_L gives +0.35 %.

### C-04: Hill is a good approximation for the FH material

**Check.** Fig. 10 (recovered samples): Hill 2.787 at 0°, 2.785 minimum, 2.794 at 90°; experiment 2.7855/2.788 at 0°, 2.781 minimum near 140°, 2.793 at 90°: differences ≤ 0.15 %. True for the recovered state. For the as-received FH, Hill lies 0.8–0.9 % above the data (2.785 against 2.763–2.770), so "FH material" holds only after annealing (see C-02). The remark that this is "not necessarily expected a priori" is fair, though Fig. 7 shows Hill inside the FE band, in its lower half, in both states, so its closeness to the FE results is not surprising.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Hill agrees with the recovered-FH data to ≤ 0.15 % (Fig. 10); the as-received state is excluded by context.

### C-05: Agreement also for c_L

**Check.** Fig. 11 (read ±3 m/s): RX LUS 6235 ± 5 against KUBC 6240 ± 9, SUBC 6218 ± 13, Hill 6213; FH recovered ≈ 6018 against KUBC-1 6024 ± 5, SUBC-1 5993 ± 10, Hill 5998. Differences ≤ 0.35 %, and the data fall inside the FE spread. This is a second observable, but both c_L and f_ZGV depend on the same tensor and the same assumptions (single-crystal constants, texture), so agreement of the two is less independent than it looks. The as-received FH c_L (≈ 5953) is 0.7 % below the lower bound; not claimed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** c_L of RX and recovered FH lies within 0.35 % of Hill and inside the FE spread (Fig. 11).

### C-06: Annealed FH inside the FE bounds

**Check.** Fig. 10: both recovered curves between the stretch-1 SUBC and KUBC curves at all angles (e.g. at 90° 2.793 between 2.788 and 2.8085; at 40° 2.782 between 2.7765 and 2.7975). Fig. 11: recovered c_L ≈ 6018 between 5993 and 6024. Holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recovered FH lies between the FE bounds at every angle (Fig. 10) and in c_L (Fig. 11).

## Group C summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
