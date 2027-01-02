# Phase 3: Group A, Growth and structure

### A-01: In-vacuum transfer

**Check.** In-vacuum transfer is described concretely; that it limits surface degradation is routine and not disputed by any data in the paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II, p. 2
- **Summary:** Standard in-vacuum transfer, plainly described; no data against it.

### A-02: Terrace radii

**Check.** Fig. 2a-c shows two clearly different terrace-size distributions with the fitted Gaussians. The ±1 and ±4 nm are evidently fit errors from one 2 µm image each; the difference between recipes is far larger than this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 3, Fig. 2c
- **Summary:** The two recipes give clearly different terrace sizes; quoted errors are fit errors from single images.

### A-03: Terrace imprint

**Check.** AFM of the completed stacks shows triangular terraces, and both HAADF cross sections follow the substrate steps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 2, Fig. 2a-b
- **Summary:** AFM and cross sections both show the terraces carried into the multilayer.

### A-04: Roughness from XRR

**Claim (verbatim).** "our MMLs exhibit monolayer-level precision with interfacial roughnesses on the order of 2-3 Å in corresponding fitted slab models" (Sec. III, p. 3, Fig. 3a-f)

**Internal evidence.** On Bi2Se3 the solid (fitted) part of the XRR curves stops near 2θ = 3.8° (Q ≈ 0.27 Å⁻¹, Fig. 3a,b), short of the multilayer Bragg peak at 2θ ≈ 4.8° (Q ≈ 0.34 Å⁻¹), which the paper says is hard to fit. Only the Si reference (Fig. 3c) is fitted through it. No parameter table or uncertainty on roughness is given.

**Literature.** No outside source needed.

**Alternatives.** Other roughness/thickness combinations may describe the low-angle data equally well; no posterior for the structural parameters is shown.

**Standard practice.** The superlattice peak is the most direct constraint on period and interface width (P-9). Parameter uncertainties are needed for a quantitative roughness.

**Strongest reading.** Slab models with 2-3 Å roughness reproduce the low-angle XRR on Bi2Se3; the Si reference is fitted over the whole range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 3a-b
- **Would settle it:** Fit the Bragg-peak region (with a terrace-height distribution if needed) and tabulate roughnesses with uncertainties.
- **Summary:** On Bi2Se3 the fits exclude the multilayer Bragg peak and no roughness uncertainties are given.

### A-05: Coherence-length explanation

**Claim (verbatim).** "This characteristic lengthscale is sufficiently similar to the Bi2 Se3 terracing for the effect of widening the average terrace width to be apparent on the reflectivity." (Sec. III, p. 3)

**Internal evidence.** The wide-terrace curves show a stronger feature near 4.8° than the narrow-terrace ones (Fig. 3a,b). The explanation uses Lc ≈ λ²/Δλ ≈ 300 nm; Δλ is not stated. λ²/Δλ is a longitudinal coherence length, while averaging over lateral terraces depends on the lateral coherence projected on the sample, set by the collimation, which is not given.

**Literature.** No outside source cited.

**Alternatives.** The narrow-terrace film was grown at a different temperature and may be rougher or have a different height distribution, which would damp the superlattice peak by itself. Nothing in the paper separates the two.

**Standard practice.** A height-distribution or roughness fit to both curves would test it. (P-9)

**Strongest reading.** The superlattice feature is clearer on the wide-terrace film.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 3
- **Would settle it:** Fit both curves with roughness from the measured AFM height distributions, and state the instrument's lateral coherence.
- **Summary:** The coherence-length argument uses the wrong kind of coherence without its inputs, and roughness differences are not excluded.

### A-06: TI damage

**Claim (verbatim).** "Notably, these are seen before and after MML deposition, indicating little to no damage to the TI throughout the sputtering process." (Sec. III, p. 3, Fig. 3g)

**Internal evidence.** Laue fringes around the Bi2Se3 reflections persist after deposition (Fig. 3g), though those around (006) are fewer and weaker than on the bare film.

**Literature.** No outside source cited.

**Alternatives.** A disordered or intermixed skin of about one quintuple layer would leave most of the film coherent and the fringes present; XRD does not exclude it. The HAADF images (Fig. 4d,g) show ordered Bi2Se3 below the interface but no chemical map.

**Standard practice.** Interface damage is normally checked by chemical mapping (EDS/EELS) or a surface-state measurement.

**Strongest reading.** The bulk of the Bi2Se3 film keeps its crystalline order and thickness after deposition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g
- **Would settle it:** EDS or EELS profile across the Bi2Se3/buffer interface.
- **Summary:** Bulk crystallinity survives; XRD fringes cannot exclude damage or intermixing in the top layer.

### A-07: The 39.88° peak is not Pt(111)

**Claim (verbatim).** "grown upon a Ta (2.0 nm) buffer display a diffraction peak seen at 39.88◦ , characteristic of Pt (111) ordering" (Sec. III, p. 3-4, Fig. 3g-h)

**Internal evidence.** Fig. 3h gives a FWHM of about 0.09 ± 0.02° at 2θ = 39.88°. Scherrer: τ = 0.9λ/(β cos θ) = 0.9 × 0.15406 nm / (0.00157 rad × 0.940) ≈ 90 nm. The six repeats are 11.4 nm thick and the whole metal stack with buffer and Pt cap is under 20 nm, and each Pt layer is 0.8 nm. A diffraction peak from this Pt cannot be that narrow; even 16 nm of coherent Pt would give about 0.5°. The peak is as sharp as the substrate reflection.

**Literature.** The Ta trace also has a weaker spike near 40.2° and one near 37.5° (Fig. 3g, read at 1200 dpi). For d(0006) of Al2O3 fixed by its Cu Kα reflection at 41.69°, the tabulated W Lα1 (1.4764 Å), W Lα2 (1.4875 Å) and Cu Kβ1 (1.3925 Å) lines [C-001] diffract at 39.88°, 40.19° and 37.52°. All three agree with the observed positions within the reading uncertainty.

**Alternatives.** Substrate reflections of tungsten L radiation (tube-filament deposit on the anode) and residual Cu Kβ explain position, width and companions. The authors' best reply is that the Mo-buffer scan, on a similar substrate with a similarly strong (0006) reflection, shows none of these spikes, which a source-line ghost would be expected to show too. The scans do differ in alignment (the forbidden Al2O3(0003) reflection, which depends on azimuth, is much stronger in the Mo trace), but the paper gives no scan conditions, so the origin is a probable identification rather than a proven one. The width argument does not depend on it: whatever produces the spike, it is not size-limited diffraction from 0.8 nm Pt layers.

**Standard practice.** Spurious source lines near strong substrate peaks are excluded with a monochromator, a repeat scan, or an offset-ω scan (P-6).

**Strongest reading.** A sharp feature appears at 39.88° in the Ta-buffer scan. It does not show Pt(111) ordering in the multilayer.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3g-h; stack thickness, Sec. II; C-001
- **Would settle it:** Repeat the scan with a Ge monochromator, or tilt the substrate off Bragg by about 1°: a substrate ghost disappears, film Pt(111) stays.
- **Summary:** The peak is far too narrow for a sub-20 nm stack and sits where tungsten L radiation diffracts from the sapphire substrate.

### A-08: Sharper interfaces on Ta

**Check.** Fig. 3e does show three levels per period where 3d and 3f show two. The fits stop below the Bragg peak and no uncertainty bands on structural parameters are given, so a difference in fitted roughness is not shown to be a difference in the films.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-f
- **Would settle it:** Posterior uncertainties on roughness for both buffers, with the Bragg peak fitted.
- **Summary:** A difference between model profiles with unstated uncertainty does not establish sharper interfaces.

### A-09: No Se vacancies

**Check.** HAADF intensity is a projection through the whole lamella and depends mainly on the heavy Bi columns; isolated Se vacancies are not visible in an image like Fig. 4d, and no quantitative column analysis is given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Would settle it:** Electrical or spectroscopic measure of vacancy doping (Hall carrier density, ARPES or STM).
- **Summary:** A single HAADF image cannot exclude Se vacancies.

### A-10: Breakdown at terrace edges without buffer

**Claim (verbatim).** "At the terrace edge, the multilayer without any buffer is seen to break down due to increased layer-to-layer intermixing which worsens closer to the Bi2 Se3 interface" (Sec. III, p. 4, Fig. 4c,g; Conclusions)

**Internal evidence.** Fig. 4c shows layer contrast washed out over a region about 10 nm wide, and the edge profile in 4g has reduced modulation at depth. One lamella and one edge are shown per condition.

**Literature.** No outside source cited.

**Alternatives.** A step edge that is not parallel to the electron beam (the terraces are triangular) projects two height levels, one quintuple layer apart (about half the multilayer period), into one image. That alone washes out the layer contrast. The paper does not exclude it. The edge in the buffered sample (Fig. 4a) looks more gradual, so the two edges may not be alike.

**Standard practice.** Chemical mapping, or several edges viewed along a zone axis parallel to the step (P-10).

**Strongest reading.** In the imaged lamella, layer contrast is lost at one edge without a buffer, while the imaged buffered edge keeps it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a-c, f-g
- **Would settle it:** EDS/EELS maps of several step edges with the step parallel to the beam, with and without buffer.
- **Summary:** One edge per condition; projection through an inclined step could mimic intermixing.

### A-11: Buffered edge stays layered

**Claim (verbatim).** "When the Ta buffer is inserted however, this effect is not seen and the line profile is unchanged at the terrace edge with all layers remaining resolvable" (Sec. III, p. 4, Fig. 4a,f; Conclusions)

**Internal evidence.** The edge and flat-region profiles in Fig. 4f overlap closely, with all periods visible. This is shown for one Ta(1.5 nm) lamella.

**Literature.** None needed.

**Alternatives.** The imaged edge may be shallower than the unbuffered one, which bears on the comparison (A-10) but not on what is seen here.

**Standard practice.** More edges would show how typical this is; optional for the statement as an observation. (P-10)

**Strongest reading.** In the imaged buffered lamella the layers stay resolved across the terrace edge.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 4, Fig. 4a,f; Conclusions
- **Summary:** The buffered lamella shows layers resolved across the imaged edge.

### A-12: Thickness drift

**Check.** The non-buffered profile is Fig. 4g, not 4f. No rate monitor or repeat growth is reported that would tie a thickness gradient to target heating.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 caption
- **Would settle it:** Deposition-rate log or calibration films at the start and end of a run.
- **Summary:** The heating explanation is asserted without test, and the panel cited is the wrong one.

### A-13: Structural methods

**Check.** Co-fitted XRR/PNR (S Fig. 4) and HAADF-STEM (Fig. 4) are both shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract
- **Summary:** Both techniques are shown.

## Group A summary

- Verdicts: 5 Supported, 3 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-07
- Registry changes made in this phase: none
