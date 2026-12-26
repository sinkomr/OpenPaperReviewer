# Group C: sweet spots and noise attribution

### C-01: common sweet spots from LSES mapping

**Claim (verbatim).** "By mapping the longitudinal spin-electric susceptibility, we identify common decoherence sweet spots" (Abstract)

**Internal evidence.** Fig. 5c,d shows that both qubits have coherence maxima at nearly the same orientations. Those maxima follow the angle to the hyperfine-protection plane, not the minima of xi. In region I, Q1's xi minimum is near 45–46°, where its T2H is under 10 µs; Q2's xi at 15° (0.0087 MHz) equals its value at the maximum (0.0082 MHz at 32.5°) while T2H changes by more than a factor of 30. Region IV has xi as low or lower than at the maxima and T2* near 2 µs (hyperfine). xi is not zero at the maxima (for Q2, P2 alone has beta of 0.057 MHz/mV at 33°, 90.25°). The xi weights (noise amplitudes) are fitted to T2* and T2H data (Supp. Eq. 9), so xi is not an independent predictor of those data.

**Literature.** Sweet-spot operation guided by susceptibility has precedent [C-004].

**Alternatives.** The maxima could be set mainly by hyperfine protection, with electrical susceptibility merely moderate there. The data in regions I, II and IV favour this.

**Standard practice.** Sweet spots located from the total susceptibility and then confirmed by coherence that tracks it (P-19, P-20).

**Strongest reading.** Both qubits share coherence maxima near their nearly common hyperfine-protection plane, at orientations where the electrical susceptibility is moderate to low. The paper itself says both conditions are combined (p. 7) and that Q1's susceptibility minimum in region I is offset from its plane (p. 8), and Q2's minima in regions I and II do lie close to the crossings, so the claim stands as written. Caveat: the map's noise weights were fitted to coherence data, so agreement between xi and coherence is not an independent test, and the map alone does not locate the maxima.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a–d; Supp. Eq. (9)
- **Would settle it:** noise weights fixed independently (or from held-out orientations), and coherence measured along a path that varies xi strongly at fixed nz' = 0.
- **Summary:** Common coherence maxima are measured where the paper's two criteria overlap; the susceptibility map alone would not locate them, especially for Q1.

### C-02: concurrent suppression required

**Claim (verbatim).** "demonstrate that coherence enhancement requires the concurrent suppression of charge and hyperfine noise" (Abstract)

**Internal evidence.** Enhancement appears in regions I and II and not in III or IV. Region IV (|nz'| about 0.8–0.95, xi low) shows that low electrical susceptibility alone is not enough. Region III (nz' = 0) shows that the hyperfine plane alone did not give enhancement there. It does not show that charge noise was the reason: see C-05. Within I and II, coherence rises and falls with nz' while xi varies little for Q2.

**Literature.** Both mechanisms are established for planar Ge holes [C-004].

**Alternatives.** A cut-specific limit in region III (field angle error, a change in tuning or measurement conditions, or noise with a symmetry no gate reproduces) would give the same flat result. None is excluded.

**Standard practice.** A control in which only the claimed variable changes (P-6).

**Strongest reading.** Hyperfine protection is necessary; it was not sufficient in region III.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Fig. 5c–f
- **Would settle it:** coherence along the protection plane (field stepped in both angles to hold nz' = 0) from a low-xi to a high-xi orientation.
- **Summary:** Need for hyperfine protection is shown; the charge-noise half is not isolated.

### C-03: why Q1 is less coherent

**Check.** The offset exists (Q1's xi minimum near 46° against its plane crossing near 30° in region I), and the ratio of xi values at the maximum (about 1.8) is compatible with the observed T2* and T2H ratios. It is offered as an attribution without a test; the xi weights were fitted to these data, and the sensor-proximity alternative is mentioned for Q2 only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c; Supp. Table 4
- **Would settle it:** independently determined noise weights.
- **Summary:** Plausible and compatible with the fit, but not independently tested.

### C-04: region III coherence times

**Check.** Read from the 400 dpi crop of Fig. 5e: T2* 3.1–4.0 µs and T2H 3.5–5.0 µs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values match Fig. 5e.

### C-05: charge noise limits region III

**Claim (verbatim).** "indicating that charge noise is the limiting mechanism" (p. 8)

**Internal evidence.** The paper's xi (Fig. 5e, recomputed) is 0.009–0.014 MHz for Q2 and 0.013–0.023 MHz for Q1 in region III. At the region I maximum it is 0.008 and 0.015 MHz. Q2's xi differs by at most a factor 1.7, and at 195° it is 0.0093 MHz, yet T2* is 3–4 µs against about 21 µs and T2H about 5 µs against 230 µs. From Eq. (1), charge noise would give T2* = 1/(sqrt(2) pi xi): 16–24 µs for Q2 and 10–14 µs for Q1. In the paper's own fit (Supp. Eq. 9), at 180° the susceptibility term is about 1/26 (Q2, 4%) and 1/9 (Q1, 11%) of the measured rate squared; the empirical cap term built from the measured T2H accounts for the rest. Region III is a local maximum of xi inside a ring of lower values (Fig. 5a,b), which is the sense in which it is a hotspot; in absolute terms it is close to the values at the coherence maxima. With equal weights on all four gates, Q2 is still no more susceptible in III than at the maxima, so this does not rest on the fitted weights.

**Literature.** Not needed.

**Alternatives.** Charge noise from sources whose symmetry none of the four gates reproduces, or a high-frequency component that also limits the echo, cannot be excluded; the paper shows neither. A field-alignment or session-specific effect is also possible. These are hypotheses.

**Standard practice.** Attribution by dependence on susceptibility or field magnitude (P-20). Neither is shown for region III.

**Strongest reading.** Something other than the longitudinal hyperfine term limits region III: with |nz'| near zero it cannot be that term, and T2* does not change as |nz'| goes from 0 to about 0.4. That it is charge noise would then follow only if no other channel could limit, and the Supplement itself names others (field drift, higher-order noise; Sec. 5.2).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b,e; Eq. (1); Supp. Eq. (9), Table 4, Sec. 3–4 matrices
- **Would settle it:** T2* and T2H against |B| at (88.5°, 175°), and repeated region I and III points interleaved in one session.
- **Summary:** The paper's own susceptibility is too small to account for the short T2* in region III; another charge source is possible but not shown.

Headline flag: the abstract depends on C-02, which survives in narrower form; this claim is one support of it, so it is not marked headline although the Conclusions repeat it.

### C-06: hyperfine limit in region IV

**Check.** |nz'| is 0.8–0.94 and xi would allow T2* above 11 µs, while T2* is about 2–3 µs, matching the roughly 2 µs hyperfine-limited value reported for similar material [C-005] and the trend of Supp. Fig. 3c,d.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Magnitude and angle trend fit hyperfine dephasing.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-05
- Registry changes made in this phase: the former C-07 (Conclusions restatement) was merged into C-05 and C-04
