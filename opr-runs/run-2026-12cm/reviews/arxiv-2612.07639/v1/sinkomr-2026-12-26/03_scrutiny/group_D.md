# Phase 3: Group D: Tuning the bidispersity

### D-01: Spatial order lost away from the limits

**Claim (verbatim).** "The spatial crystalline fraction drops rapidly away from the ideal limits fs = 0, 1 and remains close to zero over the whole window 0.1 < fs < 0.8." (p. 3)

**Internal evidence.** Read from Fig. 2a: about 0.01–0.03 at f_s = 0.1, 0.41, 0.59 and 0.93 at the ends. Error bars are not defined.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 3b
- **Summary:** Plotted values show it, and S(q) at 0.41 agrees; the definition is judged in D-02.

### D-02: Definition of the space-crystalline fraction

**Claim (verbatim).** "It is based on the fraction of the angularly resolved structure factor contained within the first six Bragg-peak windows" (p. 3, Eq. (2))

**Internal evidence.** For an isotropic S, Eq. (2) gives 6 x 2 l_W / (2 pi) = 6 l_W/pi. A value of 0.015 needs l_W = 0.45°. The window, the |q| shell and any background subtraction are not given.

**Literature.** Ref. [15], to which setup details are deferred, states l_W = 10° [C-002]; with that, an isotropic ring would give 0.33 (or 0.17 if 10° is the full width), far above the plotted 0.01–0.03.

**Alternatives.** A baseline may have been subtracted or the values rescaled.

**Strongest reading.** The quantity separates crystals from amorphous packings; its absolute value cannot be reproduced from the text.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (2), Fig. 2a; C-002
- **Would settle it:** l_W, the |q| shell and the baseline.
- **Summary:** As written, the near-zero values need windows under about 1° or an unstated subtraction.

### D-03: Directional persistence against composition

**Claim (verbatim).** "the directional persistence decreases only mildly, from 1 to ≈ 0.8, and is nearly independent of fs in the same window." (p. 3)

**Internal evidence.** Read from Fig. 2a; what P measures is judged in D-04.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Summary:** P is 0.74–0.82 for f_s 0.1–0.6 and 0.70 at 0.9.

### D-04: Temporal order reduced by only about 20%

**Claim (verbatim).** "Spatial disorder therefore reduces global temporal order by only about 20%, without destroying it." (p. 3)

**Internal evidence.** P is taken at t* where MSD = 2.5 D_s^2. For rigid rotation of a disc of radius R at short lag, MSD = R^2 (w t)^2 / 2. With R = 28.2 D_s and MSD = 2.5 D_s^2: w t* = sqrt(2 x 2.5)/28.2 = 0.079 rad = 1.3% of a turn. At f_s = 0.41 (T = 2.8 h) t* is about 2 min. Fluctuations only add to the MSD and shorten t*. P therefore measures how well the velocity direction is kept over about a hundredth of a period.

**Literature.** Ref. [15] uses the same definition and calls it a long-time measure [C-002].

**Possible reply.** t* might be meant in the co-rotating frame. The paper says 'total' MSD, and a crystal in rigid rotation would hardly reach 2.5 D_s^2 in that frame, so rotation is included.

**Alternatives.** Loss of P could come from particle-scale jitter with no effect on long-time phase; equally, P near 0.8 would not reveal slow phase diffusion.

**Standard practice.** A measure at lags of one or more periods, such as the decay of G or of the phase coherence, against f_s (P-24).

**Strongest reading.** At lags of minutes, velocity directions stay about 70–80% coherent in the amorphous packings, against about 100% in the crystals.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (3), p. 3; C-002
- **Would settle it:** The coherence of the rotation phase at lags of several periods as a function of f_s.
- **Summary:** P is read at a lag of about 1% of a period, so it cannot measure long-time order.

### D-05: Crystalline samples periodic to high accuracy

**Claim (verbatim).** "In the two crystalline samples, the motion is periodic to high accuracy." (p. 3)

**Internal evidence.** f_s = 1 zero crossings at 0.72, 2.56 and 4.92 h (±0.05): 1.84 h and 2.36 h apart, with symmetric amplitude. f_s = 0: intervals 0.74–0.91 h over three periods. Both traces are smooth, but the f_s = 1 record holds 1.4 periods with a changing rate.

**Alternatives.** A trend in the rotation rate after the transient, or a slow drift of the drive.

**Standard practice.** Rate against time over many periods (P-20, P-24).

**Strongest reading.** Both crystalline samples rotate smoothly; the period is not shown to be constant at f_s = 1. No headline conclusion rests on that constancy: they rest on the f_s = 0.41 data and on P (Fig. 2a), so a caveat suffices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** Unwrapped rotation angle against time for the full records.
- **Summary:** At f_s = 1 successive half-periods differ by about 30%.

### D-06: Disordered sample remains periodic

**Claim (verbatim).** "even at maximal bidispersity, where spatial order is completely absent, the trajectory remains periodic to good accuracy." (p. 3)

**Internal evidence.** Period about 2.6–2.8 h; intervals between crossings vary by about ±13%. 'Maximal bidispersity' is loose: equal areas is f_s = 0.5 and equal numbers 0.32.

**Strongest reading.** As written, over the 6 h shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Fig. 1c
- **Summary:** The f_s = 0.41 trace oscillates regularly for about two periods.

### D-07: Time defects

**Claim (verbatim).** "It shows only intermittent, noisy deviations, which can be viewed as “time defects” in an otherwise temporally ordered medium." (p. 3)

**Internal evidence.** One particle trace shows wiggles of a few D_s. No criterion, count or statistics are given.

**Alternatives.** Cage rattling and tracking noise give similar wiggles without any break of the collective phase.

**Strongest reading.** The single trace is noisier than in the crystals.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** Phase residuals of the collective rotation angle, separated from single-particle jitter.
- **Summary:** Small deviations are visible; their being defects is not quantified.

### D-08: Continuous connection to the spacetime crystal

**Claim (verbatim).** "show that it is connected to a spacetime crystalline phase by continuously tuning the bidispersity of the granular packing." (Abstract)

**Internal evidence.** Fig. 2a shows rotation (|omega| > 0) at every composition. The phrase 'connected to' claims no more than a path through measured states. The temporal-order measure's limits are in D-04.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Summary:** Eleven compositions connect the two monodisperse limits, with rotation throughout.

### D-09: Angular velocity against composition

**Check.** About 4, 2.2, 1.0 and 1.7 rad/h at f_s = 0, 0.41, 0.9, 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The inset shows it.

### D-10: Why the rate varies with composition

**Claim (verbatim).** "We attribute this behavior to changes in the effective system size, both in terms of particle number and structural order, as well as to quantitative differences in the dynamical properties of small and large particles." (p. 4)

**Internal evidence.** Size alone cannot give a minimum at f_s ≈ 0.9: the small-particle crystal has the largest R_eff. The other two causes are asserted.

**Alternatives.** Changes in wall contact or friction with composition.

**Strongest reading.** Larger R_eff for smaller particles is consistent with slower rotation at f_s = 1 than at 0.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, p. 4
- **Would settle it:** Rate against composition at fixed R_eff.
- **Summary:** No test separates the three proposed causes.

### D-11: Peak frequencies and periods

**Check.** 1/f_p = 1.63, 2.78, 3.91 h. 2 pi f_p x 3600 = 3.8, 2.3, 1.6 rad/h, as in the inset. No uncertainties; the smooth shape suggests windowing or smoothing that is not described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Frequencies agree with the periods in Fig. 2b and the rates in Fig. 2a.

## Group D summary

- Verdicts: 6 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
