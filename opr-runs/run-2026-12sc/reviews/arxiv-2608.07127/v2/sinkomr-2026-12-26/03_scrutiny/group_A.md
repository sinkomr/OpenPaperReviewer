# Scrutiny, group A: Film and measurement conditions

### A-01: Film recipe and thickness

**Check.** XRR on a separate chip from the same sputter run gives 141.5 ± 0.2 nm, consistent with 142 nm. The word uniform is not backed by a thickness map; nothing depends on it at the level of the quoted errors.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: S1, Fig. S1
- **Summary:** XRR on a co-sputtered chip gives 141.5 nm; uniformity across the wafer is not mapped, which affects no result.

### A-02: Density from XRR

**Claim (verbatim).** "we find a film thickness of h = (141.5 ± 0.2) nm, a surface roughness of R = (1.2 ± 0.1) nm and a material density of ρ = (7.60 ± 0.05) g/cm3" (S1)

**Internal evidence.** Fig. S1 (read at 300 dpi): the critical edge and the fringe period agree; between about 1.3° and 2.3° the simulated minima go far deeper than the measured ones, by up to an order of magnitude near 2.1°.

**Literature.** No check against a measured reference is given. 7.6 g/cm³ lies between the densities usually quoted for TiN and NbN (recollection, not checked).

**Alternatives.** Lateral thickness variation, an interface or oxide layer, or instrumental resolution would damp the fringes; none is modelled or discussed.

**Standard practice.** Report the model layers and errors that reflect the misfit (P-18, unverified judgement). The stress scales linearly with ρ, so even a few per cent would not change a conclusion.

**Strongest reading.** h ≈ 142 nm and ρ ≈ 7.6 g/cm³, with uncertainties larger than quoted by an unknown amount.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S1
- **Would settle it:** A refit with an interface or density-gradient layer (or graded roughness) and the resulting parameter errors.
- **Summary:** Values are plausible, but the model overstates the fringe contrast, so the tight fit errors are not established.

### A-03: Same batch as Ref. 51

**Claim (verbatim).** "For this study, we use the same thin film batch as in Ref. 51, which shows Tc = 16.3 K measured resistively using an unreleased transmission line." (p. 2)

**Internal evidence.** This paper: Ar:N2 = 34:6 sccm, h = 142 nm, 500 °C, 5 µbar.

**Literature.** Ref. 51, published version [C-002]: films grown at the same institute at 36.2/3.8, 150 nm, 500 °C, 5 µbar, with Tc = 16.3 K. The nitrogen fraction is 15 % here and 9.5 % there; 150 nm is also well outside the 141.5 ± 0.2 nm fitted here.

**Alternatives.** The thickness in Ref. 51 may be nominal and one of the two flow ratios a typing error, or a later run may have been used. The paper does not say, and the review cannot tell which value is right.

**Standard practice.** P-2: one recipe for one batch.

**Strongest reading.** The film was grown at similar temperature and pressure with the same target composition; identity with the Ref. 51 film, and so Tc = 16.3 K for it, is not shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, Ar:N2 = 34:6, h = 142 nm; C-002
- **Would settle it:** A corrected recipe, or a statement of which film this is and its own measured Tc.
- **Summary:** Ref. 51 states a different gas ratio (36.2/3.8) and thickness (150 nm) from those given here.

### A-04: Cause of the higher Tc

**Claim (verbatim).** "The higher Tc compared to Ref. 54, where Tc = 14.2 K, might be attributable to a difference in the deposition conditions resulting in larger grain sizes for our films." (p. 2)

**Internal evidence.** No grain size is measured here.

**Literature.** Ref. 51 [C-002] reports larger visible grains for its HF-dipped film compared with its other films; it does not compare with Ref. 54. Ref. 54 [C-001] deposits at 20 °C on SiO2 and amorphous Si, which makes smaller grains plausible. The other works cited for this sentence were not opened.

**Alternatives.** Nitrogen content, substrate, and measurement structure also change Tc.

**Standard practice.** A structural comparison.

**Strongest reading.** A plausible hypothesis, worded as one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; C-002; C-001
- **Would settle it:** XRD or TEM grain sizes of this film against those of the Ref. 54 recipe.
- **Summary:** No grain-size data for either film is compared.

### A-05: Normal state at all temperatures

**Claim (verbatim).** "We expect that, at all temperatures investigated, the NbTiN nanostring remains in the normal conducting state owing to the optical readout concept." (p. 3; abstract)

**Internal evidence.** The cryostat reaches about 13 K, limited by light through the windows (p. 2); the quoted Tc is 16.3 K, from an unreleased line. The abstract and conclusion state the normal state as fact.

**Literature.** Ref. 67 [C-003] concerns helium-ion irradiation of superconducting nanowire single-photon detectors; it does not address whether a 633 nm readout keeps a suspended string above Tc.

**Alternatives.** Either the laser heats the strings above Tc, in which case their temperature is higher than the cryostat value used on the 13 K axis, or some strings are superconducting at 13 K. No power series separates these.

**Standard practice.** A power dependence at the lowest temperature (P-6).

**Strongest reading.** The strings are likely above Tc under illumination; their temperature at the lowest points is unknown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2-3; C-003
- **Would settle it:** The frequency and linewidth against laser power at 13 K, or an in-situ resistance or temperature measurement of a released string.
- **Summary:** 13 K is below the quoted Tc and neither the string temperature nor its superconducting state was measured.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
