# Phase 3: Group D, Modelling

### D-01: Cooling time input

**Check.** [C-010], preprint version: relaxation within about 2 ps and population persisting about 10 ps; 3.5 ps not found. [C-002] calculates about 300 fs surface-state cooling through bulk carriers, the mechanism the paper invokes. Te rise scales linearly with this input.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-010; C-002
- **Would settle it:** State where 3.5 ps comes from and vary it over 0.3-4 ps.
- **Summary:** The preprint of reference 58 gives picosecond-scale population dynamics but no 3.5 ps cooling time was found; reference 40 computes about 0.3 ps for surface carriers.

### D-02: Analytical CE

**Claim (verbatim).** "another peak-like increase is predicted in Δ𝑇/T0 at ν = 3ν0, corresponding to a CE~3.3×10-5 for THG emission" (Section 2.3, p. 9-10)

**Internal evidence.** Fig. 3c: background 2.7-3.1 × 10^-5 with a bump of about 0.3 × 10^-5. Fig. 3g, black curve: about 2.5 × 10^-5 at E = 0. The text gives the baseline as about 2 × 10^-5 and attributes it to nonzero nonlinear conductivity at all frequencies.

**Literature.** Not a literature matter.

**Alternatives.** A third-harmonic power must vanish with the pump (scaling as P^3 in the perturbative limit), so a finite value at zero field is an offset of the definition CE = (T3 − T0)/T0, in which T3 contains σ0 twice (σ3,tot = σ0 + |E0|² σ3).

**Standard practice.** Check the zero-field limit.

**Strongest reading.** At most the field-dependent part, a few 10^-6 in Fig. 3c. The comparison with experiment can rest on the numerical model (Section 2.3, p. 10; Fig. 3g, red curve), which vanishes at zero field, so the analytical number needs correction only.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3c, 3g
- **Would settle it:** Recompute with CE → 0 as E → 0.
- **Summary:** About 3.0 × 10^-5 of the 3.3 × 10^-5 is a background, and the same model gives 2.5 × 10^-5 at zero pump field, where no third harmonic can exist.

### D-03: Numerical CE agrees

**Check.** Fig. 3g: red curve about 1.4 × 10^-5 at 0.43 kV/cm. Pump spot (0.4 or 0.7 mm) changes the field and, for a cubic process, the CE by (0.7/0.4)^4 ≈ 9.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3f, 3g
- **Would settle it:** List all numerical inputs and their uncertainty ranges.
- **Summary:** The numerical curve agrees in order of magnitude; with an uncalibrated experimental value and uncertain inputs this does not establish improved accuracy.

### D-04: Spot size

**Check.** Text 0.4 mm; Fig. 3 caption 700 µm; SI 0.7 mm. The Fig. 3g axes (1.6 W at 0.4 kV/cm) correspond to 0.7 mm: E²A/Z0 = (4e4 V/m)² × 3.85e-7 m² / 377 Ω ≈ 1.6 W. The intensity differs by (0.7/0.4)² ≈ 3.1.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9, Fig. 3 caption, SI S4, S6
- **Would settle it:** Measure the spot and use one value.
- **Summary:** The Fig. 3 caption, its power axis and the SI use a 0.7 mm spot.

### D-05: Doping regime

**Check.** kB × 420 K = 36 meV, about 8 times below EF. The formula Ce = (2π EF/3(ħvF)²) kB² Te is the degenerate expression, so this is a wording error.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Eqs. S7, S8, Fig. S4
- **Would settle it:** Correct the stated limit.
- **Summary:** EF is 290 meV against kBTe of about 36 meV, so the stated regime is reversed; Eq. S8 itself has the degenerate (EF much larger than kBTe) form.

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 0 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
