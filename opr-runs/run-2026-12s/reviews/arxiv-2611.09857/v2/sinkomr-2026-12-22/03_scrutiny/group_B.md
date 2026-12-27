# Phase 3: Group B, Zero-energy peak, pair momentum and temperature on/off

### B-01: Peak at zero energy at 8.5 K

**Claim (verbatim).** "Figure 3a reveals a striking feature at 8.5 K, with a sharp, well-defined peak in the two-electron energy distribution. The peak is centered at E1 = E2 = 0" (Results, p.3, Fig. 3a,c)

**Internal evidence.** Fig. 3c: central value 7.4 (68% band about 4-11), neighbours 2.9 and 2.5 at ±14 meV. Calculation: against a floor of 0.75, z^2 = (7.4 - 0.75)/0.75 = 8.9, z about 3.0, assuming Fig. 3c values are unrescaled P of one bin with Gaussian counting noise. If the cut integrates several bins the floor and z change. The paper's 68% bootstrap band (about 4-11) is well clear of the floor and, under the same noise model, slightly narrower than z = 3 predicts (about 3-13), so z of 3 to 4 is a fair range. Fig. 3a has other blobs of lower brightness, and the maps are interpolated.

**Literature.** A peak in pair energy is predicted [C-003, C-004].

**Alternatives.** A noise fluctuation: the central position was predicted, which limits the trials factor, but the energy zero itself is not documented (A-03).

**Standard practice.** P-12 not met: no counts or significance. No repeat cleave or run (P-8).

**Strongest reading.** An excess of about 3 to 4 standard errors at the origin bin at 8.5 K, in one dataset. The Fig. 4 data at 30 and 70 K also show a central maximum.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; paper: Fig. 3c; paper: p.3
- **Would settle it:** Signed excess in counts for the peak bin with its standard error, from an independent repeat, with the energy zero documented.
- **Summary:** A central P(2) excess of roughly three to four standard errors (review estimate) appears in one 8.5 K map; the paper quantifies neither its significance, its width nor its energy zero.

### B-02: Direction of the elongation

**Claim (verbatim).** "with intensity concentrated along the diagonal E− = E1 − E2 = 0." (Results, p.3, Fig. 3a)

**Internal evidence.** E- = 0 is the line E1 = E2, running lower left to upper right. The Fig. 3a blob and the Fig. 4a contours run upper left to lower right (E+ near 0), which is also what the paper reports as a larger E- width.

**Alternatives.** The sentence may have meant E+ = 0.

**Standard practice.** P-9.

**Strongest reading.** Intensity is concentrated near the anti-diagonal E+ = 0.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a; paper: Fig. 4a
- **Would settle it:** Correct the sentence, or show the cut it refers to.
- **Summary:** The feature in Fig. 3a and the 8.5 K contours in Fig. 4a are elongated across the line E1 = E2, along the anti-diagonal.

### B-03: Pair momentum

**Claim (verbatim).** "A pronounced maximum is observed at K = 0, indicating that the dominant contribution to the correlated signal arises from electron pairs with zero pair momentum" (Results, p.4, Fig. 3d)

**Internal evidence.** Fig. 3d: central pixel 1.0; a pixel at (0, -0.36 per angstrom) about 0.5; others up to about 0.3. No uncertainty. Pixel size about 0.12 per angstrom; momentum resolution not given. The map is restricted to a 75 meV x 75 meV window, much wider than the fitted 12-26 meV peaks.

**Literature.** Theory places the condensate term only at K = 0 [C-004].

**Alternatives.** With two detectors at mirror positions, the number of available momentum combinations is largest at K = 0, so counting noise and any uncorrelated residue are not uniform in K; P(2) normalization reduces but the paper does not demonstrate that it removes this. Noise in a single pixel.

**Standard practice.** P-14 not met.

**Strongest reading.** At 8.5 K the largest pixel of the momentum map is at K = 0.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; C-004
- **Would settle it:** Momentum map of the signed excess with errors, the same map at 200 K and from offset pairs, and the momentum resolution.
- **Summary:** The central pixel is brightest, but no errors, counts, resolution or reference map are given and another pixel reaches about half its value.

### B-04: Pair-density wave

**Claim (verbatim).** "At least for optimal doping, no signature of a pair-density wave, corresponding to a peak at non-zero K [33], is observed [34]." (Results, p.4)

**Internal evidence.** Another pixel reaches about half the central value and the momentum acceptance does not obviously cover the predicted PDW wavevectors; neither is discussed.

**Literature.** [33] treats PDW momenta connecting antinodes [C-004].

**Alternatives.** Insufficient counts or acceptance.

**Standard practice.** A null needs a sensitivity statement.

**Strongest reading.** Fig. 3d shows no second peak comparable to the central one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; C-004
- **Would settle it:** An upper limit on finite-K weight relative to K = 0 at the predicted wavevectors.
- **Summary:** No finite-K peak is identified, but no sensitivity or upper limit is given, so this does not bound a pair-density wave.

### B-05: Absence at 200 K

**Claim (verbatim).** "measurements performed at 200 K (Fig.3b) show a pronounced suppression of the correlated signal and no discernible peak is observed at zero binding energy" (Results, p.3, Fig. 3b,c; abstract "disappears in the normal state")

**Internal evidence.** Fig. 3c at 200 K: 0.5-1.9, central value about 0.7, at the noise floor; its band reaches about 1.3 at the centre against about 4 for the 8.5 K lower edge. Fig. 3b contains a blob near (-0.06, 0.07) eV; colour scales are not labelled. P(2) of a real signal grows with exposure, so an off-state with fewer counts would look flat.

**Alternatives.** Shorter acquisition, a degraded surface, or thermal broadening spreading the same weight over more bins.

**Standard practice.** P-4: a control needs matched statistics. Only one temperature above Tc, far above it and inside no tested pseudogap range.

**Strongest reading.** In the data shown, the central bin is at the noise floor at 200 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; paper: Fig. 3c; paper: p.3
- **Would settle it:** Equal-exposure (equal accidental counts) data just above Tc and at 200 K, with upper limits on the central excess.
- **Summary:** No peak is seen at 200 K, but exposure, counts and surface age are not reported, so a peak of the 8.5 K size is not shown to have been detectable.

### B-06: Cooper-pair interpretation

**Claim (verbatim).** "The presence of a zero-energy peak in P (2) (E1 , E2 ) below Tc is a clear signature of Cooper-pair photoemission from the superconducting condensate" (Results, p.3; abstract)

**Internal evidence.** Support: a central maximum near zero total energy and K = 0 at 8.5 K, central maxima also at 30 and 70 K (Fig. 4), none at 200 K.

**Literature.** [20] (abstract only) states that a pair can be emitted by one photon [C-003]. [33] predicts a delta-like condensate peak in excess energy at K = 0 that vanishes above Tc, plus a continuum above twice the gap, and a normal-state continuum from zero [C-004]. The paper does not discuss why neither continuum is visible.

**Alternatives.** Statistical fluctuation (B-01); a signal lost at 200 K for statistical reasons (B-05); other correlated emission near E_F whose strength changes with temperature. Spin is not measured, which the paper does not claim.

**Standard practice.** P-15 not addressed; P-8: a tier-3 claim with one dataset per condition.

**Strongest reading.** A correlated excess near E+ = 0 and K = 0, seen below Tc and not at 200 K, consistent with predicted condensate emission.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; paper: Fig. 1b; C-003; C-004
- **Would settle it:** A repeat with larger counts, a temperature series through Tc, and a measured absence in a non-superconducting reference under equal exposure.
- **Summary:** The data are consistent with the predicted condensate signal but, at about three to four standard errors with one off-state, do not yet single it out.

## Group B summary

- Verdicts: 0 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-05, B-06
- Registry changes made in this phase: none
