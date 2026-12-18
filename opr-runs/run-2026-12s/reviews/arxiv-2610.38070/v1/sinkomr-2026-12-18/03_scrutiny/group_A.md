# Group A: Deposition process and rate

### A-01: Deposition rate at 533 W

**Claim (verbatim).** "A deposition rate of 0.19 Å/s was achieved with 533 W of laser power focused to a diameter of approximately 500 µm on a Nb target." (Abstract; Sec. Film deposition p. 4; Results p. 6)

**Internal evidence.** Rate = total XRR thickness / time = 22.47 nm / 1200 s = 0.0187 nm/s = 0.187 Å/s (recomputed; agrees). Sample B: 22.84 nm / 1200 s = 0.190 Å/s. The thickness includes the 2.70 nm Nb2O5 layer, which forms after deposition by oxidation and consumes metal, so the rate of metal arriving is lower: 19.77 nm / 1200 s = 0.165 Å/s as a floor (and about 0.17 Å/s if roughly 1 nm of Nb was consumed by the oxide; the oxide-to-metal volume ratio of about 2.7 is a recalled value, unverified). The paper states how the rate was defined (p. 4). The spot diameter is "approximately" 500 µm with no definition (1/e², FWHM). The laser power is the output power; reflected and absorbed fractions are not given.

**Literature.** No outside source is needed for the arithmetic.

**Alternatives.** A time-varying flux (the paper itself reports mirror-reflectivity drift and target-morphology changes, pp. 3-4) means 0.19 Å/s is an average; no rate monitor trace is shown.

**Standard practice.** A rate quoted as an average from thickness and time is standard; a quartz-crystal or other monitor record would show stability (not needed for the claim as written).

**Strongest reading.** An average growth rate of about 0.17-0.19 Å/s was obtained at 533 W with a beam of roughly 500 µm, depending on whether the oxide is counted.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a; p. 4; p. 6
- **Summary:** Rate follows from thickness and time as defined; counting the oxide raises it about 14% above the metal-only value, which the definition discloses.

### A-02: Rastering cures flux instability

**Claim (verbatim).** "We addressed this problem by rastering the laser beam across the target surface, limiting localized deformation and helping to preserve the evaporation geometry and flux distribution during deposition." (Film deposition, p. 4)

**Internal evidence.** No flux or rate record, target photograph or profile is shown, and the raster pattern, amplitude and speed are not stated. The only outcome shown is one integrated thickness per film. The paper also notes a separate drift (mirror reflectivity, p. 4) that "plateaued after several deposition runs" with no data.

**Literature.** Ref. 26 is a PhD thesis (not reached, C-009) cited for the morphology change; Ref. 27 is a handbook chapter on pulsed-laser deposition, a different process, cited by analogy. Neither was opened.

**Alternatives.** The films' good properties might owe nothing to rastering; stable flux could equally come from the plateau in mirror reflectivity or from the particular target surface.

**Standard practice.** A flux-stability claim normally comes with a rate-monitor record or at least repeat thicknesses, and the raster parameters, so another group could copy it.

**Strongest reading.** The authors used a rastered beam and obtained two films with similar thickness (22.47 and 22.84 nm in the same time).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, no flux record or raster parameters
- **Would settle it:** A rate-monitor or reflected-power trace with and without rastering, plus the raster parameters.
- **Summary:** Plausible remedy, but nothing shown that rastering stabilised the flux, and parameters are missing.

### A-03: Rate close to e-beam rate

**Check.** Ref. 30's abstract (opened, C-002) gives a deposition rate of 1.2 nm/min, which is 0.2 Å/s, against 0.17-0.19 Å/s here; that agrees. Ref. 16 (Kowsari et al.) was not opened (C-010, metadata only). Supported for Ref. 30; Ref. 16 unverified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ref. 30 reports 0.2 Å/s, matching; Ref. 16 not read.

### A-04: Lower rate than earlier TLE explained by heat loss

**Claim (verbatim).** "the present growth rate was lower even at a higher laser power, likely because the larger target size and press-fit mounting design of our system resulted in larger radiative and conductive heat losses." (Results, p. 7 (Ref. 26))

**Internal evidence.** No thermal model, target temperature or power-balance measurement is given; the thermocouple readings are explicitly not used for temperature (p. 3). The earlier rate (0.34 Å/s at 250 W) comes from a thesis (Ref. 26, not reached).

**Literature.** Ref. 26 was not reached (C-009), so the earlier value and its conditions (target, spot size, geometry, distance) are unverified; a rate also depends on source-to-substrate distance (8 cm here).

**Alternatives.** Rastering a 500 µm beam over the target lowers the time-averaged power density and so the peak temperature; a longer throw distance or a different spot definition would also lower the rate; reflectivity of the beam path (mirror coating, p. 4) lowers the power delivered.

**Standard practice.** Comparing rates between systems needs matched geometry, or a thermal estimate; "likely because" marks it as a guess.

**Strongest reading.** The rate here is lower than an earlier report at lower power; the cause is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7, no thermal analysis
- **Would settle it:** Rate versus power with and without raster at fixed geometry.
- **Summary:** A hedged guess with several equally plausible alternatives, including the paper's own rastering.

### A-05: Substrates not heated

**Claim (verbatim).** "The substrates were not heated." (Film deposition, p. 4)

**Internal evidence.** No substrate temperature was measured or logged. The substrate sits 8 cm from a target spot heated to evaporation temperature by 533 W for 20 min. An order-of-magnitude estimate: a hot spot region of ~3 mm² at ~2700 K (assumed; the target temperature is not measured) and emissivity ~0.3 radiates ~3 W; the substrate subtends a fraction ~5 × 10^-3 of the hemisphere (1 cm² at 8 cm), so ~10 mW is incident, of which perhaps half is absorbed. Radiating from both faces (emissivity ~0.3) balances that at a rise of order 10 K (range roughly 3-50 K for the assumptions varied by a factor of three). So "not heated" means not intentionally heated; a modest rise is likely and its size is unknown.

**Literature.** None needed; this is an estimate flagged as such.

**Alternatives.** Radiative load from the target and holder, condensation heat (about 0.1 mW here, negligible).

**Standard practice.** Growth papers that compare "room-temperature" films usually log or bound the substrate temperature.

**Strongest reading.** The authors applied no intentional substrate heating; the actual temperature was not measured and may have risen by tens of kelvin at most.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, no substrate temperature record
- **Would settle it:** A thermocouple or thermal-paint record on a dummy substrate during a deposition.
- **Summary:** No intentional heating is stated; actual substrate temperature unmeasured, probably a modest rise.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
