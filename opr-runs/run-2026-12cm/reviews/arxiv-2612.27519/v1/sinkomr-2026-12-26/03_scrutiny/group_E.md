# Phase 3: group E, Optical absorption and pair model

### E-01: Fig. 2 shows this directly

**Check.** At 1.2 eV: V-650 about 14×10^4 cm^-1, N-650 and A-400 below 1×10^4 cm^-1, amorphous films 2.9-10.3×10^4 cm^-1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Fig. 2 shows this directly.

### E-02: A-400 goes negative near 0.52 eV and no film thickness or error estima

**Check.** Eq. 5 is the usual thick-film approximation and neglects interference. A-400 reaches about -0.2×10^4 cm^-1 at low energy (Fig. 2b), so the baseline is uncertain at least at that level. Thicknesses of the SiO2 films are not reported, though α scales as 1/d (P-16). The large differences between films survive this.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 5, Fig. 2b
- **Would settle it:** Thicknesses, and a transfer-matrix or ellipsometry analysis for one reduced and one oxidized film.
- **Summary:** A-400 goes negative near 0.52 eV and no film thickness or error estimate is given.

### E-03: Absorption and d-d intensity rank the four films the same way, apart f

**Check.** α(1.2 eV): V-400 10.3, As-dep 8.1, N-400 6.6, A-300 2.9 (×10^4 cm^-1). Low-loss fractions: 0.161, 0.163, 0.136, 0.066. V-400 and As-dep have the same d-d intensity yet differ in α by 28% at 1.2 eV and 50% at 0.6 eV, which bounds how quantitative the parallel is.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 4
- **Summary:** Absorption and d-d intensity rank the four films the same way, apart from a near-tie.

### E-04: Three coefficient spectra fitted to four films: the curves are largely

**Claim (verbatim).** "Using RIXS spectral weights, a phenomenological intervalence charge-transfer model captures the main NIR absorption trends of the amorphous films." (Abstract; §IV C; Eq. 11; Figs. 2, 6)

**Internal evidence.** With the Fig. 5(b) weights, the products (f4f5, f5f6, f4f6) are: V-400 (0.067, 0.031, 0.003), As-dep (0.056, 0, 0), N-400 (0, 0.128, 0), A-300 (0, 0, 0.109). Three films each have a single non-zero term. At every photon energy, three non-negative coefficients are fitted to these four films, so A-300 fixes c46, N-400 nearly fixes c56, and c45 is shared by As-dep and V-400. There is one spare degree of freedom. Re-solving with digitized data gives c = (135, 51, 26)×10^4 cm^-1 at 1.2 eV, matching Fig. 6, and residuals of +0.4 (V-400) and -0.4 (As-dep).

**Literature.** Pair-population weighting of three transitions has a precedent: Gaussian bands whose strengths follow a statistical site model in Li-intercalated films [C-001, abstract]. Guo et al. report that W4+-containing paths are not the primary ones [C-002, abstract], whereas here c45 is about 2.7 times c56; the paper cites that work but does not confront this.

**Alternatives.** Any description that orders the films by degree of reduction reproduces the trend: α proportional to the d-electron count 2f4+f5 (one coefficient) gives 8.9, 9.1, 7.3, 2.1 against 10.3, 8.1, 6.6, 2.9 at 1.2 eV (rms 1.0). The pair model is closer (rms 0.3) but with three coefficients.

**Standard practice.** More films than coefficients, or a prediction for films held out of the fit (P-10, P-17). The held-out polycrystalline films are not reproduced (E-09, E-10).

**Reply from the paper.** The model is called phenomenological, the weights are fixed independently of the optics (§IV C), and it is applied to the polycrystalline films, where it fails. None of this supplies a test within the amorphous set, which the abstract's "captures" rests on.

**Strongest reading.** The pair-product form can be fitted to the four amorphous spectra with non-negative coefficients; the trend itself (more reduced, more absorbing) is established (E-03).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 11, Figs. 2a, 5b, 6
- **Would settle it:** Fit to a larger series of amorphous films with independently measured weights, and prediction of films left out.
- **Summary:** Three coefficient spectra fitted to four films: the curves are largely a fit, not a test of the pair model.

### E-05: True of the fitted curves; their values are poorly constrained

**Check.** Fig. 6 and a re-solution of Eq. 11 agree on the ordering. c45 multiplies products of order 0.06 set by 6-7.5% W4+ weights, so a change of 0.01 in f4 of As-dep moves α by about 1.3×10^4 cm^-1 (c45·f5); no uncertainty band is shown (P-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Summary:** True of the fitted curves; their values are poorly constrained.

### E-06: Holds as a statement about the model; it rests on one film

**Claim (verbatim).** "Within this model, a finite contribution associated with W4+/W6+ configurations is required to reproduce absorption when the W5+ spectral weight is negligible." (Abstract; §IV C; §V)

**Internal evidence.** As algebra it is correct: with f5 = 0, only the f4f6 term of Eq. 11 is non-zero, and A-300 absorbs. The empirical content is one film, A-300, whose 12.5% W4+ / 0% W5+ weights carry no uncertainty; an unweighted re-fit gives 9% W4+, which raises c46 from about 26 to 34×10^4 cm^-1 at 1.2 eV. c46 is then simply α(A-300)/(f4 f6): the A-300 model curve matches its data by construction.

**Literature.** Three-transition fits including W4+/W6+ exist [C-001]; the paper itself calls that assignment less certain.

**Alternatives.** A form linear in the populations, k4 f4 + k5 f5, also gives finite absorption for A-300 (3.2 against 2.9 at 1.2 eV; poor at 0.6 eV, 1.3 against 0.7), with no pair term. Defect or oxygen-vacancy transitions, or W5+ below the fit's sensitivity, would also give absorption.

**Standard practice.** Independent confirmation that W5+ is absent and W4+ present in A-300 (P-14); more than one film constraining the term (P-10).

**Reply from the paper.** The abstract limits the claim to "Within this model", and §V adds that it "applies to the present phenomenological model" and that the microscopic process needs further evidence. Judged as written, the claim holds: with Eq. 11 and A-300's weights the c46 term is required. The points above (one film, matched by construction, weights without uncertainty) are caveats; they do not show that such a transition occurs, and the paper does not claim they do.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. 11, Fig. 5b
- **Summary:** True within Eq. 11; it rests on A-300 alone, which the model matches by construction.

### E-07: N-400 is matched by construction; As-dep and V-400 deviate by about 5-

**Check.** N-400 is essentially the only constraint on c56, so its agreement is automatic. As-dep and V-400 share c45 and deviate by about -7% and +4% at 1.2 eV, and As-dep by about +10% at the low-energy end (Fig. 2a). Agreement is real but only the As-dep/V-400 pair tests anything.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** Films held out from the fit.
- **Summary:** N-400 is matched by construction; As-dep and V-400 deviate by about 5-10%.

### E-08: The relaxed fit is not shown or quantified

**Check.** No weights, error increase or curves are given. If true, it indicates that the weights of these films are not tightly fixed by the RIXS data, which bears on D-05 and E-05.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §IV C (not shown)
- **Would settle it:** The relaxed weights, the change in loss and the resulting curves.
- **Summary:** The relaxed fit is not shown or quantified.

### E-09: Follows from Eq. 11 and is visible in Fig. 2b

**Check.** With f4 = f5 = 0 all products vanish; the measured curves stay below about 1×10^4 cm^-1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Follows from Eq. 11 and is visible in Fig. 2b.

### E-10: The predicted curve is far below the data

**Check.** V-650's only non-zero product is f4f6 = 0.23, so the prediction is about 2.1 times the A-300 spectrum: 6.1 against 14.1×10^4 cm^-1 at 1.2 eV and under 1 against 14 near 0.52 eV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** The predicted curve is far below the data.

### E-11: No transport data or spectral test of a free-carrier term is offered

**Claim (verbatim).** "particularly at long wavelengths, where free carrier absorption could contribute substantially" (§IV C, p. 8)

**Internal evidence.** The shortfall of the model grows toward low energy (about 8 at 1.2 eV to 14×10^4 cm^-1 near 0.52 eV), which is compatible with a carrier contribution. The measured V-650 spectrum turns over near 0.8 eV and falls toward low energy, unlike a simple Drude tail, and no fit is made.

**Literature.** Not cited here; WO2 is metallic [C-004].

**Alternatives.** Interband transitions of metallic WO2; failure of Eq. 5 for a reflective film.

**Standard practice.** Conductivity measurement or Drude-Lorentz fit (P-6).

**Strongest reading.** A possibility, untested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** DC conductivity and a dielectric-function fit of V-650.
- **Summary:** No transport data or spectral test of a free-carrier term is offered.

## Group E summary

- Verdicts: 6 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
