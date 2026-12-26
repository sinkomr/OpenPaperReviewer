# Phase 3, group F: Raman spectroscopy

### F-01: Raman signal lost near 13.5 GPa

**Check.** Fig. 10a shows a weak peak at 13.0 and none at 13.6 GPa; Fig. 10b shows a peak at 9.8 and none at 13.5 GPa. The RDAC value is bracketed only coarsely.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No mode at 13.5-13.6 GPa in either run.

### F-02: Broadening from deviatoric stress

**Claim (verbatim).** "The broadening is due to deviatoric stresses in case of HP-LPD which removes the degeneracy of the Raman mode." (Sec. III.2)

**Internal evidence.** The 2.1 and 5.5 GPa RDAC lines are several times wider than the HHP ones.

**Literature.** Nothing further.

**Alternatives.** Pressure gradient inside the laser spot and between grains, phonon confinement and disorder in nanocrystals, laser heating of opaque Ge. None is tested.

**Standard practice.** Recovered-sample or power-dependence checks (P-12).

**Strongest reading.** RDAC loading produces a much wider distribution of local phonon frequencies; anisotropic stress is one likely cause.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 10b, Fig. 11b
- **Would settle it:** Polarized spectra and power series; model pressure and stress distributions jointly.
- **Summary:** Lines are clearly broader under RDAC; other broadening sources are not excluded.

### F-03: Grain-level stress of 11 GPa

**Claim (verbatim).** "The mean deviatoric stress estimates from Raman spectrosocpy reached a saturation level of 11 GPa at macro pressures as low as 2 GPa" (Sec. III.2; Abstract; Conclusions)

**Internal evidence.** The model fits pressure, and a lognormal stress distribution by sequential one-dimensional minimizations, with pressure-dependent deformation potentials approximated from the hydrostatic shift. No parameters, uncertainties or degeneracy analysis are given. Fig. 11c jumps from 0 at 0.2 GPa to about 11 GPa at 1.7 GPa with no point between. The same method gives up to 5 GPa for the HHP run, where XRD gives about 0.1 GPa (C-03). A differential stress of 11 GPa implies a maximum shear of 5.5 GPa, above the 4.5 GPa ideal shear strength the paper cites, as a mean over grains; and elastic strains near 10 %, outside linear elasticity.

**Literature.** Ideal shear strength of Ge 4.5 GPa [C-002].

**Authors' possible reply.** Raman samples the anvil-contact surface and is more local than XRD; silicone oil solidifies (Sec. III.2). This does not show that 5 GPa under silicone oil is real: those lines are narrow (Fig. 11a). The paper also compares 12-13 GPa with the 14 GPa tensile strength (Sec. III.3); the computed shear limit is for one slip system at zero pressure [C-002], so that comparison is indicative.

**Alternatives.** Broadening from pressure distribution, confinement, disorder or heating assigned to stress by the model.

**Standard practice.** Validation on a case of known stress; uncertainties (P-12).

**Strongest reading.** Local stresses are more heterogeneous under RDAC than under silicone oil; no magnitude is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 11c, Sec. III.3; C-002
- **Would settle it:** Validate the inversion (it should give near zero for the HHP run) or measure local stress by spatially resolved diffraction.
- **Summary:** A multi-parameter line-shape model gives stresses beyond the ideal strength and also reports 5 GPa under silicone oil.

### F-04: Ratio to the XRD estimate

**Claim (verbatim).** "which is nearly three times larger than the deviatoric stress estimates from XRD measurements." (Sec. III.2)

**Internal evidence.** 11/2.7 = 4.1; at 2 GPa XRD reads about 2.2 GPa, a ratio of 5. At 5.4 GPa, where XRD peaks at 3.3 GPa, Raman reads about 10 GPa, a ratio of 3. With Eq. 12 as written (C-01) these would roughly halve.

**Literature.** Nothing further.

**Alternatives.** Nothing further.

**Standard practice.** Nothing further.

**Strongest reading.** The Raman estimate is about three to five times the XRD one, depending on pressure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b, Fig. 11c
- **Would settle it:** Restate the ratio, at stated pressures, after C-01 is resolved.
- **Summary:** The ratio is 3 to 5 depending on pressure, not a single value near 3.

## Group F summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-03
- Registry changes made in this phase: none
