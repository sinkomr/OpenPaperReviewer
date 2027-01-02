# Group D: low-field coherence

### D-01: field independence of T2*

**Check.** Fig. 6a: 18.2, 12.4, 16.5, 14.7 and 14.0 µs from 10 to 50 mT. The scatter is much larger than the fit error bars, so run-to-run variation dominates the uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values lie in the stated range with no trend.

### D-02: Overhauser attribution

**Claim (verbatim).** "The weak field dependence of T2∗ is consistent with quasi-static Overhauser-field fluctuations from the 73 Ge nuclear bath" (p. 8)

**Internal evidence.** At the Fig. 6 orientation the matrices give |nz'| of about 0.14; scaling region IV's 2 µs at 0.85 by 1/|nz'| gives about 12 µs, so the magnitude fits. However, Supp. Sec. 5.1 says that below |nz'| of about 0.3 hyperfine noise "is no longer the dominant dephasing channel", and in Fig. 5c T2* does not rise further where nz' crosses zero.

**Literature.** Ising-type hyperfine coupling is established [C-004].

**Alternatives.** Field drift, or a mix of charge noise and hyperfine noise, could also give a weak dependence.

**Standard practice.** An independent hyperfine signature, such as echo collapse and revival, at this orientation (P-7).

**Strongest reading.** Field independence argues against field-proportional charge noise dominating T2*, and hyperfine noise is one candidate of the right size.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; Supp. Sec. 5.1; Fig. 6a
- **Would settle it:** T2* against |nz'| at fixed low field, or a noise spectrum showing the 73Ge features.
- **Summary:** Consistent in size, but the Supplement says hyperfine is not dominant in this range.

### D-03: 396 µs Hahn echo

**Claim (verbatim).** "Under these conditions and in the low-field regime, we measure an extended Hahn-echo coherence time of 396(5) µs" (Abstract)

**Internal evidence.** Fig. 6b,d,f: repeated traces over 60 min are stable and the decay envelope falls on the stated scale. The value is from a 30 min window and its (5) is a fit error only. The fit function, exponent and time convention are not stated (P-21).

**Literature.** Exceeds the 88 µs echo of one planar Ge study [C-006]; dynamical-decoupling times beyond 1 ms are reported [C-004].

**Alternatives.** Window selection is limited here because Fig. 6f is stationary.

**Standard practice.** Decay model reported.

**Strongest reading.** As written, with the decay-model caveat.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Raw repeated traces support an echo decay of this scale.

### D-04: 1/|B| scaling

**Claim (verbatim).** "a 1/f charge-noise spectrum is consistent with T2H increasing approximately as 1/|B|" (p. 8–9)

**Internal evidence.** Fig. 6b points (396, 304, 243, 190, 116 µs) give a least-squares log–log exponent of 0.69, with local exponents from 0.38 to 2.2. From 50 to 10 mT the time grows 3.4-fold, not 5-fold.

**Literature.** An exponent of -1.04(8) against frequency is reported for another device [C-004].

**Alternatives.** Mixed noise sources, or a different noise exponent.

**Standard practice.** Fit and state the exponent with uncertainty (P-20).

**Strongest reading.** T2H rises monotonically as field falls, more slowly on average than 1/|B|.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6b
- **Would settle it:** a fitted exponent with more field points.
- **Summary:** Monotonic, but the fitted exponent is about 0.7.

### D-05: precedent for 1/|B|

**Claim (verbatim).** "as previously observed in Si nanowires [10] and planar Ge hole qubits" (p. 9)

**Internal evidence.** Citation only.

**Literature.** The planar Ge study reports the power law [C-004]. The cited Si study measures coherence at constant Larmor frequency against field angle and reports no dependence on field magnitude in the text read [C-007].

**Alternatives.** None.

**Standard practice.** Cite a source that shows the dependence.

**Strongest reading.** Observed in planar Ge.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-007; C-004
- **Would settle it:** the figure or passage of the Si study showing T2 against field magnitude.
- **Summary:** One of the two cited works does not report the stated dependence.

### D-06: no cost in driving speed

**Claim (verbatim).** "Notably, this extended coherence does not come at the expense of driving speed, with Rabi frequencies remaining in the sub-MHz range" (p. 9)

**Internal evidence.** Rabi frequencies of 0.96 MHz (30 mT) and 0.46 MHz (10 mT) at the chosen orientation only. No Rabi frequency elsewhere is stated for comparison; Fig. 1b,c show chevrons at (90°, 24°), close to the chosen orientation, which do not test the trade-off.

**Literature.** A similar 1 MHz at 20 mT is reported at another device's operating point [C-004].

**Alternatives.** Driving could be much faster at other angles.

**Standard practice.** Rabi frequency against orientation (P-7).

**Strongest reading.** Drive near 0.5–1 MHz remains available at the chosen orientation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6c,d
- **Would settle it:** Rabi frequency along the Fig. 5 cuts.
- **Summary:** Usable drive is shown; absence of a trade-off is not tested.

### D-07: quality factor 364

**Check.** 2 × 0.46 MHz × 396 µs = 364, both at 10 mT, as the abstract's "low-field regime" wording implies.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic agrees with the 10 mT values.

### D-10: quality factors stated at 30 mT

**Claim (verbatim).** "At B = 30 mT, we obtain a Ramsey quality factor Q∗ = 2fRabi T2∗ ≈ 40 (Fig. 6c) and a Hahn-echo quality factor QH = 2fRabi T2H = 364 (Fig. 6d)." (p. 9)

**Internal evidence.** Q* = 2 × 0.96 × 21.3 = 41 is at 30 mT. Fig. 6d, which gives 364, is labelled B = 10 mT with f_Rabi = 0.46 MHz. Separately, Fig. 6c is labelled T2* = 21.3(8) µs and its caption says 21.1(6) µs. The 21 µs is the best 5 min window of 120 min; 30 min averages are lower (16.5 µs at 30 mT).

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** One condition per quoted figure of merit (P-13).

**Strongest reading.** Q* is at 30 mT; QH = 364 is at 10 mT.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6c,d and caption
- **Would settle it:** correcting the sentence and reconciling 21.3(8) with 21.1(6).
- **Summary:** The echo quality factor belongs to 10 mT, not 30 mT.

### D-08: among the most coherent

**Check.** The 396 µs echo far exceeds the 88 µs of one cited comparison [C-006], and Q* near 40 is comparable with the 17.6 µs at 1 MHz of another [C-004]; a third cites a hyperfine-limited T2* of about 2 µs [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Cited planar-Ge values are comparable or lower.

### D-09: drift of Ramsey, stability of echo

**Check.** Fig. 6e shows visible fringe wander between repetitions; Fig. 6f does not.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the raw repeated traces.

## Group D summary

- Verdicts: 5 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03
- Registry changes made in this phase: D-10 added (the 30 mT sentence, separated from the abstract's quality factor)
