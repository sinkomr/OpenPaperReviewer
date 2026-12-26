# Group A: Cavity and apparatus

### A-01: Q0 ≥ 10^6 over 7.74–8.75 GHz

**Claim (verbatim).** "The cavity maintains an intrinsic quality factor Q0 ≥ 106 while tuning from 7.74 to 8.75 GHz" (Abstract)

**Internal evidence.** The paper shows no Q0 value measured in this campaign; it cites [17]. It states a linewidth of "about 5 to 35 kHz" (p. 2) and Qeff_L ≃ 0.7 QL. With Q0 = (1 + β1 + β2) QL, β1 ≤ 1, β2 ≃ 0.01 and QL = f/(0.7 Γ), a 35 kHz linewidth gives Q0 ≈ 6.3 × 10^5 (7.74 GHz) to 7.2 × 10^5 (8.75 GHz). If the 35 kHz were measured with the pulse tube off, Q0 would be lower still. So where the linewidth is at the top of the stated range, Q0 is below 10^6.

**Literature.** [C-001] measured Q0 ≳ 10^6 with the sliding mechanism over about 7.9–8.98 GHz, in another cryostat, falling to about 1.1 × 10^6 at its low-frequency end. With the sliding mechanism it has no point below about 7.9 GHz; a copper-spacer test at a 6 mm gap (about 7.87 GHz) gave Q0 about 8 × 10^6, several times the sliding-mechanism value near the same gap, and the sliding-mechanism values are falling at that end (Fig. 5b).

**Alternatives.** The broad linewidths could come from vibration broadening larger than the 0.7 factor, or β1 above 1 somewhere; the paper gives neither (β1 is said to be ≈1 or lower).

**Standard practice.** Q and β per scanned frequency would be shown (P-13).

**Strongest reading.** A closely related setup showed Q0 ≥ 10^6 from about 7.9 to 8.75 GHz; Q0 of this campaign, and below 7.9 GHz, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2, linewidth range and Qeff; C-001
- **Would settle it:** a plot of measured Q0 (or QL and β1) against frequency for this campaign.
- **Summary:** Source measurements stop near 7.9 GHz; stated 35 kHz linewidth implies Q0 below 10^6.

### A-02: ring-down Q0 over the full range

**Claim (verbatim).** "The intrinsic unloaded quality factor Q0, measured with the ring-down technique, exceeds QDM ∼ 106, the quality factor of the wave-like DM distribution [21], over the full explored frequency range [17]." (p. 2)

**Internal evidence.** None beyond the citation.

**Literature.** In [C-001] the ring-down (pulsed RF) points span gaps of about 1.0–4.2 mm, roughly 8.2–8.8 GHz. The VNA points reach about 7.9 GHz. This search extends to 7.74 GHz. So the source does not report ring-down values over the explored range. [21] (Turner 1990) concerns the signal width and modulation (abstract only, C-010).

**Alternatives.** Unpublished ring-down data may exist; none is shown.

**Standard practice.** P-8, P-13.

**Strongest reading.** Ring-down Q0 > 10^6 was reported over about 8.2–8.8 GHz; with VNA data (pulse tube off), Q0 ≳ 10^6 over about 7.9–9.0 GHz. Nothing opened shows a ring-down value below 10^6, so the claim is narrowed, not contradicted. [C-001] also has a copper-spacer point of about 8 × 10^6 near 7.87 GHz and simulations down to 7.5 GHz, but neither is a ring-down measurement with the sliding mechanism.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; paper: p. 2
- **Would settle it:** ring-down or reflection measurements down to 7.74 GHz.
- **Summary:** Cited ring-down data exceed 10^6 but cover only about 8.2–8.8 GHz of the explored range.

### A-03: earlier demonstration over more than 1 GHz

**Check.** [C-001] Fig. 5 reports about 7.9–9.0 GHz with the sliding mechanism and Q0 ≳ 10^6 (lowest about 1.1 × 10^6), which is what the sentence says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the cited work's Fig. 5.

### A-04: TM010 tuning from 7.7 to 9.0 GHz

**Claim (verbatim).** "enabling continuous tuning of TM010 mode the from 7.7 to 9.0 GHz." (p. 1)

**Internal evidence.** Fig. 2 shows TM010 from 8.77 ± 0.01 to 7.735 ± 0.01 GHz over the whole travel; the line starting near 9.0 GHz is TM011.

**Literature.** [C-001] reaches about 9.0 GHz in its setup, but only down to about 7.9 GHz.

**Alternatives.** The travel used for Fig. 2 may start from a gap larger than zero; this is not stated.

**Standard practice.** P-8.

**Strongest reading.** In this apparatus, TM010 was tuned from 7.74 to 8.77 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-001
- **Would settle it:** a statement of the gap range of this installation.
- **Summary:** Fig. 2 shows TM010 topping out at 8.77 GHz, not 9.0.

### A-05: 40 mK minimum temperature

**Check.** A reported thermometer reading; no data shown, nothing inconsistent. The search ran at 3.0 K, so nothing rests on it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Routine reported value.

### A-06: Qeff ≃ 0.7 QL

**Check.** Reported comparison with the pulse tube on and off, with no data shown. Qeff is said to be measured directly and used in the analysis, so the limits do not rest on the factor itself.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Routine reported measurement.

### A-07: coupling close to 1

**Check.** Reflection fits every 5 MHz are described and the exception (0.5 at 8.55 GHz) is stated. No figure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reported calibration with method described.

### A-08: no mode crossings

**Check.** Fig. 2, enlarged, shows four separate, roughly parallel lines. The map is coarse, so very weak modes invisible in L1–L3 transmission are not excluded.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 2.

## Group A summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
