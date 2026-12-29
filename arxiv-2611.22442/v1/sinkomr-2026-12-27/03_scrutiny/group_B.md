# Phase 3: Group B, Methods and measured fields

### B-01: Powdering limits eddy heating; epoxy cannot buffer temperature on a microsecond scale.

**Claim (verbatim).** "The powder was mixed with Stycast 1266 epoxy … to suppress eddy-current heating and reduce temperature changes associated with the magnetocaloric effect during the STC pulses." (pp. 3–4)

**Internal evidence.** Asserted; no temperature estimate.

**Literature.** Ref. 4's authors limit eddy heating with plates under 0.1 mm thick [C-002].

**Alternatives.** The stated purpose has two parts. Small (45–63 µm) electrically separated particles do limit eddy currents. My estimate (calculation, sphere of radius a = 27 µm, resistivity 2 µΩ·m, dB/dt = 2–3×10^7 T/s for 5 µs): density 8000 kg/m³): p = a²(dB/dt)²/(10ρ) ≈ (1.5–3.3)×10^10 W/m³, about 10–20 J/kg, so a rise of about 2–6 K from 13 K. The second part is doubtful: the thermal diffusion length in epoxy over 5 µs is a few µm (assumed diffusivity 10^-7–10^-6 m²/s), much less than the particle size, so the matrix takes only a small part of the heat during the transformation.

**Standard practice.** P-19: no self-heating estimate or measurement.

**Strongest reading.** Powder in an insulating binder suppresses eddy heating.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Experimental methods; C-002
- **Would settle it:** a thermal estimate or thermometry for the powder–epoxy composite on the pulse timescale.
- **Summary:** Powdering limits eddy heating; epoxy cannot buffer temperature on a microsecond scale.

### B-02: Matches Fig. 1a.

**Check.** Fig. 1(a) shows these extrema within reading accuracy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a
- **Summary:** Matches Fig. 1a.

### B-03: Consistent with the rate traces.

**Check.** Fig. 1(b) gives STC rates of about 1–4×10^7 T/s and ND rates of about 3–9×10^3 T/s where the transformations occur.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Summary:** Consistent with the rate traces.

### B-04: Steps are visible in both, with a noisier STC signal.

**Check.** Steps are visible in Fig. 2(a) and 2(c). Notes: in Fig. 2(a) the positive-field arrows on the second loop point the wrong way, and the two branches differ at high field by up to about half the step height, which indicates an uncorrected background or drift that the paper does not mention (P-8, P-18).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Steps are visible in both, with a noisier STC signal.

### B-05: First-application fields agree with the Fig. 2b markers within 0.5 T.

**Check.** Markers in Fig. 2(b) read 38.8 and 13.8 T. The 1st-pulse peak is broad and flat-topped (about 34–43 T), so ±2–3 T is a fairer uncertainty than the three-figure value suggests.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Summary:** First-application fields agree with the Fig. 2b markers within 0.5 T.

### B-06: The text value 26.1 T disagrees with the Fig. 2b marker and peak at about 28 T.

**Claim (verbatim).** "During the second application, … decreases substantially … = 26.1 T" (p. 4)

**Internal evidence.** The text and Fig. 3 give 26.1 T. In Fig. 2(b) the inverted triangle for the second application sits at 28.2 ± 0.3 T (calibrated on the axis labels; the same calibration returns 38.8, −26.2, 13.8 and 14.4 T for the other markers, against 38.5, −26.1, 13.8 and 14.3 T in the text). The largest red dM/dH peak is also at about 28 T. 26 T lies on the low-field flank of that peak, just above a dip at about 25 T that separates it from a second peak near 22–23 T. The 26.1 T value coincides with the negative-field value of the first pulse.

**Literature.** None cited.

**Alternatives.** A value of 26.1 T could be the middle of the half-maximum range of the two red peaks taken together (the Fig. 3 bar runs about 23.5–28.5 T). The paper states that fields are peak positions, not midpoints, and marks 28 T. It could also be a transcription of the negative-field value; the paper does not allow this to be decided.

**Standard practice.** P-12 departs; P-3, P-9: no fit, window or uncertainty is given for a noisy, double-peaked derivative.

**Strongest reading.** The second-application increasing-field transformation lies between about 22 and 30 T, well below the first (about 38 T).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b marker and curve against p. 4 and Fig. 3
- **Would settle it:** the dM/dH trace as numbers with the peak-finding rule, and a corrected Fig. 2(b), Fig. 3 or text.
- **Summary:** The text value 26.1 T disagrees with the Fig. 2b marker and peak at about 28 T.

### B-07: Using the Fig. 2b marker gives about 44%, not 52%.

**Claim (verbatim).** "Thus, the hysteresis width at 13 K decreases by approximately 52% from the first to the second field application." (p. 4)

**Internal evidence.** (38.5 − 13.8) = 24.7 T; (26.1 − 14.3) = 11.8 T; 1 − 11.8/24.7 = 52%. The arithmetic is right. With the Fig. 2(b) marker, W2 = 28.2 − 14.3 = 13.9 T and the decrease is 1 − 13.9/24.7 = 44%.

**Alternatives.** The double-peaked red curve makes W2 depend on the choice of peak: taking 22.5 T would give 67%. The spread 44–67% is a measure of how poorly this one number is fixed.

**Standard practice.** P-4: no uncertainty on the percentage. The Fig. 3 bars are peak widths, not uncertainties. Taking their half-widths as errors (±2.5 T per field at 13 K, up to ±3.8 T at 97 K), W carries about ±3.5–4.3 T and each reduction about ±15–20 points (calculation, independent errors).

**Strongest reading.** The width at 13 K is roughly halved, with large uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-06
- **Basis:** paper: Fig. 2b; Fig. 4
- **Would settle it:** resolve B-06 and quote an uncertainty.
- **Summary:** Using the Fig. 2b marker gives about 44%, not 52%.

### B-08: ND fields match Fig. 2d and, to 0.3 T, ref. 19.

**Check.** Markers in Fig. 2(d) agree. The preprint of ref. [19] [C-001] gives 38.7 and 16.6 T for the first application, a 0.3 T difference that changes nothing.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d; C-001
- **Summary:** ND fields match Fig. 2d and, to 0.3 T, ref. 19.

### B-09: Arithmetic and ref. 19 agree.

**Check.** 39.0 − 16.8 = 22.2 T; 20.4 − 16.4 = 4.0 T; 1 − 4.0/22.2 = 82%. Ref. [19] Fig. 1(d) shows about 4–5 T at low temperature [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; C-001
- **Summary:** Arithmetic and ref. 19 agree.

### B-10: H-up falls by 10–13 T (STC) and 18.6 T (ND); H-down changes by 2 T or less.

**Check.** STC H↓ changes by +0.4 to +2.0 T, ND by −0.4 T; H↑ falls by at least 10 T even using the Fig. 2(b) marker.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** H-up falls by 10–13 T (STC) and 18.6 T (ND); H-down changes by 2 T or less.

### B-11: Trend is in the points; the paper says a maximum is not resolved.

**Check.** The rise (3–4 T) is within the bars; the next sentence says no distinct maximum is resolved. The fall to 156 K is larger than the bars.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** Trend is in the points; the paper says a maximum is not resolved.

### B-12: At 13 K the Fig. 2b marker gives about 10 T; the comparison with ND still holds.

**Claim (verbatim).** D↑,STC "is approximately 13 T at 13, 63, and 97 K, which is smaller than 𝐷↑,ND = 18.6 T at 4.2 K." (p. 5)

**Internal evidence.** From Fig. 3: 12.4, 13.1 and 12.9 T. With the Fig. 2(b) marker the 13 K value is 38.5 − 28.2 = 10.3 T. 18.6 = 39.0 − 20.4.

**Alternatives.** Covered in B-06.

**Strongest reading.** D↑,STC is about 10–13 T and below the ND value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-06
- **Basis:** paper: Fig. 2b; Fig. 3
- **Would settle it:** resolve B-06.
- **Summary:** At 13 K the Fig. 2b marker gives about 10 T; the comparison with ND still holds.

### B-13: Fig. 4 shows 22.9–25.2 T.

**Check.** Values read 24.7, 25.2, 24.4, 22.9 T (about 23–25 T). No uncertainties (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Fig. 4 shows 22.9–25.2 T.

### B-14: A large reduction is shown; the values span about 44–61%, with no uncertainties and the 13 K value in dispute.

**Claim (verbatim).** "Magnetic-field cycling reduces the hysteresis width by approximately 50–60%" (Abstract)

**Internal evidence.** Fig. 4: 1 − 11.8/24.7 = 52% (13 K), 1 − 11.7/25.2 = 54% (63 K), 1 − 9.6/24.4 = 61% (97 K). The 13 K value becomes 44% with the Fig. 2(b) marker (B-07). No curves are shown for 63 and 97 K, so those peak choices cannot be checked. No uncertainty is given; propagating the Fig. 3 half-widths gives roughly ±15–20 points (calculation in B-07).

**Literature.** ND data of ref. [19] show a larger reduction [C-001].

**Alternatives.** Heating: a second application started at the same nominal temperature compares like with like before the transition. Incomplete transformation or a different specimen state between shots is not reported.

**Standard practice.** P-3, P-16, P-18: no uncertainty, specimen count or background treatment.

**Strongest reading.** Cycling lowers the width substantially, roughly by half, between 13 and 97 K on a microsecond timescale.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: Fig. 2b; Fig. 4
- **Would settle it:** the STC derivative curves at all temperatures with fitted peak positions and uncertainties, and repeat shots.
- **Summary:** A large reduction is shown; the values span about 44–61%, with no uncertainties and the 13 K value in dispute.

### B-15: The second-pulse drop in H-up exceeds the peak-choice and width uncertainties.

**Check.** The fall of the increasing-field transformation between shots is at least 10 T at 13 K, and about 13 T at 63 and 97 K, against bars of 2–5 T; it is visible in the raw loops of Fig. 2(a). This holds whatever the outcome of B-06 and supports suppression "substantial" in the qualitative sense.

**Alternatives.** Temperature drift between shots cannot produce it: at 63 K a first-shot field is higher, not lower, than at 13 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 2b, 3
- **Summary:** The second-pulse drop in H-up exceeds the peak-choice and width uncertainties.

### B-16: 11.8 (or 13.9) T against 4.0 T.

**Check.** Holds for either 13 K value. The two data sets differ in temperature, instrument and possibly specimen form.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** 11.8 (or 13.9) T against 4.0 T.

## Group B summary

- Verdicts: 11 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06
- Registry changes made in this phase: none
