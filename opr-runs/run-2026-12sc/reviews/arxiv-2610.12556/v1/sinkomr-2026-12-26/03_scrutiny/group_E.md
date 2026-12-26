# Group E: noise and time dynamics

### E-01: noise beyond amplifier and white noise

**Check.** Fig. 5b shows frequency-quadrature excess at low frequency well above the flatter dissipation quadrature for hBN R3 and, more weakly, control R3, as expected for TLS frequency noise [C-004]. It rests on one pair.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Visible excess in the frequency quadrature.

### E-02: TLS noise power scaling

**Claim (verbatim).** "The TLS noise component for the control and hBN resonators demonstrated scaling of P −0.51 and P −0.59 , respectively. The expected power scaling for TLS noise is P −0.5" (Sec. III.D, p. 7)

**Internal evidence.** Fig. 11 values give exponents of about −0.58 (hBN, three points) and −0.50 (control, two points).

**Literature.** P^-0.5 is the expected TLS scaling [C-004].

**Alternatives.** A two-point slope has no residual degree of freedom and cannot test the law; input power is not internal power if Q differs with power.

**Standard practice.** At least three powers with uncertainties (P-19).

**Strongest reading.** The hBN R3 scaling is near −0.5; the control points are compatible with it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 11
- **Would settle it:** Longer records at more powers.
- **Summary:** The control exponent comes from two points.

### E-03: select pair differs by 1.5 orders

**Claim (verbatim).** "The TLS noise component of the select hBN resonator is about 1.5 orders of magnitude larger than the select control resonator." (Sec. III.D, p. 7)

**Internal evidence.** Fig. 11 gives hBN R3 / control R3 at 1 kHz of about 18 at −30 dBm (1.26 orders) and 11 at −20 dBm (1.06 orders). 1.5 orders would be a factor of 32. Fig. 5b at 100 Hz, −30 dBm, gives about 15.

**Literature.** None needed.

**Alternatives.** A different frequency or power might be meant, but none is stated and none shown gives 32.

**Standard practice.** Quote the ratio with power and frequency (P-11). The chosen pair uses hBN R3, the resonator with the largest and unsaturated loss (B-04); why it was chosen is not said (P-13).

**Strongest reading.** The select hBN resonator has 11 to 18 times the TLS noise of the select control.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 11
- **Would settle it:** A corrected number.
- **Summary:** The paper's own Fig. 11 gives 1.1 to 1.3 orders.

### E-04: mean TLS noise of the sets

**Claim (verbatim).** "the mean TLS noise component at 1 kHz and -30 dBm power at the fridge input (⟨n⟩ ∼ 104 ) is 4.65 × 10−18 and 8.16 × 10−19 , respectively." (Sec. III.D, p. 7)

**Internal evidence.** Only the two means are given; no per-resonator values, number of resonators or spread.

**Literature.** None cited.

**Alternatives.** A mean can be set by one resonator such as hBN R3.

**Standard practice.** Show the distribution and count (P-3, P-13).

**Strongest reading.** Nothing beyond the stated numbers can be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.D
- **Would settle it:** A table of JTLS per resonator with uncertainties.
- **Summary:** The underlying per-resonator data are not shown.

### E-05: hBN noise larger by about one order

**Claim (verbatim).** "The hBN resonators have a larger TLS noise component contribution by roughly one order of magnitude to the on-resonance noise" (Sec. III.D, p. 7)

**Internal evidence.** The set means give 4.65e-18/8.16e-19 = 5.7 (0.76 orders); the plotted pair gives 18.

**Literature.** None needed.

**Alternatives.** Equal fridge power need not mean equal ⟨n⟩, since Qc and fR differ between chips.

**Standard practice.** Compare at equal ⟨n⟩ with spread (P-11).

**Strongest reading.** The hBN chip has higher TLS noise, about six times in the quoted means.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.D, Fig. 11
- **Would settle it:** Per-resonator noise at matched ⟨n⟩.
- **Summary:** The quoted means give a factor near six.

### E-06: hBN resonators switch, controls steady

**Claim (verbatim).** "most of the hBN resonators exhibit pronounced frequency switching, while the control resonators remain steady." (Sec. III.D, p. 7)

**Internal evidence.** Fig. 6b shows every plotted hBN resonator (six) with an Allan deviation that rises to 2e-8 to 5e-8 at long times, while the five controls stay near or below 1e-8 there. Two hBN and three control resonators are not plotted. Fig. 6a shows slow excursions in several hBN traces.

**Literature.** None needed.

**Alternatives.** The control was read through a different input chain (splitter and warm amplifier), which adds white noise; it does not explain a long-time excess on hBN.

**Standard practice.** Say why resonators are omitted and how the two chains differ (P-13, P-7).

**Strongest reading.** The claim as written, for the resonators plotted; discrete switching levels are not separately demonstrated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Summary:** Long-time excess is clear in the Allan deviation.

### E-07: Lorentzian-like Allan features

**Check.** Several hBN curves in Fig. 6b have peaks that monotonic white, flicker and random-walk terms cannot make. The paper says the Lorentzian fit is poor.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Peaked features are visible; the fit limitation is stated.

### E-08: correlation with Qi fluctuations

**Claim (verbatim).** "We observed a correlation between Lorentzian-like features in the Allan deviation of δf /f¯ and of the fractional Qi shift of the hBN resonators" (Sec. III.D, p. 7)

**Internal evidence.** No Qi timestream, plot or coefficient is shown.

**Literature.** None cited.

**Alternatives.** Fit cross-talk between fR and Qi would also correlate them.

**Standard practice.** Show the data and a coefficient (P-9).

**Strongest reading.** Nothing shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.D
- **Would settle it:** The Qi timestreams with their Allan deviations.
- **Summary:** Asserted without any data.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-05, E-06
- Registry changes made in this phase: none
