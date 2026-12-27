# Phase 3: Group B: Thermal data and mechanism

### B-01: Depth and gradient from the infrared camera

**Claim (verbatim).** "We extract thermal gradients and melt-pool depths from the thermal data" (§2, p.9)

**Internal evidence.** Only camera model, band (500-540 nm), pixel count and 10 Hz frame rate are given. No emissivity, calibration, viewing geometry, spatial scale, or procedure for depth or gradient is stated. Fig. 7 shows a camera mounted off-axis beside the laser head, so it may see the side of the rod; the viewing angle, scale and how a depth is read from that view are not stated. A surface image does not by itself give the depth of the pool inside the rod. The large camera in Fig. 7 is labelled FLIR; which device there is the Optris PI05M of the text is not identified.

**Literature.** A review of DED monitoring notes that infrared imagers are limited by surface emissivity variations [C-002].

**Alternatives.** The quoted "depth" could be the visible height of hot material including the build edge, a length of the surface pool, or a threshold-dependent size. Depths of 2.5-3 mm against a 0.7 mm layer cannot be checked against any sectioned pool.

**Standard practice.** Emissivity treatment, a temperature reference, and validation of depth against sectioned melt-pool boundaries (P-3, P-6, P-17).

**Strongest reading.** Relative trends of an unspecified optical quantity are recorded against height. That these are melt-pool depth and growth-direction gradient is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §2, Figs. 4, 7, 9; C-002
- **Would settle it:** The extraction algorithm with one frame, plus measured pool depths from sections at several heights.
- **Summary:** No method is given for obtaining melt-pool depth or gradient from the camera.

### B-02: Peak temperature over the first 15 mm

**Claim (verbatim).** "The peak temperature is highest at the beginning of the build (approximately 1960 °C) and gradually decreases to about 1850 °C within the first 15 mm" (§3.1, p.11)

**Internal evidence.** Fig. 4a: about 1940-1990 C over 0-10 mm and about 1850 C at 15 mm, read to +/-10 C. The trend agrees. Absolute temperatures carry no uncertainty and no emissivity or calibration statement.

**Literature.** Single-band thermography depends on emissivity [C-002].

**Alternatives.** An emissivity change with surface state or oxidation could produce part of the trend.

**Standard practice.** State emissivity and calibration (P-2, P-17).

**Strongest reading.** The camera reading falls by about 100 units on its temperature scale over the first 15 mm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-002
- **Would settle it:** A calibrated emissivity or a two-colour measurement.
- **Summary:** The relative fall is shown; absolute temperatures are not validated.

### B-03: Gradient constant to 50 mm

**Claim (verbatim).** "The average thermal gradients remain nearly the same until a build height of 50 mm, after which the magnitude starts to increase as the laser power decreases." (§3.1, pp.12-13)

**Internal evidence.** Over the whole range below 50 mm this does not hold: Fig. 4c runs from about 0.25 x 10^5 K/m (5-8 mm) to about 2.3 x 10^5 K/m (17 mm). From about 21 to 60 mm, however, the trace is roughly level at 0.4-1.1 x 10^5, apart from one peak near 2.0 x 10^5 at 33-37 mm, and it rises above about 60 mm. Power starts to fall at 40 mm.

**Literature.** Not a literature question.

**Alternatives.** Large excursions may be noise of the extraction; then the trace cannot show constancy either.

**Standard practice.** Smoothed trend with scatter, and the extraction method (P-6, P-14).

**Strongest reading.** The gradient is roughly level from about 21 to 60 mm, apart from one peak, and rises above about 60 mm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** The plotted data with the averaging window and uncertainty.
- **Summary:** Roughly level only from about 21 mm, with one peak; the later rise is shown.

### B-04: Stray-grain onset matches the fall of depth

**Claim (verbatim).** "The location for the onset of stray grain nucleation observed in the macro-etched image (Fig. 2(b)) matches the location where the melt-pool depth starts to decrease around 50–60 mm build height." (§3.1, p.13)

**Internal evidence.** Fig. 4b: depth peaks near 2.15 mm at 39-40 mm and declines from there, consistent with the power ramp starting at 40 mm, as the text on p.12 also says. It levels near 1.83 mm at 50-53 mm and steps down to about 1.6-1.7 mm at 54-57 mm, which the authors could point to as the decrease they mean. But that step is about the size of the point-to-point scatter, and the values after it lie within the range seen at 15-35 mm (about 1.55-1.95 mm), where the core grew as a single orientation.

**Literature.** Not a literature question.

**Alternatives.** Stray grains growing inward from the edges, visible well below 55 mm in Fig. 2b, would give an apparent central onset with no threshold in depth.

**Standard practice.** Onset height measured from EBSD, set against a smoothed depth trace with its scatter (P-9, P-14).

**Strongest reading.** Stray grains take over the section somewhere above 48-55 mm, during the second power ramp.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, Fig. 2b, §3.1
- **Would settle it:** A repeat build showing that onset follows depth when the ramp is moved.
- **Summary:** Depth falls from 40 mm; at onset it is within the clean region's range.

### B-05: Insufficient remelting as the cause

**Claim (verbatim).** "the reduction in peak temperature and, consequently, melt-pool depth leads to insufficient remelting of stray grains in the previously deposited layers, thereby hindering sustained epitaxial growth" (§3.1, p.13)

**Internal evidence.** No remelt depth, layer overlap or stray-grain depth is measured. With a 0.7 mm layer and plotted depths above 1.4 mm at 55-65 mm, each pass would remelt more than a layer, if the depths are what they are labelled.

**Literature.** The earlier works [27, 31] cited in the introduction for this mechanism were not opened [C-003, C-004].

**Alternatives.** Lateral ingrowth of edge grains; unmelted powder; a change in growth direction with pool shape; the columnar-to-equiaxed transition. None is excluded.

**Standard practice.** Melt-pool sections or remelt-depth measurement at heights with and without stray grains (P-10).

**Strongest reading.** It is a reasonable hypothesis that reduced power late in the build contributes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-01, B-04
- **Basis:** paper: §3.1, Fig. 4b
- **Would settle it:** Sectioned melt-pool boundaries and stray-grain cap depth at 30 and 60 mm.
- **Summary:** The mechanism is not tested, and the depth data do not single it out.

### B-06: Gradient scaling with scan speed

**Check.** No data or source is given for the premise used to fix 1400 mm/min. Speed sets the solidification velocity; how it changes the gradient depends on the conditions. The choice itself is harmless.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: §3, p.9
- **Would settle it:** A simulation or measurement of G at two speeds.
- **Summary:** Premise asserted without evidence.

### B-07: Power adjustment informed by thermal feedback

**Claim (verbatim).** "dynamic adjustment of laser power, informed by in-situ infrared thermal feedback" (abstract)

**Internal evidence.** Every schedule is a preset linear or stepped power programme, chosen over several trial builds. No closed-loop control, and no rule that turns a camera signal into a power, is described. Infrared traces are used to interpret builds.

**Literature.** Not a literature question.

**Alternatives.** Not applicable.

**Standard practice.** Say whether control was offline (P-11).

**Strongest reading.** Preset ramps were developed with infrared traces as one input.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3, §2
- **Would settle it:** A statement of how each schedule was derived from camera data.
- **Summary:** The schedules are preset; feedback is at most between trials.

## Group B summary

- Verdicts: 0 Supported, 3 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04
- Registry changes made in this phase: none
