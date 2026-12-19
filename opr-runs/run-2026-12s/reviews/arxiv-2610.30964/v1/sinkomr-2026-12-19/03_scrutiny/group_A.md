# Group A: Sample and linear characterization

### A-01: Film thickness

**Check.** SI Fig. S1 shows one 4 mm profilometer scan across a mechanically made step with a plateau-to-plateau height of 0.18 µm; the quoted ±0.01 µm combines the standard deviations of the two plateaus (SI p. 3). That is a statistical figure for one scan region and does not include the stylus's effect on a soft film, but a 0.18 µm film thickness is a routine measurement and nothing in the paper depends on the last digit (L_eff for a film this thin is just L).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** profilometer step height of 0.18 µm with a stated uncertainty; routine and unchallenged.

### A-02: XRD of the film

**Claim (verbatim).** "The thin-film XRD data presented in the inset of Figure 1b show excellent agreement with earlier reported diffraction patterns, strongly supporting the phase formation, crystallographic orientation, and structural quality of the prepared (BA)2 PbI4 thin films." (p. 6)

**Internal evidence.** The inset of Fig. 1b shows a pattern for 2θ from 5° to 30° with four sharp peaks labelled 002, 004, 006 and 008. That is a (00l) series. No reference pattern is overlaid, no peak positions or widths are given, and no instrument or geometry is stated.

**Literature.** Refs [34] (the same group's article) and [35] (Cao et al., J. Am. Chem. Soc. 2015) are cited for the earlier patterns; both records match; neither was opened.

**Alternatives.** A (00l)-only pattern in this geometry shows that the layers lie parallel to the substrate. It does not by itself show that no other phase is present, since reflections of other phases outside the 00l series would be absent or weak in an oriented film measured over this range.

**Standard practice.** An overlay with a calculated or database pattern, with peak positions, is routine for a claim of "phase formation". It was not given (P-18).

**Strongest reading.** The film is a layered phase oriented with its layers parallel to the substrate, with a periodicity that could be compared with the literature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b inset
- **Would settle it:** an XRD pattern over a wider range, with a reference overlay and peak positions listed.
- **Summary:** shows a (00l) series, i.e. orientation; agreement with earlier patterns and phase purity are not shown.

### A-03: Excitonic absorption peak

**Check.** Fig. 1b shows a sharp absorption maximum with the dashed line at 515 nm on its top (reading ±3 nm). The paper cites [14], [36] and [37] for agreement with the literature; their records match and I did not open them. The peak position is what claim B-08 later rests on (2 × 1.204 eV = 2.407 eV, 515 nm).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the absorption maximum in Fig. 1b is at 515 nm.

### A-04: "Direct bandgap" of 2.376 eV

**Claim (verbatim).** "the direct bandgap of the (BA)2 PbI4 film, obtained from the Tauc plot analysis of the absorption data, is 2.376 eV" (p. 6)

**Internal evidence.** The absorption maximum is at 515 nm, that is 2.407 eV (hc/λ = 1239.84/515, reading ±0.01 eV). The Tauc intercept, 2.376 eV (SI Fig. S2b), lies 31 meV below the 1s exciton peak. SI S3 applies the direct-gap Tauc relation (αhν)² = B(hν − Eg) to the excitonic peak itself (Fig. S2b spans 2.32–2.44 eV). A band-to-band gap must lie above the 1s exciton energy by its binding energy.

**Literature.** For n = 1 with butylammonium, Blancon et al. [C-007] calculate "a value of 467 meV for the RPP with n equals to 1", and Hansen et al. [C-008] tabulate 180–490 meV for BA2PbI4 depending on method and temperature (205 ± 7 meV for a room-temperature film by electroabsorption), conclude that electroabsorption and related measurements give "Eg ~ 2.8 eV for BA2PbI4 in the low-temperature phase", and state that the Tauc method "is also conceptually flawed because the functional forms used in Tauc fits only apply to non-excitonic cases". A 1s peak at 2.407 eV then puts the gap at about 2.6 to 2.9 eV. The 2.376 eV value is the intercept of the excitonic absorption edge.

**Alternatives.** The Tauc extrapolation of an excitonic edge returns an energy near the exciton peak, which is a known artefact of applying the continuum-edge formula to a resonance. The value does not enter any later calculation in the paper.

**Standard practice.** Excitonic films are usually characterised by the exciton peak and an independently determined binding energy.

**Strongest reading.** The film has an excitonic edge at about 2.38 eV and a 1s peak at 2.407 eV; the number 2.376 eV is not a band gap.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b; SI Fig. S2b, S3; C-007; C-008
- **Verification note (Phase 7):** the authors' reply is that SI S3 and the Fig. S2b caption call the intercept the "direct optical band gap", an operational Tauc number. That does not answer the objection: the main-text claim is a "direct bandgap" in agreement with the literature, the intercept lies below the 1s peak of the same spectrum, and the opened source [C-008] places the gap near 2.8 eV and says a Tauc fit does not apply to excitonic spectra. The verdict stays Contradicted and Minor (the value enters no later calculation).
- **Would settle it:** report the exciton peak energy and an independent binding energy (for example from the Rydberg series) in place of a Tauc gap.
- **Summary:** 2.376 eV is below the 1s exciton peak at 2.407 eV, so it cannot be the band gap.

### A-05: Film morphology

**Check.** Fig. 1c (1 µm bar) and Fig. S3 (500 nm bar) show a continuous film of touching grains with no obvious pinholes. The claim is the morphology only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** SEM images show a continuous grained film; one region of one sample.

### A-06: "Phase-pure" film

**Claim (verbatim).** "indicating the formation of a high-quality phase-pure film on the substrate" (p. 6)

**Internal evidence.** The statement is attached to a SEM image. An SEM image cannot show phase purity. The supporting evidence is the (00l) XRD series (A-02) and one PL spectrum (A-07).

**Alternatives.** Minor secondary phases or n > 1 inclusions would not necessarily show in a 5–30° oriented-film XRD pattern or in an SEM image.

**Strongest reading.** A continuous polycrystalline film of the n = 1 phase, oriented with layers parallel to the substrate. Nothing in the later argument depends on the film being phase-pure beyond what the absorption spectrum already shows.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-02
- **Basis:** paper: Fig. 1b inset, 1c; SI Fig. S2a
- **Would settle it:** a wide-range XRD with a reference overlay, and absorption showing a single excitonic feature without n ≥ 2 resonances.
- **Summary:** continuity and orientation are shown; "phase-pure" is inferred, not shown.

### A-07: Origin of the PL

**Claim (verbatim).** "the luminescence originates primarily from the direct free-exciton recombination rather than defect-mediated transitions" (SI p. 4)

**Internal evidence.** SI Fig. S2a shows one PL spectrum (excitation 400 nm) with a peak at 2.3 eV (540 nm) that the text calls sharp. No line width, spectrum at other excitation densities, temperature dependence or lifetime is given. The author-contribution statement (p. 26) says time-resolved luminescence spectroscopy was performed, but none appears. The peak is 107 meV below the absorption maximum at 2.407 eV (the SI states a 76 meV shift relative to the Tauc intercept).

**Alternatives.** A single sharp PL line is consistent with a free-exciton origin; a defect or self-trapped contribution at lower energy cannot be separated without further data.

**Strongest reading.** The PL of the film is dominated by one sharp band near 540 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: SI Fig. S2a
- **Would settle it:** PL line width, excitation-density dependence and decay.
- **Summary:** a single sharp PL peak is shown; its free-exciton origin is inferred.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03 (B-08), A-02 (A-06)
- Registry changes made in this phase: none
