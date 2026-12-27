# Phase 3: Group D

### D-01: same code on two vendors

**Claim (verbatim).** "The same code runs a correlated imaging, X-ray spectroscopy and diffraction workflow on microscopes from two different vendors" (Abstract; §3; §3.1)

**Internal evidence.** Fig. 3 shows HAADF, point spectrum, map and diffraction from both instruments. §3 says the same high-level code ran with instrument-specific settings. But the runs differ: the JEM-F200 wrote its archives during acquisition and took selected-area diffraction; the ThemIS was driven from a Jupyter notebook, took convergent-beam diffraction, and its archives were assembled afterwards with seven fields typed in by the operator (p.6). The abstract mentions none of this. No code or notebook diff is shown; the NOMAD record is said to hold the ThemIS notebook outputs (C-012, not reached).

**Literature.** Earlier software (Instamatic, C-001) already drives both vendors for diffraction tasks, so cross-vendor execution is plausible.

**Alternatives.** A notebook calling the same API functions in a hand-adapted sequence would give the same figure. Nothing in the paper excludes this.

**Standard practice.** P-1, P-6. The demonstration needs the two scripts, or one script with two configuration files.

**Strongest reading.** The NIMBUS API was used on both instruments to acquire the four signal types, with vendor-specific code kept below the API. That one unchanged workflow ran end to end on both is not shown. (The difference in recording is counted under F-01.)

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §3.1, p.6; Fig. 3
- **Would settle it:** publish the single workflow script and both configuration files, and rerun on the ThemIS with acquisition-time recording
- **Summary:** same API on both; an unchanged workflow script is not shown

### D-02: four JEM-F200 archives

**Check.** Fig. 3a-d shows the four modalities, consistent with four archives. The 59 minutes and the archives themselves were not checked (C-012).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-d
- **Summary:** figure shows the four products

### D-03: ThemIS archives assembled afterwards

**Check.** A plain statement of how the records were made, with operator-supplied fields listed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: §3.1, p.6
- **Summary:** stated by the paper about its own procedure

### D-04: X-ray line assignments

**Check.** Peaks in Figs. 3b,f and 5b sit at Si Kα and Ge Lα and Kα; Fig. 5b quotes 1.75, 1.21 and 9.89 keV against textbook 1.74, 1.19 and 9.89 (reviewer's recollection). A small feature near 11 keV fits Ge Kβ; one near 4.5 keV in Fig. 3b is not labelled.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b,f; Fig. 5b
- **Summary:** line positions match the labels

### D-05: maps resolve Ge layers

**Check.** Fig. 3c,g show five separate stripes each, matching the five bright lines of the HAADF groups.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c,g
- **Summary:** stripes are clearly separated

### D-06: markers from recorded coordinates

**Check.** The crosshair in Fig. 3a sits at fractional position about (0.95, 0.52), matching Fig. 5a and Fig. 5c (column 485, row 264 of 512; scan fields 0.894531 and 0.03125 equal 2·485/512-1 and 2·264/512-1). That the coordinates were read from the archives was not checked.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; Fig. 5a,c
- **Summary:** marker position agrees with the recorded pixel

### D-07: map field and figure geometry

**Claim (verbatim).** "A 128 × 128 pixel elemental map over a 625 nm field." (§3.1, p.5; Fig. 3c)

**Internal evidence.** Measured on the figure's embedded raster: image panels are about 972×845 px (aspect 1.15) for square data. In Fig. 3c the 100 nm bar (≈153 px) makes the panel ≈635 nm wide but only ≈550 nm high (±15 nm). Panel g: ≈243 by 211 nm against a 242 nm field. The box marking the square mapped region is 246×215 px in Fig. 3a (ratio 1.14) and 117×104 px in Fig. 3e (1.13). The diffraction panels confirm it: in Fig. 3d the three shortest reciprocal vectors have lengths 102, 107, 132 px and the two shortest subtend 78°; Fig. 3h gives about 106, 108, 111 px and 63–65°. Neither fits Si along <110> (two equal {111}, {002}/{111} = 1.155, angle 70.5°). Dividing horizontal components by 1.145 gives about 100, 100, 116 px and 71° (d) and 95, 100, 111 px and 70–72° (h): both then fit within measurement error. Compact diffraction spots and disks are themselves wider than tall (median 1.14 in d, 1.18 in h).

**Literature.** Si geometry is standard (diamond cubic).

**Alternatives.** Scan distortion or off-axis tilt could deform a pattern, but would not stretch the square overlay box by the same factor on two instruments.

**Standard practice.** P-4, P-8. Images with square pixels are shown with equal scale on both axes.

**Strongest reading.** The field width is consistent with the stated 625 nm. The displayed panels in Fig. 3a,c,d,e,g,h are stretched horizontally by about 14 %, so scale bars hold horizontally only and lattice angles are wrong as drawn.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3; §3.1
- **Would settle it:** replot Fig. 3 with equal axis scaling
- **Summary:** Fig. 3 images are stretched about 14 % horizontally

### D-08: diffraction at spectrum positions

**Check.** Diffraction patterns are shown, but nothing shows where the selected area was. A selected-area aperture sits on the optic axis, and the JEM-F200 spectrum point is near the edge of a 2.5 µm field; how the pattern was moved there (stage or shift) is not described. The ThemIS CBED is positioned by the probe.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.1; Fig. 3d
- **Would settle it:** the recorded stage or shift values and aperture size for the SAED event
- **Summary:** location of the selected-area pattern is not documented

## Group D summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
