# Group B: The step sequence

### B-01: Steps at nhf/3e are observed

**Claim (verbatim).** "we report discovery of a new sequence of nhf/3e in twisted cuprate Josephson junctions" (Abstract)

**Internal evidence.** Fig. 2d-f and 2g show peaks at integer multiples of hf/3e at 14.8, 16.2 and 20 GHz; Fig. 2h spans about 9-21 GHz. Recomputed: hf/3e at 14.8 GHz = 20.40 µV; read n = 1 ≈ 20.6 ± 1 µV and n = 7 ≈ 143 ± 2 µV (predicted 142.8). Fig. 3 and ED Fig. 3 repeat it over temperature and cool-downs; ED Fig. 2 shows n = ±1, ±2 in A2. No step appears at 1.5 (= hf/2e) in Fig. 2g.

**Literature.** Steps at these voltages have appeared before alongside integer 2e steps (B-02); that does not affect the observation.

**Alternatives.** For the observation itself: scale error (A-05, unlikely).

**Standard practice.** Frequency, power and temperature dependence are all shown. Uncertainties are given only as peak FWHM (P-3); raw I-V curves are shown.

**Strongest reading.** As written: two devices show a voltage ladder spaced by hf/3e without the hf/2e rung before annealing.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Multiple frequencies, powers, temperatures and two devices show the ladder.

### B-02: The hf/3e unit has never been observed before

**Claim (verbatim).** "an unusual unit of hf/3e, which has never been observed before." (p. 5)

**Internal evidence.** Asserted.

**Literature.** The authors' ref. [25], read as arXiv:2512.01586v1, reports fractional steps at ±2/3 and ±1/3 of hf/2e in 45° twisted Bi-2212 junctions after current annealing or pulsing, with integer steps also present, and attributes them to trapped vortices and higher harmonics (C-001). ±2/3 of hf/2e is hf/3e. One web search found no earlier report of a ladder with spacing hf/3e and no hf/2e step; that search is not exhaustive.

**Alternatives.** Not applicable. The authors can reply that a "unit" of hf/3e means a ladder spaced by hf/3e with no hf/2e step (p. 5; Fig. 2g, p. 7), whereas [25] has fractions beside hf/2e steps. That reply holds, so the novelty wording needs only a caveat naming the earlier hf/3e-voltage steps.

**Strongest reading.** A dominant ladder spaced by hf/3e, with the hf/2e step absent, appears not to have been reported. Steps at hf/3e voltages have been, by the same group.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: ref. 25
- **Would settle it:** a direct comparison in the text with the ±1/3, ±2/3 data of ref. [25].
- **Summary:** The earlier paper by the same group already shows hf/3e-voltage steps, as fractions of hf/2e.

### B-03: Missing standard sequence is not a resolution limit

**Check.** Fig. 2g peaks have FWHM 0.07 (units of hf/3e) and are 0.5 from the hf/2e position; the dotted rescaled peak would be plainly visible (P-8). The sum excludes power slices with erratic jumps, but the single-power maps (Fig. 2d) show no hf/2e rung either.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** An hf/2e peak of comparable width would be resolved.

### B-04: Step voltages are linear in frequency with slope nh/3e

**Check.** Fig. 2h points lie on the lines within reading precision (about 1 µV). The lowest frequency (≈ 9 GHz) has only n = ±1, -2. No fitted slope or uncertainty is given (P-3); a fit is optional for a 3:2 distinction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Positions agree with nhf/3e across frequencies.

### B-05: Reproduced in device A2

**Internal evidence.** ED Fig. 2d-e show clear plateaus at ±1 and weaker features at ±2 in hf/3e units; 2f shows linear scaling for n = ±1, ±2 from about 7.5 to 15.5 GHz. The negative branch back-bends and the 10.4 GHz curves (2h) are rounded.

**Standard practice.** One replication, same group and method (P-12).

**Strongest reading.** A2 shows the same unit for |n| ≤ 2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A second device shows the unit, with fewer and weaker steps.

### B-06: Step widths oscillate with power and fall with n

**Check.** Fig. 2i: maxima ≈ 10, 8, 2.5, 1.5 µA for n = 1-4 (text: 10, about 7, about 2), with alternating extrema. n = 4 is noisy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Bessel-like modulation is visible.

### B-07: Monotonic widths argue against the competing scenario

**Claim (verbatim).** "This monotonic decreasing behavior speaks against a competing scenario to explain the unusual sequence." (p. 7)

**Internal evidence.** The scenario tested is hf/e steps as the main sequence of a fully transparent junction, with hf/3e and 2hf/3e as fractions. Monotonic widths (B-06) do argue against it.

**Literature.** The premise that a fully transparent junction gives an hf/e main sequence is itself wrong (E-01).

**Alternatives.** The scenario that the ladder is n/3 fractions of an ordinary 2e junction is a different one and is not tested by this argument.

**Strongest reading.** It disfavours the one scenario named.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-002
- **Would settle it:** simulation of the RCSJ response of a third-harmonic (hf/6e) or parallel-path model against Fig. 2i.
- **Summary:** It addresses one weak alternative only.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
