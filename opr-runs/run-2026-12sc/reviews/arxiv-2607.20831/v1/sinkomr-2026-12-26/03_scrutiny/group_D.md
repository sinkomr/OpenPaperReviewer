# Scrutiny, group D: Resonance noise peak and effective temperature

### D-01: Effective temperatures of about 7 K and 5 K

**Claim (verbatim).** "while the fitted effective temperatures are approximately 7 K and 5 K for the shallow- and steep-slope points, respectively." (Fig. 5 caption; Sec. III B)

**Internal evidence.** Eq. (4) with Table I values reproduces the plotted peaks: 31 µΦ0/√Hz for 7.2 K and Q = 2.0e6, 23 for 4.8 K and 1.6e6, 6 for 0.307 K. So the fit is internally consistent. Teff scales as 1/Min². No uncertainty on Teff or number of retained traces is given, and the 2σ rejection acts on Teff itself.

**Literature.** Table I caption cites [28] for Min, Mfb and MSA,in. The accepted manuscript of [28] gives first-stage input couplings of 277 and 245 pH and feedback couplings of 32.6 and 28.8 pH; 690 pH and 104 pH do not appear [C-002]. The chip used here may be another variant.

**Alternatives.** A wrong Min rescales both temperatures. A smaller Min raises them; only a Min about four times larger or more would bring them to 0.3 K. Mfb = 30 pH agrees with the sweep (140 µA for 2 Φ0 gives 29.5 pH); nothing comparable checks Min.

**Standard practice.** Noise thermometry normally calibrates the coupling and quotes an uncertainty (P-3).

**Strongest reading.** The resonance noise is far above the 307 mK expectation for any plausible coupling; the values 7 K and 5 K hold only if Min = 690 pH.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Eq. (4), Table I; C-002
- **Would settle it:** Give the origin or an in-situ measurement of Min (for example by flux injection through the input coil), its uncertainty, and the resulting uncertainty on Teff.
- **Summary:** The fits recompute, but the absolute scale rests on Min = 690 pH, which the cited source does not give, and no uncertainty is stated.

### D-02: Teff depends on flux bias

**Claim (verbatim).** "We further infer the effective temperature of the resonator circuit from the resonance peak in the noise spectrum and show that it also depends on the SQUID flux-bias point" (Abstract; Sec. IV)

**Internal evidence.** Two sequential 2.2 h runs give Teff = 7.2 K and 4.8 K, a ratio of 1.5, which is independent of Min. There is one run per point and no uncertainty. In terms of the noise EMF, SV = 4 kB Teff R with R = sqrt(L0/C0)/Q (0.586 and 0.732 mΩ), the products Teff R are 4.22 and 3.51 K mΩ: a ratio of 1.20 (about 1.1–1.3 given two-figure Q).

**Literature.** No outside source bears on the two values.

**Alternatives.** A constant noise EMF with bias-dependent damping gives Teff proportional to Q, which accounts for a factor 1.25. The remaining 20 % could be EMI drift between runs.

**Standard practice.** Repeated, interleaved runs would separate bias from time (P-4, P-7).

**Strongest reading.** The fitted temperatures of the two runs differ. A difference of about 1.25 is expected from the change in damping alone if the noise EMF is fixed (Fig. 3, Fig. 5); a bias dependence of the driving noise of order 20 % is not resolved. What stands is that two single runs gave different fitted values; repeats and uncertainties are needed to show a dependence on bias.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Eq. (4)
- **Would settle it:** Alternate the two bias points several times with shorter runs and report the spread of force-noise power 4 kB Teff R.
- **Summary:** One run per bias point gives 7.2 and 4.8 K with no uncertainties; most of the difference follows from the change in damping.

### D-03: Back-action suggested by the dependence

**Claim (verbatim).** "suggesting a possible contribution from SQUID back-action noise." (Abstract; Sec. III B; Sec. IV)

**Internal evidence.** Teff differs between bias points, but Teff = SV/(4 kB R): with R changed by the SQUID-induced damping, a bias-independent source already gives Teff proportional to Q (factor 1.25 of the observed 1.50; see D-02). Only a factor of about 1.2 in noise EMF remains, from one run per point.

**Literature.** Tesche–Clarke circulating-current noise is SJ ≈ 11 kB T/Rs, as used in [C-007]. [34] itself was not read [C-013].

**Alternatives.** Estimate with assumed T = 0.3 K and Rs = 0.1–10 Ω: SV = (Mr/Lr)² ω² Min² SJ = 7e-32 to 7e-30 V²/Hz, against the 2.3e-25 V²/Hz (4 kB × 7.2 K × 0.59 mΩ) measured. Intrinsic back-action is short by four orders of magnitude or more; the result moves linearly with T and 1/Rs. EMI, microphonics and feedback of readout-chain noise remain.

**Standard practice.** No control isolates SQUID-generated noise (P-4); no comparison with the expected size (P-11).

**Strongest reading.** A bias-dependent noise contribution of order 20 % in power, of unidentified origin, is not excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Eq. (4); C-007
- **Would settle it:** Measure force-noise power against bias with EMI suppressed, and compare with a back-action calculation from the SQUID shunt resistance, inductance and coupling.
- **Summary:** The data do not exclude a small bias-dependent SQUID noise, but the dependence is mostly damping, and intrinsic back-action is far too small on standard estimates.

### D-04: Teff far above the bath temperature

**Check.** The measured peaks (31 and 23 µΦ0/√Hz) stand 4–5 times above the dashed expectation (6) in amplitude, about 14 times or more in power; only a coupling about four times larger than assumed would remove this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The measured peak is 4-5 times the 307 mK expectation in amplitude.

### D-05: Thermometer location

**Check.** The Fig. 5 caption gives the temperature of the copper plate on which the resonator was mounted; the text says the sensor sits on top of the shield. Neither affects the several-kelvin excess.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. III B; Fig. 5 caption
- **Would settle it:** State where the sensor is.
- **Summary:** The caption puts the thermometer reading on the copper plate under the resonator.

### D-06: Filter run: lower Q, no flux dependence

**Check.** The result is reported in one sentence with no figure, values against flux, filter design or filter temperature. It is important, because it bears on the impedance model (C-01).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III B
- **Would settle it:** Show Q(Φ) and the noise peaks with the filter fitted.
- **Summary:** No sweep, spectrum or filter description is shown for this run.

### D-07: Filter result points to EMI

**Check.** With R = 1.21 mΩ and 2 K, Teff R = 2.4 K mΩ against 4.2 and 3.5 before: the noise EMF power falls by 1.45–1.75, not by the 2.4–3.6 of Teff, and not by the factor of about 200 quoted for filtered pickup current. A reduction of external noise is consistent with this; how much is EMI is not determined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III B
- **Would settle it:** Report 4 kB Teff R with and without the filter, with repeats.
- **Summary:** Part of the drop is added damping; the noise EMF falls by a smaller factor than Teff, and the data are not shown.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
