# Group E: Reconstructed zone conditions and the mechanism

### E-01: The solidification velocity varies strongly

**Claim (verbatim).** "The model reveals that the local solidification velocity is not fixed by the imposed translation speed but varies strongly as the molten-zone geometry evolves." (Abstract; Sec. 3.5; Sec. 5)

**Internal evidence.** Fig. 6 (read, ±0.2 mm/h): v_s rises to ≈ 9.7 mm/h at z_s ≈ 8 mm, falls through 5.6 at 28.5 mm to ≈ 4.2 at 43 mm (dip ≈ 3.8 at 46 mm) and rises again to ≈ 9.7 mm/h at 58 mm; h_w moves between ≈ 8.4 and ≈ 19.8 mm. These two are consistent with each other: between z_s = 7.4 and 28.5 mm the zone shrinks by ≈ 6.8 mm over ≈ 3 h at a mean v_s ≈ 7 mm/h, so the upper front moves at ≈ 7 − 2.2 ≈ 4.8 mm/h, close to the 5 mm/h translation (recomputed). The qualitative point, that a zone whose length changes has fronts moving at different speeds from the lamp, follows from mass balance and the profile's kink near z = 46 mm (which fixes the zone length at that time at ≈ 66 − 46 = 20 mm, if the bar is 66 mm; l_bar is itself a fitted number, App. A.7 steps i and ii). The numbers (factor 2 in v_s) are model values. They depend on the thermal field, which is not validated for axial behaviour (D-06), on the fitted power and start position, and on a rigid 7 mm bar of fitted length in place of a 6 mm feed (C-08). No measured v_s or h_w is shown. v_s is a weighted mean over the solidification region of the 20 K mushy zone.

**Alternatives.** This review fitted a simple volume mass balance (the paper's K* of 0.900 and 1.065, the paper's seed profile Mn = 22.7 + 0.1415 z, Ga = 26.0 − 0.0690 z with z in mm, a free start position and free feed composition) to the profile read from Fig. 4 (26 points, z = 10 to 57 mm, ±0.3 at.%; the tail beyond z = 57 mm is not fitted). A constant zone height (best value ≈ 13 mm) gives an rms of 0.53 at.%; a zone height varying linearly in z gives 0.44 at.%; the paper's own h_w(z_s) read from Fig. 6 (15.2, 8.4, 19.8, 8.0 mm at z_s = 7.4, 28.5, 46.2, 58 mm) gives 0.39 at.% with fewer free numbers. The constant-zone fit misses the reversal: Mn residuals up to +1.6 at.% at z = 44 to 46 mm (5 times the reading error). So the profile does favour a varying zone length in this simple model, mainly through the minimum near z = 46 mm, where the upper front reaches the end of the bar (z_s + h_w = 46.2 + 19.8 = 66 mm). This is an estimate with a different model and a hand-read profile, not a replacement for the paper's own control, and it says nothing on the size of v_s. (An earlier version of this check, with the seed gradient mis-scaled by a factor of 10, had found no difference between constant and varying zone; Phase 7 found and corrected this, see 07_verification.md.)

**Standard practice.** A reconstructed quantity should be accompanied by a sensitivity to the fitted and assumed inputs and an independent check (P-28, P-29).

**Strongest reading.** In a calibrated model of this run, the freezing front moves at ≈ 4 to ≈ 10 mm/h while the lamp moves at 5 mm/h. That v_s departs from the translation rate in a finite rod is expected, the size is model-dependent.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** paper: Fig. 6; Sec. 3.1, p. 5; Sec. 3.5; App. A.7; calculation (this review, Phase 3)
- **Would settle it:** an independent measure of the zone height or of two interface positions in time (video, or two quenches), and a sensitivity of v_s to P, ε and the tube.
- **Summary:** v_s ≠ translation rate is expected, but the factor-2 values rest on a calibrated model with no axial validation.

### E-02: The departures from Scheil–Pfann arise from the zone geometry

**Claim (verbatim).** "These results show that deviations from ideal Scheil–Pfann behaviour arise from the evolving molten-zone geometry and solidification conditions." (Abstract; Sec. 3.3; Sec. 5)

**Internal evidence.** The paper's evidence is (a) the Scheil–Pfann curve of Fig. 2c against the data and (b) a fitted model with variable zone height that matches the data (Fig. 4). (b) shows that a model with a varying zone can match the profile; it does not show that one with a constant zone cannot. No run of the same model with a constant zone length (or of the classical equation with the real seed and feed) is given. The Scheil–Pfann curve of Fig. 2c is computed with C0 = 28 at.% and no seed gradient, while the model uses 29.0 at.% and the seed profile; the mismatch of the first ≈ 10 mm is partly the seed's own profile.

**Literature.** [42] gives the equations; it was not opened (C-006).

**Alternatives.** (1) The seed profile and melt-back transient (the paper's own model includes them). (2) Mn loss from the surface: the paper names Mn vapour as a problem (Sec. 2.2) and the mass balance has no loss term. (3) Incomplete mixing, which the fitted K* absorb (p. 7, p. 9). (4) Loss of the exact feed composition (A-07). (5) A variable zone length, the proposed cause. In the simple fit described in E-01 a constant zone fits worse (rms 0.53 against 0.44 for a linear and 0.39 at.% for the paper's own h_w(z_s)), with the misfit concentrated at the reversal near z = 44 to 46 mm, so (5) is favoured over (1) for that feature; the first ≈ 15 mm is fitted equally well with a constant zone, i.e. it is the seed and melt-back (1). Nothing in the paper itself separates (5) from (1) to (4), and the solidification velocity enters the paper's mass balance only through the volumes (K* is constant), so the words "and solidification conditions" are not tested.

**Standard practice.** To attribute a deviation to a cause, run the model with and without it and show the difference (P-6, P-26, P-7).

**Strongest reading.** A variable-zone model, calibrated to the profile, reproduces its features, and this review's simple check suggests that a varying zone length is needed for the reversal near z = 46 mm. The paper itself shows no run without the variation, uses a baseline (Fig. 2c) without the seed and with C0 = 28 at.%, and does not test Mn loss, mixing or a rate-dependent K*; what is established is that geometry accounts for the late reversal, not that it accounts for all the departures from Scheil–Pfann or for the role of solidification velocity.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Fig. 2c; Fig. 4; Sec. 3.3; Sec. 2.2; calculation (this review, Phase 3)
- **Would settle it:** the same model run with a constant zone length (and the same fitted K*, seed and feed), with Mn loss added, and with a rate-dependent K*, each compared with the profile with an uncertainty.
- **Summary:** a fitted variable-zone model matches the profile and a simple check suggests the late reversal needs it, but the paper shows no control and does not test the other causes or the velocity.

### E-03: The zone shrinks in the first half because of heat extraction

**Claim (verbatim).** "During the first half of the growth, the molten-zone volume gradually decreases. This is attributed to the increasing length of solidified crystal below the molten zone, which enhances heat extraction from the melt."

**Check.** The decrease is the model's output (Fig. 6: 15.2 to 8.4 mm between z_s = 7.4 and 28.5 mm). The attribution is plausible physics but untested: no variation of the rod length or the lower conductance is run. The initial height may also reflect the start-up (the heat-up of 1500 s, a transient) rather than the crystal length.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Fig. 6; Sec. 3.2
- **Would settle it:** a model run with a different seed length or a heat sink at the bottom.
- **Summary:** the decrease is a model output; its cause is attributed without a test.

### E-04: End effects in longer growths

**Claim (verbatim).** "In longer growths, such end effects would be less pronounced once the molten zone is sufficiently far from both ends"

**Check.** A prediction for a geometry that was not simulated. It is plausible, but there is no calculation or measurement.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2, p. 6 (only one 66 mm geometry is calculated)
- **Would settle it:** a model run with a longer rod.
- **Summary:** the statement is not tested by a longer-rod calculation.

### E-05: The zone moves off the focal position

**Check.** Fig. 3 shows the focal marker at the zone's edge in the later snapshots, and the paper reads this as a shift towards the side with less thermal mass. As a model output, this is shown. No measurement of the zone against the focus is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3 shows the model's zone offset from the focus.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
