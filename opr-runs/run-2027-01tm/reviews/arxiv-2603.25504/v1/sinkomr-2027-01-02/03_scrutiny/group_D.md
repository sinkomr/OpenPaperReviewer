# Group D: Hall decomposition and spin-texture Hall signal

### D-01: Hall jumps follow magnetization jumps

**Check.** Fig. 3b and S12c show rho_yx stepping at the fields where M steps. A Hall contribution tied to magnetization is the anomalous Hall effect.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Hall and magnetization steps coincide.

### D-02: carrier densities and mobilities from the two-band fit

**Claim (verbatim).** See registry (p. 8).

**Internal evidence.** Fig. S13a gives a hole density of about 8x10^22 cm^-3 at 2 K, rising to about 2x10^23 cm^-3. The cell (a, b, c above; 8 formula units) holds 5.4x10^21 formula units per cm^3, so the fit needs about 15 holes per formula unit at 2 K and up to about 35. With mu_h of about 17 cm^2/Vs the hole channel gives e n_h mu_h of about 2.2x10^5 S/cm, essentially the whole conductivity. The fitted curve in Fig. 3d departs visibly from the data, by amounts comparable to the residual later called rho^T.

**Literature.** [C-002] reads the non-linear Hall effect as multiple bands; it does not support these numbers.

**Alternatives.** The n_h value is what a two-band form returns when it is made to absorb curvature of another origin, such as a field-dependent anomalous term or more bands.

**Standard practice.** Fit rho_xx(H) and rho_yx(H) together, report uncertainties and parameter correlations, check densities against the cell (P-13, P-16).

**Strongest reading.** Carriers of both signs may contribute; the densities and the electron pocket size are not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3d, S13a; p. 20 lattice parameters
- **Would settle it:** a simultaneous multi-band fit of both tensor components, or quantum oscillations.
- **Summary:** The fit implies about 15 or more holes per formula unit.

### D-03: removing the jumps before fitting the ordinary part

**Claim (verbatim).** See registry (p. 8).

**Internal evidence.** S12d shows straight lines fitted on either side of each jump, the offset between them being removed. This removes any step at HC1 and HC2 by construction, together with any change of slope attributed to the step. Only 7 K and 15 K are shown; fit windows are not given.

**Alternatives.** Carrier densities may themselves change at a metamagnetic transition (a Fermi-surface reconstruction, or the density-wave changes reported in [C-004]), in which case a single two-band curve across all fields is not valid.

**Standard practice.** State the windows, vary them and show the effect on rho^A and rho^T (P-14, P-16).

**Strongest reading.** One possible construction of an ordinary background, without a test of its uniqueness.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S12d-e; p. 33; C-004
- **Would settle it:** the decomposition repeated with different windows and background models.
- **Summary:** The procedure is described but its effect on the results is untested.

### D-04: the additional term vanishes above 4.2 T

**Check.** In Fig. 3f the 2 K residual falls to near zero (within about 0.02 uOhm cm) by about 4.3 T, then reaches about 0.03 in size near 7 T. The map S14 instead shows about 0.05 from 4.2 to about 5.3 T at 2 to 5 K, and does not match Fig. 3f at 2 to 2.5 T either (about -0.01 against +0.03 to +0.05). Residuals of 0.03 to 0.05 are a fifth to a quarter or more of rho^A (0.17), which is extrapolated from this field region.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S14; Fig. 3f
- **Would settle it:** the residual plotted with its uncertainty over the extrapolation window.
- **Summary:** The residual is still non-zero above 4.2 T in Fig. S14 and near 7 T in Fig. 3f.

### D-05: maximum of the additional Hall resistivity

**Claim (verbatim).** "At 2 K, ρ^T_yx attains a maximum value of up to 0.12 µΩ cm" (p. 8; symbols simplified from the text)

**Internal evidence.** Fig. 3f has this maximum as a narrow feature near 3.7 T, where the measured Hall step and the scaled magnetization step in Fig. 3e are offset from each other. The same curves are non-zero and roughly linear in field from 0 to 3 T, reaching about 0.05, including the collinear antiferromagnet below HC1. The negative-field extremum is about -0.09, although antisymmetrized data and an odd M(H) should give an odd residual. No uncertainty is given.

**Alternatives.** A small field or orientation mismatch between the magnetization run and the transport run at a sharp step produces exactly such a spike; so do errors of the two-band background (D-02).

**Standard practice.** Measure M and rho on the same crystal and geometry, and state the uncertainty of the subtraction (P-16, P-21, P-26).

**Strongest reading.** Subtracting this particular model leaves a residual with a maximum near 0.12 uOhm cm. Its size is not established as a physical contribution.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3d-f, S14
- **Would settle it:** the residual from independent background models and same-crystal M(H), with an error band.
- **Summary:** The value is the peak of a model residual with no uncertainty.

### D-06: the Hall residual is driven by spin textures

**Claim (verbatim).** "exhibiting Berry curvature-induced giant anomalous and spin texture-driven Hall responses" (Abstract; the spin-texture half is judged here)

**Internal evidence.** The residual of Eq. (1), and the ac peak. No spin-texture measurement is made; the conclusion says the textures "remain to be directly resolved". The residual is also present where no texture is argued (below HC1, D-05).

**Literature.** [C-002] and [C-003] report domains or textures near these fields; [C-002] reports no detectable domain walls within the plateau and below HC2 to H3, and concludes a minimal spontaneous anomalous contribution without separating anomalous from topological parts. [C-002] also attributes Hall spikes in thinned flakes to domain-wall skew scattering. [C-012] reviews how inhomogeneous or multiple anomalous Hall channels can produce such signals.

**Alternatives.** Background-model error (D-02, D-03); M and transport mismatch; R_S taken constant while rho_xx changes by about 30% across the sweep; Fermi-surface changes with magnetic state [C-004]. None is excluded.

**Standard practice.** Independent evidence of a finite scalar chirality or skyrmion-like texture at the fields of the signal, and exclusion of the above (P-9, P-11, P-26).

**Strongest reading.** A spin-texture contribution is one possible explanation of a residual whose existence depends on the decomposition.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f, p. 11; C-002; C-012
- **Would settle it:** neutron or resonant X-ray determination of the spin structure at 3.4-4 T, and a residual that survives alternative backgrounds.
- **Summary:** No texture is measured and ordinary sources of the residual are not excluded.

### D-07: comparison with MnSi, MnP and MnGe

**Check.** The sentence says 0.12 uOhm cm is significantly larger than in MnSi (0.004), MnP (0.01) and MnGe (0.16). It is larger than the first two and smaller than MnGe. The values match those tabulated in [C-010].

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8; C-010
- **Would settle it:** rewording.
- **Summary:** 0.12 is smaller than the 0.16 quoted for MnGe.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05, D-06
- Registry changes made in this phase: none
