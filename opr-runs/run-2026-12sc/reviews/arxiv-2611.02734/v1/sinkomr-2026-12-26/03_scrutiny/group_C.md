# Phase 3: Group C: Data and analysis

### C-01: Stable-data selection

**Check.** The arithmetic is right. The stability criterion and the fate of the other 220 spectra are not given; a cut on total power is nearly blind to a line of order 1e-19 W on 7e-17 W per bin. Noted, not a fault of the claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 1580 × 2 s = 52.7 min; selection on total power is unlikely to bias a narrow line.

### C-02: Signal template

**Check.** The standard halo model, the same as in the earlier DOSUE-RR searches [C-014, C-015]. Eq. (6) writes v for v′ (cosmetic).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard halo model; the date-specific speed differs by 0.4 km/s.

### C-03: Null samples

**Check.** True by construction. The same property removes stationary baseline structure, so the null distribution tests noise statistics only, not baseline mis-modelling (see Methods, topic 4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Pairwise differences remove stationary features.

### C-04: No excess

**Claim (verbatim).** "The minimum local p-value was 0.33. Thus, no significant excess was found in the search band." (Sect. 4; Abstract)

**Internal evidence.** Fig. 5 shows 25 points; the largest positive value is about +0.8e-19 W near −190 kHz, with p = 0.33, matching the text. With σ ≈ 1.7e-19 W implied by the p-values and by the limits, the dip of −4e-19 W near −450 kHz is about −2.3σ; neighbouring scan points share data, so it is one feature.

**Literature.** The method follows [11] and [19] [C-014, C-015].

**Alternatives.** A real line could be absorbed by the cubic baseline; the fit floats both together over 1 MHz while the line spans about 0.16 MHz, so it is not removed. A broad negative feature could hide a weak line, but Eq. (7) floors negative estimates at zero.

**Standard practice.** No signal-injection test of the full pipeline or variation of fit range is shown (optional here).

**Strongest reading.** No positive excess at any scanned frequency.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** All 25 fitted powers are compatible with zero or negative.

### C-05: Systematic budget

**Claim (verbatim).** "Table 1 lists the contributions to the systematic uncertainty in χ." (Sect. 4, Table 1)

**Internal evidence.** Quadrature sum of 2.4, 2.9, 2.2, 0.35 and 3.8 is 5.8; the gain terms sum to 2.9. A plate tilt of 0.72° against a 12.8° beam changes the response by about 1%, matching 0.35% in χ. ρ = 0.39 ± 0.03 gives 3.8% in χ; [7] quotes ±0.025 to ±0.027 [C-016], about 3.2–3.5%.

**Literature.** The framework follows [19] [C-014].

**Alternatives.** Reflections between plate, window and horn can change the received power of a narrow line by an amount that a broadband load calibration does not see; a rough estimate (amplitude reflection 0.05–0.15, assumed) gives 5–15% in χ.

**Standard practice.** A budget normally states how the absolute optical path is calibrated (P-17).

**Strongest reading.** The listed contributions are reasonable; the list is incomplete.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1; C-016
- **Would settle it:** State the load positions and measure or bound the plate–horn standing wave.
- **Summary:** Listed terms add correctly, but polarization, optical path and reflections are not listed.

### C-06: LSB leakage

**Check.** 10^(−39.35/10) = 1.2e-4 in power, 0.006% in χ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 10^-3.9 ≈ 1e-4 in power.

### C-07: Limit construction

**Check.** 1.89 is above the Gaussian 1.645, and negative estimates are floored at zero, so the bound does not undercover for noise of this kind. How the 5.8% systematic is folded in is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A conservative bound using the measured rather than Gaussian quantile.

### C-08: Search carried out

**Claim (verbatim).** "We performed a direct search for DPDM in the mass range 1.0047578–1.0047598 meV, corresponding to the frequency range 242.94935–242.94983 GHz" (Abstract; Sect. 7)

**Internal evidence.** The 2500 kHz span allows ν0 from −650 to −150 kHz (relative to 242.95 GHz) given the fit window −100/+900 kHz and 500 kHz side windows; the scan −650 to −170 kHz fits, with 25 points as plotted. IF = 242.95 − 235 = 7.95 GHz, inside 4–12 GHz.

**Literature.** No outside source is needed.

**Alternatives.** None applies to a statement of what was done.

**Standard practice.** Procedure and parameters are stated (P-7).

**Strongest reading.** Holds as written. The range is 480 kHz, a fraction 2e-6 of the mass.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sect. 4
- **Summary:** Scan range, span, fit and side windows are mutually consistent.

## Group C summary

- Verdicts: 7 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-04, C-07, C-08
- Registry changes made in this phase: none
