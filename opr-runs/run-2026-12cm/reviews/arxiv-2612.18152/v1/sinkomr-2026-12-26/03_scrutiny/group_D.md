# Scrutiny, group D: time-resolved vortex experiment and simulation

### D-01: resonance frequency agreement

**Check.** Both experiment and simulation peak at 52 MHz (grid 1 MHz). The curve shapes differ: the measured one has a plateau near 185 nm from 45 to 48 MHz and drops to zero at 44 and 56 MHz, which the text does not discuss.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Both curves peak at 52 MHz on a 1 MHz grid.

### D-02: larger measured orbit

**Check.** Read from Fig. 3: 440 +/- 50 nm against about 113 nm at 52 MHz. The explanations offered are worded as possibilities; none is tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** About 440 nm measured against about 113 nm simulated at 52 MHz.

### D-03: 6 ns time window

**Claim (verbatim).** "The electron beam was periodically deflected onto the sample for short (≈ 6 ns) time windows at a 50 MHz repetition rate." (Sec. II C)

**Internal evidence.** The value is stated without derivation or measurement. The arcs in the video span roughly 90-130 degrees, i.e. 5-7 ns at 50 MHz (reviewer's reading). No chopping aperture is used, so the window shape is set by the beam sweep and is not a top hat.

**Literature.** None.

**Alternatives.** Vortex smearing from jitter would lengthen arcs, which would make the true window shorter.

**Standard practice.** Measure the pulse (P-14).

**Strongest reading.** A window of roughly 6 ns.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Supplementary Video 1
- **Summary:** The vortex arcs in each frame span roughly a third of the orbit, consistent with a window near 6 ns of a 20 ns period.

### D-04: polarity

**Check.** Frames and video show clockwise rotation; an earlier UTEM study states that clockwise gyration implies p = -1 [C-002]. The paper's parenthesis, core magnetization anti-parallel to the beam, depends on the image handedness and z convention, which are not stated; if z points from the image toward the viewer at the gun side, p = -1 points along the beam. The authors should check it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-002
- **Summary:** Clockwise rotation implies p = -1 in the image frame, as in earlier work using the same relation.

### D-05: defect deforms orbit

**Claim (verbatim).** "deformed in the lower-left part due to a material defect or grain boundary which the vortex core avoids" (Sec. II C; Sec. III)

**Internal evidence.** Fig. 5(b) markers form an elongated loop: about 340 nm wide and 430 nm tall (reviewer's measurement from the source figure, about +/-20 nm), so the departure from a circle is not confined to the lower left. No structural image of the site is shown.

**Literature.** Moller et al. 2022 report, with correlated grain maps, orbits that avoid large grains [C-003]; that supports plausibility, not this assignment. Vortex orbits under current and Oersted drive are in general ellipses [C-002].

**Alternatives.** Intrinsic ellipse from STT plus Oersted drive; contact and sample geometry (the film is partly covered by contacts); image drift or projection; phase sampling with 9 frames.

**Standard practice.** Correlate with structure (P-16).

**Strongest reading.** The measured orbit departs from a circle, and pinning or grain structure is one candidate reason.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5(b); C-003; C-002
- **Would settle it:** A bright-field or diffraction image of the same area locating a grain at the deformation, and a drive-amplitude or phase series showing the deformation stays at that position.
- **Summary:** The orbit is not circular, but no defect or grain is imaged and ellipticity has other expected causes.

### D-06: vortex speed

**Claim (verbatim).** "While the average velocity of the vortex core is 38 m/s, it increases up to 46 m/s when the vortex core moves around the unfavorable defect position" (Sec. II C; Fig. 5)

**Internal evidence.** Geometry: mean speed v = pi*d*f for a circle. Fig. 5(a) scale bar: 1 um = 142 px in the source file; panel (b) magnifies a 79 px box to 460 px. The marker loop is 283 x 354 px in (b), i.e. 342 x 428 nm, mean d about 385 nm. v = 3.14 x 385e-9 m x 50e6 1/s = 60 m/s. A speed of 38 m/s needs d = 242 nm, which is the Fig. 3 value at 50 MHz (about 250 nm) rather than the loop in Fig. 5. Independent check on Supplementary Video 1 (800 nm bar): centroids of the arcs in the nine frames give d about 290 nm, a lower bound because a 6 ns arc's centroid lies inside the orbit; correcting for that gives about 340 nm and 53 m/s. So both images indicate about 53-60 m/s. The colour scale of Fig. 5(b), about 28-48 m/s, carries the same normalization. The relative variation comes from the brightness of single pixels in a time average, with no uncertainty, background treatment or bright-pixel definition.

**Literature.** Not needed for the arithmetic.

**Alternatives.** 38 m/s equals pi x 242 nm x 50 MHz, close to the 248 +/- 50 nm that Fig. 3 gives at 50 MHz, so that value may have been used; Sec. IV, however, says the radius was taken from the time average of this dataset, whose loop in Fig. 5(b) is about 385 nm. A wrong scale bar would resolve it, but then the bars of Fig. 5(a) and Video 1 would both be off. A different dataset or frequency for Fig. 5 than stated would also.

**Standard practice.** Track positions and give uncertainties (P-17), as in earlier UTEM work [C-002].

**Strongest reading.** Not counted as headline: the demonstration does not depend on the value. The core moves at several tens of m/s, well below the reversal speed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5(a), 5(b) and scale bars; Sec. IV
- **Would settle it:** The fitted orbit radius used in the calculation, the image calibration, and core positions tracked frame by frame with uncertainties.
- **Summary:** The orbit shown in Fig. 5 has a diameter near 390 nm, which at 50 MHz gives about 60 m/s, not 38 m/s.

### D-07: agreement with other studies

**Claim (verbatim).** "The measured velocity agrees with values obtained in other studies when accounting for different resonance frequencies due to different sample geometries" (Sec. II C)

**Internal evidence.** No numbers are quoted.

**Literature.** Bolte et al. report 100 +/- 8 m/s at 62.5 MHz under a higher current density [C-010]; scaling by frequency alone does not give 38 m/s.

**Alternatives.** Not applicable.

**Standard practice.** Quote the values compared.

**Strongest reading.** The speed is of the same order of magnitude as earlier reports.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II C; C-010
- **Would settle it:** A table of orbit radius, frequency, current density and speed for this and the cited work.
- **Summary:** No values or scaling are given, and speed depends on drive amplitude as well as frequency.

### D-08: below critical velocity

**Check.** Lee et al. give 330 +/- 37 m/s for permalloy [C-008] and Vansteenkiste et al. quote 250-320 m/s [C-009]. The conclusion holds for any of the speed estimates in D-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-008; C-009
- **Summary:** Cited works give 250-330 m/s; even 60 m/s is far below it.

### D-09: time-resolved demonstration

**Claim (verbatim).** "the gyration of a magnetic vortex core residing in the center of a Landau pattern was imaged in a time-resolved manner, demonstrating the suitability of the approach for UTEM applications" (Sec. III; Abstract; Fig. 4)

**Internal evidence.** The video and Fig. 4 show a bright arc that advances monotonically with the set phase delay over one period, with the same sense as the simulation; a static or unsynchronized beam would give a full ring as in Fig. 3. This is at 50 MHz with about 6 ns windows, without using the GHz resonances. Fig. 4 labels a frame 22.5 ns although the video holds delays 0-18 ns; it is the next period.

**Literature.** Comparable imaging has been done with laser-pulsed sources [C-002].

**Alternatives.** Frame-to-frame changes unrelated to phase would not progress systematically.

**Standard practice.** A drive-off control would be a useful extra (P-6).

**Strongest reading.** Stroboscopic imaging of vortex gyration with this deflector at 50 MHz and about 6 ns resolution.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; Supplementary Video 1
- **Summary:** Nine phase steps show the core arc advancing clockwise around the orbit, in step with simulation.

### D-10: uniform along thickness

**Claim (verbatim).** "The magnetization was found to be constant along the out-of-plane direction; therefore, the film was only sampled with one pixel in that direction" (Sec. IV)

**Internal evidence.** Exchange length sqrt(2A/(mu0 Ms^2)) with A = 11 pJ/m, Ms = 800 kA/m is 5.2 nm. The test behind 'was found' is not shown. The 3.25 nm in-plane cell is below, though not far below, this length.

**Literature.** Material values match the cited sources [C-011, C-012].

**Alternatives.** Not applicable.

**Standard practice.** Show a convergence test (P-18).

**Strongest reading.** A two-dimensional model is a usual approximation for a 33 nm film.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** The same run with cells of 5 nm or less through the thickness, comparing orbit diameter.
- **Summary:** No multi-layer test run is shown, and the single 33 nm cell exceeds the 5 nm exchange length.

## Group D summary

- Verdicts: 6 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
