# Group A: Measurement and cavities

### A-01: Tilted versus zone-axis contrast

**Claim (verbatim).** "aligning the 200-keV electron beam along the [0001] zone axis restricts diffraction to in-plane {hk0} reflections, kinematically extinguishing vertical breathing contrast (g · uz ≈ 0) while preserving full sensitivity (g · u∥ ≠ 0) to horizontal basal-plane acoustic waves." (Results, p3; Fig. 1A)

**Internal evidence.** The g · u argument is correct kinematically for zero-order {hk0} reflections. The paper shows no measured suppression: no breathing amplitude for the same region at tilt and at [0001]. The [0001] data are band-passed 25–52 GHz (Fig. 3A,B), which removes 60 GHz; the unfiltered-above-18-GHz spectrum (Fig. 3C) shows little 60 GHz power on 43L. On 59L the signal sits at the breathing frequency itself.

**Literature.** Du and Flannigan show that dynamical scattering changes simulated bend-contour images, so kinematic selection is a first approximation [C-018].

**Alternatives.** Residual breathing contrast through dynamical diffraction, foil bending (surface slope) or an imperfect zone-axis setting is not excluded by a measurement. Sloped wavefronts argue that much of the signal is travelling.

**Standard practice.** A measured suppression factor would be normal (P-11).

**Strongest reading.** Zone-axis imaging weights the contrast toward in-plane motion; complete extinction is assumed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p3, Fig. 3; C-018
- **Would settle it:** Power at 43 and 60 GHz for the same region at 29° and at [0001], including standing (k ≈ 0) components.
- **Summary:** Kinematic selection is sound in principle; extinction of breathing contrast is not measured.

### A-02: Two terrace frequencies

**Claim (verbatim).** "Deep inside each terrace within contour-aligned analysis corridors (Fig. 1B), vertical breathing frequencies plateau at f1,∞ = 59.98 ± 0.06 GHz on 43L and f2,∞ = 43.25 ± 0.03 GHz on 59L (Table 1), matching bulk standing-wave cutoffs within ~1 to 2%" (Results, p4; Table 1)

**Internal evidence.** Recomputed cutoffs: vc = (52.0e9 Pa / 5060 kg m⁻³)^½ = 3.206 km/s; vc/2h = 60.7 GHz (26.4 nm) and 44.2 GHz (36.3 nm), so offsets are 1.2 % and 2.1 %. The plateau values hold for the primary scan. Table 1 gives 57.43 ± 0.10 and 41.82 ± 0.05 GHz for the same terraces at 19°, lower by 2.55 and 1.43 GHz (4.3 % and 3.3 %), and Fig. S5A/Table S1 give 60.27 ± 0.13 and 60.70 ± 0.06 GHz for other 43L data.

**Literature.** Elastic constants are taken from Feldman [C-012, not opened].

**Alternatives.** A thickness cavity frequency should not depend on viewing tilt; session-to-session calibration, temperature or fluence differences, or different sampled areas, are candidates, none examined.

**Standard practice.** The quoted ± 0.03–0.10 GHz is a fit scatter, not a reproducibility (P-2).

**Strongest reading.** The primary scan gives 60.0 and 43.3 GHz; between sessions the values move by up to 2.6 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1, Table S1
- **Would settle it:** Frequencies for every scan with the time-base and fluence record, and a combined uncertainty.
- **Summary:** Primary-scan values hold; between-session differences far exceed the quoted uncertainties.

### A-03: Randomized scans and drift

**Claim (verbatim).** "randomized delay-order scans exclude slow instrumental drift" (Results, p10; section S4; Fig. S5A)

**Internal evidence.** Fig. S5A shows matching terrace asymptotes (+0.29 and 0.00 GHz). Its randomized 59L points scatter by about ± 1 GHz (read from the panel), larger than the 0.50 GHz near-step shift, so the overlay does not show the softening profile being reproduced. Run 4 gives no near-step quantity; Run 6 gives a −36 % Q change.

**Literature.** None needed.

**Alternatives.** Drift correlated with delay is disfavoured by matching asymptotes.

**Standard practice.** A fit of δ and Q to each randomized scan would test the halo and collapse themselves (P-6).

**Strongest reading.** Randomized scans reproduce terrace frequencies; they do not reproduce the halo.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5A, Table S1
- **Would settle it:** Fitted δj and near-step Q with uncertainties for Runs 4 and 6.
- **Summary:** Asymptotes agree; the halo itself is not shown in the randomized data.

### A-04: Diffraction nonlinearity control

**Check.** Table S3: spline minus linear regimes −0.53 and +0.78 nm; welded-truth inputs recover 18.8 ± 4.2 and 26.0 ± 3.7 nm, none of 50 reaching the observed values. The test is a model of rocking-curve displacement built on measured I0, not a multibeam diffraction calculation, and it does not include specimen bending or the contour changes at the step.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S3, Fig. S3C
- **Summary:** Within the tested forward model, nonlinear contrast does not create the long halo.

## Group A summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
