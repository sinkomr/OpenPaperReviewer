# Phase 3: Group B scrutiny

### B-01: Activated to plateau

**Claim (verbatim).** "a transition in electrical resistivity from high-temperature, thermally activated behavior … to a distinctive low-temperature plateau" (Abstract)

**Internal evidence.** Fig. 2a: both samples fall steeply with rising T above about 30 K. S1 is constant to within about 1 % below 10 K. S2 still rises slightly on cooling (about 0.0027 at 15 K to 0.0029 ohm cm at 2 K, about 8 %), a near-saturation.

**Literature.** Saturating resistance after activated behaviour is the known SmB6 pattern [C-003].

**Alternatives.** Impurity-band or damaged-layer conduction would also saturate; that bears on interpretation (B-11), not on the observation.

**Standard practice.** Two samples (P-20); no error bars (P-3), not needed for a factor of several change.

**Strongest reading.** As written: a crossover from activated-like behaviour to saturation or near-saturation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Both curves cross from steep T dependence to near saturation

### B-02: Plateau below about 30 K

**Check.** Read from Fig. 2a, S1 still rises from 0.0132 at 30 K to 0.0162 ohm cm at 2 K (about 23 %), flattening below about 10 K; S2 rises about 21 % over the same range and is not fully flat at 2 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** Plot dln(rho)/d(1/T) for both samples.
- **Summary:** Curves flatten near 10 K, not below 30 K

### B-03: Gap of about 20 meV

**Claim (verbatim).** "a narrow gap at the Fermi level (∆ρ ∼ 20 meV)" (Abstract; Summary)

**Internal evidence.** The value comes only from the two-channel fit (20 and 18 meV, no uncertainties). That form misses the data by up to about +12 % and -19 % (S1, 30 and 60 K) and -15 % (S2, 2 K) (B-04). Local activation energies of sigma(T) - sigma_s read from Fig. 2a run from about 8 meV (20-35 K) to about 20 meV (50-60 K) for S1, and from about 4 to 15 meV for S2 depending on the sigma_s subtracted and the window (12-15 meV near 50-60 K). Above about 60 K the two traces merge in the figure and were not read. With sigma proportional to exp(-Delta_rho/kBT), an intrinsic semiconductor would have gap 2 Delta_rho (about 40 meV); an extrinsic or impurity-activated one would not give the gap at all. The text calls Delta_rho the gap without saying which case applies.

**Literature.** Choi et al. quote their PuB4 activation energy in the same convention as a gap [C-002]. LDA+DMFT for PuB6 gives a small gap of order 15 meV read from its Fig. 3b [C-001].

**Alternatives.** Impurity-level activation or a hopping regime would give a similar energy over a limited window; nothing excludes them.

**Standard practice.** An Arrhenius plot with a stated window and uncertainty is the usual support (P-3, P-11); it is not shown.

**Strongest reading.** Transport has an activation energy of order 10-20 meV above about 30 K. The authors could reply that ~20 meV is an approximate scale, matched by S1 at 50-60 K and similar in both samples; that does not fix the fit window or say whether the gap is Delta_rho or 2 Delta_rho.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a and fit text, p. 3
- **Would settle it:** Arrhenius and d ln(sigma)/d(1/T) analysis over stated windows, with uncertainties; an independent gap probe (optics or point contact).
- **Summary:** An activation scale of order 10-20 meV, not a determined gap of 20 meV

### B-04: Two-channel description

**Claim (verbatim).** "The electrical resistivity reveals a narrow energy gap at the Fermi level and can be described by a two-conductivity channels model" (Introduction)

**Internal evidence.** Evaluating the equation with the fit parameters (with sigma_b read as 13.9e3 and 11.9e3 per ohm cm, B-05) reproduces the dashed curves. Against data read from Fig. 2a the S1 model is 10-12 % high at 25-30 K and 15-19 % low at 50-60 K; the S2 model is 15 % low at 2 K and about 5 % high at 40 K. The misfit is visible in the figure: the S1 dashed line turns down near 25 K where the data turn down near 15 K.

**Literature.** Syers et al. use a parallel surface-plus-activated-bulk model for SmB6 [C-003]. Choi et al. note for PuB4 that the data saturate more slowly than this form predicts [C-002].

**Alternatives.** A third channel (impurity band, variable-range hopping), a temperature-dependent surface term (S2), or a temperature-dependent gap would account for the misfit.

**Standard practice.** Residuals, fit window and parameter uncertainties are not given (P-2, P-3, P-11).

**Strongest reading.** The model captures the qualitative shape: a constant parallel conductance plus an activated one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** Show residuals and a fit with a third channel or a free surface temperature dependence.
- **Summary:** Reproduces the shape only; residuals reach 10-19 %

### B-05: Fit parameters and units

**Check.** sigma is printed in "ohm m^-1". The plateau values of the dashed curves (0.0162 and 0.0025 ohm cm) give 1/rho = 62 and 405 per ohm cm, so sigma_s is in (ohm cm)^-1, 100 times the printed S/m. With sigma_b = 13.9e-3 in either unit the bulk term is negligible at all T and the model is flat; the dashed curves are reproduced with sigma_b = 13.9e3 and 11.9e3 (ohm cm)^-1 (for S1 at 40 K: 62 + 13900 exp(-5.80) = 104, rho = 0.0096 ohm cm).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a and p. 3
- **Would settle it:** Correct to sigma_s in (ohm cm)^-1 and sigma_b about 1.4e4 and 1.2e4 (ohm cm)^-1.
- **Summary:** Printed units and the sign of the sigma_b exponent are wrong

### B-06: Similar gap in both samples

**Check.** 20 and 18 meV differ by 10 %, within the spread the fit windows allow (B-03). No uncertainties are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two fitted values agree within the analysis spread

### B-07: Bulk term independent of geometry

**Check.** 13.9 and 11.9 (whatever the exponent, B-05) differ by about 15 %, small against the 6.8-fold change in S/V.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Bulk prefactors agree to about 15 %

### B-08: Surface term follows geometry

**Claim (verbatim).** "σs exhibits a clear dependence on the samples geometry with σs being much larger for S2, in agreement to what is expected for topological insulators." (p. 3)

**Internal evidence.** sigma_s ratio 405.4/62.1 = 6.5 against S/V ratio 6.0/0.887 = 6.8. As conductance per unit surface, sigma_s/(S/V) = 7.0 mS (S1) and 6.8 mS (S2) per square. The S2 value of sigma_s does not match its data, though: the dashed curve ends near 0.0025 ohm cm and the points at 2 K are near 0.0029 ohm cm (Fig. 2a), that is 345 per ohm cm and 5.8 mS per square. The measured values therefore agree to about 20 %, not the 4 % the fit parameters suggest. A bulk-only conductor would give the same resistivity for both, against the observed ratio of about 5.6. The paper does not make this calculation, which is its best evidence for conduction on the surfaces.

**Literature.** A sheet conductance of about 150-180 e^2/h is of the order reported for SmB6 surfaces (about 100 e^2/h [C-003]).

**Alternatives.** A conducting skin made by FIB processing would scale with surface area in the same way.

**Standard practice.** A thickness series with more than two samples and dimension uncertainties would be normal (P-4, P-24).

**Strongest reading.** The low-temperature conductance is consistent with a sheet on the sample faces; that much is expected of a topological insulator, though not unique to it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3 and Fig. 2 caption; C-003
- **Summary:** Conductance per surface area agrees to about 20 % between the two lamellae

### B-09: Resistivity falls with S/V

**Claim (verbatim).** "the resistivity decreases with increasing surface-to-bulk ratio (S/V), with S/V values of 0.9 and 6 µm−1 for samples S1 and S2" (p. 3; Abstract)

**Internal evidence.** Fig. 2a: plateau resistivity 0.0162 ohm cm (S/V 0.9 um^-1) and 0.0029 ohm cm (S/V 6 um^-1). S/V values recompute from the dimensions (0.887 and 6.0 um^-1).

**Literature.** Same kind of thickness dependence as in SmB6 [C-003].

**Alternatives.** Sample-to-sample disorder or a PuB4 inclusion could also differ between two lamellae; the agreement of sheet conductance to about 20 % (B-08) argues against chance.

**Standard practice.** Two samples (P-20); no dimension uncertainties (P-4).

**Strongest reading.** As written, for the two lamellae measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a and caption
- **Summary:** Holds for the two lamellae; S/V recomputes

### B-10: Why resistivity falls

**Check.** Reducing the bulk conductance alone would raise the resistivity; it falls because the surface contributes a larger share of the conductance per unit cross-section.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** Reword.
- **Summary:** Wording: the cause is the larger surface share

### B-11: Surface states supported

**Claim (verbatim).** "The presence of surface states is further supported by the low-temperature resistivity plateau and the dependence of electrical resistivity on crystal geometry" (Introduction; also p. 3 "shift from bulk state-dominated conduction to surface state-dominated conduction")

**Internal evidence.** The plateau (B-01) and the S/V scaling (B-08, B-09) support a conducting channel on the faces of two FIB-cut lamellae. Nothing probes whether that channel is topological, and the FIB-exposed faces are not characterised.

**Literature.** Surface processing changes the low-temperature channel of SmB6. FIB-cut trenches and scratches raise the plateau resistance [C-010]. Ion irradiation leaves a damaged layer that is poorly conducting, though more metallic than bulk SmB6, and the authors of that study read their data as the surface state surviving beneath it [C-011]. Neither study shows damage creating a plateau where there is no surface state; they show that the preparation of a surface matters to what is measured.

**Alternatives.** A damaged, boron-deficient or Pu-rich metallic skin from plasma FIB milling, or from ambient reaction, would give both the plateau and the area scaling. This is the reviewer's hypothesis for PuB6, not something shown by the sources; nothing in the paper excludes it. PuB4 or other inclusions are less likely to scale with area.

**Standard practice.** Surface preparation checks, a thickness series, non-local or Corbino transport, or phase-coherent and spin-sensitive signatures (P-24 to P-26).

**Strongest reading.** Both lamellae carry a surface-proportional low-temperature conductance of unidentified origin; this is consistent with surface states.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-010
- **Would settle it:** Repeat with the FIB damage layer varied (final beam energy) and with three or more thicknesses.
- **Summary:** Surface conduction shown; intrinsic or topological surface states not

### B-12: Comparison with the DFT gap

**Check.** The Fig. 3c gap read from the vector figure is about 97 meV, so the DFT number is about right for its indirect gap, although 100-120 meV is not stated anywhere else. The quoted 100-120 meV is 5-6.7 times Delta_rho, but only about 2.5-3.3 times an intrinsic gap of 2 Delta_rho (B-03), and LDA+DMFT already gives a much smaller gap [C-001].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; C-001
- **Would settle it:** State the activation convention and quote the DFT gap with U.
- **Summary:** Arithmetic holds only if the activation energy is the full gap

### B-13: PuB4 literature values

**Check.** Choi et al. report a DFT gap of 254 meV and a resistivity gap of 35 meV [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** Matches the cited source

## Group B summary

- Verdicts: 6 Supported, 6 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see Depends on lines in the registry
- Registry changes made in this phase: none
