# Group E: interpretation and significance

### E-01: width trend from lower threshold

**Claim (verbatim).** "The plateau efficiency increases as the wire width decreases, which we attribute to the lower energy threshold for hotspot formation in narrower microwires." (§4.2 p. 11)

**Internal evidence.** No measurement of threshold versus width. The argument sits uneasily with D-02: if internal efficiency is saturated for all three widths, every deposit that can fire the wire already does, and a lower threshold would not raise the plateau at equal fill factor. A threshold effect on plateau height would need part of the deposit spectrum to stay below threshold at all scanned currents, which is not saturation.

**Literature.** [27] (C-002) finds 75 % at 1 µm width, so 1 µm wires are not intrinsically limited to about 40 %.

**Alternatives.** Pixel and chip variation; different gap widths (substrate- or gap-hit contribution); critical-current constrictions.

**Standard practice.** An interpretation of this kind needs a threshold handle: temperature, I/I_sw, or a particle of different energy loss (P-9).

**Strongest reading.** Threshold may play a role; nothing shown isolates it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §4.2 p. 11, Fig. 8; C-002
- **Would settle it:** Plateau height versus width with several temperatures, or a model of the deposit spectrum and threshold that predicts the three values.
- **Summary:** no test of the mechanism, and it sits uneasily with the claimed saturation

### E-02: 10 nm threshold above typical deposit

**Claim (verbatim).** "the 10 nm-thick film has a higher energy threshold for hotspot formation that exceeds the typical deposited energy from 120 GeV hadrons, preventing the efficiency from saturating." (§4.2 p. 11)

**Internal evidence.** The paper offers this as one possible interpretation and states its assumption. Non-saturation (D-06) is what a higher threshold would give. No threshold or deposit estimate is made.

**Literature.** None checked for thresholds.

**Alternatives.** Switching current below the value needed (constrictions) would also give a rising curve.

**Standard practice.** An order-of-magnitude deposit and threshold estimate would be usual (P-9).

**Strongest reading.** A higher threshold in the thicker film is a plausible explanation of the missing plateau.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §4.2 p. 11
- **Would settle it:** Threshold estimate from T_c, resistance and bias, compared with a simulated deposit spectrum.
- **Summary:** plausible and hedged, but untested and with no estimate

### E-03: thicker film gains from path length

**Claim (verbatim).** "the higher efficiency of the thicker film would reflect the higher probability of an energy deposit in the microwire, owing to the longer path length of the hadron through the film." (§4.2 p. 11)

**Internal evidence.** Offered as one possible interpretation, with the assumption stated that the signal comes from deposits in the wire rather than the substrate (§4.2 p. 11); §5 says "may indicate". Doubling 5 to 10 nm at 0.41 µm raises the upper-range value only from about 19–22 % to 23–25 % (factor about 1.2). That does not rule the reading out, because the same picture gives the thicker film a higher threshold (E-02), which would offset part of a larger deposit probability.

**Literature.** [26] (C-001): 60 % fill-factor-normalized at 3 nm; [27] (C-002): 75 % at 4.7 nm; here about 40–55 % at 5 nm and 61 % at 10 nm. These do not follow thickness, but the devices differ in much else.

**Alternatives.** Energy from the substrate or a-Si/oxide layers (phonons, secondaries), which the paper's assumption sets aside; film properties that change with thickness.

**Standard practice.** A test needs a thickness series with other parameters fixed, or an energy-deposit simulation (P-9, P-11).

**Strongest reading.** A longer path raises the chance of a deposit in the wire and may contribute to the higher efficiency of the thicker film; the data do not isolate it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §4.2 p. 11, §5 p. 14, Fig. 8; C-001; C-002
- **Would settle it:** Several thicknesses from one recipe at matched I/I_sw, with a GEANT4-type simulation including the substrate.
- **Summary:** a hedged reading with a stated assumption; path length is plausible but not isolated

### E-04: thick and narrow is promising

**Claim (verbatim).** "These observations may indicate that combining thicker films with narrower microwires is a promising route toward higher efficiency for particle detection." (abstract)

**Internal evidence.** At fixed 0.41 µm the 10 nm sensor beats 5 nm (D-06), and at 5 nm the 0.41 µm sensor beats the wider ones (D-04). No device combines a thicker film with a narrower wire than 0.41 µm.

**Literature.** [27] (C-002) also suggested thicker films help, from a 3 to 4.7 nm comparison.

**Alternatives.** The gain may come from film properties other than thickness (E-03).

**Standard practice.** Stated with "may" (P-12).

**Strongest reading.** The two observed trends make it a reasonable direction to try.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 7, 8
- **Summary:** a hedged suggestion that follows from the measured ordering

### E-05: absolute, calibrated efficiency

**Claim (verbatim).** "The absolute and calibrated detection efficiency was measured for 120 GeV hadrons and compared across wire geometries" (§5 p. 14)

**Internal evidence.** Efficiency is counted against tracked particles, which is an absolute method. Only statistical errors are given. Fig. 7 shows a floor of 0.9–1.0 % (2.3–2.6 % fill-factor-normalized) out to |d| = 0.18 mm in all four sensors, about 250 times the dark-count accidental estimate; it is neither discussed nor subtracted. Fig. 8, Fig. 9 and the text differ by about 1 point (C-05, C-06, D-05). Track and amplitude cuts are not varied.

**Literature.** [26] (C-001) lists a systematic uncertainty and a smearing correction for its efficiencies.

**Alternatives.** The floor could be tracks matched to the wrong particle, noise passing the cuts, or real counts from particles outside the pixel.

**Standard practice.** A systematic budget and an off-sensor control value are usual for "calibrated" (P-21, P-25).

**Strongest reading.** Efficiencies were measured against a tracking reference with an accuracy of roughly 1 point.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, Fig. 8; C-001
- **Would settle it:** Give the systematic budget and explain or subtract the floor.
- **Summary:** measured against tracks, but with no systematic budget and an unexplained 1 % floor

### E-06: first simultaneous study

**Check.** A narrow priority statement about this combination of devices. Nothing opened in this run reports it earlier; no exhaustive search was made.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** narrow claim; nothing contrary found in the sources opened

### E-07: informs future trackers

**Check.** The measurements bear on SMSPD design for trackers, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** modest statement of relevance

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
