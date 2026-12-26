# Group A: Preparation, tracking and measurement

### A-01: Raft escapes its host lens

**Check.** The only evidence cited is Supplementary Video S1, which was not supplied. Fig. 1(a) shows a raft outside a lens but not how it got there, and "reproducibly" has no count.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II; SI video list
- **Would settle it:** Video S1 and the number of rafts tried and escaped.
- **Summary:** Rests on a video that was not available; no count of attempts is given.

### A-02: Propulsion mechanism outside the lens

**Check.** Ref. 11 [C-002] attributes particle propulsion to thermal Marangoni flow from cap heating, and ref. 20 [C-001] uses the same for rafts inside lenses. Neither tests a raft outside its lens, and the sentence claims only an expectation. Raft speeds here (about 2-165 µm/s) are far below the 1-10 mm/s of ref. 20, which the paper does not discuss.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Worded as an expectation; the cited works give the thermal Marangoni mechanism inside lenses.

### A-03: Mean contact angle

**Claim (verbatim).** "The mean contact angle was ⟨θC ⟩ = 1.54◦ ± 0.02◦" (Sec. II, p. 3; SI I, Fig. S1)

**Internal evidence.** SI Eq. (1) assigns bright fringes to h = mλ/(2n). The reproduced mean and spread of the four plotted values are consistent with Fig. S1 (1.514, 1.545, 1.570, 1.543 give 1.543°, standard deviation 0.020-0.023°).

**Literature.** Ref. 11 [C-002] uses the same condition, stating that the outermost fringe corresponds to a phase difference of 2π.

**Alternatives.** For oil (n = 1.42) between air (1.00) and water (1.33), the Fresnel amplitude coefficients of the two faces have opposite signs, so exactly one reflection carries a π shift from either side. Reflection is then maximal at 2nh = (m - 1/2)λ, not mλ: h_m = (2m-1)λ/(4n), and every assigned height is too large by λ/(4n) = 111 nm. Check at h = 0: the two terms sum to the bare water-air value, -0.033 + 0.174 = 0.141 = (1.33-1)/(1.33+1), and |-0.033 - 0.174| = 0.207 at half a period, which is brighter.

**Standard practice.** P-8 departs. Subtracting 111 nm from each fitted parabola h0(1 - r²/R²) gives R' = R·sqrt((h0 - 0.111)/h0): 2R' = 55, 389, 357, 301, 227 µm for events (a)-(e), against Fig. 2 Dd(0) = 55, 387, 357, 300, 225 µm. This removes the unexplained 7-10 µm excess of the Fig. S1 diameters, an independent check from the paper's own numbers. Edge angles scale by R'/R: 1.48, 1.51, 1.53, 1.49° for (b)-(e), mean 1.50°.

**Strongest reading.** The lenses have contact angles near 1.5°, about 0.04° below the printed value, a shift about twice the quoted spread.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Eq. (1), Fig. S1, Fig. 2 titles
- **Would settle it:** Refit the profiles with h_m = (2m-1)λ/(4n) and compare the fitted edge with the tracked edge.
- **Summary:** The bright-fringe condition is off by half an order; the corrected mean is about 1.50 degrees.

### A-04: Velocity and length resolution

**Check.** 1/1.0624 = 0.941 µm per pixel; over 0.05 s this is 18.8 µm/s and over 0.5 s 1.88 µm/s; two boundaries at one pixel give 1.9 µm. These are resolution figures, not a full error budget (P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The numbers follow from the stated calibration and sampling.

### A-05: Smoothing of trajectories

**Claim (verbatim).** "Before differentiation, the tracked coordinates were smoothed using a second-order Savitzky–Golay filter with a target window of approximately 0.5 s." (Sec. II, p. 3)

**Internal evidence.** Events (b)-(e) are sampled every 0.5 s. A 0.5 s window spans at most two samples; a second-order polynomial needs three, and a three-point second-order fit returns the data unchanged. The statement can hold as written only for event (a) (0.05 s sampling).

**Literature.** No outside source needed; this is arithmetic.

**Alternatives.** A wider window or smoothing before decimation may have been used; neither is stated.

**Standard practice.** P-4 departs: the window actually applied to (b)-(e) is not determinable.

**Strongest reading.** Event (a) was smoothed as described; (b)-(e) were either unsmoothed or smoothed differently.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II
- **Would settle it:** State window length in samples and polynomial order for each event.
- **Summary:** A 0.5 s window cannot smooth data sampled every 0.5 s with a second-order polynomial.

### A-06: Transport in all seven events

**Claim (verbatim).** "In all seven recorded events, the neighboring droplet was transported together with the raft." (Sec. II, p. 3)

**Internal evidence.** Fig. 2 shows droplet motion in all five fixed-stage events and Fig. 3 in one steering experiment. The second steering event is not shown.

**Literature.** None relevant.

**Alternatives.** If events were kept because transport was seen, the count says nothing about how often it happens. The paper says it assigns no transport probability.

**Standard practice.** P-7: selection criteria and number of attempts are not given.

**Strongest reading.** Droplet motion alongside a raft is shown in five fixed-stage events and one steering experiment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II, Figs. 2, 3
- **Would settle it:** Show the seventh event and state how events were chosen.
- **Summary:** Six of the seven events are shown; selection of events is not described.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
