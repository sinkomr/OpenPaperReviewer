# Group A scrutiny

### A-01: Carbon-based tubes form on heating

**Claim (verbatim).** "Amorphous carbon-based nanotubes are obtained after in situ thermal annealing of PVP-capped silver nanowires as shown in Figure 1." (Sec. 3.1, p. 3; Fig. 1)

**Internal evidence.** Fig. 1 shows solid wires before and hollow, thin-walled tubes after heating. No diffraction, EELS, EDS or Raman result is shown, so 'amorphous' and 'carbon' are not measured. Movies S1 and S2 were not available.

**Literature.** No reference is cited for the composition. PVP carbonising on a silver template is plausible; not checked against a source.

**Alternatives.** The shells could be partly graphitic, keep silver, or keep oxygen and nitrogen from PVP. Nothing shown separates these.

**Standard practice.** A new nanostructure used as a model system is normally characterised (P-6).

**Strongest reading.** Hollow tubes remain after in situ heating of PVP-capped Ag nanowires.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1, Sec. 3.1
- **Would settle it:** Electron diffraction and EELS or EDS of the heated tubes.
- **Summary:** Hollow tubes are shown; their composition and amorphous structure are not.

### A-02: Inner diameters about 20–80 nm

**Check.** The per-figure ranges (23–43, 39–59, 45–77, 42–58, 21–65 nm) lie within 20–80 nm. No count or uncertainty is given (P-8).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figure ranges agree with the stated range.

### A-03: Walls are water-permeable and rougher than CNTs

**Claim (verbatim).** "The amorphous carbon-based nanotube’s walls can be penetrated by water and they are rougher compared to crystalline CNTs which both affects the wetting behavior." (Sec. 3.1, p. 4)

**Internal evidence.** Stated without an image, measurement or citation.

**Literature.** None cited.

**Alternatives.** Water may enter only through open ends.

**Standard practice.** Permeability would be shown by filling a closed tube, or by a cited measurement (P-6).

**Strongest reading.** Amorphous walls could plausibly be permeable and rough.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.1, p. 4
- **Would settle it:** Filling of a tube with both ends closed, or a source for permeability of comparable walls.
- **Summary:** Asserted without evidence, although the wall permeability matters for gas exchange.

### A-04: Tubes entirely filled with water

**Claim (verbatim).** "The nanotubes were entirely filled with water by drop-casting onto the tubes at the in situ chip and their aqueous environment was kept after assembling the in situ TEM holder." (Sec. 3.2, p. 4; Conclusions, p. 9)

**Internal evidence.** Bubbles with curved caps inside tubes show liquid beyond the cap (Figs. 2–4). No image of a filled tube before exposure is shown, and every plotted series starts with a bubble already present.

**Literature.** The paper's introduction itself notes that trapped gas can prevent complete filling (p. 2).

**Alternatives.** Gas trapped during drop-casting would give the same starting images.

**Standard practice.** A low-dose image of the whole tube before focusing (P-10).

**Strongest reading.** The imaged tubes contain water next to a gas pocket.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; Figs. 2–4
- **Would settle it:** Low-dose images of the whole tube before the beam is focused.
- **Summary:** Water is present; complete filling is not shown.

### A-05: Flux range 3–69 e/Å²s

**Check.** Fig. 4A falls to about 1.6 e⁻/Å²s (read at 300 dpi, ±0.5) and stays there from 29 to 35 s. The text on p. 7 gives 3 e⁻/Å²s for that step (P-8).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4A; p. 3
- **Would settle it:** Correct the range and the p. 7 value.
- **Summary:** Fig. 4A goes below the stated lower limit.

### A-06: Dose rate 1.6–4.4 × 10⁷ Gy/s

**Claim (verbatim).** "the utilized conditions for the electron beam resulted in dose rates 𝛹 between 1.6 ∙ 107 Gy/s and 4.4 ∙ 107 Gy/s" (Sec. 2.2, p. 3)

**Internal evidence.** Recomputed with the paper's equation and constants: (1 + 100/238) × 2.798 MeV cm²/g gives 6.37 × 10⁶ Gy/s per e⁻/Å²s. For 3 and 69 e⁻/Å²s this is 1.9 × 10⁷ and 4.4 × 10⁸ Gy/s; for 1.6 it is 1.0 × 10⁷. The dose rate is linear in flux, so a 23-fold flux range cannot give a 2.75-fold dose-rate range. The printed upper value is ten times too small; the lower value also differs from 1.9 × 10⁷.

**Literature.** The equation's form follows ref. 23 [C-006].

**Alternatives.** A different liquid thickness rescales both ends equally and cannot fix the ratio.

**Standard practice.** Derived values should follow from their inputs (P-8, P-3). z_L = 100 nm is assumed with no uncertainty.

**Strongest reading.** About 1–44 × 10⁷ Gy/s for the fluxes plotted, under the stated assumptions.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 equation and constants
- **Would settle it:** Restate the range, and say which value went into the radiolysis estimate of S2.
- **Summary:** The upper dose rate is low by a factor of ten.

### A-07: Data available at the DOI

**Check.** On 2026-12-26 the DOI handle service returned responseCode 100 (handle not found) and https://doi.org/10.15480/882.20396 returned HTTP 404 [C-009]. It may be registered later (P-1).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009
- **Would settle it:** Register the DOI and include movies and frame-level traces.
- **Summary:** The data DOI did not resolve on the review date.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
