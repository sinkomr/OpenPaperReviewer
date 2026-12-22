# Phase 3: Group D, Magnetoconductance

### D-01: Quasi-periodic oscillations

**Check.** Raw traces (Figs. 5a, S10a) show clear structure; in my digitization most of the 12 traces correlate 0.8-0.9 with their mirror image, as two-terminal symmetry requires.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a, Fig. S10a
- **Summary:** Raw traces show reproducible, near-even-in-B conductance structure.

### D-02: Dominant 2.5 per tesla peak and area

**Claim (verbatim).** "a field period of 0.4 T in Δ𝐵 corresponds to an Aharonov-Bohm" (p.14; Fig. 5c)

**Internal evidence.** h/(e × 0.4 T) = 10340 nm2 and a hexagon side of 63 nm (checked). The field range 3.59 T gives resolution of about 0.28 T^-1 (0.56 if the two field signs are redundant).

Reanalysis: I digitized the 12 raw traces of Fig. S10a and averaged FFT amplitudes. With a 0.4 T moving average the leading peaks are 2.24-2.52 and 3.95 T^-1, close to the paper. With 0.25 or 0.3 T windows the 3.95 peak is the largest. With a parabola or 4th/6th-order polynomial removed, the largest peak is at 2.25 T^-1 (amplitude about 5.3-5.9) but 1.5 T^-1 is nearly as high (5.1-5.4) and exceeds the value at 2.5 (about 4.0). A 0.4 T moving average passes about 0.5 of 1.5 T^-1 and 0.9 of 2.25 T^-1. Individual traces peak anywhere from 1.2 to 4.0 T^-1. The paper's smoothing method is not stated, so a moving average is my assumption; digitization adds some error.

**Literature.** h/e periodicity in GaAs/InAs shells is established [C-010].

**Alternatives.** A broad fluctuation spectrum shaped by a high-pass filter.

**Standard practice.** Show that the peak survives processing choices (P-6). (P-6, P-10)

**Strongest reading.** A maximum near 2.25-2.5 T^-1 survives most choices, within a broad band with nearly equal weight near 1.5 T^-1; at 2.25 T^-1 the loop side would be about 60 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5, Fig. S10a
- **Would settle it:** Spectra of the raw traces for several background methods and windows, with a stated resolution.
- **Summary:** The area arithmetic is right, but how far 2.5 per tesla stands above other frequencies depends on the background subtraction.

### D-03: AB-like, phase-coherent tubular shell

**Claim (verbatim).** "Aharonov-Bohm-like oscillations, suggesting a phase-coherent tubular InAs shell" (Abstract; p.14; conclusion)

**Internal evidence.** For: spectral weight near the h/e frequency expected for a loop inside the shell. Against: the perpendicular-field trace (Fig. S10b) fluctuates about twice as strongly as the axial one, with a peak at 3.3 T^-1, so structure of this kind arises without flux along the wire; adjacent-gate traces correlate weakly (mean of all pairs 0.06 in my digitization, after removing a parabola); period and dominance vary (D-02, D-08).

**Literature.** Haas et al. identify h/e oscillations in GaAs/InAs by their disappearance on tilting while universal fluctuations persist at all angles [C-004].

**Alternatives.** Universal conductance fluctuations in a diffusive 1 um wire, whose axial-field correlation scale is set by the cross-section and therefore also lies near h/e.

**Standard practice.** Angle dependence and gate statistics are the usual test (P-14). (P-5, P-14)

**Strongest reading.** The devices show quantum-interference conductance structure at 15 mK; it is compatible with, but does not demonstrate, Aharonov-Bohm interference in a tubular shell.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Figs. S10-S11; C-004
- **Would settle it:** A field-angle series and a dense gate-field map showing an h/e peak that fades with tilt and persists over many gate values.
- **Summary:** Phase-coherent conductance fluctuations are shown; their origin in orbits around a tubular shell is not separated from universal conductance fluctuations.

### D-04: Robust against gate voltage

**Claim (verbatim).** "interference is robust against changes" (p.14; Fig. 5e)

**Internal evidence.** Fig. 5e averages 12 traces over 31.75-38 V with a band about ±0.35 of the mean. My per-trace dominant frequencies (parabola removed) range from 1.2 to 4.0 T^-1.

**Literature.** None beyond D-03.

**Alternatives.** An average of fluctuation spectra under a fixed filter keeps the filter's preferred band whether or not a fixed period exists.

**Standard practice.** A dense map would show it. (P-6, P-14)

**Strongest reading.** The averaged spectrum under the authors' processing retains its two maxima over this narrow gate window.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d,e, Fig. S10a
- **Would settle it:** A gate-field FFT map of unfiltered or polynomial-detrended data.
- **Summary:** The average keeps a 2.5 per tesla maximum under the same filter; single traces do not.

### D-05: Second peak read as h/2e

**Claim (verbatim).** "attributed to an ℎ/2𝑒 contribution" (p.14)

**Internal evidence.** 2.07e-15 Wb × 4 T^-1 = 8270 nm2 and side 56.4 nm (checked). The same loop would give h/2e at 5 T^-1.

**Literature.** None cited.

**Alternatives.** A second UCF feature; a filter-window effect.

**Standard practice.** An h/2e assignment normally uses phase rigidity and angle dependence. (P-5)

**Strongest reading.** A second maximum near 3.9 T^-1 exists under the stated processing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.14; Fig. 5e
- **Would settle it:** Temperature, angle and phase behaviour of the 4 per tesla component.
- **Summary:** The peak sits at 1.6 times the fundamental, and no test separates h/2e from a fluctuation feature; the paper calls it tentative.

### D-06: Carriers near the outer surface

**Claim (verbatim).** "with the interfering electrons located near the outer surface of the" (p.14)

**Internal evidence.** A 2.5 ± 0.3 T^-1 peak gives a hexagon side from about 59 to 67 nm; other peaks (D-05, D-08) give other radii. Loop radius near 63 nm against outer 65.2 nm.

**Literature.** Ref. 16 concerns GaAs/InAs [C-010].

**Alternatives.** The valence-band offset changes strongly with Sb and may shift charge toward the inner interface.

**Standard practice.** A calculation for this structure is expected. (P-5)

**Strongest reading.** The nominal loop area is slightly smaller than the outer cross-section.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.14; C-010
- **Would settle it:** Schrodinger-Poisson calculation for this GaAsSb/InAs geometry.
- **Summary:** The radius has wide uncertainty, and the cited band structure is for GaAs cores, not GaAsSb.

### D-07: Perpendicular-field loops

**Check.** With B perpendicular to the wire only loops with area projected on planes containing the axis pick up flux; the statement is geometry plus a hedge. It also shows that such structure appears with no axial flux (see D-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S10b,c
- **Summary:** For a transverse field, flux threads planes that contain the axis, and the periods differ from the cross-section, as hedged.

### D-08: Device C oscillations

**Claim (verbatim).** "Aharonov-Bohm-like oscillations are also observed in another" (p.15; Fig. S11)

**Internal evidence.** Fig. S11c (one gate) peaks near 1.9-2 T^-1; Fig. S11d (ten gates) peaks near 1.7 ± 0.2 T^-1 although its caption says near 2. Window 0.5 T here, 0.4 T for device A; both reported single-gate peaks sit at about one over the window. A side of 59.5 nm (area 9200 nm2) predicts h/e at 2.2 T^-1; 1.7 T^-1 corresponds to about 52 nm. The loop could be an inner path; no core radius is given for device C.

**Literature.** None cited.

**Alternatives.** UCF shaped by the background filter.

**Standard practice.** Same processing across devices (P-6). (P-6, P-10, P-11)

**Strongest reading.** Device C shows conductance structure with spectral weight from about 1.5 to 3.5 T^-1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S11c,d and caption
- **Would settle it:** Spectra of device C under one processing recipe, with the expected frequency from its measured geometry.
- **Summary:** Oscillations exist, but the gate-averaged spectrum peaks near 1.7 per tesla, not the stated 2, and the window again differs.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03
- Registry changes made in this phase: none
