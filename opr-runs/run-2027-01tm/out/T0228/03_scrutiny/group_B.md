# Group B: Polarization-resolved Raman at room temperature

### B-01: Mode symmetries from angle dependence

**Claim (verbatim).** "Angle-dependent measurements establish the symmetry of the dominant Raman-active modes" (Abstract)

**Internal evidence.** In cross polarization the 100 and 115 cm-1 modes (633 nm) and 45, 100, 115 cm-1 modes (488 nm) show four lobes near 45 degrees, as sin^2 cos^2 requires for Ag; the 84 cm-1 mode has lobes near 0 and 90 degrees, as cos^2 2theta requires for Bg (Figs. 3, 4).

**Literature.** Standard monoclinic selection rules; an earlier work lists a Bg mode near 100 cm-1 [C-004].

**Alternatives.** Polarization leakage or misalignment changes the minima but not the 45 degree shift between the two patterns.

**Standard practice.** Caveats: the 55 cm-1 cross pattern (Fig. 4f) does not follow the model, as the text states; Fig. 2a shows 56 and 100 cm-1 peaks in cross polarization at theta = 90 degrees that are as tall as the Bg peak, where Ag intensity should vanish (Fig. 3d), and trace scaling is not stated.

**Strongest reading.** The dominant 84, 100 and 115 cm-1 assignments hold; 55 cm-1 is less secure.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4
- **Summary:** Cross-polarized lobes at 45 degrees versus 0/90 degrees separate Ag from Bg.

### B-02: 100 cm-1 mode is Ag

**Claim (verbatim).** "whereas earlier work attributed the feature near 100 cm⁻¹ to a Bg mode, our Raman measurements demonstrate that this mode exhibits the characteristic angular dependence of an Ag mode" (Sec. 2.2, p. 14)

**Internal evidence.** Figs. 3d and 4g show the 100 cm-1 mode with cross-polarized lobes near 45 degrees and small values near 0 and 90 degrees.

**Literature.** Ref. [31] does list a Bg phonon at 100.0 cm-1 for bulk Bi4I4 [C-004]; the abstract of ref. [47] does not settle what it assigned [C-005].

**Alternatives.** A Bg mode would peak at 0 and 90 degrees in cross polarization, which is not seen.

**Standard practice.** Adequate.

**Strongest reading.** The 100 cm-1 mode has Ag angular dependence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3d, 4g; C-004
- **Summary:** The cross-polarized lobes at 45 degrees are those of an Ag mode.

### B-03: Deviation from the real-tensor model

**Claim (verbatim).** "the experimental results (solid spheres) deviate from the predictions of the conventional Raman tensor model" (Sec. 2.2, p. 11)

**Internal evidence.** S5 and S6 were not available. This review digitized the parallel-polarized points of Figs. 3 and 4 and fitted them (05_methods.md, Topic 2): a real tensor without background fails clearly for the 115 cm-1 mode at 633 nm (rms residual 0.198 against 0.083 for the complex form), less strongly for the 100 cm-1 mode at 633 nm (0.083 against 0.047), and differs little at 488 nm (0.09-0.11 against 0.07-0.09).

**Literature.** None needed.

**Alternatives.** See B-04.

**Standard practice.** Show both fits in the same panels with residuals (P-22).

**Strongest reading.** At least the 633 nm data (115 cm-1 clearly, 100 cm-1 less so) depart from a real-tensor form without background.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11
- **Would settle it:** Supplementary Figs. S5 and S6 with residuals.
- **Summary:** The comparison with the real-tensor model is only in S5 and S6.

### B-04: Complex tensor is required

**Claim (verbatim).** "require a complex Raman tensor formalism to account for absorption-induced phase effects" (Abstract)

**Internal evidence.** Complex-tensor curves follow most parallel data (Figs. 3b,c; 4a-d). No |b|, |c|, phase or residual is reported. The parallel intensity has the form A cos^4 + B sin^4 + 2C cos^2 sin^2. A real tensor forces C = +/- sqrt(AB); a phase allows any C between. A real tensor plus an angle-independent background also frees C, since bg = bg (cos^2 + sin^2)^2. In this review's fits of the digitized points the two give the same residual in every panel (e.g. 0.083 for 115 cm-1 at 633 nm, with b/c < 0 and background about 0.33 of the maximum). The cross data do not vanish at 0 and 90 degrees in several panels (Figs. 3e, 4f), where both tensor models give zero.

**Literature.** Complex elements are an established description for absorbing anisotropic crystals [C-009, C-010], so the effect is plausible.

**Alternatives.** Depolarization or leakage (0.50 NA objective, single analyzer, unmeasured background) and dichroism or birefringence acting on the beams are not excluded. The authors could answer that a background of a third of the maximum is implausibly large for leakage in a background-subtracted peak area; it may well be, but it is not measured, and cross panels stay filled where both tensor models give zero (Figs. 3e, 4f). No optical absorption data are shown.

**Standard practice.** Report fitted magnitudes and phases, measure the leakage on a reference, and compare models with residuals (P-22, P-24).

**Strongest reading.** A complex Raman tensor is a consistent description; the data shown do not establish that it is required or that the phase comes from absorption. The abstract claim survives in that weaker form, so Major.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4; Table 1; C-009; C-010
- **Would settle it:** Measured leakage on an isotropic reference and fits of both models with that background fixed.
- **Summary:** Complex elements can describe the data, but the need for them and their absorption origin are not isolated.

### B-05: Phase term absent in cross geometry

**Claim (verbatim).** "In the cross geometry, this phase-dependent term does not contribute" (Sec. 2.2, p. 12)

**Internal evidence.** Table 1 gives the complex Ag cross intensity as [(|b| - |c| cos phi)^2 + |c|^2 sin^2 phi] sin^2 cos^2. This equals (|b|^2 + |c|^2 - 2|b||c| cos phi) sin^2 cos^2, which depends on phi. Only the angular shape is independent of it.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Wording correction.

**Strongest reading.** The phase does not change the shape of the cross pattern (B-08); it does change its amplitude.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** Rewording the sentence.
- **Summary:** Table 1's own cross-polarized Ag intensity contains the phase.

### B-06: Origin in optical anisotropy and absorption

**Claim (verbatim).** "indicating significant absorptive anisotropy along different crystallographic directions" (Sec. 2.3 end, p. 25)

**Internal evidence.** No fitted phases, optical spectra or dielectric calculation are given. A phase difference in a Raman tensor reflects derivatives of the complex dielectric tensor (Eq. 2), not the absorption anisotropy itself.

**Literature.** Complex Raman elements arise in absorbing crystals [C-009]; that does not size the dichroism here.

**Alternatives.** Depolarization can produce the same parallel-pattern shapes (B-04).

**Standard practice.** Measure polarized reflectance or absorption.

**Strongest reading.** Anisotropic absorption is plausible for a quasi-1D material; it is not shown here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4
- **Would settle it:** Polarized optical spectroscopy at 488 and 633 nm.
- **Summary:** No absorption is measured and no fitted phases are reported.

### B-07: 55 cm-1 anomaly not from global factors

**Claim (verbatim).** "Because similar deviations are not observed for the other phonon modes, the effect is unlikely to arise from global experimental factors, such as laser-induced heating." (Sec. 2.3, p. 18)

**Internal evidence.** Only Fig. 4f stays high at 0 and 90 degrees. Figs. 4e, g and h share a different departure: lobes near 320 degrees exceed those near 40 degrees by about 1.3-1.6 (reading about +/-10 percent), which the four-fold-symmetric model cannot give.

**Literature.** Not needed.

**Alternatives.** Drift, beam walk during sample rotation or sample tilt would affect all modes; the shared asymmetry suggests some global factor is present.

**Standard practice.** Repeat with half-wave-plate rotation or a reference mode.

**Strongest reading.** The filled minima of the 55 cm-1 mode are mode-specific; global effects are not excluded for the rest of the pattern.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e-h
- **Would settle it:** A repeat of the cross scan monitoring a reference intensity.
- **Summary:** The filled minima are specific to 55 cm-1, but other cross panels also depart from the model.

### B-08: Cross-geometry angular shape unchanged

**Check.** The second half of the B-05 sentence. In Table 1 the complex and real Ag cross intensities are both a constant times sin^2 cos^2, so the angular shape is the same.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** Both tensor forms give a sin^2 cos^2 shape in cross polarization.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none in Phase 3; Phase 7 split B-05 into B-05 and B-08
