# Group F: Test scope, yield and mapping

### F-01: Resonators found

**Check.** 11 × 3448/6 = 6321 designed; 5200/6321 = 82.3%. Fig. 10 shows the sweeps. A found dip is a resonance, not a confirmed optically responsive detector, and peak-finder settings were not varied.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 10
- **Summary:** The two numbers agree: 11 networks of about 575 designed give 6321, and 5200 is 82.3%.

### F-02: Found yield against uncollided yield

**Claim (verbatim).** "This yield estimate is roughly consistent with the percentage of resonators separated by >5 linewidths after trimming under expected on-sky loading conditions" (Sec. 3.1.1, p. 10)

**Internal evidence.** Fig. 7 (the text says Fig. 8) gives 81% uncollided at 5 linewidths at expected on-sky Qi. The found fraction is a peak-finder count in the lab at unmeasured Qi. The finder's resolution limit is not stated to be 5 linewidths.

**Literature.** None.

**Alternatives.** Losses from the finder settings, weak or broad resonances, or lab loading could give a similar number.

**Standard practice.** Compare like with like (P-8). The paper itself says further work is needed.

**Strongest reading.** The two numbers are close; this does not show that collisions explain the missing resonators.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; Sec. 3.1.1
- **Would settle it:** A collision count at the Qi measured in this cooldown, matched to the peak finder's separation limit.
- **Summary:** 82% and 81% agree numerically, but they count different things under different loading.

### F-03: Fully integrated module

**Claim (verbatim).** "We then report on the results of in-lab testing of the fully-integrated module" (Abstract)

**Internal evidence.** The design has three arrays (Sec. 2.4). Sec. 3.1.1: "the two detector arrays installed for this cooldown", one network lost to a broken amplifier joint, so 11 of 18 networks. Figs. 10-12 contain no Array 3 data. The paper does not say whether Array 3 was installed and tested before shipping. The body states the fact; the abstract and conclusion do not.

**Literature.** None needed.

**Alternatives.** "Fully integrated" may refer to the optics and cold readout; a reader would still take it to include the focal plane.

**Standard practice.** The abstract should give the tested configuration (P-13).

**Strongest reading.** In-lab testing of the module with two of its three arrays.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3.1.1, p. 10; Fig. 10
- **Would settle it:** State that two of three arrays were installed, or report a test with all three.
- **Summary:** Only two of the three detector arrays were installed, with 11 networks read out.

### F-04: High yield under realistic loading

**Claim (verbatim).** "The module demonstrates stable cryogenic operation over long timescales with high yield in the detector arrays under realistic loading conditions." (Sec. 4, p. 14; Abstract)

**Internal evidence.** Stable operation is shown (E-04). The yield is 82% of designed resonances found on two arrays (F-01). The loading was set by a reduced Lyot stop that is "expected to reduce loading to levels more similar to that expected on-sky"; no loading power, Qi, Qr or noise from this cooldown is reported. The yield counts resonances, not detectors shown to respond or to be uncollided.

**Literature.** None bears on this module's loading.

**Alternatives.** Loading above or below the sky value changes linewidths and therefore how many resonances are resolved.

**Standard practice.** Report the measured loading or Qi with a yield (P-18).

**Strongest reading.** On two arrays, with the module open to the room through a reduced stop, a peak finder located 82% of designed resonators and temperatures were stable.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3, p. 9; Sec. 3.1.1, p. 10
- **Would settle it:** Measured Qi (or optical power) during the cooldown compared with the on-sky expectation, and the fraction of found, uncollided, optically responding detectors for all three arrays.
- **Summary:** Stable operation and an 82% resonance count are shown; that the loading was realistic is not measured.

### F-05: Locating detectors with the beam mapper

**Claim (verbatim).** "We have also shown the ability to physically locate detectors using a translating source" (Sec. 4, p. 14)

**Internal evidence.** Fig. 11 shows networks occupying separate regions, so positions are recovered at the network level over much of the scanned area. It also shows many points on the boundary (x ≈ -101 mm, y ≈ 101 mm), with networks 1.3 and 2.3 almost wholly there. The caption says poorly localised or unphysical resonators were cut and that those near the edge of the mapped region are not well constrained. The text states it is difficult to identify exact pixels; the caption calls the map preliminary. No count of located resonators, residual, or comparison with design positions or the LED map is given.

**Literature.** The 280 GHz work [C-004] maps 7,138 positions and compares them with the expected geometry at 14 mm resolution.

**Alternatives.** Clustering by network can be recovered even from poor fits; pixel identity is not tested.

**Standard practice.** Comparison with design geometry or an independent map (P-21).

**Strongest reading.** The source can place many resonators roughly, enough to tell networks and regions apart; per-pixel location is not yet shown. The limitations stated in the body and caption are not carried into the conclusion's wording, which also ties it to reconstructing per-detector pointings.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 11; Sec. 3.1.2
- **Would settle it:** Compare beam-mapper positions with the LED map of the same arrays: fraction assigned to the right pixel and the position residual distribution.
- **Summary:** Coarse, network-level positions are shown; no accuracy is measured and many fits sit on the scan boundary.

## Group F summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
