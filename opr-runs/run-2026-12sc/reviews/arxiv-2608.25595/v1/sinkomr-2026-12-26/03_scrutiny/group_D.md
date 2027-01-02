# Group D: Energy calibration

### D-01: reconstructed Kβ energy

**Check.** (6.71 − 6.49)/6.49 = 3.4 %, and 5.89 keV/0.769 V = 7.66 keV/V agrees with C. The measured Kβ/Kα ratio 1.138 against 1.102 shows the reconstruction is not linear between the two lines.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from Fig. 9b.

### D-02: truncated-fit 55Fe calibration

**Claim (verbatim).** "To overcome this issue, a truncated template fit [50] is applied. In this approach, the template pulse … is fitted only in the amplitude range that remains within the linear regime" (p. 18)

**Internal evidence.** The pulse saturates near 0.35 V and the fit, using only the part below 0.2 V, extrapolates to 0.78 V (Fig. 9a). The single factor C is then applied linearly from 5.9 keV down to eV scales, three orders of magnitude (P-5, P-10). The paper shows no test that the fit returns the right energy, no variation of the truncation limit, and the Kβ line is off by 3 % (D-01).

**Literature.** Ref. [10] finds that a linear model distorts the baseline-energy scale by up to 18 % even in the nominal linear range [C-006]. The collaboration's companion analysis of this detector did not use 55Fe because the pulses are saturated, and calibrated with LEDs [C-002].

**Authors' reply considered.** Secs 5.3 and 5.5 themselves name the truncated fit, nonlinearity (up to 18 %) and the extrapolation as possible biases, and the 26.5 % difference as the present systematic. The abstract and conclusion nevertheless give the factor of two, "state-of-the-art" and "best reported" without it, so the disclosure does not reduce the finding to Minor.

**Alternatives.** The LED scale could instead be the biased one (photon statistics, position, phonon losses); nothing in the paper decides between them.

**Standard practice.** A low-energy X-ray or recoil line inside the linear range, or a demonstrated linearisation with heater pulses.

**Strongest reading.** The truncated fit gives a usable position for the saturated Kα line; its accuracy as an eV scale at baseline is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9, Secs 5.3, 5.5; C-002; C-006
- **Would settle it:** A calibration of one detector with lines inside the linear range (for example the sub-keV fluorescence source of Ref. [10]), compared with the 55Fe and LED scales.
- **Summary:** Accuracy of the saturated-pulse scale at eV energies is not shown, and two methods differ by 36 %.

### D-03: difference between the 55Fe and LED values

**Claim (verbatim).** "This difference corresponds to a 26.5 % lower baseline resolution for the 55Fe-based calibration than for the LED-based value. The difference … illustrates the present systematic uncertainty" (p. 21)

**Internal evidence.** (2.94 − 2.16)/2.94 = 26.5 %; equivalently the LED value is 36 % higher. The paper states the difference illustrates the systematic uncertainty.

**Literature.** Ref. [44] gives 2.94 ± 0.05(stat) ± 0.74(syst) eV for this detector with LED calibration; the ± 0.74 is its ~25 % LED systematic, which it takes from a comparison with 55Fe in the present paper (its Ref. [38]) [C-002]. Its per-channel values in the best configuration, about 3.8 and 3.6 eV, against Table 1's 3.51 and 2.53 eV, give channel-dependent ratios (0.92 and 0.70) that a single scale factor does not describe; this paper does not mention it.

**Alternatives.** The two analyses may use different templates and filters; this is not stated.

**Standard practice.** Quote per-channel values on both scales.

**Strongest reading.** The two calibrations give 2.16 and 2.94 eV, a systematic far above the statistical error.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 21; C-002
- **Summary:** The arithmetic and the reading of it as a systematic are right.

### D-04: a 25 % scale uncertainty is acceptable

**Check.** Ref. [6] (preprint v3) assumes 25 % on the absolute scale and finds the leading systematics contribute at the few-percent level [C-004]. The 36 % difference measured between the LED and 55Fe values for detector D is larger than that allowance if 55Fe is the reference.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches the cited study; the allowance is not a measurement of this scale.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
