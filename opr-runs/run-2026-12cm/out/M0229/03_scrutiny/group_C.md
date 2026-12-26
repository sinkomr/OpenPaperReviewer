# Group C: Power and excitation spectroscopy

### C-01: Linear power dependence

**Check.** Fig. 2a spans about 10⁻³ to 2 mW/µm² with binned means on the fitted line. No uncertainty on the exponent is quoted. The extracted text renders the exponent as "𝑃0.96".

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Three decades of power follow a slope near one.

### C-02: Not two-photon absorption

**Check.** Unsaturated two-photon routes give a slope near 2; 0.96 is observed. Note that one-photon phonon-assisted up-conversion is also linear [C-003], so the slope does not single out a surface-state cycle (see E-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** A slope near one excludes unsaturated quadratic processes.

### C-03: Narrow sub-gap resonance

**Claim (verbatim).** "a distinct resonance at λd = 783 ± 1 nm, approximately 360 meV below the QD exciton with a linewidth of 14 ± 4 meV" (p. 3; Fig. 2c; Abstract)

**Internal evidence.** In Fig. 2c the points at 777–786 nm lie together above the dashed background, by up to roughly 4–7 times near 783 nm (read from the figure), and the single-particle spectra in Fig. 2b also recover near that wavelength. Error bars are not defined and span factors of about 3–10, reaching the background at several wavelengths. The 800 nm point (≈8.5×10³) lies about ten times above the fitted curve (≈7×10²). R² = 0.97 on data spanning over two decades is carried by the exponential and does not test the peak. The caption says normalised to the brightest NPoM while the axis is in cts/s.

**Literature.** No outside report of this resonance is cited.

**Alternatives.** Particle-to-particle spread (one bright particle can dominate an average); wavelength-dependent in-coupling correction and the angle-tuned filters near 785 nm; drift or blinking during the scan. A coherent run of points argues against random noise, not against these.

**Standard practice.** Per-particle spectra, scan order, error definition and a model comparison (P-9, P-11). (P-5, P-9, P-10, P-11)

**Strongest reading.** A local excess near 783 nm on an exponential background is visible in the six-particle average and in the single particle shown; how reproducible it is between particles, and how firm its width is, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c
- **Would settle it:** A repeat PLE scan with more NPoMs, per-particle curves, stated error bars and a pump-off-resonance calibration, with the fit compared against background only.
- **Summary:** A coherent excess near 783 nm is visible, but error bars are undefined and wide, only one particle is shown, and no background-only comparison or repeat scan is given.

### C-04: Urbach energy from PLE

**Check.** The dashed line falls from about 2.6×10⁵ at 750 nm (1.653 eV) to about 1.9×10³ at 795 nm (1.560 eV): E_U ≈ 93 meV / ln(137) ≈ 19 meV, consistent within reading error. The PDS value 20.8 ± 1.8 meV (SI, not seen) differs by about 1.9 combined standard errors.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Summary:** The slope read from the figure agrees.

### C-05: Not band-edge fine structure

**Check.** 360/20 ≥ 18. The text gives 350 meV here and 360 meV in the abstract (Cosmetic). Refs 55–58 were not opened; the millielectronvolt scale of fine structure is taken from field knowledge, so confidence is Medium. The argument excludes fine structure, not by itself the assignment to a surface state.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Summary:** A 350 meV offset is far outside exciton fine structure.

### C-06: Purcell factor 10⁴

**Claim (verbatim).** "enhanced optical coupling (estimated Purcell factor ≈10⁴, SI Section S8)" (p. 3)

**Internal evidence.** Fig. 4a gives lifetime shortening of about 10× (22.9→2.1 ns, 64.5→6.9 ns) from film on glass to NPoM. This does not test a 10⁴ estimate, because components faster than the 0.67 ns response would not be resolved.

**Literature.** None cited for the value.

**Alternatives.** Quenching, emitter position and orientation reduce ensemble averages.

**Standard practice.** A stated calculation. (P-5)

**Strongest reading.** Large radiative enhancement is plausible in such gaps; the number is not checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 4a
- **Would settle it:** The S8 calculation, with emitter position and orientation, set against the measured rate changes.
- **Summary:** The estimate is only in the supplement.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
