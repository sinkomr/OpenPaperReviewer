# Group D: ARPES and APS measurements

### D-01: ARPES shows the surface recovered

**Claim (verbatim).** "Angle-resolved photoemission spectroscopy (ARPES) measurements of the valence band dispersion in Al0.4Ga0.6N demonstrate that the film surface is recovered after InN decapping" (Abstract; Sec. 5)

**Internal evidence.** Figure 8b,c is dominated by non-dispersing bands near 4.7 and 9 eV binding energy. Some momentum-dependent intensity is visible; I confirmed it by subtracting the momentum-averaged intensity from a smoothed copy of the published panels (a check on the image, not on data). No reference spectrum of a never-exposed or uncapped surface is shown.

**Literature.** Reference 25, for example, checked recovery after decapping by LEED [C-002].

**Alternatives.** Non-dispersing weight can come from alloy disorder, adsorbates, residual In or oxide, or momentum broadening by roughness. These are not separated.

**Standard practice.** Raw and processed cuts, momentum and energy distribution curves, and the uncapped comparison (P-16, P-17).

**Strongest reading.** After decapping, the surface is ordered and clean enough for faint band dispersion to be seen.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; paper: Table 1; C-002
- **Would settle it:** ARPES of decapped, never-exposed and uncapped air-exposed films under identical settings.
- **Summary:** Weak momentum-dependent intensity shows some ordered surface, not a recovered one.

### D-02: Isoenergy map and Brillouin zone

**Claim (verbatim).** "The isoenergy surface measurement taken at 750 eV with circular polarization reveals the high symmetry directions of Al0.4Ga0.6N, with the Brillouin zone is shown in red for reference" (Sec. 3, p. 8, Fig. 8a)

**Internal evidence.** Figure 8a carries a single red dashed line at kx = 0 and no zone boundary. The map shows one diagonal and one arc-like weak feature; no sixfold pattern can be identified.

**Literature.** Calculation: for a = 3.16 Å, |ΓK| = 4π/(3a) = 1.33 Å⁻¹ and the reciprocal vector is 4π/(√3 a) = 2.30 Å⁻¹, so the plotted window could hold a zone overlay.

**Alternatives.** The arcs could follow a detector or normalisation pattern; no symmetrised map or second sample is given.

**Standard practice.** Overlay the zone and show symmetry of the features (P-17).

**Strongest reading.** The map has some momentum structure.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8a
- **Would settle it:** Zone overlay on a wider map with its processing described.
- **Summary:** No Brillouin zone is drawn and the map shows only partial diffuse arcs.

### D-03: Inverted parabola at Γ

**Claim (verbatim).** "The expected inverted parabolic energy-momentum dispersion around Γ was also resolved" (Sec. 3, p. 8, Fig. 8b,c)

**Internal evidence.** The red curve "traces" the dispersion; no fitted peak positions, curvature or effective mass are given. Unaided, the parabola is hard to see at either temperature. In my background-subtracted copy, momentum-dependent weight appears but is left–right uneven and does not define the whole curve.

**Literature.** None needed.

**Alternatives.** A drawn guide can lead the eye; the pattern could be matrix-element-modulated angle-integrated density of states. No peak analysis excludes this.

**Standard practice.** EDC or MDC peak positions with uncertainties, and the unmarked image (P-16, P-17).

**Strongest reading.** There is faint momentum-dependent intensity broadly compatible with a hole-like valence band.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** Extracted peak positions overlaid on calculated bands, with a longer acquisition.
- **Summary:** A hand-drawn curve carries the dispersion; the data show at most a faint trace of it.

### D-04: Weak signal from alloy disorder

**Claim (verbatim).** "the weak signal is primarily due to cation disorder in the Al0.4Ga0.6N random alloy." (Sec. 3, p. 8)

**Internal evidence.** No binary GaN or AlN film is decapped and measured, and no estimate of disorder broadening is made.

**Literature.** The DFT study cited for comparison computes effective band structures of random alloys [C-005]; its abstract gives no number that would set the signal here.

**Alternatives.** Residual In (below 5%), oxygen, carbon, roughness, charging of an undoped film and low soft X-ray cross section each reduce contrast. None is excluded.

**Standard practice.** Decapped GaN or AlN under the same settings (P-15).

**Strongest reading.** Alloy disorder is one likely contributor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3, p. 8; C-005
- **Would settle it:** The same cap and decap on a binary nitride film.
- **Summary:** No control separates alloy disorder from surface residue, charging or cross section.

### D-05: Agreement with DFT

**Check.** Figure 8 overlays no calculation. The cited work does compute random-alloy band structures [C-005], but any hole-like valence band at Γ would match qualitatively. Overlaying the calculated band with extracted peaks would make it testable.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; C-005
- **Would settle it:** Overlay of the calculated band on extracted peak positions.
- **Summary:** No calculated band is shown or compared.

### D-06: Bands need minimal oxygen

**Check.** No spectrum with higher oxygen is shown and "minimal" is not quantified. Pairs of XPS oxygen content and ARPES cuts would settle it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3, p. 8
- **Would settle it:** XPS oxygen content paired with ARPES cuts.
- **Summary:** No ARPES with higher oxygen and no oxygen values are shown.

### D-07: Uncapped films show no bands

**Claim (verbatim).** "attempts to take ARPES measurements of similar AlGaN films that had not been capped, where band dispersion could not be observed due to signal saturation by surface contaminants." (Sec. 3, p. 8)

**Internal evidence.** No uncapped spectrum, treatment, measurement settings or number of films is given. Figure S4 shows that an uncapped film had large pits, so uncapped and capped films may differ for reasons other than the cap.

**Literature.** None cited.

**Alternatives.** Uncapped films may have failed because of charging, growth defects or not being degassed at the same temperature.

**Standard practice.** Show the control, given the same thermal treatment (P-1, P-15).

**Strongest reading.** The authors report a null result on uncapped films; it cannot be assessed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3, p. 8
- **Would settle it:** Uncapped air-exposed film, annealed as the capped one, measured identically.
- **Summary:** The decisive control is described but not shown.

### D-08: Indium below 5% at APS

**Check.** Figure S3 shows In 3d and 4d lines. My rough estimate from the In 4d and Ga 3d areas in the inset (cross-section ratio recalled, unverified) gives a few at.%. The paper gives no quantification method or uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S3
- **Summary:** The In 4d to Ga 3d ratio in the inset is consistent with a few at.% In.

### D-09: Surface fully recovered

**Claim (verbatim).** "The AlGaN surface was fully recovered following decapping." (Sec. 3, p. 8)

**Internal evidence.** Not marked headline: the abstract's statement is D-01; this is the stronger wording used in the body. Table 1 gives 11.3 at.% O, 3.9 at.% C and 0.4 at.% In after decapping in the XPS. At the APS the surface kept up to 5% In, with oxygen depending on the vacuum, and Figure S3 shows O 1s and C 1s lines. The text calls O and C there "very little" without a number.

**Literature.** None needed.

**Alternatives.** Much of the oxygen may come from the chamber after decapping, not from the cap. That changes its origin, not the fact that the surface is not fully recovered.

**Standard practice.** Define recovery against a never-exposed reference (P-3).

**Strongest reading.** The surface is recovered enough to show diffraction and faint bands, with residual In, C and O.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1; paper: Fig. S3; paper: Sec. 3, p. 8
- **Would settle it:** Quantified composition of the ARPES surface against a never-exposed film.
- **Summary:** The paper reports residual In, oxygen and carbon after decapping.

### D-10: Energy of the isoenergy map

**Check.** In Figure 8b,c the drawn valence-band maximum is at about 3.6 eV binding energy and the strong band at 4.7 eV. A cut 4.7 eV below the maximum would sit near 8.3 eV. The caption most likely means binding energy 4.7 eV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 8b
- **Would settle it:** Correct the caption or state the cut energy.
- **Summary:** 4.7 eV appears to be the binding energy; the drawn maximum is near 3.6 eV.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 5 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07
- Registry changes made in this phase: none
