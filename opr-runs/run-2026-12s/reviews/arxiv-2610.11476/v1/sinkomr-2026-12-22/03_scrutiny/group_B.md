# Phase 3: Group B, Data generation (PIONEER)

### B-01: Automated transfer and scanning XAS

**Claim (verbatim).** "The PIONEER system automates sample handling, vacuum transfer, and scanning X-ray absorption spectroscopy at the BL08U soft X-ray beamline of NanoTerasu" (Abstract; Sec. II, Fig. 2)

**Internal evidence.** Fig. 2 shows the air robot, transfer chamber, UFO chamber with vacuum robot and main chamber, and p. 3 gives the transfer sequence and the control of gate valves and pressure. No log, video, timing or failure count is shown. p. 3 says both that the air robot loads samples into the transfer chamber and that operation needs only "placing various samples into the UFO chamber"; which step a person does is unclear.

**Literature.** Ref. [16] confirms that BL08U at NanoTerasu exists and was newly developed, and describes an ambient-pressure XPS station there; it says nothing about PIONEER [C-002].

**Alternatives.** The automation could be partial (manual steps between transfer and scan). The description argues against this but nothing measures it.

**Standard practice.** An instrument paper would report unattended runs and success rates (P-25). That matters for performance claims (B-04 to B-06), less for the existence of the automated chain.

**Strongest reading.** An automated air-to-vacuum transfer and scanning-XAS chain has been built at BL08U, as described.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, p. 3
- **Summary:** The hardware and sequence are described and pictured; no run record is given.

### B-02: Chamber vacuum levels

**Check.** 10^-7 Pa is a routine ultrahigh-vacuum pressure and needs no special evidence. The comparison with outer space is loose, since pressures in space span many orders of magnitude, and nothing rests on it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Summary:** A routine UHV pressure; the outer-space comparison is loose.

### B-03: Micrometre-order beams

**Claim (verbatim).** "We currently generate micro-beams on the order of micrometers tailored to specific objectives" (Sec. II, pp. 2-3)

**Internal evidence.** No knife-edge scan, focus image or beam size at BL08U is given. The Fig. 1 maps use 10 um steps, which does not test a micrometre spot.

**Literature.** Ref. [17], abstract only, reports an 800 nm spot from a compact Wolter-mirror system, which is a different optic from a demonstration at this end station [C-006]. Ref. [16] states that BL08U focuses with two mirrors, M4 and M5 [C-002].

**Alternatives.** The spot could be tens of micrometres and still give the smooth maps of Fig. 1.

**Standard practice.** A beam size is normally shown from a knife-edge or test-pattern scan.

**Strongest reading.** Position-resolved XAS with 10 um steps is shown; a micrometre-order spot is stated but not measured here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; C-006
- **Would settle it:** A knife-edge scan at the sample position of this end station.
- **Summary:** No beam-size measurement; the maps show only roughly 10 um scale structure.

### B-04: About 100 spectra a day

**Claim (verbatim).** "Currently, we are able to acquire tens of thousands of data points (approximately 100 spectra) daily using fully automatic operations" (Sec. II, pp. 3-4)

**Internal evidence.** No run log, acquisition time per spectrum, measurement period or number of unattended hours is given. Arithmetic: 100 spectra per 24 h is one per 14.4 min, and 'tens of thousands of points' needs at least 200 points per spectrum, so the two numbers are mutually plausible.

**Literature.** No citation.

**Alternatives.** The figure could be a peak rate, a design value or a measured average; the text does not say which.

**Standard practice.** Report the spectra acquired over a stated period with the interventions needed (P-25).

**Strongest reading.** The rate is plausible for automated soft X-ray XAS but is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 3-4
- **Would settle it:** A time-stamped acquisition log for a representative multi-day run.
- **Summary:** A throughput figure with no run record, period or basis.

### B-05: Large volumes of spatial spectra

**Claim (verbatim).** "systematically generating large volumes of spatially resolved spectral data" (Abstract, sentence 4)

**Internal evidence.** The experimental data shown are the Fig. 1 stacks (B K and N K over 10 x 7 pixels, c-BN) and three points in Fig. 5 whose origin is not shown (D-05). Fig. 1 does not say which instrument recorded it. No count of spectra, samples or runs is given beyond the daily rate.

**Literature.** No external source bears on the volume produced by this system.

**Alternatives.** A single demonstration map would look the same whether routine high-volume operation exists or not.

**Standard practice.** A data-generation claim would carry a dataset summary: samples, spectra, period, failures (P-18, P-25).

**Strongest reading.** The system is designed for high-volume spatial spectroscopy, and one example of spatially resolved spectra is shown, instrument not stated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1, Fig. 5, pp. 3-4
- **Would settle it:** A summary of the accumulated dataset, with the OMNES record count, and a statement that Fig. 1 was taken with PIONEER.
- **Summary:** Spatial mapping is shown on one c-BN example; large-volume production is only asserted.

### B-06: Data are of high quality

**Claim (verbatim).** "We developed a system to automate these X-ray absorption spectroscopy (XAS) experiments, enabling the unstaffed acquisition of large volumes of high-quality data." (Sec. I, p. 2)

**Internal evidence.** No signal-to-noise figure, repeatability, energy resolution or comparison with manual acquisition is given. In Fig. 1 the B K spectra are visibly noisier than the N K spectra, and axes are in arbitrary units.

**Literature.** No citation.

**Alternatives.** Drift, beam damage or positioning error could degrade unattended data; none is measured.

**Standard practice.** Repeat scans at one position, a reference sample over time and an energy-calibration record (P-3, P-4, P-25).

**Strongest reading.** Spectra with recognisable c-BN structure were recorded; their quality is not quantified and unstaffed operation is not documented.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1
- **Would settle it:** Repeated spectra on a reference sample across an unattended run, with signal-to-noise and energy drift.
- **Summary:** No quality metric, repeat measurement or unattended-run record is given.

### B-07: Robots give high reproducibility

**Claim (verbatim).** "precise robotic movements ensure high task reproducibility" (Sec. IV, p. 6)

**Internal evidence.** No repeatability of transfer or positioning, and no repeat spectra, are reported.

**Literature.** Refs. [35] and [36] are cited for robots freeing researchers for creative work; [36] was checked as a record only and neither was opened.

**Alternatives.** Robot precision in general does not fix sample re-positioning accuracy under a micro-beam.

**Standard practice.** A repositioning-error measurement is usual when micro-spots are mapped.

**Strongest reading.** Robotic handling is expected to be repeatable; the paper does not measure it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** Position error over repeated load cycles, in micrometres.
- **Summary:** No positioning or repeat-transfer data are given.

### B-08: Spatially resolved c-BN spectra

**Claim (verbatim).** "Figure 1 bottom panel also shows spatially resolved B K edge and N K edge XAS spectra of cubic boron nitride (c-BN) acquired at different measurement positions." (Sec. II, p. 3; Fig. 1)

**Internal evidence.** Two maps (10 x 7 pixels) and two spectrum stacks are shown. B K maxima near 198 and 215 eV and N K maxima near 406.5, 410, 416.5 and 424 eV (read from a 300 dpi crop). The maps have no colour bar, do not say what is mapped, and no detection mode, step or instrument is given.

**Literature.** The experimental c-BN B K spectrum in ref. [37], Fig. 7b, also has maxima near 198 and 215 eV [C-001].

**Alternatives.** Variation among traces could be offsets or flux differences rather than material differences; the claim asserts only that spectra were taken at different positions.

**Standard practice.** Colour bar, mapped quantity and acquisition conditions should be given (P-16, P-20).

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; C-001
- **Summary:** Spectra at many positions are shown; maps lack a colour scale and conditions.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04
- Registry changes made in this phase: none
