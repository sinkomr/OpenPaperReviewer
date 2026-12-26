# Phase 3: Group B, Out-of-plane loss and gain

### B-01: Two transitions in S21

**Claim (verbatim).** "Two distinct transitions are visible in the microwave transmission, suggesting two vortex populations." (p. 3, Fig. 2 left)

**Internal evidence.** The 2.5 GHz points in Fig. 2 (left) show a change of slope near 25–35 mT, which the two-sigmoid fit follows. Only this frequency is shown with data.

**Literature.** A two-film device (NbTiN strip, Nb ground plane) is a reasonable origin; [C-001] attributes losses in a similar stack to vortices in both films.

**Alternatives.** A single broad distribution of pinning strengths, or avalanches in the ground plane. Not tested, and the claim says only "suggesting".

**Standard practice.** Show data and residuals for more than one frequency (P-6).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 left
- **Summary:** A shoulder is visible in the one data set shown and the wording is tentative.

### B-02: Softening above the inflection

**Check.** The inset of Fig. 2 (left) shows a steep drop followed by a much flatter slope at higher frequency, and the paper offers saturation only as a possibility. No quantitative GR fit is shown, so the statement is a qualitative one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 inset
- **Summary:** The inset shows loss that softens above the inflection, as the text says.

### B-03: Onset field against frequency

**Claim (verbatim).** "We compare the shape of the curve to ω0 ∝ H −1 , and show a qualitative agreement with a decreasing ω0 with increasing applied field" (p. 3, Fig. 2 right)

**Internal evidence.** H1* falls from about 15.5 mT at 2 GHz to about 6 mT at 7–9 GHz. The red curve reads about 16 mT at 2 GHz and 5.8 mT at 10 GHz (±0.3 mT). A pure ω0 ∝ 1/H law through 16 mT at 2 GHz would give 16 × 2/10 = 3.2 mT at 10 GHz. The curve fits H = b + a/f instead: from the two end points a = (16 − 5.8)/(0.5 − 0.1) = 25.5 mT·GHz and b = 3.25 mT, and this reproduces the curve at 3 GHz (11.8 mT) and 4 GHz (9.6 mT). The offset b is not mentioned.

**Literature.** The cited studies [33]–[35] were not needed for this check.

**Alternatives.** The onset definition H1 − σ_H1 is a choice; H1 itself may scale differently.

**Standard practice.** Give the fitted function with all its parameters (P-6).

**Strongest reading.** The onset field falls with frequency, so a depinning frequency that falls with field is plausible; a 1/H law is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 right
- **Would settle it:** The fit function and parameters, and a power-law fit with the exponent free.
- **Summary:** The decrease is shown, but the plotted 1/H curve carries an offset of about 3 mT.

### B-04: Loss of gain out of plane

**Claim (verbatim).** "we find KTWPA gain vanishes in devices oriented perpendicularly to a field of 0.02 T" (Abstract)

**Internal evidence.** At fixed settings the gain at 0.02 T is about 0 dB or negative from 4 to 10 GHz (Fig. 4 top left), and the average over all settings is negative (bottom left).

**Literature.** The threshold is lower than the roughly 60 mT of the 340 nm device in [C-001]; a narrower strip admits vortices at higher field.

**Alternatives.** Trapped flux: Table III shows this chip went to 2.5 T on Jan. 6 and was not quenched, so the history may move the threshold.

**Standard practice.** A zero-field-cooled reference and the sweep direction (P-4, P-13).

**Strongest reading.** For the one perpendicular chip measured, with its field history, on/off gain is gone at 20 mT. The claim does not depend on the history for its truth as an observation; the threshold value may.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4 left
- **Summary:** On/off gain of the perpendicular device is about zero or below at 20 mT.

### B-05: Transmission at 20 mT

**Claim (verbatim).** "This is consistent with our bias-less microwave transmission measurements showing no transmission by 20 mT." (p. 4)

**Internal evidence.** Fig. 2 (left) at 20 mT: about −5 dB at 2.5 GHz, −9 dB at 3.0 GHz, −13 dB at 3.5 GHz and −20 dB at 5.0 GHz (±1 dB). The inset at 12 mT reads about −11 dB near 6 GHz.

**Literature.** Not needed.

**Alternatives.** "No transmission" may mean that loss at higher frequencies reaches the noise floor; no floor or data at 4–10 GHz and 20 mT are shown.

**Standard practice.** Quote the loss in dB (P-8).

**Strongest reading.** By 20 mT the line is strongly attenuating over much of the amplifier band.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2 left
- **Would settle it:** The unpumped |S21| from 4 to 10 GHz at 20 mT.
- **Summary:** Fig. 2 shows transmission reduced by about 5 to 20 dB at 20 mT, not absent.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
