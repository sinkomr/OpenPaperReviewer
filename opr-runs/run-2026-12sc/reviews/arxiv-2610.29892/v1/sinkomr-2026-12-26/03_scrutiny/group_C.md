# Group C

### C-01: Ignoring δ change underestimates the local change

**Check.** For a fixed measured reflection change, a thinner excited layer needs a larger surface change; Fig. 4a,d red points lie above blue at every fluence, by about 1.2–1.4 times (±0.1). The words on saturation follow Ref. [15], which makes the same point about excited depth [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the layered optics and is visible in Fig. 4.

### C-02: Absorbed-fluence correction

**Claim (verbatim).** "Neglecting this effect overestimates the absorbed fluence by a factor (1 − R0)/(1 − R(F))" (p. 3)

**Internal evidence.** The ratio follows from A = F(1 − R). The blue-to-red fluence ratio at the top point of Fig. 4 is 1.26 at 19.3 THz and 1.10 at 16.5 THz; the latter matches Fig. 3b, the former matches Fig. 2e at 19.3 THz (R ≈ 0.29→0.44, ±0.02) and not the resonance average of Fig. 3b (ΔR = 0.105).

**Literature.** Not needed.

**Alternatives.** R in Fig. 2 is taken at the peak of the probe response. Pump energy is absorbed while R is still changing, so a time-weighted R lies between equilibrium and the peak value, and the correction as applied is probably an upper bound (reviewer's inference).

**Standard practice.** P-12: the value of R used, single frequency or pulse-spectrum average, should be stated.

**Strongest reading.** The formula holds for the pulse- and spectrum-averaged R.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Figs. 2e, 3b, 4
- **Would settle it:** Time- and frequency-resolved absorptance weighted by the pump spectrum.
- **Summary:** The formula is right, but the R that should enter it is not the single peak-delay value evidently used.

### C-03: Iteration converges

**Check.** Fig. S1 shows the power-law R² unchanged over one or two steps (about 0.993 and 0.997).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. S1 shows it.

### C-04: Real and imaginary parts scale alike

**Claim (verbatim).** "Both follow similar power-law scaling, so the optical conductivity is a suitable quantity for the reconstruction." (S4, Fig. S3)

**Internal evidence.** Fig. S3 shows the summed |Δσ1| and |Δσ2| rising with similar curvature; reviewer's end-point exponents are about 0.62 and 0.64. Only one pump frequency appears (axis to 4.45 mJ/cm², matching 19.3 THz), and the data are the first, linear-profile iteration.

**Literature.** Not needed.

**Alternatives.** Sums of absolute values hide any frequency or sign dependence of the scaling.

**Standard practice.** P-5.

**Strongest reading.** At 19.3 THz the band-summed parts scale similarly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3
- **Would settle it:** The same plot for 16.5 THz and at a few individual frequencies.
- **Summary:** Shown for one pump frequency and band sums only.

### C-05: Dependence steeper after correction

**Claim (verbatim).** "The dependence on absorbed fluence is therefore steeper and closer to linear. The same trend is observed for 16.5 THz pump" (p. 5, Fig. 4a,d)

**Internal evidence.** Digitized points of Fig. 4a,d give exponents 0.55→0.67 (19.3 THz) and 0.60→0.72 (16.5 THz), about ±0.02. Fig. S2 prints 0.55→0.72 and 0.61→0.72 for the first iteration.

**Literature.** Not needed.

**Alternatives.** The steepening follows from the two corrections applied.

**Standard practice.** P-2: no exponent uncertainties.

**Strongest reading.** The fitted exponent rises by about 0.1–0.2.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4a,d, S2
- **Summary:** Both the printed and the re-fitted exponents rise.

### C-06: Sublinearity attributed in large part

**Claim (verbatim).** "We show that the observed sublinear growth is to be attributed in large part to the enhanced reflection and reduced penetration depth of the pump field at high fluences." (abstract)

**Internal evidence.** Linear response is exponent 1. The corrections move it from 0.55 to 0.67 and from 0.60 to 0.72 (reviewer's fits to Fig. 4), that is (n_red − n_blue)/(1 − n_blue) ≈ 27% and 29% of the shortfall. With the first-iteration values printed in Fig. S2 it is 38% and 28%. About 60–70% of the departure from linearity remains after both corrections, and no interval is given.

**Literature.** Ref. [8] reported that ωσ2 at 19.2 THz is linear in pump field, that is as F^0.5, without saturation [C-001]; the paper does not compare its exponent of about 0.7 with that.

**Alternatives.** The remaining sublinearity could be saturation, field-linear scaling, or error in δ and R; none is separated.

**Standard practice.** P-4, P-8.

**Strongest reading.** The two corrections account for roughly 27–38% of the sublinearity.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4a,d, S2; C-001
- **Would settle it:** Exponents with uncertainties for equilibrium, δ-only, R-only and both corrections, and an account of the remaining departure from 1.
- **Summary:** The corrections remove only about a third of the departure from linearity.

### C-07: Power law fits better than saturation

**Claim (verbatim).** "the saturation model proposed in Ref. [15], which describes the measured fluence dependence less accurately than a power law" (p. 5)

**Internal evidence.** Fig. S1: R² about 0.993 against 0.975 (19.3 THz) and 0.997 against 0.989 (16.5 THz) at the first step. Reviewer's refits of Fig. 4a,d points give the same ordering in all four cases (0.993–0.998 against 0.979–0.990).

**Literature.** The saturable profile is that of Dodge et al. [C-002]; the paper does not write down the form it used. Fig. S2 curves and F_sat values agree with A·F/(F + F_sat).

**Alternatives.** The ordering could change with weighting or an added offset.

**Standard practice.** P-2.

**Strongest reading.** With these fits, R² is higher for the power law.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. S1, S2
- **Summary:** The ordering of R² is as stated, though the margin is small.

### C-08: Saturation model ruled out

**Claim (verbatim).** "This provides further evidence that the saturation model does not describe the photoinduced response of YBCO." (S3, p. 10)

**Internal evidence.** The saturation fit's R² falls on iteration (about 0.975 to 0.959; 0.989 to 0.983), which by itself compares fits to differently reconstructed data. Stronger support is in Fig. S2: the saturation curves pass systematically below the low-fluence points, because this form is linear at low fluence and the data are not. Reviewer's refit of Fig. 4a,d points gives the same pattern. What is shown is that the one-parameter form A·F/(F + F_sat), applied to the band-summed change, fits worse than a power law. It does not exclude saturation combined with another nonlinearity, and no saturation-profile spectrum is shown.

**Literature.** Dodge et al. argue for K3C60 that a saturable profile changes the reconstructed spectrum [C-002]; the group's comment finds the 1/ω σ2 survives [C-006]. Rosenberg et al. report qualitatively similar YBCO changes for linear, square-root and saturation profiles [C-005].

**Alternatives.** Saturation plus a low-fluence sublinear component.

**Standard practice.** P-4, P-11.

**Strongest reading.** The simple saturation form is disfavoured by the fluence data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S3, Figs. S1, S2; C-005
- **Would settle it:** σ1, σ2 reconstructed with the converged saturation profile, and residuals against measurement uncertainty.
- **Summary:** The simple saturation form fits worse; saturation in general is not excluded.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-06
- Registry changes made in this phase: none
