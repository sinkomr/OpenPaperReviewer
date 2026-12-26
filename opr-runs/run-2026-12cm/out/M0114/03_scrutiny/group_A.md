# Phase 3: Group A, sample, preparation and setup

### A-01: perpendicular anisotropy and no remanence

**Check.** Fig. S1 (25-47 °C) shows loops with near-zero magnetization at zero field and saturation fields that grow with temperature, as expected for a perpendicular film with a multidomain remanent state.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1
- **Summary:** Loops at five temperatures pass through zero and saturate as described.

### A-02: topological charge condenses on cooling

**Claim (verbatim).** "Topological charge condenses on cooling [32-34], and a skyrmion lattice forms" (Sample Setup, p. 4)

**Internal evidence.** Fig. 1a shows that the procedure yields a lattice in this film.

**Literature.** [32] is a Monte Carlo phase diagram of Pd/Fe/Ir(111) with finite topological charge in several regions [C-006]. [33] reports skyrmion generation by current pulses and transient Joule heating [C-007] (abstract). [34] creates bubble lattices with femtosecond laser pulses [C-008]. Together they support thermally assisted nucleation; none is the slow field cooling used here.

**Alternatives.** Not at issue: the lattice is imaged.

**Standard practice.** P-10. A citation to the procedure's own precedent would be enough.

**Strongest reading.** Skyrmions can be nucleated thermally, and this protocol produces a lattice here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-007; C-008
- **Would settle it:** A citation or data for slow field cooling in a comparable stack.
- **Summary:** The cited works show thermally assisted skyrmion generation, not all by cooling from a reorientation region.

### A-03: accessible temperature range

**Claim (verbatim).** "The accessible range in the present configuration is from room temperature to about 45 °C" (Diffraction setup, p. 3)

**Internal evidence.** Figs. 2b, 4 and 5 have temperature axes to 50 °C with data up to the top edge; Fig. 2a also reaches 50 °C.

**Literature.** Not applicable.

**Alternatives.** The maps could be extrapolated or the text out of date; the paper does not say.

**Standard practice.** P-10.

**Strongest reading.** The setup reaches at least the temperatures plotted, or the plotted top rows are not measurements.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 against Figs. 2, 4, 5 and S1
- **Would settle it:** State the range actually used, or how points above 45 °C were reached.
- **Summary:** The diffraction maps extend to 50 °C and a loop is shown at 47 °C.

### A-04: collection by a bare sensor

**Claim (verbatim).** "the diffraction pattern already sits in reciprocal space and can be collected by a bare sensor" (Diffraction setup, p. 3; abstract ("lensless"))

**Internal evidence.** No figure is identified as lensless. The distance, the laser wavelength and the use of a lens are not stated.

**Literature.** [30] is lensless imaging with a pinhole, several sensor planes and phase retrieval [C-004]; it does not demonstrate ring analysis without optics.

**Alternatives.** The frames in Figs. 1b and S3 may have been taken with a lens. Calculation (assumptions: laser 450-700 nm; pixel 3.45 µm, typical of the Zelux family and not stated in the paper; the paper's pairing of a 200 px radius with a 12 µm period, p. 5). Ring angle = wavelength/period = 0.04-0.06 rad; radius 200 × 3.45 µm = 0.69 mm; bare-sensor distance = radius/angle = 12-18 mm. The 1 mm spot is then as wide as the 0.7 mm ring radius, and the far-field distance (spot²/wavelength) would be about 2 m. A lens, binning or a different pixel scale is therefore likely. The inference is sensitive to the pixel scale.

**Standard practice.** P-3: geometry and calibration of a diffraction measurement are normally stated.

**Strongest reading.** A far-field diffraction ring needs no image-forming objective. Whether these data were taken lensless is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3; calculation in block; C-004
- **Would settle it:** State sample-camera distance and lens for every data set, and show one frame taken with no lens.
- **Summary:** Far-field collection without a lens is possible in principle, but the paper does not show it for its own data.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
