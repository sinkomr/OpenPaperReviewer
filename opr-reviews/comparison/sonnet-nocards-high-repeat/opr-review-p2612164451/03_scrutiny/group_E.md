# Group E: The HLN analysis and the Rashba parameter

The HLN fit and the Rashba parameter. hbar^2/(2 m0) = 3.81e-20 eV m^2; l = sqrt(hbar/(4 e B)): 1 T gives 12.8 nm, 2 T gives 9.1 nm, 10 T gives 4.1 nm, 0.15 T gives 33 nm.

### E-01: The HLN expression fits the magnetoconductance at all T below 50 K

**Check.** The red fit lines in Fig. 5a and S8 overlay the data closely. The fit has at least five free parameters (alpha, B_phi, B_so, D and the zero-field reference) and the data are smooth and monotonic, so a close overlay is not diagnostic. No residuals, fit range or parameter uncertainties are given.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a, S8

### E-02: B_SO and B_phi ranges comparable to LAO/STO

**Claim (verbatim).** "The observed values—ranging from BSO ∼ 1–10 T and Bϕ ∼ 0.1–4 T—are comparable to those reported for the benchmark LAO/STO interfacial 2DEG systems (0.1 T < BSO < 10 T and 0.05 T < Bϕ < 2 T at 1.5 K) [55–57]." (Sec. III.B, p. 8; Fig. 5b, c)

**Internal evidence.** Fig. 5b and 5c show B_phi from about 0.15 to 3.7 T and B_so from about 1 to 10 T (the maximum is one point of the 11.4 nm film), so the quoted ranges fit the figures.

**Literature.** Hurand et al. (open full text) fit B_SO and B_phi but give their values only in a figure [C-008]. Caviglia et al. (full text) give the fit parameters in figures [C-005]. Ref. [57] was not opened [C-009]. The numerical LAO/STO ranges quoted could not be confirmed from the text of the sources.

**Alternatives.** None beyond those noted under internal evidence.

**Standard practice.** Compare with values at stated temperatures and gate settings, with sources and numbers.

**Strongest reading.** The quoted B_so and B_phi values match the paper's own figures. The LAO/STO ranges could not be checked.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 5b, 5c
- **Would settle it:** The numeric B_so, B_phi values from [55]-[57] at 1.5 K.

### E-03: Below 50 K, B_SO exceeds B_phi: spin-orbit dominates

**Claim (verbatim).** "Below 50 K, BSO significantly exceeds Bϕ, indicating that spin-orbit scattering dominates the overall relaxation rate in this regime." (Sec. III.B, p. 8; Fig. 5b, c)

**Internal evidence.** At T <= 30 K, B_so is about 1-2.5 T against B_phi of about 0.15-0.7 T, so B_so exceeds B_phi by 2-10 times. At 50 K, B_phi is 3.7 T (22.3 nm), 2.25 T (32.5 nm), 1.85 and 1.8 T (11.4, 41.2 nm), while B_so is about 1.5-2.7 T: for two of four films B_phi is larger or equal. Fig. 5e, f give the same crossing, with l_phi about 7-10 nm and l_so about 8-10 nm at 50 K. "Significantly exceeds" holds for T <= 30 K, not up to 50 K.

**Literature.** No literature bears on this claim beyond what is cited; no source was needed.

**Alternatives.** Fit degeneracy (see D-06) makes the fitted ratio uncertain.

**Standard practice.** Routine; the checklist items listed in the registry apply (P-18, P-17).

**Strongest reading.** For T up to about 30 K, B_so exceeds B_phi, as stated; near 50 K they are comparable.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5b, 5c, 5e, 5f
- **Would settle it:** Parameter uncertainties.

### E-04: l_phi about 35 nm at 10 K falling to about 10 nm at 50 K

**Check.** Fig. 5e gives l_phi of about 29-36 nm at 10 K and 7-10 nm at 50 K. Check: B = 0.15 T gives l = sqrt(hbar/4eB) = 33 nm; B = 2 T gives 9 nm; these agree. l_phi falls below 10 K (about 29-31 nm at 2 K), which the text does not mention. The values rest on the fit (D-06) and carry no uncertainties.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b, 5e

### E-05: l_phi exceeding film thickness shows exceptional quality

**Claim (verbatim).** "The observation that lϕ exceeds the physical thickness of the STA film confirms the exceptional structural and electronic quality of our epitaxial films." (Sec. III.B, p. 8)

**Internal evidence.** l_phi is set by inelastic and spin-flip dephasing (as the same paragraph says) and by the prefactor and D that were fitted (D-06). It is not a direct measure of structural perfection. The statement also sits poorly with the 3D treatment with alpha ~1e6: if l_phi exceeds t the film is a 2D system for WAL and the standard 2D prefactor would apply.

**Literature.** No literature bears on this claim beyond what is cited; no source was needed.

**Alternatives.** Low dephasing rate at low T in any metal with weak e-e scattering; fit artefact.

**Standard practice.** Routine; the checklist items listed in the registry apply (P-8, P-14).

**Strongest reading.** l_phi is comparable to or larger than t at low temperature. It does not "confirm" quality.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B p. 8, Fig. 5e
- **Would settle it:** Independent structure and mean-free-path measurements (rho, Hall, TEM).

### E-06: l_phi ~ T^-1/2 above 10 K means e-e dephasing

**Claim (verbatim).** "Above 10 K, the phase coherence length (lϕ ) exhibits a powerlaw temperature dependence, lϕ ∝ T −p , with an extracted exponent of p = 1/2 [see Fig. 5(e)]. This scaling" (Sec. III.B, p. 8; Fig. 5e)

**Internal evidence.** The ~T^-0.5 line spans six points over a factor of five in T, with no fit uncertainty on p. The exponent 1/2 is the 2D electron-electron value; l_phi of 10-35 nm is comparable to the film thickness, so neither a 2D nor a 3D exponent clearly applies. The paper does not discuss the fall of l_phi below 10 K, which is not what e-e scattering predicts at lower T.

**Literature.** Lee and Ramakrishnan [58] was not opened.

**Alternatives.** Electron-phonon dephasing, which can give similar apparent exponents; fit degeneracy.

**Standard practice.** Routine; the checklist items listed in the registry apply (P-8, P-11, P-3).

**Strongest reading.** The l_phi values over 10-50 K are compatible with a T^-1/2 law; the mechanism is not established.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e
- **Would settle it:** An exponent with uncertainty over a wider range and an explanation of the sub-10 K decrease.

### E-07: alpha_R = 1.2e-12 eV m from alpha_R = hbar^2/(2 m l_SO)

**Claim (verbatim).** "Using the extracted spin-orbit length, we estimated the Rashba coupling parameter (αR ) via the relation: … The calculated value is αR = 1.2 × 10−12 eV · m" (Abstract; Sec. III.B, p. 8; Fig. 5f)

**Internal evidence.** The effective mass m is not stated; l_so lies between about 4 and 12 nm depending on T and thickness (Fig. 5f); no uncertainty is given. hbar^2/(2 m0) = 3.81e-20 eV m^2, so with m = m0 and l_so = 8-12 nm alpha_R is 3.2-4.8e-12 eV m; the quoted 1.2e-12 follows from m = 2.8 m0 (the mass Okuma et al. take for SrNbO3) and l_so about 11 nm, which the paper does not say. At l_so = 4 nm (11.4 nm film at 10-12 K) the same mass gives 3.4e-12. The temperature and thickness for 1.2e-12 are not stated. The relation holds for Dyakonov-Perel relaxation of a single Rashba-split parabolic band; the paper does not test the mechanism (spin-orbit time against scattering time).

**Literature.** The relation matches Caviglia [C-005] (tau_so = hbar^4/(4 alpha^2 m^2 D)). Okuma et al. [C-001] find alpha_R = 8.8e-13 to 1.7e-12 eV m in STA films on an insulating LSAT substrate, using the same relation with m = 2.8 m0 and a 2D analysis, so a value near 1e-12 eV m for STA films is corroborated by an outside source, independent of the analysis in this paper.

**Alternatives.** Elliott-Yafet spin relaxation from the strong atomic SOC of Ta (not excluded; C-005 notes that both can act); l_so from a fit dominated by classical MR (D-05, D-06).

**Standard practice.** State m, temperature, thickness and uncertainty; test D'yakonov-Perel (tau_so against tau) as in [C-006]; use sheet-conductance fits.

**Strongest reading.** An alpha_R of order 1e-12 eV m (about 0.9-1.7e-12 for plausible m) is expected for STA films, in agreement with [30]; the specific 1.2e-12 eV m is not reproducible from what the paper states.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5f, Sec. III.B p. 8; C-001; C-005
- **Would settle it:** A statement of m, T, thickness and an uncertainty from fits with the prefactor constrained.

### E-08: The extracted Rashba parameter is interfacial

**Claim (verbatim).** "yields a giant interfacial Rashba spin-orbit coupling parameter of αR ≈ 1.2×10−12 eV·m" (Abstract; Intro p. 2; Conclusions)

**Internal evidence.** The WAL fits use the total film magnetoconductance. By the paper's own Hall analysis (Sec. III.B) the high-temperature conduction is "overwhelmingly" in the STA film and the fitted 2DEG sheet conductance is a tiny fraction of the total (e n mu about 0.01-0.05 S against about 30 S measured, see F-06). l_so is similar for films of 11.4-41.2 nm thickness (Fig. 5f), as expected for a film-wide property rather than an interface term that should be diluted with thickness. There is no gating, no field-orientation dependence and no insulating-substrate control.

**Literature.** Okuma et al. fabricated STA on an insulating LSAT substrate "to exclude interface conduction" and find alpha_R of 8.8e-13-1.7e-12 eV m [C-001]. A value of this size therefore arises in STA films without any STO interface, which is direct evidence that the Rashba parameter extracted here is a film property. The STA/STO 2DEG itself is inferred in [28] (see claim F-10) [C-002].

**Alternatives.** Bulk or surface Ta 5d spin-orbit relaxation in the STA film (Elliott-Yafet or broken symmetry at the free surface); strain gradients; STO-side conduction. None excluded by a measurement here.

**Standard practice.** Insulating-substrate control (done in [30]), thickness scaling, gate or angle dependence.

**Strongest reading.** STA films on STO have a spin-orbit length of 4-12 nm and a Rashba-type parameter of order 1e-12 eV m (E-07), as in [30]. That it belongs to the interface is not shown and is contradicted in spirit by [30].

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 5f, Sec. III.B p. 8-10; C-001
- **Would settle it:** WAL on STA/STO versus STA on an insulating substrate with the same thickness and T; gate or angle dependence.

### E-09: alpha_R among the highest for oxide heterointerfaces (Fig. 5d)

**Claim (verbatim).** "establishing that STA thin films host one of the largest αR values observed among oxide interfaces to date." (Abstract; Sec. III.B, p. 8; Fig. 5d)

**Internal evidence.** In Fig. 5d the SrTaO3/STO point is at about 1.2e-3 eV nm. Plotted oxide interfaces above it: LaAlO3/STO (about 2e-3), Al/KTO (about 7e-3), EuO/KTO (about 8.5e-3), CaZrO3/STO (about 1.2e-2) and another point at about 7e-3; below it SrNbO3/STO (about 9e-4) and SrIrO3/STO (about 5e-5). Five of seven other oxide points are higher than STA. The semiconductor points (GaSe, InSb) are also higher. The abstract says "ranking among the highest reported for oxide heterointerfaces"; the conclusion and Fig. 5d caption use "one of the largest".

**Literature.** Ref. [30] reports 8.8e-13 to 1.7e-12 eV m for STA films and calls this "comparable to" LAO/STO and "much larger than" other metallic oxide films [C-001]; that is a comparison among metallic films and not among oxide interfaces. Ref. [30]'s STA data are not placed in Fig. 5d.

**Alternatives.** Not applicable.

**Standard practice.** Routine; the checklist items listed in the registry apply (P-12, P-15, P-16, P-18).

**Strongest reading.** alpha_R of about 1e-12 eV m places STA among the larger values for metallic oxide films, comparable to SrNbO3 and to LAO/STO within a factor of two, and well below the KTO- and CaZrO3-based oxide interfaces in Fig. 5d.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5d; C-001
- **Would settle it:** A benchmark plot with the values and sources tabulated, including the STA data of [30].

### E-10: alpha_R comparable to the 1.0e-12 eV m of SrNbO3

**Check.** Ref. [59] reports alpha_R "on the order of 1e-12 eV m" in SrNbO3 films [C-006]; ref. [30] reports STA values of 8.8e-13 to 1.7e-12 and says its values are "slightly larger" than those of SrNbO3 [C-001]. So 1.2e-12 is comparable to both. Ref. [30] is an STA paper and is cited here for SrNbO3, a citation-form slip.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006; C-001

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-07, E-08
- Registry changes made in this phase: none
