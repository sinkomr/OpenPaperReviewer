# Group A: Samples, structure and baseline transport

Passages and figures were re-read before this group was judged. Checklist items (P-n) are in `01_checklist_and_references.md`. Claim ids look like C-01; citation ids (C-001 and so on) have three digits.

### A-01: High-quality films

**Claim (verbatim).** "we fabricated high-quality YBCO thin films via pulsed laser deposition" (Abstract; Summary)

**Internal evidence.** Fig. 1e shows strong (00l) peaks, but also (100)/(200) a-axis peaks and a Y2O3 peak. Fig. 1g gives Tc onset 86.57 K and zero 81.34 K for the 300 nm film (width 5.2 K) and onset 82.10 K and zero 67.75 K for the 15 nm film (width 14.4 K). Fig. 1d shows a small atomic-resolution patch. Both films are below the 92 K the paper itself quotes for optimal doping (p. 2).

**Literature.** No source is cited for what counts as high quality. Established practice for YBCO films (not opened in this run, so recorded as recollection only) expects transitions a few kelvin below 92 K and a narrow width.

**Alternatives.** The label may mean no more than epitaxial c-axis texture. Oxygen deficiency, a-axis grains, Y2O3 inclusions and thickness-dependent strain each broaden and lower the transition.

**Standard practice.** Careful film papers give a rocking curve, in-plane epitaxy (phi scan), resistivity ratio and a transition width. Only a symmetric 2theta scan, TEM and R(T) are shown (P-35, P-31).

**Strongest reading.** Well-oriented c-axis films with a minority of a-axis grains and a secondary phase, with a sharp transition for 300 nm and a broad one for 15 nm.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e; paper: Fig. 1g
- **Would settle it:** Rocking-curve widths, a phi scan and the film oxygen content.

### A-02: c-axis epitaxial growth

**Check.** A symmetric 2theta scan establishes predominant c-axis orientation (Fig. 1e) but not epitaxy, which needs a phi scan or reciprocal-space map (T-XRD item 8, P-35). The narrower statement 'predominantly c-axis oriented' is established. Would settle it: a phi scan of YBCO (103) on MgO(001).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High

### A-03: 99.95% c-axis fraction

**Check.** The derivation is in Supplementary Note 1, which was not supplied. In Fig. 1e the a-axis (100) and (200) peaks are visibly weaker than the c-axis peaks by 2-3 orders of magnitude, so a very high fraction is plausible, but peak intensities of a- and c-axis grains are not directly proportional to volume fraction, and no uncertainty is given. Would settle it: Note 1 and the intensity-to-volume conversion used.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium

### A-04: c-axis lattice parameters

**Check.** Fig. S4 was not supplied. A difference of 0.017 A (0.15 percent) needs a calibrated angular scale and a stated uncertainty (T-XRD item 4, P-36); neither is given in the text. Would settle it: Fig. S4 with the calibration standard and the fitted peak positions.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium

### A-05: Strain from c-axis shift

**Claim (verbatim).** "length of the 15 nm film, compared with the 300 nm film, indicates a stronger in-plane tensile strain in the thinner film." (p. 3)

**Internal evidence.** Only the out-of-plane parameter is quoted (A-04). Strain needs the in-plane parameters (P-33). The paper gives no oxygen content (P-32).

**Literature.** No source cited for the inference. Tensile strain on MgO is expected from the lattice mismatch, which is recollection and not checked here.

**Alternatives.** In YBCO the c-axis length also changes with oxygen content, so a 0.15 percent shrinkage could come from different oxygen loading of the two films, as well as from strain or relaxation.

**Standard practice.** Strain claims need both lattice parameters or a reciprocal-space map (T-THIN-FILM-GROWTH item 5). Neither is shown.

**Strongest reading.** The c-axis of the 15 nm film is slightly shorter, which is compatible with tensile strain, oxygen difference or both.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, c-axis values only
- **Would settle it:** Asymmetric reciprocal-space maps giving a and b, and oxygen content by an independent method.

### A-06: Optimally doped

**Claim (verbatim).** "The YBCO films are optimally doped, as evidenced by the linear temperature dependence of resistance in the range of 130−300 K." (p. 4, Fig. 1f)

**Internal evidence.** Linearity from 130 K to 300 K is shown (Fig. 1f), but the same paragraph reports a pseudogap temperature T* = 130 K (a feature that I recall as usually associated with doping below optimum; not checked in this run) and Tc onset 86.57 K and 82.10 K, with Tc zero 81.34 K and 67.75 K, against the 92 K the paper gives for optimal doping (p. 2). No oxygen content is measured (P-32). The paper's own mechanism for Dome I (oxygen optimisation raising Tc, p. 10) requires the films to be below the optimum, which conflicts with the label.

**Literature.** Refs 15 and 16 (records match) are cited for the T* definition, not for the doping assignment. Their abstracts were not needed here. Established practice (recollection) assigns doping from oxygen content or from Tc against a known dome, not from linearity alone.

**Alternatives.** A film with oxygen deficiency, disorder or strain can be linear and lower Tc. Thin-film Tc reduction relative to bulk is common.

**Standard practice.** A doping claim needs oxygen content or a Tc/c-axis calibration against bulk data (T-THIN-FILM-GROWTH item 4, P-32). Not done.

**Strongest reading.** The films show linear-in-T resistance above T*, as expected for near-optimal doping; their doping level is not established.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g, Tc zero 67.75 K (15 nm); paper: p. 3, c = 11.714 A; paper: p. 4, T* = 130 K
- **Would settle it:** An independent oxygen-content measurement, or a c-axis and Tc comparison against a calibrated bulk series.

### A-07: Pseudogap temperature

**Check.** Fig. 1f marks T* where the curve leaves the fitted line; the criterion is the standard one named in refs 15 and 16 (records matched). No uncertainty is given, which is normal for this criterion.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-08: Baseline Tc values

**Claim (verbatim).** "the superconducting transition temperatures are extracted as Tconset=86.57 K, Tczero=81.34 K for the 300 nm YBCO/MgO film and Tconset=82.10 K, Tczero=67.75 K for the 15 nm YBCO/MgO film." (p. 4, Fig. 1g)

**Internal evidence.** Fig. 1g agrees with the text. The dark values in later figures differ for films the text calls the same: 300 nm Tc onset about 87.1 K (Fig. 2d), about 86.1 K (Fig. 2g), 86.57 K (Fig. 1g); Tc zero about 85.3 K (Fig. 2d) and about 84.2 K (Fig. 2g) against 81.34 K (Fig. 1g). 15 nm: onset 82.10 K (Fig. 1g) against 81.7 K (text, Fig. 3c); zero 67.75 K against about 72.8 K (Fig. 3c). Rn(90 K) also differs: about 0.61 ohm (Fig. 2c) against about 1.42 ohm (Fig. 2f) for the 300 nm film. These may be different cooldowns or pieces; the paper does not say.

**Literature.** No literature needed.

**Alternatives.** Different cooldowns, contact sets, thermal-history or oxygen changes, or different pieces of film; each would give a baseline spread of the observed size.

**Standard practice.** Baseline repeatability is the noise scale against which the 1 K Dome I effect and the 0.3 K wavelength effects must be judged (P-19, P-40). None is stated.

**Strongest reading.** Fig. 1g gives the stated values; the dark Tc of the films used in Figs. 2 and 3 is not fixed by the paper to better than about 1 K (onset) and 5 K (zero).

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g; paper: Fig. 2d; paper: Fig. 2g; paper: Fig. 3c
- **Would settle it:** Dark R(T) repeated across cooldowns and on a second piece, with the spread stated.

### A-09: STEM shows crystalline quality

**Check.** Fig. 1d is a roughly 5 nm wide atomic-resolution patch. It shows local crystalline order, not film-wide quality. The caption calls it HAADF, the text ADF (cosmetic). Fig. 1b and 1c show the thickness. Would settle it: lower-magnification images and diffraction across the film.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High

## Group A summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
