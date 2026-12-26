# Scrutiny, group A: Measurement and raw observations

### A-01: Spectral coverage

**Claim (verbatim).** "covering photon energies from 15 meV to 3.2 eV" (Abstract; SI B)

**Internal evidence.** Fig. 1(a) plots R(ω) from near zero to 26,000 cm⁻¹ (3.22 eV). 15 meV is 121 cm⁻¹, a wavelength of 10⁴ µm·cm⁻¹/121 = 83 µm, larger than the 40–50 µm crystals. Aperture and spot size are not stated; the low-frequency trace is very noisy.

**Literature.** None needed.

**Alternatives.** Diffraction and light missing the sample or reaching the mount would distort R below a few hundred cm⁻¹; nothing shown excludes this.

**Standard practice.** Aperture, spot size and a 100 % line per range are normally given (P-11, P-7).

**Strongest reading.** Spectra were recorded over the stated range; accuracy at the lowest frequencies is not demonstrated. Affects the Drude parameters (Γ_D = 93 cm⁻¹ at 296 K lies below the lowest measured 121 cm⁻¹).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI A, B; Figs. 1(a), 5
- **Would settle it:** Aperture sizes and a reflectance repeatability curve below 500 cm⁻¹.
- **Summary:** Coverage is shown, but the far-infrared end is doubtful on 40-50 µm crystals.

### A-02: Reference calibration

**Claim (verbatim).** "The reflectivity spectra were calibrated thanks to gold (infrared) and aluminum (near-infrared and visible) references measured at each temperature." (Experimental data, p.1–2)

**Internal evidence.** SI B defines R = I_samp/I_ref with an aluminum-foil reference for NIR–VIS. No tabulated aluminum reflectance is said to be applied, and a foil surface scatters.

**Literature.** Aluminum has a well-known interband absorption at about 0.8 µm (≈1.5 eV, ≈12,000 cm⁻¹) [C-009], in the range of the shoulder and of oscillator L5. An uncorrected ratio overestimates R there by 1/R_Al.

**Alternatives.** The correction may have been applied and not written down.

**Standard practice.** In-situ metal evaporation or a tabulated-reflectance correction (P-9); the earlier ab-plane study used in-situ evaporation [C-008].

**Strongest reading.** Temperature ratios at fixed geometry are calibrated; absolute R in NIR–VIS carries an unquantified multiplicative uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI B; C-009
- **Would settle it:** State whether R_Al(ω) was multiplied in; show the corrected spectra.
- **Summary:** Raw ratio to aluminum foil; no correction for aluminum's 1.5 eV absorption is described.

### A-03: Reproducibility and no degradation

**Claim (verbatim).** "The measurements were reproduced over several heating and cooling cycles, confirming the reproducibility of the observed spectral evolution and the absence of sample degradation." (Experimental data, p.2)

**Internal evidence.** Asserted only. No figure compares heating with cooling, first with later cycles, or 296 K before and after. Numbers of crystals and cycles are not given.

**Literature.** No source is cited for stability in N2 to 723 K. Oxygen content in this compound is variable (the authors' own O2 anneal at 500 °C addresses vacancies; refs [12]–[14] concern La3Ni2O7−δ). Oxygen loss in flowing N2 at these temperatures is this review's hypothesis, not verified against a source.

**Alternatives.** Irreversible or slowly reversible oxygen loss above ~500–600 K would produce monotonic spectral changes like those seen up to 723 K. Nothing shown excludes it.

**Standard practice.** Overlay of pre- and post-cycle spectra, or Raman/TGA after heating (P-5, P-8).

**Strongest reading.** The authors report reproducibility; the reader cannot check it. The Raman recovery is not shown either.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.2; no cycling data in Figs. 1-4 or S1-S6
- **Would settle it:** Overlay 296 K spectra before and after a 723 K cycle, and heating vs cooling at ~530 K.
- **Summary:** No cycling data are shown for crystals heated to 723 K in N2.

### A-04: Metallic low-frequency limit

**Check.** Fig. 1(a) shows the rise, noisy and with phonons; consistent with the metallic R reported by an independent study [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(a), Fig. S4(a)
- **Summary:** R rises towards ~0.9-1 at low frequency in all spectra.

### A-05: Low-temperature depletion fills on heating

**Claim (verbatim).** "This feature progressively weakens upon heating and is strongly suppressed around the structural transition at Tst ≃ 544 K" (Experimental data, p.2)

**Internal evidence.** Fig. 1(a): R at ~1900 cm⁻¹ rises from 0.15 (296 K) to a shoulder by 548 K and ≈0.50 at 723 K. The change is large compared with any plausible calibration factor.

**Literature.** The absolute depth is a separate question (A-06).

**Alternatives.** Sample change on heating (A-03).

**Standard practice.** Complies for the relative trend (P-4).

**Strongest reading.** As written, for these spectra.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(a)
- **Summary:** The reflectivity minimum near 1900 cm-1 fills smoothly and is gone by ~548 K.

### A-06: Structures in the room-temperature conductivity

**Claim (verbatim).** "At low temperatures (blue curves), several distinct structures are resolved in the mid-infrared region, including features around 1000 and 4000 cm−1." (Experimental data, p.2)

**Internal evidence.** Fig. 1(b): σ1 ≈ 0.00 kS/cm near 2300 cm⁻¹, peak 0.51 kS/cm at 4000 cm⁻¹.

**Literature.** Liu et al. [C-008] (ab plane, floating-zone crystals, in-situ gold/silver reference): at 300 K σ1 ≈ 0.25 kS/cm at 1000–1600 cm⁻¹ (Fig. 1(c); this paper ≈0.1 at 1600); at 150 K σ1 ≈ 0.25–0.3 kS/cm at 2500 cm⁻¹ and only a weak shoulder (≈0.35) near 4000 cm⁻¹ (Fig. 2(a); no 300 K curve shown there). Transport resistivity at 300 K ≈2 mΩ·cm (≈0.5 kS/cm), against σ(0) = 3450²/(60·93) ≈ 2.1 kS/cm from the present Drude fit. The paper does not cite this study.

**Alternatives.** Different oxygen content or intergrowths; diffraction or reference errors on small crystals (A-01, A-02); a surface layer. Nothing in the paper discriminates.

**Standard practice.** Comparison with prior optics of the same compound (P-12).

**Strongest reading.** These crystals, as measured, show a deep minimum and a 4000 cm⁻¹ peak; that this is the intrinsic ab-plane response of La3Ni2O7 is not established. The authors could answer that samples differ; no data here decide.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b); C-008
- **Would settle it:** Repeat on a second crystal with larger area or in-situ evaporated reference, and report transport on the same batch.
- **Summary:** Features are in these data, but an independent ab-plane study shows no near-zero minimum and no strong 4000 cm-1 peak.

### A-07: Crossing near 8000 cm-1

**Check.** Fig. 1(a) shows the crossing at about 7000–8000 cm⁻¹ and monotonic decrease above it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(a)
- **Summary:** Visible in the raw reflectivity.

### A-08: Red-region variation and colour change

**Check.** Read as referring to the range above 8000 cm⁻¹ (over the whole spectrum the largest change, ≈0.35, is near 1900 cm⁻¹). [C-001] reports a pink-to-blue change and a red-side reflectivity decrease on heating. 800 nm is the edge of the visible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(a); C-001
- **Summary:** Within the range above the crossing, the change peaks in the red/NIR and agrees with the reported colour change.

### A-09: Raman redshift

**Check.** Fig. 1(c) shows modes 2 and 3 softening; anharmonic softening is the usual cause and is consistent with the wording.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c)
- **Summary:** Dotted guides show the redshift of the modes.

### A-10: Tilt modes vanish at Tst

**Claim (verbatim).** "modes (2) and (3), associated with tilts of the NiO6 octahedra [8], exhibit a similar asymmetry before disappearing completely between 543 and 545 K" (p.2)

**Internal evidence.** Modes 2 and 3 fade and are barely above noise already at 533–540 K; a 2 K window is finer than the data resolve without fits.

**Literature.** [C-004] (read as arXiv:2511.15265v3) assigns an octahedral rotational mode to a separate 200–300 cm⁻¹ peak and gives 390–520 cm⁻¹ to possible stretching; it lists ambient peaks at 352, 538, 569 cm⁻¹ without calling them tilt-shearing modes. The same group's earlier study [C-001] does support loss of the 360 and 565 cm⁻¹ modes at 544 K as a marker of the Amam phase.

**Alternatives.** Gradual broadening into the background.

**Standard practice.** Fitted intensity versus T (P-15).

**Strongest reading.** The 360 and 565 cm⁻¹ modes become undetectable near 540 K, consistent with the transition reported in [C-001].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c); C-004; C-001
- **Would settle it:** Fitted integrated intensity with error bars versus T; cite a source that assigns the modes.
- **Summary:** Disappearance near 540 K is seen; the cited source does not assign these two modes to tilts.

### A-11: Fano asymmetry

**Claim (verbatim).** "The increasing Fano-like asymmetry reflects an enhanced interplay between the phonon excitations and the electronic continuum [16, 17]." (p.2)

**Internal evidence.** No fit or asymmetry parameter is given; on a sloping background the asymmetry is not evident by eye.

**Literature.** [C-001] fits Fano line shapes and reports 1/|q| rising towards 544 K.

**Alternatives.** Overlap with a changing background or neighbouring weak modes.

**Standard practice.** Fano fits with q(T) (P-15).

**Strongest reading.** Consistent with the earlier report; not shown by these data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c); C-001
- **Would settle it:** Fano fits of these spectra.
- **Summary:** No line-shape fits are shown; the effect rests on the group's earlier fits.

## Group A summary

- Verdicts: 5 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
