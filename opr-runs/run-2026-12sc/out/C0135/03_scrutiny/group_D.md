# Phase 3: Group D, Pump balance and power dependence

### D-01: Optimum along balanced gains

**Claim (verbatim).** "we find that the strongest squeezing occurs along approximately balanced-gain trajectories" (Abstract)

**Internal evidence.** At both minima the cut markers in Fig. 6 are blue (imbalance ≤ 1 dB); the half-flux star markers there range up to about 2.5 dB, although Fig. 9(a) gives under 1 dB at equal power (see B-02). But the three trajectories (star, P2 fixed, P1 fixed) all cross at or near the optimum, and the two cuts reach the same minimum, so they cannot show that balance is what selects it. No pair of points at equal total power with different imbalance is compared. At flux 0.5 the optimum sits where each gain is only about 1 dB or less (Fig. 9(a)), so imbalance is small almost regardless of the ratio; and the "balanced" trajectory is in fact equal-power (B-02).

**Literature.** Ref. [19] [C-001] selects pumps to maximize dual-pump gain and minimize single-pump gain, not to balance single-pump gains at large values.

**Alternatives.** Near-equal pump intensity maximizes |χ| at fixed total (Eq. F1), which would give a near-diagonal optimum without any role for measured single-pump gains. Phase mismatch can shift it (Fig. 11).

**Standard practice.** Scan imbalance at fixed total power and plot minimum variance against |G1 − G2| (P-7). Fig. 5 holds such data but they are not analysed that way.

**Strongest reading.** The measured optima occur at pump settings where the two single-pump gains differ by no more than about 1 dB.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 6, 9(a); C-001
- **Would settle it:** Cuts of Fig. 5 at constant total power, plotted against the measured gain imbalance.
- **Summary:** The optima lie where both gains are small; balance is not isolated, and half flux is unbalanced elsewhere.

### D-02: Optimum is not at highest gain

**Check.** Fig. 6 shows the variance turning up while gain rises well above its value at the optimum. This holds however the gain is defined (B-04).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Summary:** Squeezing degrades while the measured gain keeps rising at both biases.

### D-03: Cuts reach similar minima

**Check.** The square and triangle branches start near 0 dB and reach the minimum of the star branch within the error bars.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Summary:** Fig. 6 shows this.

### D-04: Persistence at high power with balance

**Claim (verbatim).** "At both biases, the high-power deterioration persists even for approximately balanced single-pump gains." (Sec. V; Sec. IV)

**Internal evidence.** At flux 0.0, Fig. 6(b) star points stay blue (≤ 1 dB) to −65 dBm while squeezing is lost: the statement is shown. At flux 0.5 the star sweep turns up from −1.55 dB near −74.5 dBm total. Its markers show 4 dB or more from about −73 dBm total. Fig. 9(a) at equal power gives less: about 1.5 dB at −72.3 dBm total (squeezing −0.8 dB), 2.4 dB at −71.4 dBm (0 dB) and 5 dB at −69.3 dBm (+3 dB).

**Literature.** Not needed.

**Alternatives.** The authors can reply that at flux 0.5, by Fig. 9(a), squeezing has already lost about half its depth while the gains differ by about 1.5 dB. But imbalance grows together with power along this sweep, so the two cannot be separated, and the paper's own marker colours put these points at 4 dB or more. Large single-pump gains also couple 5.15 GHz to idlers at 2.45 and 7.85 GHz.

**Standard practice.** P-7.

**Strongest reading.** At zero flux, gain imbalance does not explain the upturn. At half flux the onset may occur with moderate imbalance, but persistence with balanced gains is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 6(a), 6(b), 9(a)
- **Would settle it:** A gain-balanced half-flux trajectory to high power.
- **Summary:** Shown at zero flux only; at half flux imbalance grows with power along the sweep and the figures disagree.

### D-05: Origin of the upturn is open

**Check.** Higher-order nonlinearity, residual 3WM, loss and spurious processes are listed as possibilities. Residual 3WM squeezing has been reported in this class of device [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV; C-005
- **Summary:** The paper tests no mechanism and says so.

### D-06: Phase matching as a partial cause

**Check.** Fig. 2(b) does show a smaller magnitude at flux 0.0 over the lower-power range, and the text says the measurements do not isolate this. See A-04 on the size of the mismatch.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), Sec. IV
- **Summary:** Stated as a possibility, with its limit given.

### D-07: Flux dependence of the operating point

**Check.** The squeezing depths differ by more than their error bars. The "lower gain" part depends on the gain curves questioned in B-04; the conclusion about flux dependence does not.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 6
- **Summary:** The two biases give clearly different optima; the gain part is uncertain.

## Group D summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
