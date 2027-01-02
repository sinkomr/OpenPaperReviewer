# Group B: descriptors and processing

### B-01: refined lateral roughness

**Claim (verbatim).** "The framework introduces a refined root mean square lateral sidewall roughness descriptor" (Abstract)

**Internal evidence.** Eqs. (4), (B4)-(B5): Rq of each filtered lateral line, averaged over lines at different heights, with stated λS and λC. The chain starts from Eq. (B1), which is wrong as written (B-03).

**Literature.** Rq of sidewall line profiles from tilted-scanner AFM is reported by Yoo et al. [C-007]; the paper itself cites tilted-AFM line-edge roughness work [16], [20]. Yoo et al. mention filtering but give no cutoff and describe no averaging over heights.

**Alternatives.** Not applicable.

**Standard practice.** A refinement should be named and shown to differ from the usual quantity (P-13).

**Strongest reading.** The paper specifies a bandwidth-defined, height-averaged Rq for qubit sidewalls. This is a useful specification of an existing quantity. The authors can reply that the specification (Sec. II.C, App. B.2) is the refinement; it holds once Eq. (B1) is corrected, and no gain in performance is demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (4), (B1), (B4)-(B5); C-007
- **Would settle it:** A statement of what is refined, with a comparison against a single-line or unfiltered Rq.
- **Summary:** A specified, height-averaged Rq whose printed projection is wrong; no gain over usual Rq is shown.

### B-02: new curvature radius

**Check.** Eqs. (B6)-(B12) define the inverse of the line-averaged RMS curvature along arc length. The definition is explicit. No precedent for using it as a sidewall descriptor was found or searched for beyond the paper's references.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** The descriptor is defined explicitly; its novelty was not independently searched.

### B-03: tilted-scan projection

**Claim (verbatim).** "For the measurement geometry used in this work, this projection is approximated by" (App. B.2, Eq. (B1))

**Internal evidence.** Eq. (B1): X_LSP ≈ Z_AFM cos θ, θ being 'the angle between the substrate normal and the AFM measurement direction' (50° wedge). Geometry: let the wall be inclined φ to the substrate. A lateral shift δX moves the surface by δX sin φ along its normal; the AFM reads δz = δX sin φ / cos(φ − θ). So δX = δz cos(φ − θ)/sin φ. For a vertical wall (φ = 90°) δX = δz sin θ; for a wall perpendicular to the AFM axis (φ = θ) δX = δz / sin θ. Neither is δz cos θ. At θ = 50°: cos θ = 0.643, sin θ = 0.766 (ratio 1.19), 1/sin θ = 1.305 (ratio 2.03). These two ratios bracket walls inclined between θ and 90° to the substrate; shallower walls give larger ones.

**Literature.** Yoo et al., with the same definition of the tilt angle, use X = Z'·sin θ for vertical sidewalls [C-007].

**Alternatives.** θ may have been meant as the angle between the sidewall normal and the AFM axis (40° for a vertical wall), for which cos θ would be right for such a wall; the text and Fig. 6 define it from the substrate normal. The software (SPIP, Sec. VI.D) may also have applied a different conversion; the paper does not say.

**Standard practice.** The projection must be written for the stated geometry (P-3, P-12).

**Strongest reading.** The lateral profile is proportional to the measured height, with a factor that depends on θ and the local wall angle.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: App. B.2, Eq. (B1), Fig. 6; C-007
- **Would settle it:** The conversion actually coded, checked on a grating of known line-edge roughness.
- **Summary:** If applied as written, Rq is low by a factor of about 1.2 to 2 or more.

### B-04: effective probe radius

**Claim (verbatim).** "The effective radius of the batch of probes used - including wear - was estimated from images and profiles of a sample designed for AFM probe characterization and found to be" (Sec. VI.B, Eq. (5))

**Internal evidence.** App. E: characterizer protrusion radii < 5 nm; six sharpest features of a 93-line average give 21.7 nm; 128 single lines give an average smallest protrusion radius of 8.5 nm (Fig. 8). The result 10.9 nm is half of 21.7, from the assumption that sample and probe radii are comparable (App. C.1). For circle-on-circle dilation the image radius is r_probe + r_sample. With r_sample < 5 nm and 21.7 nm observed, r_probe = 16.7 to 21.7 nm. If instead the 8.5 nm single-line value is real, r_probe ≤ 8.5 nm. 10.9 nm lies in neither interval. The stated u = 6.3 nm (Eq. (C5), rectangular from 0 to 21.7 nm) lets 10.9 nm reach 17.2 nm, just into the first interval, and 4.6 nm, into the second; the two intervals still exclude each other, so the data do not fix the value. The text also calls 21.7 > 8.5 nm confirmation that the bound is conservative.

**Literature.** Villarrubia: the tip apex radius cannot exceed the radius at the top of the sharpest isolated maximum in the image [C-006]. [63], cited for the 5 nm, could not be opened [C-009].

**Alternatives.** The 8.5 nm values may be noise or feedback spikes sharper than the tip [C-006]; then single-line curvature is noise-dominated at this scale, which affects Rρ. Averaging 93 lines may blunt apexes through drift, or, if the lines cross different protrusions, smear them, inflating 21.7 nm. The sample radius is quoted second-hand; App. C.3 counts it within the uncertainty.

**Standard practice.** Tip radius is normally obtained by blind reconstruction or a calibrated characterizer, with the known sample radius subtracted (P-4, P-11).

**Strongest reading.** The probe radius is somewhere below about 22 nm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: App. C.1, C.2, App. E, Figs. 7-8; C-006
- **Would settle it:** Blind tip reconstruction or imaging a characterizer of certified radius, before and after the series.
- **Summary:** 10.9 nm rests on an assumption at odds with the stated sample radius and observed radii.

### B-05: traceability of the correction

**Claim (verbatim).** "Consequently, the method remains traceable through the AFM calibration" (App. C.3)

**Internal evidence.** The radius rests on an assumed equality of sample and probe radius and a rectangular prior from zero to the observed value.

**Literature.** No source is offered.

**Alternatives.** Not applicable.

**Standard practice.** Traceability needs a calibration chain with a stated uncertainty for each input, including the characterizer (P-4).

**Strongest reading.** The length scale of the AFM is traceable; the probe-radius correction is an assumption.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: App. C.3
- **Would settle it:** Calibrated characterizer or an uncertainty budget for the sample radius.
- **Summary:** Calibrated axes do not make an assumed tip radius traceable.

### B-06: curvature correction formulae

**Claim (verbatim).** "The local radius of curvature corrected for the probe radius is therefore given by" (App. B.3)

**Internal evidence.** Eq. (B8) ρ = ρOBS + r is right for circle-on-circle geometry with the stated signs. But Eq. (C4)'s third branch (ρOBS + r ≥ 0) returns a positive radius for an observed protrusion sharper than r (e.g. ρOBS = −5 nm, r = 10.9 nm gives +5.9 nm), App. C.4 writes ρ = ρOBS − r, and Sec. III.B writes ρ = ρOBS − r = −21.8 + 10.9.

**Literature.** Additivity follows from dilation [C-006].

**Alternatives.** The floor of App. E.1, applied first, keeps the bad branch from being reached if the code does it in that order.

**Standard practice.** Formulae, signs and code should agree (P-8).

**Strongest reading.** Eq. (B8) with the floor applied first.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (B7)-(B9), (C4), App. C.4, Sec. III.B
- **Would settle it:** The analysis code, or corrected piecewise formulae.
- **Summary:** The basic correction is right; the piecewise form and two signs are wrong.

### B-07: protrusion floor

**Claim (verbatim).** "a conservative lower limit of 21.8 nm is applied on the observed radius of protrusions" (App. E.1)

**Internal evidence.** All observed protrusion radii below 21.8 nm are set to 21.8 nm, so corrected values cannot be sharper than 10.9 nm. It caps the contribution of sharp features to κRMS and so tends to raise Rρ. The paper says so ('a radius significantly smaller than 21.8 nm cannot be measured').

**Literature.** Consistent with a resolution limit if the probe radius were 21.8 nm [C-006], which contradicts the 10.9 nm used for the correction.

**Alternatives.** Not applicable.

**Standard practice.** A floor is a censoring step; the fraction of points censored should be reported (P-5).

**Strongest reading.** It is a stated resolution floor. It is conservative about reporting sharp features, not about field concentration.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. E.1
- **Would settle it:** Fraction of points floored per profile and Rρ with the floor varied.
- **Summary:** A stated floor; 'conservative' only in one direction, and its effect on Rρ is not shown.

### B-08: reported minimum radius

**Claim (verbatim).** "Corrected for the probe shape, the best estimate of the local radius of curvature is ρ = ρOBS − ρeff probe = −21.8 nm + 10.9 nm = −10.9 nm." (Sec. III.B)

**Internal evidence.** The observed −21.80 nm in Fig. 4c is exactly the floor of App. E.1, and the text says it equals the resolution limit. The number is therefore the floor, not a measurement. The formula sign is also wrong (B-06).

**Literature.** Not needed.

**Alternatives.** The true feature may be of any sharpness below the floor.

**Standard practice.** A censored value is reported as a bound (P-2).

**Strongest reading.** The feature is at or beyond the resolution limit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.B, Fig. 4c, App. E.1
- **Would settle it:** Re-measure with a sharper, characterized probe.
- **Summary:** A floored value quoted as a best estimate.

### B-09: robust sidewall detection

**Claim (verbatim).** "the height-based sidewall detection method provides a robust and reproducible definition of the transition length" (Sec. II.E)

**Internal evidence.** Fig. 2 applies three methods to one profile each of two structures. In Fig. 2a the widths differ visibly (summed-gradient extends to about 378 nm, others to about 340 nm). No repeat scans, threshold variation or statistics.

**Literature.** None cited.

**Alternatives.** Agreement on two profiles may not hold for bumps or overshoots as in Fig. 4a (device 6).

**Standard practice.** Robustness needs threshold sweeps and repeated scans (P-6).

**Strongest reading.** The methods return plausible edges on two clean profiles.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II.E, Fig. 2
- **Would settle it:** Widths over all lines and repeats with thresholds varied.
- **Summary:** Robustness and reproducibility are asserted from two example profiles.

### B-10: validity checks

**Claim (verbatim).** "all measurements were checked for signs of instability and related artifacts" (App. D)

**Internal evidence.** Four criteria are listed; no phase, trace-retrace or setpoint data are shown.

**Literature.** [59]-[61] not opened.

**Alternatives.** Not applicable.

**Standard practice.** One example of phase and trace-retrace data would show the criteria at work.

**Strongest reading.** The criteria are stated.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. D
- **Would settle it:** Phase and retrace data for a representative scan.
- **Summary:** Criteria are stated but no data show they were met.

### B-11: cutoffs for Rρ

**Claim (verbatim).** "A short-wavelength cutoff of λS = 8 nm and λS = 25 nm was applied to the capacitor and electrode profiles, respectively." (Sec. III.B)

**Internal evidence.** Sec. VI.C gives λS = 25 nm for linear components including capacitor pads, and λS = 8 nm for JJ electrode Rρ: the reverse.

**Literature.** None needed.

**Alternatives.** One of the two sections is a transposition.

**Standard practice.** Processing parameters must be stated once and consistently (P-5, P-8).

**Strongest reading.** Cutoffs of 8 and 25 nm were used.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.B versus Sec. VI.C
- **Would settle it:** The code or a corrected statement.
- **Summary:** Methods and results assign the two cutoffs oppositely.

## Group B summary

- Verdicts: 1 Supported, 4 Partially Supported, 3 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04, B-07, B-09, B-11
- Registry changes made in this phase: none
