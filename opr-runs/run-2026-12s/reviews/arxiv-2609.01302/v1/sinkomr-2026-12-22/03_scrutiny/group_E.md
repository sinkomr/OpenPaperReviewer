# Group E: Torque values and normalization

### E-01: Similar magnitude as Pt

**Claim (verbatim).** "Depending on the stack order, the measured DL torque is overall of a similar magnitude as in our Pt(8)/CoFeB(3) reference sample." (p. 7)

**Internal evidence.** Extracted B_DL/E: 10-33 (Co/Gd/Cr) and 10-54 plus one 200 (Cr/Gd/Co), against 43 and 32 for the Pt pair (10^-9 T m/V).

**Literature.** Not needed.

**Alternatives.** Part of the Cr-stack values may be thermal (D-01).

**Standard practice.** As D-01.

**Strongest reading.** The fitted coefficients are of the same order as Pt's; that they are torques of that size is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 8a
- **Would settle it:** the control of D-01.
- **Summary:** Order of magnitude holds for the fitted values only.

### E-02: "500 % larger" outlier

**Claim (verbatim).** "An outlier in the more intermixed Cr / Gd / Co series displays a 500 % larger DL torque compared to the reference." (p. 7)

**Internal evidence.** 200.3/42.7 = 4.69, that is 4.7 times as large, or 370 % larger. "More intermixed" is not shown structurally.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** P-10.

**Strongest reading.** The outlier is about 4.7 times the reference in B_DL/E.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8a
- **Would settle it:** correcting the figure.
- **Summary:** The paper's own values give 370 % larger.

### E-03: DL contribution keeps its sign, FL changes

**Claim (verbatim).** "upon reversing the stack order, the FL contribution changes sign, whereas the DL contribution does not change sign within the harmonic Hall measurements." (Abstract)

**Internal evidence.** All 12 B_DL/E values in Fig. 8a are positive and all B_FL/E values change sign between the series (Fig. 8b). The Pt pair reverses (D-02).

**Literature.** The same non-reversal of the DL-like signal between Cr/Co and Co/Cr is reported independently [C-001].

**Alternatives.** The wording is limited to what the harmonic Hall analysis returns, so artefact explanations bear on F-02 and not on this statement.

**Standard practice.** Raw scans for both orders would let a reader confirm the sign (P-1); one sample of one order is shown.

**Strongest reading.** The claim as written, as a statement about the extracted contribution.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a,b; C-001
- **Summary:** The extracted DL-like term keeps its sign at every thickness.

### E-04: FL torque changes sign

**Check.** Fig. 8b,d: Cr/Gd/Co positive (8-16), Co/Gd/Cr negative (−9.5 to −15), as an Oersted-dominated FL term requires. The FL term is separated by its own angular and field dependence.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Sign reversal at every thickness.

### E-05: Ms used in the alloy model

**Claim (verbatim).** "we assume the alloy model with tFM = tCo + tGd… and Ms from the SQUID data for each tGd normalized to the same thickness." (p. 8)

**Internal evidence.** ξ_alloy/ξ_naive equals the ratio of areal moments, so Fig. 8 reveals the moments used. Co/Gd/Cr: they are exactly the "Ms SQUID @ RT" saturation values of Fig. 6 (e.g. 375 kA/m at 4 nm). These differ from Fig. 3, which is measured at 50 mT and is not Ms. Cr/Gd/Co: no saturation values are tabulated. Implied Ms for t = 0-5 is about 1050, 440, 340, 300, 120, 100 kA/m against 1013, 630, 320, 267, 125, 77 at 50 mT (Fig. 3a); at 5 nm the 300 K loop (Fig. 4a) gives 100-115 up to 1 T, which supports the value used. At 1 nm the value used is 30 % below even the 50 mT moment.

**Literature.** The areal moment is the right input [C-004].

**Alternatives.** Separate high-field loops for Cr/Gd/Co, not shown; an error at 1 nm.

**Standard practice.** One tabulated Ms per sample (P-15).

**Strongest reading.** Saturation values from SQUID were used, as stated, for Co/Gd/Cr; those for Cr/Gd/Co are not shown, and the 1 nm one looks inconsistent with Fig. 3a.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a, 4a, 6, 8c
- **Would settle it:** a table of Ms per sample as used in Eq. 6.
- **Summary:** Co/Gd/Cr uses the Fig. 6 values; Cr/Gd/Co values are not shown and the 1 nm one looks inconsistent.

### E-06: Factor between the models

**Claim (verbatim).** "The difference between the two magnetic layer models amounts to more than a factor of two in the Co / Gd / Cr sequence and up to a factor of five in the Cr / Gd / Co sequence…" (p. 8)

**Internal evidence.** From Fig. 8c,d the largest naive/alloy ratios are 2.15 (Co/Gd/Cr, 5 nm) and 3.94 (Cr/Gd/Co, 5 nm). Alloy values are never larger.

**Literature.** Not needed.

**Alternatives.** The 50 mT moments of Fig. 3d would give 4.7, so the text may rest on a different data set from the figure.

**Standard practice.** P-10.

**Strongest reading.** Up to about a factor of two and four.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8c,d
- **Would settle it:** stating which Ms values the factor refers to.
- **Summary:** Figure shows at most about four, not five.

### E-07: Alloy (areal moment) description is the better one

**Claim (verbatim).** "A naive analysis based on a fixed Co thickness substantially overestimates the DL torque efficiency, whereas an alloy model… provides a more physically meaningful description." (Conclusion)

**Internal evidence.** Eq. 6 needs Ms t, the areal moment. The alloy model uses the measured total; the naive model ignores the Gd moment that Figs. 3 and 6 show. The size of the overestimate depends on the Ms used (E-05).

**Literature.** [16] uses the areal moment for the same reason [C-004].

**Alternatives.** None material.

**Standard practice.** P-15.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 6, Figs. 3, 8; C-004
- **Summary:** Using the measured areal moment is correct.

### E-08: Co/Gd/Cr extremum near the Pt value

**Claim (verbatim).** "This sequence also shows a clear extremum in ξDL at tGd = 2 nm, which reaches nearly the same value as the Pt/CFB reference sample." (p. 8)

**Internal evidence.** 3.6 (alloy, about ±0.5) against 1.9 and 2.2 at 1 and 3 nm, and 4.1 for Pt (10^5 Ω^-1 m^-1).

**Literature.** Comparable peak in [16] [C-004].

**Alternatives.** Thermal term divided by a small R_AHE (F-01).

**Standard practice.** Uncertainty including R_AHE and Ms (P-2).

**Strongest reading.** The extracted value peaks at 2 nm near the Pt value; its identification as torque efficiency is open.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Figs. 5, 8c; C-001
- **Would settle it:** the control of D-01.
- **Summary:** The number is as plotted; its meaning depends on the untested thermal model.

### E-09: Cr/Gd/Co(5) exceeds Pt

**Claim (verbatim).** "Within this framework, the largest DL torque efficiency is observed for the Cr(10)/Gd(5)/Co(3) stack, exceeding the Pt/CoFeB reference." (Conclusion)

**Internal evidence.** Plotted: 4.87 against 4.08 ×10^5 Ω^-1 m^-1, a 19 % margin. The Ms used (about 100 kA/m) agrees with the 300 K loop of Fig. 4a at low field, so Ms does not by itself remove the margin. B_DL/E here is 4 times the neighbouring sample's, near a compensation point (about 250 K) with a small moment that rises with field (Fig. 4a). R_AHE and B_sat of this series, the measurement temperature and any slope fit beyond Fig. 2b are not given. The error bar reflects device scatter only.

**Literature.** Orbital torques in Gd-Co alloys depend strongly on Gd content and temperature [C-007, abstract].

**Alternatives.** Small R_AHE magnifying a thermal term; Joule heating toward compensation.

**Standard practice.** Uncertainty budget and temperature control (P-2, P-9, P-13).

**Strongest reading.** The fitted coefficient of this sample gives an efficiency at or above the Pt reference; that it is a torque efficiency of that size is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Figs. 2b, 4a, 8; C-001
- **Would settle it:** R_AHE and temperature for this device, a wide-field fit and a thermal control.
- **Summary:** The excess over Pt rests on an untested thermal model, with R_AHE and temperature unstated.

### E-10: Consistent with Sala et al.

**Claim (verbatim).** "Our results on the Co/Gd/Cr sequence are fully consistent with the previous observation by Sala et al…" (p. 8)

**Internal evidence.** Peak 3.6 at 2 nm and 1.1 at t = 0.

**Literature.** [16] Fig. 5: Co(2)/Gd/Cr(9) from about −1.0 to −3.2 at 3 nm [C-004]. [16] reverses the sign for ferromagnet-below-source stacks; this paper's Co/Gd/Cr, plotted positive, has the sign opposite to its Pt-on-top reference, so the signs agree once that convention is applied. The paper does not state it.

**Alternatives.** Not applicable.

**Standard practice.** State the sign convention.

**Strongest reading.** Magnitudes and trend agree; peak position differs, which the paper says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004
- **Summary:** Agrees with the published curve after the sign convention.

## Group E summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-09
- Registry changes made in this phase: none
