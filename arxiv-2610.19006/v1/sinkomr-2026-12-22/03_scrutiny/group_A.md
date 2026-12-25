# Group A: Method and capability

### A-01: Prior work inferred strain from topography
**Check.** The introduction cites far-field studies; the opened source ref. 15 does combine far-field PL with AFM-derived strain [C-003]. Ref. 20 (tip-enhanced, per its title) suggests near-field emission studies exist, but the sentence concerns direct correlation of strain with the excitonic response in general and is a fair description for absorption-type probes.
- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the opened strain-imaging source; other cited studies not opened.

### A-02: Sub-meV sensitivity shown before
**Check.** Ref. 22 reports "energy resolution below 1 meV" [C-007], on hBN-encapsulated monolayer MoSe₂ at 11 K with a 4 meV linewidth. The sentence names no material, so it holds as written; that the same precision is reached on the broader, noisier spectra here (Fig. S5C) is not shown and is taken up under B-04.
- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ref. 22 reports below-1 meV resolution, on MoSe₂.

### A-03: About 40 nm resolution

**Claim (verbatim).** "This field confinement enables sub-diffraction optical resolution (~40 nm), roughly ten times tighter than the diffraction limit" (p. 2)

**Internal evidence.** No edge profile or other resolution measurement on these samples. Fig. S1 shows near-field decay with height, not lateral resolution. The mapped pixels in Fig. 3 are visibly about 0.1 µm, larger than 40 nm; line-scan pixel size is not stated.

**Literature.** Ref. 22 measured 45 nm with the same group of instrument type on a flake edge [C-007].

**Alternatives.** Not applicable.

**Standard practice.** A measured edge response and the pixel size (P-25).

**Strongest reading.** s-SNOM of this kind can reach about 40–50 nm; these maps sample more coarsely.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. S1; C-007
- **Would settle it:** an edge profile from these scans and the pixel sizes.
- **Summary:** Instrument capability is plausible; the resolution of these data is pixel-limited and not measured.

### A-04: Strain-induced shifts resolved below the diffraction limit

**Claim (verbatim).** "At 9 K, we spatially resolve exciton strain-induced resonance shifts with sub-diffraction limit resolution by simultaneously measuring near-field optical response and topography." (abstract)

**Internal evidence.** Fig. 3D shows a rim band of raised centre energy a few tenths of a micrometre wide around one indent, and Fig. 2C shows smooth variation between indents, both with co-recorded topography. That the shifts are strain-induced is not measured; it is inferred.

**Literature.** Ref. 22 shows cryogenic visible s-SNOM mapping of exciton energy at this kind of resolution [C-007].

**Alternatives.** Dielectric environment, doping, disorder, loss of contact and topography coupling can also move a fitted resonance. Fig. S3 addresses bare PMMA only (A-05).

**Standard practice.** Fit uncertainties, spectra and fits at the key positions, a measured resolution (P-3, P-10, P-25).

**Strongest reading.** Near-field spectroscopy resolves variations of the fitted A-exciton energy on sub-micrometre scales around indents; their cause is an interpretation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2C, 3D, S3
- **Would settle it:** an independent local strain measure (for example low-temperature Raman or tip-enhanced Raman) at the same positions.
- **Summary:** Sub-micrometre energy variation is shown; that it is strain-induced is inferred, not measured.

### A-05: Bare-PMMA control

**Claim (verbatim).** "Repeated measurements on bare PMMA do not exhibit any resonance within the probed energy, confirming the response measured is from WSe₂, and not from unwanted background artifacts along a highly deformed substrate" (p. 3)

**Internal evidence.** Fig. S3 shows contrast around the bare indent that changes little between 1.734 and 1.759 eV, so no exciton-like dispersion. The contrast itself is large (amplitude about 0.5 to 2, phase ±1 rad) within about 1 µm of the indent, comparable to the signal on WSe₂. The caption's own statement is restricted to "beyond 1 micron from the indent center". The colour bars are labelled s₅/s₂L and φ₅−φ₂L, not a PMMA reference. No FDM fit of the control is shown.

**Literature.** None needed.

**Alternatives.** Topography-coupled background could bias a fit on WSe₂ near the rim even though it carries no resonance of its own.

**Standard practice.** Run the same fit on the control and show what energy and error it returns; compare harmonics on slopes (P-6, P-24).

**Strongest reading.** PMMA contributes no resonance, so the dispersive feature belongs to WSe₂. That the topographic background does not perturb fitted energies near the rim is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3
- **Would settle it:** the same fitting pipeline applied to the bare-indent spectra, plus a harmonic-by-harmonic comparison on WSe₂ near the rim.
- **Summary:** The control excludes a PMMA resonance but shows strong topographic contrast near the indent.

### A-06: DBR has no effect

**Claim (verbatim).** "The DBR structure does not modify the near-field results in this study" (p. 7)

**Internal evidence.** Asserted. The FDM stack treats PMMA as infinite (SI 4). Sample 2, without a DBR, shows a similar rim blueshift (Fig. 3D), but no like-for-like comparison of spectra is made.

**Literature.** None cited.

**Alternatives.** Far-field interference from a reflector under 300 nm PMMA can change the self-homodyne and illumination factors with energy; substrate normalisation removes most of it.

**Standard practice.** A short calculation or a comparison of the two substrates (P-6).

**Strongest reading.** Normalisation to nearby PMMA probably removes it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §4.2, SI 4
- **Would settle it:** reference spectra with and without the DBR, or a transfer-matrix estimate.
- **Summary:** Asserted without a test.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
