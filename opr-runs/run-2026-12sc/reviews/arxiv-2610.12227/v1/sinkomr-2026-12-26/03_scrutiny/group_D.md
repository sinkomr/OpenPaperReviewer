# Group D: Readout, SPAM and thermometry

### D-01: readout overlap

**Check.** The two fitted Gaussians are well separated at 0.1 nW. No uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the histograms.

### D-02: tail is not |f>

**Check.** A πfe–πeg test is described but no data, numbers or comparison of reset methods are shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.5
- **Would settle it:** Show the populations with and without the πfe and πeg pulses.
- **Summary:** The test is described without its result.

### D-03: ionization interpretation

**Claim (verbatim).** "We therefore interpret the tail as ionization of the transmon induced by the combination of optical illumination and strong microwave readout." (p.5)

**Internal evidence.** Failed-reset fraction rises from 0.026 at 0.1 nW to 0.084 at 10 nW and 0.50 at 50 nW, so light raises out-of-class outcomes. No zero-light or readout-power dependence is shown.

**Literature.** Refs. [40–42] are background on readout-induced transitions; not opened.

**Alternatives.** The readout resonator shifts and broadens with light (Fig. 3e); with fixed frequency, integration weights and thresholds, ordinary |g⟩/|e⟩ shots could fall outside their windows. The Fig. 8 baseline also moves at 30 nW. Recalibration per power is not mentioned.

**Standard practice.** Readout-power sweep and per-power recalibration (P-11).

**Strongest reading.** Light increases outcomes that are neither |g⟩ nor |e⟩; at low power the tail is plausibly ionization.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c–3e
- **Would settle it:** Repeat at several readout powers, recalibrating frequency and thresholds at each optical power.
- **Summary:** Light dependence is shown; identification as higher transmon states at all powers is not.

### D-04: two SPAM regimes

**Check.** g fidelity 0.965 → 0.929 up to 10 nW, then 0.85, 0.70, 0.49 at 20, 32, 50 nW; failed resets follow.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Clear crossover.

### D-05: g and e degrade alike

**Check.** Both infidelities roughly double (3.5→7.1 %, 6.5→12.7 %). The excess relaxation is resolved (B-04) but too small to produce this, so the point stands without the word 'absence'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Relative growth matches; relaxation is not the cause.

### D-06: readout resonator response

**Check.** The notch moves down and becomes shallower and broader up to 300 nW. The bare frequency is not marked, so 'toward bare' rests on the stated high-power measurement and the usual sign of the shift.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shift and broadening are visible.

### D-07: bare resonator unaffected

**Check.** No figure or numbers are given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.5
- **Would settle it:** Show the high-power spectra at each optical power.
- **Summary:** No data shown.

### D-08: excited-state population

**Check.** pe = 0.019, 0.016, 0.018, 0.013, 0.012 at 0–30 nW, with no uncertainties; temperatures recompute from pe at 4.404 GHz (48–54 mK). Ref. [45] also finds no significant rise [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** No upward trend in five points.

### D-09: Rabi envelope as resilience

**Check.** With T1 = 11 µs near 32 nW, an 800 ns drive would lose only a few percent. The window cannot separate T1 of 10 µs from 50 µs, so it adds no evidence of resilience.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Fig. 8f
- **Would settle it:** Use T1 data (Fig. 2a) for this point.
- **Summary:** The test is insensitive to the relevant decay times.

### D-10: hot bath and transmon

**Check.** Flat pe to 30 nW bounds the transmon's effective temperature. It does not measure the phonon bath, stops below the collapse at 100 nW, and cannot distinguish weak coupling from no hot bath, or from a bath too cold to excite 4.4 GHz above the offset.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. F, App. G
- **Would settle it:** Independent thermometry of the substrate or parity-switching rates against power up to 100 nW.
- **Summary:** Excited-state population does not establish absence of coupling.

## Group D summary

- Verdicts: 5 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
