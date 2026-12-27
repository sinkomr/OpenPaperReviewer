# Group B

### B-01: 25 nΦ0 flux sensitivity

**Claim (verbatim).** "Above the 1/ f noise knee of 2 kHz, our sensors show flux sensitivity as good as 25 nΦ0 Hz−1/2" (abstract)

**Internal evidence.** Reading Fig. 2f, the lowest point, near (125 nm, 4.4 nT), gives 26 nΦ0 (±15 %), so the value is plotted. Its spectrum is not among Fig. 2d,e. The caption says all Fig. 2f values are taken at about 1.5 kHz, below the stated 2 kHz knee. Noise is divided by (∂It/∂B) taken from static sweeps (Fig. 2c); the paper does not say whether an ac calibration was used.

**Literature.** Ref. 6 reports 42 nΦ0 [C-002].

**Alternatives.** If the point was biased where the response rolls off (Fig. 4f), a static calibration overstates the transfer function and understates the noise: by about 1.1–1.4 at the 1.5 kHz extraction frequency and up to about 2 at a few kHz on the sensor tested in Fig. 4f. The paper itself advises calibrating at the measurement frequency (p. 5).

**Standard practice.** Quote the spectrum, bias point and ac calibration of the best device with an uncertainty (P-2, P-4, P-8).

**Defence considered.** The Fig. 2 caption speaks of a "calibrated transfer function" and p. 5 warns against static calibration, but neither states how Fig. 2 was calibrated; p. 3 describes a numerically extracted (static) one. Extraction below the knee can only raise the noise and does not favour the claim's value.

**Strongest reading.** One sensor gave about 25 nΦ0 at 1.5 kHz under the authors' calibration, whose frequency is not stated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 caption, p. 2; Fig. 4f and p. 5
- **Would settle it:** The best sensor's noise spectrum with its transfer function measured by an ac field at the same frequency.
- **Summary:** value is plotted, but the frequency of the transfer-function calibration is not stated

### B-02: a few nT for 150 nm tips

**Check.** 25 nΦ0 over a 150 nm loop is 2.9 nT, so the conversion is right. Fig. 2f shows points near 150–170 nm between about 3 and 13 nT: the best tips reach a few nT, typical ones are higher. The calibration caveat of B-01 applies to the value.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f
- **Summary:** arithmetic and Fig. 2f agree with the best 150 nm tips

### B-03: white floor range

**Check.** Fig. 2d,e show floors of about 1.3–8 nT and 30–180 nΦ0 for the five sensors, matching the quoted ranges. The full set of 47 spans a wider range (about 26–340 nΦ0).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d,e
- **Summary:** matches the plotted spectra

### B-04: size-independent floor

**Claim (verbatim).** "we demonstrate a low, size-independent white noise floor" (p. 5)

**Internal evidence.** Fig. 2f shows 47 sensors (p. 3) against flux isograms. Flux noise runs from about 26 nΦ0 (125 nm) to about 340 nΦ0 (202 nm), a factor of 13; at 150–170 nm alone the spread is about 4. No fit, correlation or binned value is given. Temperatures from 100 mK to above 2 K are mixed.

**Literature.** Faoro and Ioffe discuss size independence of 1/f noise, not of the white floor [C-007].

**Alternatives.** A weak size dependence (for example proportional to diameter) could be hidden under this scatter.

**Standard practice.** A fit of log noise against log diameter with its uncertainty (P-5, P-7).

**Strongest reading.** No diameter trend is visible by eye; any dependence is smaller than the device-to-device scatter.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2f
- **Would settle it:** A power-law exponent with confidence interval fitted to the 47 points.
- **Summary:** no trend visible, but a 13-fold scatter and no fit

### B-05: marginal gain over prior art

**Check.** Ref. 6 reports 42 nΦ0 [C-002]; 42/25 is 1.7. The comparison is modestly worded. Frequencies and calibration may differ between the two.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-002
- **Summary:** consistent with the cited value

### B-06: below 5 nT not reported before

**Claim (verbatim).** "…below 5 nT Hz−1/2, which has not been previously reported" (p. 3)

**Internal evidence.** Fig. 2f itself shows a literature planar point near 1 nT at 800 nm, so the statement can only mean nSOTs.

**Literature.** Ref. 25 reports an nSOT of 350 nm with 1–3 nT/√Hz [C-004], and ref. 23 an indium SQUID of 141 nm at 4 nT/√Hz [C-003]. Both are cited by this paper.

**Alternatives.** Those values may come from tips of the same process; they are still earlier reports.

**Standard practice.** A priority claim should name what was searched (P-5).

**Strongest reading.** The paper gives a first statistical characterisation showing many large tips below 5 nT.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; C-004
- **Would settle it:** Removing or restricting the priority wording.
- **Summary:** two cited works already report nSOTs below 5 nT

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
