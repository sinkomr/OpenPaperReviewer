# Phase 3: Group D: External cooling and single-crystallinity

### D-01: Near-steady-state at the solidification interface

**Claim (verbatim).** "maintaining near-steady-state conditions at the solidification interface" (abstract)

**Internal evidence.** Fig. 9: the cooled and uncooled traces overlap up to about 60 mm although cooling starts at 22 mm. In the cooled builds the camera peak temperature still falls from about 1880 C near 40 mm to about 1750-1830 C above 70 mm, and the gradient fluctuates between about 0.4 and 3.5 x 10^5 K/m. Above 65 mm the cooled builds do drift much less than the uncooled one: depth averages about 1.5-1.6 mm against 1.24 mm (65-100 mm).

**Literature.** Not a literature question.

**Alternatives.** The difference above 65 mm follows the laser power (950 or 1000 W against a ramp to 850 W) as much as the cooling.

**Standard practice.** A stated criterion for steadiness, and interface quantities validated against sections (P-9, P-17).

**Strongest reading.** The cooled builds hold the camera-derived temperature and depth more nearly constant in the upper part than the ramped uncooled build.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-01
- **Basis:** paper: Fig. 9; values extracted from the plotted curves
- **Would settle it:** Calibrated traces for cooled and uncooled builds at equal power with a stated steadiness criterion.
- **Summary:** Drift is reduced late in the build; steadiness at the interface is not shown.

### D-02: Good topology beyond 40 mm only with cooling

**Claim (verbatim).** "resulting in a build with good topology beyond 40 mm which was not possible before without cooling at laser powers higher than 850 W" (§4.3, p.18)

**Internal evidence.** Fig. 3 (uncooled, 1000 W) overflows and Fig. 8b (cooled, 1000 W) does not. But the uncooled ramp build of Fig. 2b was above 850 W all the way from 40 to 100 mm and kept its shape.

**Literature.** Not a literature question.

**Alternatives.** Build-to-build variation; one build each.

**Standard practice.** Repeat both (P-4, P-8).

**Strongest reading.** At a constant 1000 W, the cooled build keeps its shape where the uncooled one overflowed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 3, 8b
- **Summary:** True for constant 1000 W, not for all powers above 850 W.

### D-03: Very few stray grains at the edges

**Claim (verbatim).** "clean epitaxial growth from the bottom to the top at the center, with very few stray grains at both edges as we move towards the top of the build" (§4.3, p.19)

**Internal evidence.** The clean centre is visible in the Fig. 8a map. Both edges of its upper part carry continuous pink, red and yellow bands. A colour-threshold estimate on the published image puts very roughly 24-34% of the mapped pixels in the upper three fifths of Fig. 8a, and 16-21% in Fig. 8b, outside the matrix colour, depending on the threshold and on whether the rim is excluded (not an orientation analysis). The top few millimetres are polycrystalline.

**Literature.** Not a literature question.

**Alternatives.** Some edge colour may be rim indexing noise, but the bands are hundreds of micrometres wide and elongated along the build.

**Standard practice.** Quantify stray-grain fraction from the EBSD data (P-7, P-14).

**Strongest reading.** The centre is uniform up to near the top.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a; reviewer pixel estimate
- **Would settle it:** Area fraction above a stated misorientation, against height, from the raw EBSD data.
- **Summary:** Centre clean; edge bands are substantial, not very few.

### D-04: Continuous single-crystal growth validated by EBSD

**Claim (verbatim).** "The developed strategy results in continuous single-crystal growth, as validated by electron backscatter diffraction (EBSD)." (abstract)

**Internal evidence.** Fig. 8 shows a continuous central region of one colour from substrate to near the top in two cooled builds, with matching low contrast in the macro-etch. Limits: stray grains along both edges and a polycrystalline cap; only the build-direction IPF is shown, which cannot distinguish grains rotated about the build axis; maps are grain-averaged with a 10 degree tolerance, which hides smaller boundaries; no pole figure, misorientation distribution, step size or indexing rate is given.

**Literature.** Low-angle boundaries, down to fractions of a degree, are studied as defects in cast CMSX-4 single crystals [C-005].

**Alternatives.** Rotated [001] grains or sub-grains would give the same maps. The macro-etch contrast and the dendrite pattern in Fig. 10 (one area, 45 mm) argue against large rotations in the core, but not along the whole height.

**Standard practice.** Full orientation data with a stated misorientation criterion, on more than one section (P-7, P-10, P-16).

**Strongest reading.** The core of each cooled rod has its [001]-type axis continuous with the substrate to near the top; the rod as a whole is not a single crystal.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8, Fig. 8 caption; C-005
- **Would settle it:** Unaveraged maps with two sample directions or pole figures and a misorientation profile from substrate to top.
- **Summary:** A single-orientation core is shown, not a single-crystal rod.

### D-05: [001] orientation from the IPF map

**Check.** Fig. 8 has no colour key, and its matrix colour is orange, not the pure red that marks [001] in the Fig. 2e key; the substrate is the same orange. This suggests an offset of the analysis axis from [001] or a different colouring; the angle is not reported. The large uniform region itself is evident.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8 and Fig. 2e
- **Would settle it:** A colour key and the measured angle between [001] and the build axis.
- **Summary:** A large uniform region is shown; its angle to [001] is not stated.

### D-06: EBSD matches the macro-etch

**Claim (verbatim).** "the EBSD maps match the grain structure depicted in the macro-etched images for this parameter" (§4.3, p.19)

**Internal evidence.** At higher resolution the photograph shows a distinct cap at the top and faint longitudinal streaks near both edges, matching the map qualitatively. The edge bands are far more extensive and distinct in the Fig. 8a map than in the photograph, so the two agree on the core and the cap but not on how much of the edges is off-orientation.

**Literature.** Not a literature question.

**Alternatives.** Etch contrast in a smartphone photograph may be too weak to show all the bands.

**Standard practice.** Overlay at matched scale (P-14).

**Strongest reading.** Both show a uniform core, a top cap and some edge grains.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a
- **Would settle it:** Higher-contrast macrographs registered to the maps.
- **Summary:** Core and cap agree; the edge bands are much fainter in the macrograph.

### D-07: Nearly twice the height of process control alone

**Claim (verbatim).** "extending continuous epitaxial growth to nearly twice the build height achievable through process control alone" (abstract)

**Internal evidence.** Uncooled ramp: uniform core to about 48 mm, stray grains beyond about 55 mm. Cooled: uniform core to near 98-99.65 mm, the end of the build. The ratio 1.8-2.0 follows from these.

**Literature.** Not a literature question.

**Alternatives.** The cooled builds also use higher late-build power (950-1000 W against a ramp to 850 W). The authors can reply that this is part of the strategy, since 1000 W cannot be held without cooling (Fig. 3). "Process control alone" is still one reported uncooled recipe, described as optimized from unreported trials, and one build each.

**Standard practice.** Repeats and a stated selection of the best uncooled recipe (P-4, P-8).

**Strongest reading.** In the builds shown, the combined strategy roughly doubles the height of uniform core over the one reported uncooled ramp.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 8
- **Would settle it:** Replicate builds and the set of uncooled ramps tried, with their stray-grain onset heights.
- **Summary:** A comparison of single builds, not a limit of process control.

### D-08: Higher temperature and depth with cooling

**Check.** Curves extracted from Fig. 9 give mean depth for 65-100 mm of about 1.24 (uncooled), 1.51 and 1.63 mm (cooled), and peak temperature 1690, 1770 and 1795 C. Holds in the upper part only; the traces coincide below about 60 mm, as the text says for temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted cooled traces are higher above about 65 mm.

### D-09: Higher average gradients with cooling

**Claim (verbatim).** "in addition to the higher average thermal gradients, resulted in significant improvement in the epitaxial growth regime" (§4.3, p.21)

**Internal evidence.** The sentence concerns the 1000-950 W cooled build (orange). Averaging the plotted Fig. 9c curves over 48-100 mm, where the uncooled build lost its grain structure, gives about 1.9 x 10^5 K/m uncooled against 1.6 cooled (65-100 mm: 2.4 against 1.9; constant 1000 W cooled: 1.6 and 1.5). The authors could point to 40-60 mm, where the cooled averages are higher (1.0 and 1.6 against 0.75), but for the orange build this comes from a short stretch near 40-47 mm; over 48-65 mm it is 0.8 against 0.9.

**Literature.** Not a literature question.

**Alternatives.** Curve extraction from a raster is approximate where lines overlap, but the uncooled trace is visibly highest above about 90 mm.

**Standard practice.** Plot smoothed means (P-14).

**Strongest reading.** Improved growth coincides with higher temperature and depth; only the constant-power build has a clearly higher gradient near the onset height (48-65 mm).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9c
- **Would settle it:** The underlying gradient data.
- **Summary:** Over 48-100 mm the plotted cooled gradients average lower than uncooled.

### D-10: Attribution of the constant-power gain

**Check.** Fig. 8a and 8b differ modestly, one build each, and the Fig. 9 green and orange depth traces differ by about 0.1 mm, within their point-to-point noise. The wording is hedged ("possibly").

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 8, 9
- **Would settle it:** Replicate builds of both schedules.
- **Summary:** The small difference cannot be attributed from single builds.

### D-11: Uniformity of temperature, depth and PDAS

**Claim (verbatim).** "The uniform solidification conditions are evidenced by near-constant melt-pool temperature, melt-pool depth, and PDAS across the build height." (§7, p.31)

**Internal evidence.** In the cooled constant-power build (Fig. 9, green), peak temperature falls from about 1970 to 1760 C and depth from about 2.6 to 1.5 mm over the build, mostly during the deliberate power ramp of the first 15 mm. After 40 mm, at constant power, the temperature still drifts down by about 100 C while depth stays near 1.5-1.8 mm; the gradient (not listed in the claim) swings between about 0.8 and 3 x 10^5 K/m. PDAS rises from 35 to 56 um by 21 mm and is then 56-62 um (Fig. 13). The first 21 mm precede the cooling.

**Literature.** Not a literature question.

**Alternatives.** At 45 mm the two IR traces nearly coincide while PDAS is 57 against 76 um, so these camera quantities do not track what sets PDAS.

**Standard practice.** Error bars and a criterion (P-2, P-9, P-11).

**Strongest reading.** PDAS is constant within its bars above 21 mm, and temperature and depth vary little above about 60 mm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-01
- **Basis:** paper: Figs. 9, 13
- **Would settle it:** Restate with height ranges, and measure pool size from sections.
- **Summary:** Near-constancy holds only over part of the height.

## Group D summary

- Verdicts: 1 Supported, 8 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
