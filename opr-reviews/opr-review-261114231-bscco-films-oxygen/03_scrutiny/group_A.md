# Group A: Growth and structural characterization

Re-read for this group: pp. 4–6, Figs. 1–2 (PDF pp. 20–21, viewed as images), SI S1–S4 (Tables S1, S2, Figs. S2, S3).

### A-01: Deposition and annealing route

**Check.** The deposition and annealing parameters are given in full in SI S20 (target, substrate cleaning, distance, pressures, power, times, furnace geometry, O2 flow, ramp rates) and film thickness is measured by AFM step height on lift-off strips for the 5 and 10 min films (SI S1). The 210 nm thickness is not shown to be measured, a minor gap.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Phase evolution with annealing temperature

**Claim (verbatim).** "XRD and SEM analyses (Fig. 1) reveal a transition from mixed-phase, disordered films at low annealing temperature to highly c-axis-oriented 2212 phase at intermediate temperatures, followed by degradation at higher temperatures." (p. 4)

**Internal evidence.** Fig. 1(a) shows 00l reflections of 2212 and 2201 with Bi2O3 and STO peaks at all temperatures. Table S1 gives the 2212 fraction as –, 58.89, 16.28, 77.97, 82.01, 27.82 % for 830–880 °C, and the 2201 fraction 33.92 % at 840 and 80.91 % at 850 °C. So the 2212 share is not monotonic below the optimum: it falls from 840 to 850 °C before rising at 860–870 °C, and 870 °C has the largest 2212 share. "Highly c-axis-oriented" rests on a symmetric θ–2θ scan only (no rocking curve or φ scan). The same scans show a 2212 (319) reflection at 840–880 °C, which in a symmetric scan comes from grains that are not c-axis oriented, so the texture is incomplete and unquantified.

**Literature.** [31] (Nane et al. 2013, PLD films on MgO) is cited; only its record was reached (C-009), so it is not used for or against the claim.

**Alternatives.** The apparent "degradation" at 880 °C (2212 27.82 %, 2201 67.94 %) could be decomposition of 2212 into 2201, as the authors suggest, or sample-to-sample variation, since one film per temperature was measured (P-20).

**Standard practice.** Texture claims in films normally include a rocking curve FWHM (P-42); phase-fraction claims need detection limits (P-37).

**Strongest reading.** The films go from Bi2O3-dominated (830 °C) to mixtures in which 2212 dominates at 860–870 °C, with 2201 dominant at 850 and 880 °C; the 00l pattern indicates c-axis texture, degree unquantified.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(a); Table S1
- **Would settle it:** rocking curves and repeat films at 840–880 °C to show the phase sequence is systematic rather than sample-specific.

### A-03: Minimum FWHM 0.239° near 850–860 °C

**Claim (verbatim).** "The (0010) reflections confirm phase evolution of BSCCO-2212 phase, with optimal crystallinity near 850–860◦ C as indicated by minimum FWHM of 0.239◦ [Fig. 1 (b)]." (p. 4)

**Internal evidence.** The minimum FWHM2212 is 0.2398° at 860 °C (Table 1, Table S1, Fig. 1b). At 850 °C it is 0.3036°, the second largest of the series, so the minimum is at 860 °C, not across 850–860 °C. Table 1 also gives 0.2484° at 840 °C and 0.3186° at 870 °C, while Table S1 gives "–" for both and Fig. 1(b) plots only 850, 860, 880 °C (P-16). The 840 °C value is within 4 % of the minimum, and no fit uncertainty is given (P-3), so whether 860 °C is narrower than 840 °C is not shown. SI S2 says instrumental broadening was subtracted, but a 2θ step size and fit uncertainty are not stated.

**Strongest reading.** Among the values given, FWHM2212 is smallest at 860 °C (0.2398°); 850 °C is broad.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(b); Table 1; Table S1
- **Would settle it:** fit uncertainties on FWHM for all six temperatures, plotted in one figure.

### A-04: c increase attributed to tensile strain from thermal expansion

**Claim (verbatim).** "…an increase in the lattice constant ‘c’ from 30.46 Åto 30.58 Å, confirming the development of tensile strain due to thermal expansion and suggesting the onset of structural defects and disorder." (p. 4)

**Internal evidence.** The c values (Table S1) rise 30.46 → 30.58 Å. A check of the stated peak: (0010) at 2θ = 29.2° with Cu Kα (λ = 1.5406 Å, assumed; the wavelength is not stated) gives d = 3.056 Å and c = 30.56 Å, consistent. XRD was measured at room temperature, after cooling at 5 °C/min, so thermal expansion during the anneal does not by itself leave a larger c at room temperature; a residual strain would need a mechanism (e.g. thermal mismatch with STO on cooling), and only out-of-plane c is measured, no in-plane a for the films (P-33). No angular calibration is described (P-39).

**Literature.** Bulk Bi-2212 at ambient pressure has c = 30.750(5) Å [C-006]; all film values (30.46–30.59 Å) are below this, so the films are contracted along c relative to bulk and the increase moves c toward the bulk value.

**Alternatives.** In Bi-2212, c also depends on oxygen content and on cation (Bi:Sr, Ca) stoichiometry and intergrowths; any of these could change c by 0.1 Å. Nothing in the paper separates them.

**Strongest reading.** c of the 2212 phase increases by 0.12 Å with annealing temperature; its cause is not identified.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c); Table S1; SI S20; C-006
- **Would settle it:** in-plane and out-of-plane lattice parameters (reciprocal-space map) with angular calibration, together with an independent oxygen-content probe.

### A-05: Coarsening due to bismuth volatility

**Claim (verbatim).** "SEM images show concurrent morphological evolution from fine grains to plate-like crystallites and eventual coarsening due to bismuth volatility [Fig. 1(d-g)]." (p. 4)

**Internal evidence.** Fig. 1(d–g) shows the morphological sequence. No composition measurement against annealing temperature is reported: the Bi 4f XPS spectra in Fig. S8 are shown without Bi/Sr/Cu ratios, and there is no EDX or RBS. Bi loss is asserted. The morphological observation stands; the cause does not.

**Alternatives.** Ostwald ripening and grain growth, secondary-phase segregation (Bi2O3 rods are seen at all temperatures), or partial melting would also coarsen the surface.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(d–g); Fig. S8 (no quantification)
- **Would settle it:** cation ratios (EDX/WDS or RBS) on each film against annealing temperature.

### A-06: Sharpening of 2212 peaks from 30 min to 3 h

**Claim (verbatim).** "Increasing the annealing time to 3 h results in significant sharpening of the (00l) peaks associated with the 2212 phase, reflecting enhanced atomic diffusion, improved phase percentage, and the development of c-axis oriented growth." (p. 5)

**Internal evidence.** Table S2 gives FWHM2212 = 0.2448° (0.5 h), 0.2842° (1 h), 0.2398° (3 h), 0.2743° (5 h). From 0.5 h to 3 h the width changes by 0.005° (2 %), without an uncertainty; the 1 h film is broader than the 0.5 h film. Fig. 2(b) plots only 0.5, 3 and 5 h, where the two lowest points are nearly equal. The text's own description of the 30 min pattern ("relatively broad and weak reflections", "peak broadening") is not borne out by the 2212 (0010) width. The 2212 phase fraction does rise from 61.52 % (0.5 h) to 77.97 % (3 h), so the "improved phase percentage" part has some support, but it continues to rise to 81.21 % at 5 h.

**Strongest reading.** The 2212 (0010) width is essentially the same at 0.5 h and 3 h, and larger at 1 h and 5 h; the 2212 phase fraction increases with annealing time up to 5 h.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S2; Fig. 2(b); Table 1 (B47i 0.2448, B44c 0.2398)
- **Would settle it:** FWHM with fit uncertainties for 0.5, 1, 2, 3, 4, 5 h, and rocking curves.

### A-07: Compressive stress in 2201, tensile strain in 2212 with time

**Claim (verbatim).** "As the annealing time increases, the 2201 phase experiences greater compressive stress, whereas the 2212 phase experiences tensile strain, as observed in Fig. 2(c)." (p. 5)

**Internal evidence.** Table S2: c(2201) 24.318, 24.342, 24.33, 24.246 Å (not monotonic); c(2212) 30.48 → 30.59 Å. Only c is measured, so neither stress nor strain is determined (no in-plane parameter, no unstrained reference for the film composition). The 3 h row of Table S2 gives c(2201) = 24.33 Å while the 860 °C row of Table S1, with identical phase fractions and FWHM (same sample), gives 24.276 Å, and microstrain 3.74 vs 4.01 (P-16).

**Literature.** [49] (Mark et al., C-006) is a high-pressure equation-of-state study of bulk Bi-22(n−1)n under hydrostatic compression to 155 GPa; it contains nothing on annealing or on strain in films (Phase 4, ref_49). It does not support the statement.

**Alternatives.** Oxygen content and cation stoichiometry changes, as in A-04.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1; Table S2; Fig. 2(c); C-006
- **Would settle it:** reciprocal-space maps giving a and c for both phases, with a composition measurement.

### A-08: Structural optimum 860 °C for 3 h

**Claim (verbatim).** "Our optimal parameters are 860◦ C for 3 h." (p. 6)

**Internal evidence.** On structural grounds alone the evidence is mixed: FWHM2212 is smallest at 860 °C/3 h (A-03), but the 0.5 h value is within 2 % (A-06); the 2212 phase fraction is larger at 870 °C (82.01 %) and at 5 h (81.21 %) than at 860 °C/3 h (77.97 %). The transport data independently give the highest Tc at 860 °C/3 h (C-10), and the optimum stands on that basis. One film per condition was measured (P-20), so the precision of the optimum (±10 °C, ±1 h) is not known.

**Strongest reading.** Within the sampled grid, 860 °C/3 h gives the narrowest 2212 (0010) peak and (C-10) the highest Tc; structural data alone do not single it out.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Tables S1, S2; Table 1
- **Would settle it:** two or more films per condition near the optimum with uncertainties on FWHM and Tc.

### A-09: Films are not single-phase; Bi2O3 secondary phase

**Check.** Figs. 1(a) and 2(a) index Bi2O3 and 2201 peaks at every condition and Tables S1–S2 list nonzero Bi2O3 and 2201 fractions throughout; SEM shows rod-like features. The paper states this limitation plainly on p. 9 and draws the right consequence (transport reflects an inhomogeneous network). The identification of the rods as Bi2O3 rests on XRD plus morphology, without local composition, which the authors also acknowledge.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-10: Quantitative phase percentages

**Claim (verbatim).** "The phase percentage indicates the observation of amorphous Bi2 O3 at an annealing temperature of 830 °C. As the annealing temperature increases, the 2201 and 2212 phases become evident." (SI p. 5)

**Internal evidence.** Phase percentages are ratios of summed peak intensities (SI Eqs. 2–4), with "dominant intensities" as references. In a strongly 00l-textured film, relative intensities of different phases depend on texture, structure factors, absorption and film thickness, none of which is corrected (P-38, P-41). Amorphous material gives no Bragg peaks, so a 100 % "amorphous Bi2O3" phase fraction computed from Bragg intensities is self-contradictory as stated; in Fig. 1(a) the 830 °C pattern shows only the STO reflections and one weak peak at the position labelled Bi2O3 (2̄13), so the 100 % figure rests on a single weak reflection. Table S1 gives 2201 c = 24.276 Å identically at 850, 860 and 880 °C, while Table S2 gives 24.33 Å for the same 860 °C/3 h film.

**Strongest reading.** The intensity ratios give a qualitative ranking of which phase dominates each pattern.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Eqs. (2)–(4); Table S1; Fig. 1(a)
- **Would settle it:** quantitative phase analysis with structure-factor and texture corrections (or Rietveld on a powder-like sample) with stated detection limits.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03 (B-04), A-08 (F-01), A-09 (C-02, D-04)
- Registry changes made in this phase: none
