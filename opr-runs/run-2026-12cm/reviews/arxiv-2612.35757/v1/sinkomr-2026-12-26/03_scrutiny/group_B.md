# Phase 3: Group B

### B-01: correlated jumps exist

**Claim (verbatim).** "we show that a fraction of these trapping events result in correlated offset charge jumps on both quantum dots."

**Internal evidence.** Fig. 7 has a peak of about 39 at zero shift above a local level of about 13–19 at shifts of a few hundred ms. Fig. 6: the dark-blue count is about 45 at 20 ms; its slope beyond the knee (about 0.95 per ms between 20 and 100 ms) gives an extrapolated intercept of about 26. Both indicate an excess of roughly 20–25 events over chance. Fig. 3 gives 29 same-sign pairs in the light and 3 in the dark.

**Literature.** Wilen et al. found correlated charge jumps on superconducting qubits [C-002]; Lou et al. find highly correlated jumps in a Si/SiGe device under gamma irradiation [C-009].

**Alternatives.** Accidental coincidences: present and large (see B-06). Cross-talk: removed by a cut on a line (B-02); residual same-sign cross-talk is not expected from the stated capacitive mechanism, which gives opposite sign. Common-mode electrical or optical disturbance at pulse edges: not tested.

**Standard practice.** P-22, P-23: the excess is shown but not subtracted or given an uncertainty.

**Strongest reading.** Some light-induced jumps occur together on both sensors more often than chance. The size of that fraction is judged in B-06.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 6, 7
- **Summary:** An excess of same-time jumps over chance is visible, though smaller than the raw count.

### B-02: cross-talk removal

**Claim (verbatim).** "We find that there is cross-talk between both feedback loops for large jumps on one dot. ... We identify and exclude anti-correlated jumps due to cross-talk"

**Internal evidence.** Gray points lie near the two cross-talk lines. The acceptance window, the measured coefficient per pair and the number removed are not stated; Fig. 6 suggests about 120 cross-talk coincidences against about 45 others.

**Literature.** None.

**Alternatives.** Real anti-correlated events near the line are removed; cross-talk outliers remain among the 11.

**Standard practice.** P-11, P-20, P-23: state coefficient, window, count, and show robustness.

**Strongest reading.** Most cross-talk artefacts are removed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 3
- **Would settle it:** Measured cross-talk coefficient per pair and counts against cut width.
- **Summary:** The cut is plausible but its width and validation are not given.

### B-03: 20 ms window

**Claim (verbatim).** "We choose 20 ms as the timing allowance window for identifying two events as coincident."

**Internal evidence.** The light-blue curve has a clear knee at 20 ms. The dark-blue curve's change of slope there is weaker and it keeps rising at about 1 count/ms, the signature of accidentals. The text does not say whether 20 ms is the half-width or the full width, and the caption calls the gray line black.

**Literature.** None.

**Alternatives.** A narrower window would lower accidentals.

**Standard practice.** P-9, P-11.

**Strongest reading.** 20 ms is a reasonable timing tolerance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. B, Fig. 6
- **Would settle it:** Timing-difference histogram of coincident jumps with flat background.
- **Summary:** The window is located at the cross-talk knee; the chance fraction it admits is not stated.

### B-04: test against chance

**Claim (verbatim).** "We verify that the simultaneous jumps observed are not due to random coincidence by performing an autocorrelation of our time series data"

**Internal evidence.** The method is a time-shifted cross-correlation. It shows a maximum at zero, but the counts at nearby shifts (about 13–19) are around 40–50% of the peak (about 39). The text does not say whether cross-talk pairs are included (the peak is well below the roughly 165 total coincidences of Fig. 6, so probably not), and no background is subtracted anywhere.

**Literature.** Wilen et al. count coincidences against a window and quote rates with an accidental background considered [C-002].

**Alternatives.** Accidentals explain about a third to a half of the zero-shift count.

**Standard practice.** P-22: quote excess = observed − background with uncertainty.

**Strongest reading.** The two sensors' jump times are correlated; a substantial part of individual coincidences is random.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7, App. C
- **Would settle it:** Publish the zero-shift count, local background and difference for each pair.
- **Summary:** The shifted-time test shows an excess, not that the listed coincidences are non-random.

### B-05: elevated background regions

**Claim (verbatim).** "There is a background correlation rate corresponding to random coincidences, and this rate is elevated if tshift corresponds to the time between laser illuminations. In Fig. 7, these regions are when 0 < tshift < 1000ms and 1100ms < tshift < 1200ms."

**Internal evidence.** Fig. 7 shows the elevated background around zero (roughly ±1 s) and again from about +10 to +11.5 s, one 11 s laser period later. It is flat at 1100–1200 ms. The likely intended ranges are near 0–1000 ms and near 11000 ms.

**Literature.** None.

**Alternatives.** Typographical error.

**Standard practice.** P-16.

**Strongest reading.** Background is elevated when shifted pulses overlap laser-on periods.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Would settle it:** Corrected sentence.
- **Summary:** The stated shift ranges do not match the figure.

### B-06: 1.4% correlated fraction

**Claim (verbatim).** "We find an average fraction of 1.4% of measured ΔQ0 > 0 during the 1 s illumination period results in correlated jumps between two dot pairs at our 0.016 e sensitivity level"

**Internal evidence.** 26 same-sign positive pairs in Fig. 3 over all 1807 positive light jumps (both sensors) = 1.44%. Counted as the fraction of jumps that have a positive partner it is 52/1807 = 2.9%; per top-row jump 26/859 = 3.0%. No accidental subtraction: Fig. 6's slope implies about 19 accidentals among about 45 non-cross-talk coincidences (about 40%), and the local level of Fig. 7 gives about 13–19. With about 85% of jumps positive on each side, about 71.5% of random pairs are ++, so roughly 9–14 of the 26 are chance, leaving about 12–17, or 0.7–0.9% on the paper's definition. No uncertainty is given; counting alone is about ±5 on 26 (±0.3% of the fraction). Attributing all 11 mixed-sign pairs to chance would imply about 30 random ++ pairs, but it would also make almost every listed coincidence random, against the excess in Figs. 6 and 7 (B-01), so it is not used as an estimate.

**Literature.** None.

**Alternatives.** Accidentals; residual cross-talk.

**Standard practice.** P-3, P-15, P-22.

**Strongest reading.** The raw coincidence fraction is 1.4% (on a per-jump-over-both-sensors definition); the fraction due to common events is smaller, by our estimate about 0.7–0.9%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 6, 7
- **Would settle it:** Time-shifted background per pair and sign quadrant, subtracted, with Poisson errors.
- **Summary:** The arithmetic reproduces, but chance coincidences, roughly 40% of the count on Figs. 6 and 7, are not subtracted.

### B-07: dark coincidences

**Check.** At about 0.02 s^-1 dark rates, the expected number of chance pairs is well below 3. No printed figure shows the three events.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A stated count consistent with a low chance rate in the dark.

### B-08: anti-correlated as rearrangement

**Claim (verbatim).** "We hypothesize that the remaining 11 anti-correlated jumps that do not match this cross-talk signature arise from charge rearrangement"

**Internal evidence.** 11 mixed pairs against 29 same-sign pairs in the light. Independent jumps with 85% positive sign give 26.5% mixed: of about 19 accidentals (Fig. 6) that is about 5. The remaining 6 or so could be rearrangement or cross-talk that missed the cut; the data do not separate the two.

**Literature.** None.

**Alternatives.** Accidentals and cross-talk residue, neither excluded.

**Standard practice.** P-22.

**Strongest reading.** Some mixed pairs may be real; the data do not show it. The paper words this as a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 6
- **Would settle it:** Mixed-sign excess over the time-shifted background, and counts against cross-talk cut width.
- **Summary:** Chance explains about half of the 11 mixed pairs, and residual cross-talk is not excluded for the rest.

### B-09: each correlated pair is one charge

Not marked headline: the abstract and conclusions rest on the existence of correlated jumps (B-01) and on D-05, not on the attribution of every listed pair.

**Claim (verbatim).** "We interpret correlated jumps found within the top right and bottom left quadrants as being due to a single charge trapping nearby to both dots."

**Internal evidence.** Every same-sign pair is assigned to one charge. Figs. 6 and 7 indicate that roughly a third to a half of coincidences are random (B-06), and no test says which. The excess above the time-shifted background is different: carriers arriving independently during the same pulse are already part of that background, so a common origin within the 20 ms window is the natural reading of the excess, and Fig. 4a shows that one electron can shift two nearby dots.

**Literature.** Lou et al. attribute their correlated jumps to many traps filling per gamma event [C-009]; there one gamma event releases many carriers at once, unlike single absorbed photons spread over a 1 s pulse.

**Alternatives.** Accidentals for individual pairs; a trapping event that sets off a second charge.

**Standard practice.** P-8, P-22.

**Strongest reading.** Most same-sign pairs, statistically, probably share a single trapping event as their origin; which pairs, and so which heights, is not known.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 6, 7
- **Would settle it:** Excess over background by pair, and a joint (ΔQ_a, ΔQ_b) comparison with single-charge electrostatics.
- **Summary:** The excess over chance supports a common origin, but a large share of the listed pairs are chance coincidences.

### B-10: unequal heights imply a near interface

**Claim (verbatim).** "The majority of these correlated jumps are not 1:1 in height, consistent with the interpretation that the charges are trapped at a nearby interface."

**Internal evidence.** Top-row points are mostly far from 1:1. Random pairs would be too, and PS sits on the other side of the channel with different screening (Sec. II). No simulated joint distribution is compared.

**Literature.** [37] cited for the dislocation network; only its abstract was read [C-006].

**Alternatives.** Accidentals; different dot sensitivities; multiple charges.

**Standard practice.** P-8.

**Strongest reading.** The data do not favour a symmetric distant source for the pairs.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** Simulated ΔQ_PS against ΔQ_top for charges at each candidate depth, against background-subtracted pairs.
- **Summary:** Random pairs and unequal sensor lever arms give unequal heights too.

## Group B summary

- Verdicts: 2 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
