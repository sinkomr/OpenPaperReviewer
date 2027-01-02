# Phase 3: Group C, Transport measurements

### C-01: Resistivity peak at 90 K

**Check.** Fig. 4a peaks at ≈90 K. Current direction and geometry are not stated (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** The peak is plainly at about 90 K.

### C-02: Lifshitz-transition attribution

**Claim (verbatim).** "This peak is attributed to a temperature-induced Lifshitz transition, where the Fermi level shifts across the Dirac point, leading to a crossover in the dominant carrier species[34]" (§III.C)

**Internal evidence.** No temperature-dependent Hall or thermopower data are shown, so no carrier crossover is observed in these crystals.

**Literature.** ARPES [18] [C-004] reports a temperature-induced Lifshitz transition (at ≈135 K, Tp of its crystals), and [12] observes a Hall sign change near Tp ≈ 95 K [C-001]. The preprint of [34] reports Tp ≈ 60 K and a 3D Dirac band, and does not attribute the peak to a Lifshitz transition; its 'Lifshitz transition' is a change of contour topology with binding energy [C-003]. Ref. [26] offers a rival bipolar-conduction account [C-002].

**Alternatives.** Bipolar conduction with anisotropic carriers [26].

**Standard practice.** Hall data against temperature.

**Strongest reading.** The peak is consistent with the carrier crossover reported for comparable crystals.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-003; C-004
- **Would settle it:** ρxy(B) from 2 to 200 K on the measured crystal, and citing [18] for the mechanism.
- **Summary:** An established reading for similar crystals, but not tested here and not shown by the cited preprint of [34].

### C-03: Clear SdH oscillations

**Claim (verbatim).** "high quality ZrTe5 single crystals enabling clear quantum oscillations in electrical transport" (title; §III.C; Fig. 4b)

**Internal evidence.** Fig. 4b has maxima at ≈0.38, 0.61 and 1.6 T and a deep minimum at 1.02 T (0.02 against 0.35 mΩ cm). 1/B of the maxima, 2.63, 1.64 and 0.625 T−1, are spaced by ≈1.0 T−1: a frequency near 1 T (my estimate).

**Literature.** Ref. [12] finds B_F = 1.18 ± 0.02 T for B along b [C-001], close to this.

**Alternatives.** Non-oscillatory magnetoresistance cannot produce a drop by a factor of about 11 (0.225 to 0.02 mΩ cm) followed by a recovery to 0.35 mΩ cm.

**Standard practice.** A fan diagram and frequency would be expected (P-10); the existence of the oscillations does not depend on them.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b; C-001
- **Summary:** Large ρxx oscillations, roughly periodic in 1/B, are visible.

### C-04: More than three sets of oscillations

**Claim (verbatim).** "More than three sets of SdH oscillations in ρxx can be well observed below 2 T" (§III.C; Fig. 4b)

**Internal evidence.** Maxima at ≈0.38 (a weak shoulder), 0.61 and 1.6 T; minima or steps at ≈0.47 and 1.02 T. No background subtraction, derivative or fan diagram is shown that would reveal more.

**Literature.** Ref. [12] shows more oscillations below 0.4 T for B along b [C-001].

**Alternatives.** Small ripples in the trace are at noise level.

**Standard practice.** Index the extrema on a fan diagram (P-10).

**Strongest reading.** About two full periods are visible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** −d²ρxx/dB² against 1/B with indexed extrema.
- **Summary:** The trace shows three maxima and two clear minima, about two periods.

### C-05: Remarkably low onset field

**Claim (verbatim).** "magnetotransport measurements reveal a remarkably low Shubnikov-de Haas oscillation onset field (Bint ≈ 0.38 T)" (abstract; §III.C; §IV)

**Internal evidence.** Fig. 4b shows the first identifiable feature near 0.38 T, a weak shoulder. No onset criterion is given.

**Literature.** Ref. [12], cited by the paper, states in its preprint that for B along b 'the oscillation can be discerned at Bint ~0.067 T' at 1.5 K, and its Fig. 2a shows resolved peaks near 0.3 and 0.4 T [C-001]. The published version was not opened. No comparison with any onset field is made in the paper.

**Alternatives.** Onset depends on temperature, noise, frequency and background treatment. With F ≈ 1 T only Landau indices of about 3 or less lie above 0.38 T, so the onset is not a precise mobility measure. Taken as µ_q ≈ 1/B_int it gives ≈2.6 × 10^4 cm2/Vs.

**Standard practice.** A superlative needs a stated criterion and a comparison (P-6).

**Strongest reading.** SdH oscillations are visible from about 0.38 T, a low field in absolute terms, higher than the best cited for ZrTe5.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b; C-001
- **Would settle it:** Derivative or background-subtracted ρxx at low field with a stated criterion, compared with published onsets.
- **Summary:** Oscillations from about 0.38 T are seen, but ref. [12] reports a much lower onset in ZrTe5 for the same field direction.

### C-06: Ultra-low carrier density

**Claim (verbatim).** "we extract the density n = 9.20 × 1016 cm−3" (§III.C; Fig. 4c)

**Internal evidence.** Slope ≈6.7 mΩ cm/T gives n = 1/(e R_H) = 1/(1.602e-19 × 6.7e-5) = 9.3 × 10^16 cm−3, reproducing the value. The curve is steeper near zero field: ≈10 mΩ cm/T within ±0.1 T and ≈13 within ±0.05 T (digitized from the figure, about ±20 %), giving an apparent 5–6 × 10^16 cm−3.

**Literature.** Ref. [12] extracts n and µ from Hall data shown over ±0.1 T [C-001].

**Alternatives.** The low-field bend may be a second high-mobility carrier, an anomalous Hall term (reported in ZrTe5) or mixing of ρxx.

**Standard practice.** State geometry, fit model and uncertainty; fit a multicarrier model or show that the bend is negligible (P-11).

**Strongest reading.** n is of order 5 × 10^16 to 10^17 cm−3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; C-001
- **Would settle it:** A two-carrier (plus anomalous) fit of σxy and σxx with uncertainties.
- **Summary:** Order of magnitude is sound; the single-slope value depends on the fit window.

### C-07: Ultra-high mobility

**Claim (verbatim).** "ultra-high mobility of 5.58 × 105cm2V−1s−1" (abstract; §III.C; §IV)

**Internal evidence.** µ = R_H/ρ0 = 6.7e-5/1.2e-6 = 56 m2/Vs uses ρ0 = 0.12 mΩ cm from Fig. 4b. Fig. 4a gives ≈0.085 mΩ cm at low temperature for the same quantity, which gives 7.9 × 10^5. With the ±0.1 T Hall slope and 0.12 mΩ cm it is ≈8 × 10^5. The paper states neither which crystal or temperature Fig. 4a and 4b correspond to jointly, nor why they differ by 40 %.

**Literature.** Fig. 1d of [12] (preprint) shows µ ≈ 5 × 10^5 cm2/Vs at 1.5 K [C-001], although its text says about 10^5.

**Alternatives.** Different crystals, contacts or cooldowns for Fig. 4a and 4b; magnetoresistance admixture; multicarrier transport.

**Standard practice.** Dimensions, current direction, uncertainty, fit model and several crystals (P-2, P-3, P-9).

**Strongest reading.** A Hall mobility of several times 10^5 cm2/Vs, in the range reported for good ZrTe5.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a-c; C-001
- **Would settle it:** Geometry with uncertainties, a multicarrier fit, and one crystal's ρxx(T) and ρxx(B) shown to agree.
- **Summary:** Follows from Figs. 4b and 4c, but other readings of Fig. 4 give about 8 × 10^5; no uncertainty; comparable to earlier ZrTe5.

### C-08: Kink in the magnetoresistance at 1.3 T

**Claim (verbatim).** "a kink is observed in the magnetoresistance near B ≈ 1.3 T" (§III.C)

**Internal evidence.** Fig. 4b climbs steadily from the 1.02 T minimum to the 1.6 T maximum with no kink at 1.3 T. The bend near 1.1–1.5 T is in ρxy (Figs. 4c, 4d), and the conclusion calls it 'a distinct Hall resistivity signature'.

**Literature.** Not needed.

**Alternatives.** A derivative might show an inflection near 1.2–1.3 T, which is not a kink and is not shown.

**Standard practice.** Text and figure should name the same quantity (P-7).

**Strongest reading.** The Hall slope changes between about 1.1 and 1.5 T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b; Fig. 4c; §IV
- **Would settle it:** Say 'Hall resistivity', or show the derivative of ρxx that is meant.
- **Summary:** ρxx rises smoothly through 1.3 T; the slope change is in ρxy.

### C-09: Quantum limit at 1.3 T

**Claim (verbatim).** "access to the the quantum limit at B ≈ 1.3 T" (abstract; §III.C; §IV)

**Internal evidence.** No frequency, fan diagram or criterion is given. From Fig. 4b, F ≈ 1 T. The last ρxx maximum is at 1.6 T, and 1.3 T lies on its rising flank. The Hall bend near 1.1–1.5 T is the only marker offered.

**Literature.** In [12] (preprint) the extreme quantum limit is reached at ≈1.3 T, where that sample's last ρxx maximum (≈1.25 T) lies [C-001]. By the same reading the corresponding field here would be nearer 1.6 T.

**Alternatives.** The 1.02 T minimum and 1.6 T maximum may be different Landau or spin-split levels; without ρxx above 2 T the assignment is open.

**Standard practice.** Fan diagram and ρxx to high field (P-10). Fig. 4d shows the instrument was run to 8 T.

**Strongest reading.** These crystals approach the quantum limit at a field of order 1–2 T.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b-d; C-001
- **Would settle it:** ρxx(B) to 8–14 T at the b-axis orientation with a Landau fan diagram.
- **Summary:** A low oscillation frequency puts the quantum limit within a few tesla, but the field is not determined and no index analysis is shown.

### C-10: Feature persists on tilting; robust quantum limit in a 3D Dirac semimetal

**Claim (verbatim).** "This feature persists when the magnetic field is tilted from the out-of-plane direction (b-axis) toward the in-plane direction (c-axis), suggesting the robustness of the quantum limit in this 3D Dirac semimetal" (§III.C; Fig. 4d)

**Internal evidence.** The shoulder moves from ≈1.4–1.6 T at large angle to ≈2.5 T at ±30° and is not identifiable near 0°. Fig. 4d is ρxy, not magnetoresistance. ρxy at 0° (in-plane field) is not zero, which is not discussed.

**Literature.** Ref. [12] finds ρxy depending on the perpendicular field component, and concludes a weak-TI (gapped) phase from Berry phases [C-001].

**Alternatives.** Scaling of the feature with B sin θ follows from any strongly anisotropic Fermi pocket.

**Standard practice.** Plot against the perpendicular component; no Dirac-semimetal test is made here.

**Strongest reading.** A Hall shoulder that scales roughly with the out-of-plane field component.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Would settle it:** Feature field against angle, with a fit, and ρxx data.
- **Summary:** The Hall shoulder moves to higher field on tilting and fades near in-plane; neither robustness nor a Dirac semimetal follows.

## Group C summary

- Verdicts: 2 Supported, 6 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-05, C-07, C-09
- Registry changes made in this phase: none
