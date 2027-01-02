# Scrutiny: group B

### B-01: Bare-film near field near 400 nm

**Claim (verbatim).** "The porous Ag morphology sustains plasmonic near-field enhancement around 400 nm wavelength for the bare porous Ag film, as demonstrated by finite element methods simulations in Figure S1." (p. 4)

**Internal evidence.** The claim cites Fig. S1, which shows bare-film maps at 512 and 633 nm only, none at 400 nm. Fig. 1d shows a map at 400 nm but no comparison wavelength. Fig. 1f (bare film, black) has about 4.5e6 at its first point, 400 nm, 2-3e6 over 405-480 nm, and its largest value, about 6.5e6, near 620 nm.

**Literature.** No outside source is offered.

**Alternatives.** The raised point at 400 nm may be the red edge of a resonance below the simulated window; the figure cannot show that.

**Standard practice.** A resonance is shown by a spectrum extending to both sides of it (P-13).

**Strongest reading.** The bare film has some field enhancement at 400 nm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1f, Fig. S1
- **Would settle it:** Bare-film simulation extended to 350 nm.
- **Summary:** No figure shows a bare-film resonance around 400 nm; Fig. 1f's maximum is near 620 nm.

### B-02: Stronger simulated near field in the cavity

**Claim (verbatim).** "Comparison of Figures 1d and 1e shows a strongly increased near-field enhancement of the NPMoDM structure with respect to the bare nanoporous Ag film" (p. 6)

**Internal evidence.** Fig. 1d and 1e compare different wavelengths (400 and 512 nm), but Fig. 1f integrates over the porous layer at matched wavelengths: at 510 nm about 18e6 (Cavity 1) against about 2e6 (bare), and at 630 nm about 7-11e6 against 2.5e6. Fig. 2 shows the same at 512 and 633 nm.

**Literature.** Enhancement of a thin metal film by a reflector spacer is an established effect; no source was needed for the verdict.

**Alternatives.** The result could depend on the model choices: a 2D SEM mask extruded in thickness, one 250 nm periodic cell, unstated optical constants and mesh. These change magnitudes more than the sign of the comparison.

**Standard practice.** Mesh convergence, materials data and a check of computed against measured reflectance are absent (P-13).

**Strongest reading.** In this model the cavities give several times more integrated |E| in the metal layer than the bare film at both laser lines. The integral is of |E|, not of the |E|^4 that SERS follows.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f, 2
- **Summary:** The matched-wavelength integrals in Fig. 1f support the comparison within the model.

### B-03: Bare film surface-localised, cavity penetrating

**Claim (verbatim).** "for the bare Ag layer the enhancement is mainly localised on the surface of the film, while the NPMoDM structure strongly enhances the penetration of the nearfield enhancement into the bulk porous film" (p. 7)

**Internal evidence.** In Fig. 2a (enlarged) the bare-film hot spots at 512 and 633 nm are vertical streaks spanning the p-Ag thickness, with some concentration at the lower interface at 633 nm, not at the free surface. The cavity maps (b, c) show much brighter streaks over the same depth.

**Literature.** No outside source.

**Alternatives.** An extruded geometry has vertical gap walls by construction, so through-thickness distribution follows partly from the model.

**Standard practice.** Field profile against depth would quantify localisation (P-13).

**Strongest reading.** The cavity raises the field amplitude throughout the film thickness.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** Depth profile of |E|^4 averaged over each cell, normalised, for all three structures.
- **Summary:** Stronger field through the film is shown; a change from surface to bulk localisation is not.

### B-04: Hybrid plasmonic-cavity modes

**Claim (verbatim).** "the calculations show that the spectral behavior of the hotspots does not coincide with the minima in reflectance, and evidence the occurrence of hybrid plasmonic and cavity modes." (p. 3, intro)

**Internal evidence.** Integrated-field peaks (520 and 660 nm; 540 and 680 nm) differ from the broad reflectance minima (506, 638 nm). No mode analysis, field phase, dispersion or anticrossing is shown to establish hybridisation.

**Literature.** Ref. [30] is cited for hybrid character; it concerns another structure and was not opened.

**Alternatives.** The difference can also arise because reflectance includes mirror interference while the integral weighs only the porous layer, or because the simulated film differs from the measured one.

**Standard practice.** Simulated reflectance beside the measured one and a thickness sweep are the usual evidence (P-13).

**Strongest reading.** Near-field peaks and reflectance minima do not coincide.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, 1f
- **Would settle it:** Simulated reflectance and a spacer-thickness sweep showing mode anticrossing.
- **Summary:** Non-coincidence is shown; hybridisation is inferred, not analysed.

### B-05: Resonance at the two laser lines

**Check.** Fig. 1f: Cavity 1 peaks at 520 nm, close to 514 nm; at 630 nm Cavity 2 (about 7e6) is off its peaks and below Cavity 1 (about 11e6); Fig. 1b puts Cavity 2's reflectance minimum at 638 nm. So the model predicts less pump enhancement for Cavity 2 than Cavity 1 at 633 nm (see C-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, 1f
- **Summary:** Consistent with the plotted simulation and reflectance.

### B-06: Red shift from thicker spacer

**Check.** In the model the two structures differ in spacer thickness, so the 20 nm shift of the peaks follows from it; 'dielectric environment' is a fair description.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f
- **Summary:** Follows from the only changed model parameter.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
