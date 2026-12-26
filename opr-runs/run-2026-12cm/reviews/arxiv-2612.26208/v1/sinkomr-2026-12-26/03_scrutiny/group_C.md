# Phase 3: Group C, FIB milling and aperture geometry

### C-01: Aperture diameter range

**Claim (verbatim).** "focused ion beam (FIB) milling of apertures with diameters in the range of 25–80 nm." (Abstract)

**Internal evidence.** Fig. 7: exit diameter about 19 nm (0.5 s) to 50 nm; entrance about 30 to 80 nm. The abstract's 25–80 nm is within what was milled. Note for readers: the upper end is the entrance face; the flow-limiting exit diameter stays at or below about 50 nm, and the conclusions quote 25–55 nm (C-02).

**Literature.** Patterson et al. report 18–100 nm exit diameters with a similar beam [C-012].

**Alternatives.** Edge-definition choices change values by several nm.

**Standard practice.** No independent TEM check (P-17).

**Strongest reading.** Apertures of roughly 20–80 nm were milled.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Summary:** Fig. 7 spans about 19–80 nm, counting entrance and exit faces.

### C-02: Conclusion diameter range

**Claim (verbatim).** "yielding apertures with diameters ranging from 25 to 55 nm." (Sec. IV, p.8)

**Internal evidence.** Exit values from 1 to 9 s run from 28 to 50 nm; 0.5 s gives about 19 nm; entrance values reach 80 nm.

**Literature.** None.

**Alternatives.** Mean of faces could be meant; not said.

**Standard practice.** P-10.

**Strongest reading.** Exit diameters of about 20–50 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Would settle it:** One stated face and range throughout.
- **Summary:** Matches neither the plotted exit range (19–50 nm) nor the abstract (25–80 nm).

### C-03: Short exposures stay circular

**Check.** Seen in Figs 3, 4 and 7; the smallest holes span only a few pixels, so circularity there is coarse.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs 3, 7
- **Summary:** Fig. 3 shows round holes growing slowly.

### C-04: Drift distortion and exclusion

**Check.** Fig. 3 shows vertically elongated holes at 11–20 s. Exposure length and milling order are confounded, which the paper states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Elongated holes are visible, and the exclusion is disclosed.

### C-05: Cone confirmed by SE and TE

**Claim (verbatim).** "Consistent differences in the measured aperture diameters between the SE and TE modes were observed, confirming the conical profile of the FIB-milled channels." (Sec. III, p.6)

**Internal evidence.** No SE diameters are tabulated. The cone inference rests better on the two-level intensity profiles of Figs 5 and 6 (C-07). The edge criterion is not stated.

**Literature.** Patterson et al. saw near-conical holes by TEM [C-012].

**Alternatives.** SE edge contrast and TE thickness contrast measure different things.

**Standard practice.** P-17.

**Strongest reading.** The profiles are consistent with a conical hole.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs 4–6; C-012
- **Would settle it:** A TEM tilt series or FIB cross-section.
- **Summary:** A cone is likely, but SE values are not given and SE/TE can differ for imaging reasons.

### C-06: Four measurements as error bar

**Claim (verbatim).** "yielding four independent measurements for each individual aperture. The sample standard deviation (using Bessel’s correction, n − 1) across these four datasets was used as the error bar" (Sec. III, p.6)

**Internal evidence.** Four images (BF and DF, both sides) of one aperture. Fig. 7 gives separate top and bottom series, so how four values enter one face's bar is unclear. Figs 5 and 6, both 3 s, read 36.2 and 43.2 nm for the inner width, a 7 nm difference.

**Literature.** None.

**Alternatives.** Systematic threshold and scale errors are common to all four.

**Standard practice.** P-13.

**Strongest reading.** An imaging-repeatability estimate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III; Fig. 7 caption
- **Would settle it:** Diameters of many apertures at each exposure.
- **Summary:** The bar reflects imaging repeatability of one hole, not hole-to-hole spread or SEM calibration.

### C-07: Entrance–exit difference

**Claim (verbatim).** "the top aperture diameter exceeding the bottom diameter by approximately 25-30 nm for exposure times above 1 s." (Sec. IV, p.8; Fig. 7 inset)

**Internal evidence.** Read from the inset: 25.6 (1 s), then 25.1–30.5 nm. θ = atan(ΔD/2 / 50 nm) gives 14.0° to 16.7°, as stated on p.6. One aperture per time; no uncertainty on ΔD. Calling a factor of about 1.9 between entrance and exit at 1 s 'slightly conical' understates it. The top and bottom edge criteria are not defined.

**Literature.** Near-conical Ga FIB pores are reported [C-012].

**Alternatives.** Thickness-dependent scattering sets the ramp width; the beam at 30 kV is much narrower than the roughly 17 nm ramps, so beam blur alone does not explain them.

**Standard practice.** P-17 not met; a note, not a failure.

**Strongest reading.** As claimed, for these apertures and this edge definition.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7 inset
- **Summary:** Inset values from 1 s lie at 25–30.5 nm; the cone angle of 14–17° follows.

### C-08: Departure from cylindrical puncture

**Claim (verbatim).** "We also analyze how the FIB milling process shifts away from a sharp cylindrical puncture regime over time." (Abstract)

**Internal evidence.** ΔD is about 11.5 nm at 0.5 s, 25.6 nm at 1 s, then flat. The exit diameter is already smaller than the entrance at the shortest quantified time, so no cylindrical regime is observed. Growth of diameter with time is documented.

**Literature.** Patterson et al. track breakthrough with a back-face detector [C-012]; this paper does not.

**Alternatives.** Gaussian beam tails give both a taper and slow growth from the start.

**Standard practice.** Only two points below 2 s.

**Strongest reading.** Diameter grows sublinearly; the taper is established by about 1 s.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7 inset; Sec. III
- **Would settle it:** Profiles at sub-second exposures around breakthrough.
- **Summary:** Taper changes only below about 1 s; no cylindrical stage or breakthrough is measured.

### C-09: Power-law fit

**Check.** Refit of the nine points read from Fig. 8 gives α = 27.7 nm, b = 0.28 ± 0.02, consistent. No uncertainty is printed, the 0.5 s point of Fig. 7 (about 19 nm; the law predicts 24) is left out without saying so, and Fig. 8 does not say it shows exit diameters.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8
- **Summary:** A refit of the plotted points gives b = 0.28 ± 0.02.

### C-10: Instant puncture and ion transmission

**Claim (verbatim).** "Once the through-hole is established, the majority of the primary ions pass directly through the open aperture without interacting with its sidewalls" (Sec. III, p.7)

**Internal evidence.** No breakthrough time or transmitted current is measured.

**Literature.** Patterson et al. describe detection of transmitted particles [C-012].

**Alternatives.** For a Gaussian beam with a removal threshold, D² = 8σ² ln(t/t0). Fitting the Fig. 8 points gives σ ≈ 10 nm with an rms residual of 1.7 nm (power law: 1.4 nm), and predicts only about 6–8 nm at 0.5 s (depending on the values read) against about 19 nm measured, so it is not a complete model either. The data do not select a mechanism.

**Standard practice.** P-5.

**Strongest reading.** Holes open within 0.5 s or less and then widen slowly.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** Back-face ion detection or a sputtering simulation.
- **Summary:** The exponent does not show this; a Gaussian beam-tail model also gives slow growth.

### C-11: Through-holes enabled

**Check.** Dark-field zero signal and bright-field saturation inside the holes are consistent with through-holes at the imaged exposures. 'Reliable' is not quantified. The aspect-ratio 5:1 statement attributed to Ref. 9 is not in its abstract.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs 5, 6
- **Summary:** Transmission images show open holes.

## Group C summary

- Verdicts: 6 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
