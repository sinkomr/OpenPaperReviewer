# Group D: nanowire noise source

### D-01: self-calibration in the high-bias limit

**Claim (verbatim).** "just as in the SNTJ case, the high bias limit is independent of this factor – making the MR noise source an effective SNTJ-alternative." (Sec. IV)

**Internal evidence.** Eq. (20) requires zeta V >> T0, with zeta = sqrt(3) e/(2 pi kB) = 3.2 K/mV. Digitized points of the Fig. 4(a) fit curve (0, ±0.5, ±1, ±1.5, ±2 mV) were refitted here with Eqs. (18)-(19) at 7 GHz. Result, repeated independently in Phase 7 on the traced curve: T0 = 4.25 K (rms 0.07 Gquanta); with T0 = 0.5 K or 0.05 K the best rms is 1.5-1.7 even with a free offset, and with a free offset the best T0 is still 4.25 K. The setup puts the source at 0.05 K (Fig. 5). At T0 = 4.2 K the fit range 1-2.5 mV has zeta V/T0 = 0.76-1.9, not >> 1, and Eq. (20) is 18.7 quanta against 22.8 from the full formula at 2.5 mV. With eta = 0.7 this T0 also reproduces the N_in span of Fig. 4(b) (10.5 to 16.1). The inference assumes the plotted voltage is that across the nanowire.

**Literature.** The source [52] has no open copy that could be reached [C-007].

**Alternatives.** Electron heating of the reservoirs to several kelvin; a voltage-axis scale error; a T0 absorbing amplifier noise in a fit without a noise term (B-02), which the printed model invites.

**Authors' best reply.** The limit of Eq. (20) is independent of T0 as the bias grows, which is correct mathematically, and the stage-1 fit uses the full Eq. (19), so the high-bias limit is not needed if T0 is right. The calibration then rests on the fitted T0, which is not reported and is far from the 0.05 K of Fig. 5. In each case the calibration depends on a fitted quantity that is not reported.

**Standard practice.** Report T0, show the asymptotic regime, and check it at two bath temperatures or against a thermal standard (P-18).

**Strongest reading.** The source produces bias-dependent noise usable for Y-factor fits once T0 is modelled; independence from T0 is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (18)-(20), Fig. 4(a,b), Fig. 5
- **Would settle it:** The fitted T0, and Fig. 4(b) redone at bias with zeta V/T0 of 10 or more.
- **Summary:** The plotted curve needs T0 near 4 K, where the data are not in the high-bias limit.

### D-02: 1.0 quanta from the MR at 7 GHz

**Claim (verbatim).** "The y-intercept yields the semi-QARC excess noise of 1.0 quanta at 7 GHz with this tuning." (Fig. 4 caption)

**Internal evidence.** The intercept is an extrapolation from N_in of 10.5-16 to zero, with slope 1.34. It inherits B-02 (model, idler, plane) and D-01 (T0). Appendix B gives 0.99 ± 0.35. The text says Fig. 4(a) is at 6 GHz; the caption says 7 GHz.

**Strongest reading.** The fit as performed returns 1.0; its meaning as excess noise is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02, D-01
- **Basis:** paper: Fig. 4(a,b); App. B
- **Would settle it:** As for B-02 and D-01.
- **Summary:** Depends on the unestablished estimator and source temperature.

### D-03: agreement of the two sources

**Claim (verbatim).** "our preliminary analysis shows that the two noise sources provide consistent results over the semi-QARC bandwidth." (Sec. V)

**Internal evidence.** In Fig. 4(c) the SNTJ trace is about 2.1-2.2 and the MR about 1.1-1.2 at 6.5-7.2 GHz: one quantum, about three times the MR uncertainty of Fig. 4(d). Minima differ too (about 0.5 against 1.1). The KTWPA tunings differ, so the two were not measuring the same amplifier state.

**Authors' best reply.** The text states that the tunings differ, calls the analysis preliminary and claims agreement in the ultimate noise. The minima still differ (about 0.5 against 1.1), so only agreement in order of magnitude is shown.

**Alternatives.** Tuning difference (likely part of it); calibration error of either source. The data cannot separate them.

**Strongest reading.** Both give order 1-2 quanta and similar band edges.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(c,d); Sec. IV
- **Would settle it:** SNTJ and MR measured at one identical tuning.
- **Summary:** Differences reach about 3 sigma and tunings differ, so the comparison does not validate the source.

### D-04: shot-noise regime

**Check.** The usual classification of a diffusive wire puts interaction-free shot noise at lengths above the elastic mean free path and below the electron-electron length; below the mean free path transport is ballistic. This is recall, not checked against a source here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. IV p. 8
- **Would settle it:** A corrected statement with a citation.
- **Summary:** The stated regime boundary conflicts with standard mesoscopic usage (recalled).

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
