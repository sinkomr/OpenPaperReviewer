# Group A: fabrication and mirror

### A-01: superconducting levitation of a 30 µg micromirror

**Claim (verbatim).** In the registry (Abstract).

**Internal evidence.** Figs. 1–4 show the device, lift-off, a lifetime curve, camera tracks and an interferometer spectrum. The mass is an estimate (A-04).

**Literature.** Ref. [10] already reports "superconducting levitation of a mg-scale cavity mirror": a small coated mirror levitated above a superconductor disk at ambient condition and used as the end mirror of a cavity [C-002]. The paper cites it only in a group on removing supports.

**Alternatives.** None material: the motion at 50–170 Hz and the loss of levitation on heating are what a free superconducting levitator gives.

**Standard practice.** A new method is normally set against the closest earlier one (P-13).

**Strongest reading.** As written: a method is introduced and demonstrated. The claim does not say "first". A reader should be told how it differs from [10]: superconductor on the object, microgram mass, quadrupole trap, cryogenic.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1–4; C-002
- **Summary:** Levitation of the device is shown; the difference from the earlier levitated mirror [10] deserves a sentence.

### A-02: dimple geometry

**Claim (verbatim).** In the registry (p. 3).

**Internal evidence.** A parabola of radius r and curvature radius R has sag h = r²/(2R). With r = 10 µm and R = 120 µm, h = 100 µm² / 240 µm = 0.42 µm. With h = 4 µm and r = 10 µm, R = 100 / 8 = 12.5 µm. The stated depth, diameter and ROC cannot all hold; they differ by a factor of about 10. The diameter agrees with Fig. 1(d) (about 20 µm). The white-light profile and fit behind ROC = 120(1), 122(1) µm are not shown.

**Literature.** Not needed: geometry.

**Alternatives.** The 4 µm may be an etch depth that includes material removed around the dimple, or a typing error; the text calls it the depth of the parabola.

**Standard practice.** A surface profile with the fit (P-9) would show which number is right.

**Strongest reading.** A shallow dimple about 20 µm across exists; its depth and curvature as a set are not as stated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 (depth, diameter, ROC)
- **Would settle it:** the white-light-interferometry line profile with the parabolic fit.
- **Summary:** Depth 4 µm and diameter 20 µm imply a curvature radius near 12.5 µm, not 120 µm.

### A-03: localized coating reduces stress deformation

**Check.** Standard thin-film mechanics: a coating over a smaller area bends less of the membrane. No comparison is shown, and none is needed for the qualitative statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A qualitative design statement consistent with thin-film mechanics.

### A-04: mass budget

**Check.** A 100 µm sphere of density 10.9 g/cm³ [C-007] weighs 5.7 µg. The listed parts sum to 4 × 5.6 + 10 + 0.5 = 32.9 µg, consistent with "approximately 30 µg"; the membrane mass is not derived.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5, p. 12; C-007
- **Summary:** The parts add to about 30 µg within the precision claimed.

### A-05: finesse above 10^4

**Claim (verbatim).** In the registry (p. 5).

**Internal evidence.** Fig. 1(e) shows one reflection trace with 1 GHz sidebands; the central dip has a full width of about 0.33 ± 0.05 GHz (read from the plot). Eq. (4) needs the cavity length L, which is "estimated from calibrated microscope images" and never given; no linewidth or finesse value with uncertainty is printed. From the figure's width, F ≥ 10^4 requires L ≤ c/(2 F Δν) = 3.0×10^8 / (2 × 10^4 × 3.3×10^8 Hz) = 45 µm. That is a possible length for a cavity on a 120 µm curvature mirror, but the reader cannot check it.

**Literature.** The same laboratory line of work determines L from the measured free spectral range and cross-checks finesse by ring-down [C-009]. Here the free spectral range exceeded the tuning range.

**Alternatives.** A longer true length lowers F in proportion. The fit also misses the depth of one sideband, so the frequency scale and width carry some uncertainty.

**Standard practice.** L, Δν, F, uncertainties and number of devices (P-3, P-25, P-18). The mirror measured is unreleased, at room temperature and without spheres; the levitated device was not measured, which the text says.

**Strongest reading.** A cavity formed with one unreleased mirror showed a resonance; the coating is specified at 10 ppm, so a high finesse is expected. The value "> 10^4" cannot be checked from what is given.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5, p. 15, Fig. 1(e); C-009
- **Would settle it:** the measured linewidth and cavity length with uncertainties, and the same measurement on a released device with spheres fitted.
- **Summary:** The cavity length that converts the linewidth into a finesse is not reported.

### A-06: finesse loss at long spacing is geometric

**Check.** No finesse-against-length data are shown (P-9). Clipping beyond the parabolic region is a plausible cause, but alignment and mode matching are not excluded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 15
- **Would settle it:** finesse against cavity length for one or more devices.
- **Summary:** No data on finesse against spacing are shown.

## Group A summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
