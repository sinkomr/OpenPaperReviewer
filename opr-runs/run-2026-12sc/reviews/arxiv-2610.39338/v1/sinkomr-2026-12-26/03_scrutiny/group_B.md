# Phase 3: Group B, Position dependence

### B-01: Peak response at the KID

**Check.** Figs. 1, 2 and 15 show the maximum at the resonator and loss of signal on the holder. The hot spot appears in both the continuous and pulsed scans.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1, 2, 15
- **Summary:** Shown directly in two independent scan modes.

### B-02: 34% off-KID response

**Claim (verbatim).** "The “off-KID” response is measured to be 34% of the “on-KID” response" (Abstract; Sec. III.B)

**Internal evidence.** For linearised δf_r/f_r on the L-scan horizontal branch, 5–8 mm mean, 0.340 ± 0.005 is what Fig. 2 shows. Three things narrow it. (1) The V-scan arms read 0.36–0.43 over the same radii (Fig. 2). (2) App. E says the ΔT estimator gives a far-field ε_ph 'higher ... by about 40%'; Fig. 15 shows about 0.45 against 0.33. (3) The temperature data at 10 mK give about 0.5 (ΔT) or 0.32–0.38 (Δf/f) for the peak ratio (Fig. 7). The quoted ± 0.005 is the precision of one mean, not the uncertainty of an off-to-on efficiency ratio.

**Literature.** Ref. [9] measured a Mask C device of this consortium with a fibre at on- and off-KID spots; no off-to-on efficiency ratio to compare with was found in it [C-002].

**Alternatives.** Estimator nonlinearity: ΔT(Δf) is concave at base temperature because f_r(T) is nearly flat there (App. E, Fig. 14), so a ratio of Δf values is not a ratio of temperature rises. Scan settings (Table I) differ between L and V scans. Nothing in the paper shows which estimator is proportional to absorbed energy at 10 mK (no amplitude sweep, P-24). Sec. III.B states that proportionality of δf_r/f_r to energy is a core assumption to be examined in Sec. IV, and Sec. IV.B concludes that at low temperature the peak Δf_r/f_r is not proportional to the absorbed energy; the 34% is not revised in the light of this.

**Standard practice.** State the estimator with the number and carry its spread into the uncertainty (P-4, P-11).

**Strongest reading.** In linearised δf_r/f_r, the L-scan far-field response is 0.34 of the on-KID value; as an energy ratio it lies roughly between 0.33 and 0.5 depending on estimator and scan.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2; Fig. 15 and App. E
- **Would settle it:** An LED-amplitude sweep at both positions, to find which estimator is linear in deposited energy.
- **Summary:** 0.34 holds for one estimator and scan; other choices give about 0.4 to 0.5.

### B-03: Independence of direction

**Claim (verbatim).** "is largely independent of direction" (Abstract; Fig. 2)

**Internal evidence.** Within about 10 mm the horizontal and vertical L-scan branches agree to about 0.02–0.03, and the two V-scan arms agree with each other. The V-scan sits about 0.05 above the L-scan, a difference between scans with different settings rather than between directions.

**Literature.** Moore et al. report that position information is lost once phonons diffuse [C-004].

**Alternatives.** Diffusive averaging over many reflections produces isotropy for any weakly absorbing set of sinks, so isotropy alone does not identify the loss channel (see C-04).

**Standard practice.** Two geometries were used (P-13).

**Strongest reading.** The response within about 10 mm is isotropic to roughly 10–15%.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Summary:** Branches and arms agree within about 10 mm.

### B-04: No excess loss at clamps

**Claim (verbatim).** "but instead see a remarkably isotropic response that decays only with distance from the center of the detector" (Sec. III.B)

**Internal evidence.** The preceding words say excess loss to the copper clamps at the V-scan corners was expected and not seen. In Fig. 2 the two diagonal arms agree within their scatter out to about 11 mm. From about 11 to 13 mm the arm toward the clamped corner reads roughly 0.03–0.07 lower, about one to two error bars, on consecutive points. At 14 mm the gap is large (0.17–0.20 against 0.33), but Fig. 2 puts the clamped corner at about 13.1 mm and the other at about 14.0 mm from the KID. At equal distance the comparison is therefore between a point past one corner and a point not past the other. Measured from its own corner marker, each arm falls in a similar way, to about 0.2 roughly 1 mm beyond it.

**Literature.** Moore et al. note that more phonon energy can be lost to the housing near the substrate edge [C-004].

**Alternatives.** Partial blocking of the beam by the holder near the corners, which would account for the fall of both arms; a small clamp loss, which could account for the lower values at 11–13 mm. The paper tests neither.

**Standard practice.** The clamp/no-clamp comparison is a good control; the small difference near the corners could be stated (P-6).

**Strongest reading.** The response is isotropic to about 11 mm and close to it up to the corners, with a small unexplained deficit on the clamped side. This does not affect the far-field level on which the loss argument rests.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 (top and bottom), V-scan arms and corner markers
- **Would settle it:** Radial profiles of the two arms with the beam-clipping radius measured, or a repeat with the clamp on the other corner.
- **Summary:** Isotropic to about 11 mm; slightly lower toward the clamp, and the large gap reflects unequal corner distances.

### B-05: Feedline loss subdominant

**Claim (verbatim).** "The weak divergence in the experimental relative peak height data between the vertical branch along the feedline and the horizontal branch away from the feedline suggests that loss to the feedline’s dead metal is subdominant but non-zero." (Sec. III.C)

**Internal evidence.** The branches differ by about 0.02. A small direct effect of the feedline near its own track is consistent with this.

**Literature.** Not addressed by the cited work.

**Alternatives.** The same 0.02 could come from the nearby support, position calibration (15.5 against 14.2 mm per volt) or scan drift. A feedline that removes phonons after many reflections lowers both branches equally and would not show as a divergence.

**Standard practice.** An uncertainty on the difference.

**Strongest reading.** A local, direct feedline effect is small; the divergence does not bound the feedline's share of the total diffuse loss.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Fig. 11
- **Would settle it:** Simulations with feedline absorption varied, compared with both branches.
- **Summary:** The branch difference cannot measure the feedline's share of diffuse loss.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-04
- Registry changes made in this phase: none
