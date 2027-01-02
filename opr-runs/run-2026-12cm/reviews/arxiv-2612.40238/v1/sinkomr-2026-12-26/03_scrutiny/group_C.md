# Phase 3: Group C, X-ray diffraction

### C-01: (001) and (002) reflections near the infinite-layer

**Claim (verbatim).** "All films retain the infinite-layer SrCuO2 phase across the spot-area range" (Sec. 2.3; Fig. 3a)

**Internal evidence.** Fig. 3a shows both reflections for all films. For the 3.4 nm film they are very broad humps, so its identification is weaker than the others, but a chain-type film (c near 3.9 A [C-005]) would peak elsewhere.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-005
- **Summary:** (001) and (002) reflections near the infinite-layer positions appear for all eight films.

### C-02: Image mode rises; the focus-mode change of about 0.005 A

**Claim (verbatim).** "The c-axis lattice parameter exhibits opposite overall trends with increasing spot area in the two optical modes" (Sec. 2.3; Fig. 3b)

**Internal evidence.** Read: focus 3.448, 3.444, 3.443, 3.443 A; image 3.442, 3.452, 3.451, 3.480 A. 0.005 A is a 2-theta shift of about 0.09 degree at 53 degrees, on films with broad, fringed peaks, one film each, no error bars. The image-mode rise is dominated by the 3.4 nm film.

**Strongest reading.** c is larger for large image-mode spots; the focus-mode values are constant within an unstated precision.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3; Fig. 3b
- **Would settle it:** Repeated growths and a fit uncertainty on c.
- **Summary:** Image mode rises; the focus-mode change of about 0.005 A has no uncertainty or repeat.

### C-03: In Fig. 2e the lowest focus-mode ratio is at 3.1e-2 cm2

**Claim (verbatim).** "Within each mode, c is largest where fSr/fCu is lowest (Figure 2e), at the smallest focus mode spot and the largest image mode spot" (Sec. 2.3)

**Internal evidence.** Fig. 2e: 1.90 (2.7), 1.90 (3.0), 1.84 (3.1), 2.25 (3.6). Fig. 3b: c is largest at 2.7. The values at 2.7 and 3.1 agree within error, so the correct statement is that neither series resolves a focus-mode minimum. The image-mode half holds.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2e, 3b
- **Would settle it:** Correct the sentence, or show the focus-mode differences are resolved.
- **Summary:** In Fig. 2e the lowest focus-mode ratio is at 3.1e-2 cm2 (1.84), not at the 2.7e-2 spot (1.90).

### C-04: Oxygen content, strain and thickness also move c by as

**Claim (verbatim).** "Because Sr deficiency expands the c-axis of SrCuO2, a larger c suggests a lower Sr content in the film" (Sec. 2.3)

**Literature.** [6] could not be opened. [42] reports c elongation from excess oxygen, not Sr deficiency [C-006]. [48] is a study of stoichiometric-looking MBE films and reports c = 3.48 A, attributed to compressive strain [C-005]: the value the paper's most "Sr-deficient" film shows. So a c of 3.48 A does not by itself imply Sr vacancies.

**Reply for the authors.** O2 pressure was fixed, and [C-006] obtained the infinite-layer phase in pure O2; its elongated-c phase needed ozone. That makes a large oxygen effect less likely but does not measure oxygen, and [C-005] still shows 3.48 A without reported Sr deficiency.

**Alternatives.** Oxygen uptake during growth and cooling [C-006]; thickness-dependent structure [C-007]; strain relaxation across 3.4-46.7 nm. None excluded (P-27).

**Strongest reading.** Sr vacancies are one possible cause of the larger c.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a thickness list; C-005; C-006
- **Would settle it:** Measured Sr/Cu at matched thickness and controlled oxygen (ozone or vacuum anneal test).
- **Summary:** Strain, oxygen and thickness can also change c, and their effects are not separated from Sr content.

### C-05: Focus rises; image mode is not monotonic and its end value

**Claim (verbatim).** "It generally increases with spot area in the focus mode and decreases in the image mode" (Sec. 2.3; Fig. 3d)

**Internal evidence.** Read: focus 9.8, 10.7, 11.2, 15.6; image 15.8, 7.9, 9.1, 0.6. No uncertainties. Integrating a very weak broad (001) and (002) of a 3.4 nm film under substrate tails is fragile.

**Strongest reading.** As the claim says, "generally", with the image-mode trend resting on the end points.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.3; Fig. 3d
- **Would settle it:** Repeated films with stated integration uncertainty.
- **Summary:** Focus rises; image mode is not monotonic and its end value comes from a 3.4 nm film.

### C-06: The calculated curve's shape is right, but its absolute

**Claim (verbatim).** "The decreasing ratio in the image mode is thus consistent with increasing Sr deficiency" (Sec. 2.3; Figs. 3d, 3e)

**Internal evidence.** I recomputed |F(002)/F(001)|^2 with Cromer-Mann form factors, c = 3.43 A (derivation in `05_methods.md`). At full Sr occupancy: 15.7 without anomalous dispersion (paper's curve: about 14.5), 24.8 with it, about 50 with a single-crystal instead of powder Lorentz-polarization factor. Lowering O occupancy to 0.9 gives 44. Sr dependence is steep in all cases, as claimed. But measured values of 15.6-15.8 lie above the paper's own curve maximum, and the choice of convention moves the inferred Sr content by 0.1 or more.

**Alternatives.** O content, disorder, Debye-Waller factor, thickness and footprint corrections.

**Strongest reading.** A lower ratio is qualitatively compatible with fewer Sr; it is not a calibrated composition. For the 3.4 nm film the ratio 0.6 would imply about half the Sr sites empty on the paper's curve, which nothing else in the paper supports.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3d, 3e
- **Would settle it:** Calibrate I002/I001 on films of RBS-measured composition and equal thickness.
- **Summary:** The calculated curve's shape is right, but its absolute scale is not fixed well enough to read Sr content, and measured points exceed its maximum.

### C-07: The XRD indicators move with the emission ratio at the

**Claim (verbatim).** "The crystal structure and electronic structure of the deposited films follow the same trends" (Abstract (crystal-structure part))

This entry judges the crystal-structure half; D-11 judges the electronic half.

**Internal evidence.** Image mode: ratio 2.25, 1.61, 1.51, 1.34; I002/I001 15.8, 7.9, 9.1, 0.6; c 3.442, 3.452, 3.451, 3.480. Broad correspondence at the ends. Focus: ratio 1.90, 1.90, 1.84, 2.25 while I002/I001 rises 9.8, 10.7, 11.2, 15.6 and c is nearly flat.

**Alternatives.** Both series may follow thickness or growth rate, which also vary with spot setting (C-04).

**Strongest reading.** XRD peak ratios and the emission ratio both peak near 3.6-5.3e-2 cm2 and are lower at the largest spot.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2e, 3b, 3d
- **Would settle it:** Error bars and repeated growths for c and I002/I001.
- **Summary:** The XRD indicators move with the emission ratio at the extremes, not point by point, and without uncertainties.

### C-08: Neither OES nor XRD here measures cation

**Claim (verbatim).** "the OES and XRD results support a correlation between laser spot geometry, plume emission, and the cation stoichiometry of the films" (Sec. 2.3)

**Internal evidence.** See B-09, C-04, C-06. The correlation between spot setting, emission and XRD is shown; the third term, film cation content, is inferred from XRD itself.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04, C-06
- **Basis:** paper: Sec. 2.3; C-006
- **Would settle it:** Direct composition measurement.
- **Summary:** Neither OES nor XRD here measures cation stoichiometry.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04, C-05, C-06
- Registry changes made in this phase: none
