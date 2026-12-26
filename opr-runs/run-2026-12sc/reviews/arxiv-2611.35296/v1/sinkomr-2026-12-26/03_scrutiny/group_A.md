# Group A: Array, hardware and components

### A-01: Array format

**Check.** 12×529 = 6,348 pixels, ×2 = 12,696, ×3 = 38,088. The companion paper quotes about 38,000 [C-005]. Table 1 designed totals imply 1,052-1,056 resonators per network, not 1,058; the difference is not explained (note in C-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1; C-005
- **Summary:** Arithmetic closes (12×1,058 = 12,696; ×3 = 38,088); companion paper quotes about 38,000.

### A-02: Record detector count per wafer

**Claim (verbatim).** "and the most detectors per wafer of any submm receiver to date." (Sec. 2.1, p. 3)

**Internal evidence.** No comparison is shown.

**Literature.** A companion paper makes a similar statement (more than 10,000 MKIDs on one wafer, the most to date) without a table [C-005]; same collaboration, so not independent.

**Alternatives.** None applicable.

**Standard practice.** A record claim normally carries a comparison (P-6).

**Strongest reading.** The array has 12,696 designed detectors on one 150 mm wafer, a very large number.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 2.1; C-005
- **Would settle it:** A table of detectors per wafer for existing submillimetre receivers with sources.
- **Summary:** No survey of other receivers is given; not checked exhaustively here.

### A-03: Readout band

**Claim (verbatim).** "The 1,058 detectors per network are spread over 2 readout octaves between 0.2 GHz and 1.2 GHz" (Sec. 2.1, p. 3)

**Internal evidence.** log2(1.2/0.2) = 2.58 octaves. Fig. 7 (network 1) designed axis runs from about 0.23 to 0.90 GHz: log2(0.90/0.23) = 1.97 octaves; as made about 0.215 to 0.752 GHz: 1.8 octaves.

**Literature.** No outside source needed.

**Alternatives.** The 1.2 GHz figure may be the readout hardware limit; the sentence says the detectors are spread over that range.

**Standard practice.** Not applicable.

**Strongest reading.** The designed frequencies span about two octaves, roughly 0.23-0.9 GHz.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.1; paper: Fig. 7
- **Would settle it:** The designed minimum and maximum frequency per network.
- **Summary:** 0.2 to 1.2 GHz is 2.6 octaves, and Fig. 7 shows designed frequencies from about 0.23 to 0.90 GHz (2.0 octaves).

### A-04: Logarithmic spacing

**Claim (verbatim).** "a geometric scaling factor x slightly greater than unity ( 1.001) provides a uniform fractional separation between adjacent channels." (Sec. 2.1, p. 3)

**Internal evidence.** 1.001^1055 = 2.87 (1.52 octaves). Two octaves need x = 4^(1/1055) = 1.00131. Fig. 7 shows a break between about 0.38 and 0.42 GHz as made, so spacing is not one uniform geometric series.

**Literature.** A companion paper states that the gap between shorted and unshorted resonators is intentional [C-005].

**Alternatives.** x may be quoted rounded to 1.001.

**Standard practice.** Not applicable.

**Strongest reading.** Spacing is approximately logarithmic within each sub-band, with x of order 1.001.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.1; paper: Fig. 7
- **Would settle it:** The exact x and any gaps in the designed frequency comb.
- **Summary:** x = 1.001 spans only 1.5 octaves over 1,056 channels, and Fig. 7 shows a gap near 0.45 GHz.

### A-05: Charlieplex capacity

**Check.** n(n−1) with n = 24 gives 552, and 552 − 529 = 23 open junctions, as drawn in Fig. 2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** 24×23 = 552 ≥ 529; Fig. 2 shows open junctions.

### A-06: Rectangle split

**Claim (verbatim).** "the charlieplexed network is split into two rectangles: one 23x10 and one 23x11 section." (Sec. 3.2, p. 6)

**Internal evidence.** 23×10 + 23×11 = 483. 23×12 + 23×11 = 529, which matches "46 columns and 11.5 rows" in the preceding sentence and the schematic.

**Literature.** None needed.

**Alternatives.** A typographical error.

**Standard practice.** Not applicable.

**Strongest reading.** The split is 23×12 and 23×11.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2; paper: Sec. 3.2
- **Would settle it:** Correct "23x10" to "23x12".
- **Summary:** 23×10 + 23×11 = 483, not 529; Fig. 2 shows 12 rows and 11 rows.

### A-07: Parallel LED uniformity

**Claim (verbatim).** "but LED luminance was observed to be well-distributed over multiple networks." (Sec. 3.1, p. 5)

**Internal evidence.** Fig. 4 is a photograph of three lit LEDs on one board; no photometry is given.

**Literature.** None.

**Alternatives.** Forward-voltage differences at low temperature could split the current unevenly; the statement does not say whether it was checked cold.

**Standard practice.** A histogram of LED-induced shift per network would show it.

**Strongest reading.** LEDs on several networks light visibly when driven in parallel.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1; paper: Fig. 4
- **Would settle it:** Brightness or induced frequency shift per network with one and four LEDs driven.
- **Summary:** No measurement, temperature or number is given for the uniformity.

### A-08: Only suitable LED size

**Claim (verbatim).** "The only commercially available standalone SMD LED size suitable for this application is the 0201 form factor." (Sec. 3.2, p. 6)

**Internal evidence.** The pitch is 1.4 mm; a 0.65 × 0.35 mm package fits. Smaller packages would also fit geometrically.

**Literature.** The cited "(Xinglight, 2026)" is not in the reference list.

**Alternatives.** Smaller packages may exist; not checked from an opened source.

**Standard practice.** Not applicable.

**Strongest reading.** The chosen 0201 LED fits the pitch and was used.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Cosmetic
- **Confidence:** Low
- **Basis:** paper: Sec. 3.2
- **Would settle it:** A complete reference for the LED and the size constraint used to exclude others.
- **Summary:** No component survey is given and the one citation is missing from the reference list.

### A-09: Collimator alloy

**Claim (verbatim).** "1 mm diameter holes are machined for each pixel, and MIC6 aluminum is used because of its high dimensional stability." (Sec. 3.4, p. 7)

**Internal evidence.** Sec. 4.1: "The collimator assembly is machined from black-anodized 7075 aluminum".

**Literature.** None.

**Alternatives.** Two different parts or versions; the paper does not say so.

**Standard practice.** Not applicable.

**Strongest reading.** The collimator is black-anodized aluminium with 1 mm holes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.4; paper: Sec. 4.1
- **Would settle it:** State which alloy the tested collimator was.
- **Summary:** Sec. 4.1 says the collimator is machined from black-anodized 7075 aluminium.

### A-10: Thermal-contraction tolerance

**Claim (verbatim).** "The design accomodated the worst-case shift and the LED’s were mated directly into the collimator holes to minimize optical cross-talk." (Sec. 3.4, p. 7)

**Internal evidence.** Package diagonal sqrt(0.65² + 0.35²) = 0.74 mm; radial clearance in a 1.0 mm hole is about 0.13 mm (less at the diagonal corners, more across the short side). A 0.4 mm change across the long diagonal is ±0.2 mm from a centred registration, unless the hole pattern was drawn to its cold size.

**Literature.** With the integrated Al to epoxy-glass differential contraction of 1.36×10^-3 (10-293 K) used by Shroyer et al. [C-003], the roughly 112 mm long diagonal (46 pixels × 1.4 mm × sqrt(3)) changes by about 0.15 mm, so the paper's 0.4 mm is conservative. That design pre-scaled the collimator pitch.

**Alternatives.** Pre-scaled hole pitch, slotted mounting or board flexure.

**Standard practice.** A cold alignment check.

**Strongest reading.** The LEDs evidently worked well enough to map most pixels.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.4; C-003
- **Would settle it:** A drawing with hole positions, registration point and clearance at 300 K and cold.
- **Summary:** How a 0.4 mm relative shift is accommodated by 1 mm holes around 0.65 × 0.35 mm LEDs is not described.

### A-11: Feedhorns limit cross-talk

**Claim (verbatim).** "The feedhorn-coupled architecture provides well-controlled beam profiles and minimizes optical crosstalk between neighboring pixels" (Sec. 2.2, p. 3)

**Internal evidence.** No cross-talk data in this paper.

**Literature.** Austermann et al. show simulation-matched 350 GHz beams and 850 GHz optical efficiency; 850 GHz beams were not measured, and cross-talk is not reported [C-004].

**Alternatives.** Feedhorn isolation is a generally expected property.

**Standard practice.** Not applicable.

**Strongest reading.** Feedhorns give well-controlled beams; isolation is expected but not shown by the cited work.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** A measured or simulated pixel-to-pixel cross-talk for these feedhorns.
- **Summary:** Reference 17 reports beam profiles and efficiency but no cross-talk measurement.

### A-12: Collimator suppressed cross-talk

**Claim (verbatim).** "the black-anodized aluminum collimator effectively suppressed optical crosstalk." (Sec. 6, p. 13)

**Internal evidence.** Fig. 7 shows the selected resonator responding to a small cluster of LEDs. Sec. 5.3 says surrounding LEDs "often provided enough incidental illumination to stimulate a measurable frequency shift". No control without collimator and no leakage ratio.

**Literature.** Shroyer et al. use an aluminium collimator for the same purpose and list excessive illumination as a cross-talk risk [C-003].

**Alternatives.** Localisation may come from LED geometry or feedhorns rather than the collimator.

**Standard practice.** Quote a neighbour-to-own response ratio (P-11).

**Strongest reading.** Response is concentrated near the lit LED in the example shown, with some leakage to neighbours.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; paper: Secs. 4.4, 5.3
- **Would settle it:** Distribution of shift from nearest-neighbour LEDs relative to the own-pixel LED, over many resonators.
- **Summary:** One example shows a localised response, but cross-talk is not measured and the method relies on spillover.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 3 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
