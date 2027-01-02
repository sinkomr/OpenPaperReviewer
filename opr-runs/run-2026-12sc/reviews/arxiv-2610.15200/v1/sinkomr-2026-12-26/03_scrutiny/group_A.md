# Scrutiny, group A: Implantation, ranges and topography

### A-01: Moats without etching

**Claim (verbatim).** "We report direct write silicon ion implantation with a focused ion beam as a way to make moats without etching the film, by locally suppressing superconductivity in niobium (Nb)." (Abstract)

**Internal evidence.** Figs. 4 and 5 show that an implanted line has lower Tc and J_C. No moat (a flux-holding structure in a ground plane) was made or field-cooled; the conclusion says flux trapping was not measured. Every line with a depth measurement is etched: 8–87 nm (Fig. 2), 61 nm at the Exp. 2 top fluence.

**Literature.** Etched moats and flux trapping are the established context [C-005].

**Alternatives.** Pinning could come from the sputtered trench (a thickness step) as much as from disorder; no sample separates the two.

**Standard practice.** A moat demonstration images or counts trapped flux with and without the structure (P-10). The claim needs this; it is absent.

**Strongest reading.** Focused Si implantation locally lowers Tc and J_C of Nb, with a shallow trench at low fluence; it is a candidate route to implanted pinning sites.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2; paper: Sec. 3.5; paper: Conclusion
- **Would settle it:** Field-cool a ground plane with implanted, etched and no moats and image the vortices.
- **Summary:** Local suppression is shown; no moat was tested and the beam mills 8–87 nm trenches.

### A-02: What was measured

**Claim (verbatim).** "Single implanted lines were written across Nb electrodes in films of three thicknesses over two orders of magnitude in ion fluence, and the transition temperature, resistance, and critical current density of each line were measured." (Abstract)

**Internal evidence.** The fluence span (1e11–1e13 /cm) and three thicknesses match Table 1. But the 50 nm film lines have no R or J_C shown, the 250 nm electrodes were set aside, Exp. 1 electrical data cover 750 and 1000 nm only, and the 1e11 line in the 100 nm film shows no J_C.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** State how many lines gave each quantity (P-16, P-17).

**Strongest reading.** The three quantities were measured on a subset of lines in the 100 and 200 nm films.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.3; paper: Sec. 3.3
- **Would settle it:** A table of every line with Tc, R, J_C or the reason it is missing.
- **Summary:** Not every line has Tc, R and J_C: 50 nm lines are resistive at 4 K, 250 nm lines were excluded.

### A-03: SRIM range

**Check.** A static amorphous-target estimate, stated as such; the text notes channeling and target evolution. Not rerun in this review.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2
- **Summary:** A routine static SRIM result; not rerun here.

### A-04: Lateral extent l

**Claim (verbatim).** "This agrees with the measured trench width at half depth of 50 to 60 nm (Section 3.1), and we take l = 53 nm as the lateral extent of the implanted line." (Sec. 3.2)

**Internal evidence.** 53 nm is the width holding 90 % of simulated displacements; 50–60 nm is the trench full width at half depth in Exp. 1. Exp. 2 gives 45–80 nm, and Sec. 3.1 says true widths may be smaller. l enters ρ_eff and the broad-beam conversion linearly.

**Literature.** None.

**Alternatives.** The match may be coincidental: the two widths measure different things.

**Standard practice.** Cross-sectional TEM or composition mapping would give the width directly (P-20).

**Strongest reading.** l is of order 50 nm, uncertain by roughly ±50 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1; paper: Sec. 3.2
- **Would settle it:** Cross-section microscopy of one line.
- **Summary:** A damage width and a trench width are different quantities; Exp. 2 widths are 45–80 nm.

### A-05: Collapse on area fluence

**Claim (verbatim).** "When plotted against the area fluence in the beam spot [Fig. 2(b)], the two experiments fall on one curve." (Sec. 3.1, Fig. 2b)

**Internal evidence.** Read from Fig. 2 (±2 nm): at nearly equal area fluence, Exp. 1 is 24 nm (8.3e17) and Exp. 2 16 nm (9.1e17), a ratio of 1.5. At 4.5e18, Exp. 2 is 61 nm; log interpolation of Exp. 1 (25 nm at 1.7e18, 67 nm at 8.3e18) gives 25 + 42 × log(4.5/1.7)/log(8.3/1.7) = 51 nm. The curves cross. At the highest common line fluence, line-fluence plotting (a) agrees better (67 vs 61 nm) than area-fluence plotting.

**Literature.** None.

**Alternatives.** The change of axis narrows the low-fluence gap because it shifts one data set horizontally; a contamination floor (mentioned by the paper) or redeposition in single-pass milling could also separate the modes.

**Standard practice.** Uncertainties on depth and a stated criterion for collapse (P-3).

**Strongest reading.** The area-fluence axis reduces the low-fluence offset; the two sets do not coincide.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** Depth with repeat lines and error bars at matched fluences.
- **Summary:** Fig. 2b shows two curves that cross and differ by up to about 50 %.

### A-06: Depth set by area fluence

**Claim (verbatim).** "The beam sputters a trench whose depth is set by the area fluence in the beam spot." (Conclusion)

**Internal evidence.** Rests on A-05. Also, the beam diameters (6, 11 nm) are far below the 53 nm width of the simulated cascade and the 45–80 nm trench widths, which do not differ by the factor of two that the diameters do. Order-of-magnitude check: at 1e13 /cm the beam-spot fluence is 1.7e19 /cm²; if all sputtering left from that 6 nm spot, depth = 1.7e19 × 1.33 / 5.55e22 cm⁻³ ≈ 4 µm, against 87 nm measured. So the removed volume is spread laterally, and line fluence over the trench width is the natural variable.

**Literature.** None relied on.

**Alternatives.** Differences between the modes (redeposition with long single-pass dwell, contamination floor) are not excluded.

**Standard practice.** Vary beam diameter at fixed mode and fluence (P-6).

**Strongest reading.** Depth rises with fluence in both modes. No headline result uses the depth-fluence relation, and Sec. 3.6 also gives the recommendation as a line fluence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; paper: Sec. 3.2
- **Would settle it:** Same write mode with two beam diameters at equal line fluence.
- **Summary:** The Fig. 2b collapse fails; depth rises with fluence, but area fluence in a beam spot narrower than the cascade is not shown to set it.

### A-07: Sputter estimate

**Claim (verbatim).** "The measured trench at this fluence (Fig. 2), approximated as a triangle 200 nm wide and 87 nm deep, has a cross section of approximately 9 × 10³ nm², within a factor of 3 of the prediction." (Sec. 3.2)

**Internal evidence.** Prediction: 1e13 cm⁻¹ × 1.33 / 5.55e22 cm⁻³ = 2.4e-10 cm² = 2.4e4 nm² (agrees). A triangle with a 200 nm base has a half-depth width of 100 nm, not 50–60 nm. Using 87 nm × 55 nm ≈ 4.8e3 nm² gives a factor of 5. The 200 nm base is that of the deepest trenches including tip effects.

**Literature.** None.

**Alternatives.** Redeposition into the trench reduces net removal.

**Standard practice.** Integrate the measured profile.

**Strongest reading.** The measured removal is several times below the static prediction (factor 3–5).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.1; paper: Sec. 3.2
- **Would settle it:** Area integrated directly from the AFM profile.
- **Summary:** The 200 nm base conflicts with the 50–60 nm half-depth width; with that width the factor is about 5.

### A-08: Cause of the shortfall

**Claim (verbatim).** "We attribute the difference to the fall of the sputter yield as the surface becomes silicon rich." (Sec. 3.2)

**Internal evidence.** The argument assigns a steady-state net Nb removal of 0.33 atom per ion. No surface composition is measured and SRIM is static.

**Literature.** None.

**Alternatives.** Redeposition in a narrow trench, AFM tip convolution (acknowledged in Sec. 3.1), and crystalline-target effects.

**Standard practice.** Dynamic-target simulation (the paper cites TRI3DYN) or composition analysis (P-20).

**Strongest reading.** A possible contributor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2
- **Would settle it:** Dynamic-composition simulation and a composition map.
- **Summary:** No composition measurement or dynamic simulation; redeposition is not considered.

### A-09: Damage depth

**Claim (verbatim).** "the damage reaches about 190 nm below the original surface" (Sec. 3.3)

**Internal evidence.** 87 nm + 100 nm ≈ 190 nm. At 5e11 /cm the same rule gives 24 + 100 ≈ 124 nm, leaving about 76 nm of the 200 nm film, although a line transition and plateau are seen (Sec. 3.3). The paper's channeling remark covers the last 10 nm at top fluence, not this gap.

**Literature.** None.

**Alternatives.** Deeper damage by channeling or diffusion at low fluence, or a residual layer weakened by proximity.

**Standard practice.** Cross-section microscopy (P-20).

**Strongest reading.** At the top fluence damage plausibly approaches the full thickness.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3; paper: Fig. 2
- **Would settle it:** Cross-section microscopy at low and high fluence.
- **Summary:** An additive estimate for the top fluence only; the same sum at the lowest fluence gives about 124 nm.

## Group A summary

- Verdicts: 1 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05
- Registry changes made in this phase: none
