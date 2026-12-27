# Group C: Energy analysis

### C-01: Zero-field magnon splitting

**Claim (verbatim).** "This results in an energy difference given by ΔE αβ = hΔfαβ = ΔEmagnons = 2.6 x 107 eV" (p. 5, Fig. 2b)

**Internal evidence.** Fig. 2b shows the two branches about 0.9 THz apart at zero wave number. Calculation: h x 0.9 THz = 4.136e-15 eV s x 9e11 s-1 = 3.7e-3 eV. The stated value, read as 2.6 x 10^7 eV (superscript), is larger by about 7e9. A sign error in the exponent would give 2.6e-7 eV, still about 1e4 too small.

**Alternatives.** No unit reading of the printed number reproduces the figure.

**Strongest reading.** The splitting in Fig. 2b is a few meV, and a finite zero-field splitting survives correction. The comparison in the abstract (C-05) does not: the printed 10^7 eV figures resemble each other, the plotted few meV does not resemble them.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b; p. 5
- **Would settle it:** A corrected value with its derivation.
- **Summary:** The paper's own dispersion plot gives about 4 meV.

### C-02: Energy expression

**Claim (verbatim).** "The magneto-optical energy variation can be expressed as ΔEM-O = γhΔλΔH/λLaser = 1.1 x 107 eV [41-50], which yields ΔEM-O = 1.6 x 107 eV." (p. 7)

**Internal evidence.** No derivation. The expression is Zeeman-like (γhΔH) multiplied by Δλ/λLaser, where Δλ is a shift of a 7 um axis (B-03) and λLaser is 532 nm, giving 0.75 from two unrelated wavelength scales. Two different results (1.1 and 1.6 x 10^7 eV) are given for one expression.

**Literature.** References [41-50] were not opened; whether any contains this expression is unknown.

**Alternatives.** None applies: this is a formula.

**Standard practice.** A derivation or a traceable source, and a dimensional check (P-7).

**Strongest reading.** γhΔH alone is an energy scale for a spin in a field. The factor Δλ/λLaser has no shown basis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 7
- **Would settle it:** A derivation of the expression or the specific equation in a named source.
- **Summary:** No derivation, inconsistent results, and a ratio of unrelated wavelengths.

### C-03: Constants used

**Claim (verbatim).** "In this expression, γ = 2π x 2.8 MHz/kOe is the gyromagnetic factor [21-30]" (p. 7)

**Internal evidence.** Calculation for g = 2 (constants from recall, no source opened): γ/2π = g μB/h = 2 x 9.274e-24 J/T / 6.626e-34 J s = 28.0 GHz/T = 2.8 GHz/kOe (2.8 MHz/Oe). The printed 2.8 MHz/kOe is 1000 times smaller. The text also gives h = 4.3 x 10^-15 eV s; h/e from the SI definitions is 4.136 x 10^-15 eV s. With γ/2π in cycles per second the energy is h(γ/2π)H; using 2πγ'h adds a factor 2π that belongs with ħ.

**Literature.** [21-30] not opened.

**Strongest reading.** The intended constant is evidently the electron value.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 7
- **Would settle it:** Correct constants and a recomputed result.
- **Summary:** γ is low by 1000 and h is off by 4%.

### C-04: Magneto-optical energy

**Claim (verbatim).** "Quantitative analysis shows that the associated magneto-optical energy variation is on the order of 107 eV" (Abstract; p. 7)

**Internal evidence.** Using the paper's own inputs: γh ΔH Δλ/λ = (2π x 2.8e6 s-1/kOe) x (4.3e-15 eV s) x 5.2 kOe x (400/532) = 3.0e-7 eV. The abstract's 10^7 eV differs by about 14 orders of magnitude, as if the exponent's sign were lost. 1.1 x 10^7 equals 2.8e6 x 5.2 x 400/532 (no 2π, no h), a frequency in Hz. 10^7 eV is 10 MeV, far beyond any spin excitation in a solid.

**Alternatives.** A typographical minus sign would give about 10^-7 eV, which changes the next claim (C-05).

**Standard practice.** Unit check (P-7, P-9).

**Strongest reading.** The paper's inputs give 3 x 10^-7 eV; the expression itself is unsupported (C-02).

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 7
- **Would settle it:** A corrected calculation from a justified expression.
- **Summary:** The paper's own inputs give 3e-7 eV, not 1e7 eV.

### C-05: Comparison with magnon energy

**Claim (verbatim).** "comparable to the magnon energy scale in NiO" (Abstract)

**Internal evidence.** The paper's own magnon scale is a few meV at zero wave number (Fig. 2b, about 1 THz) and, from its two-magnon band near 1400 cm-1, about 87 meV per magnon (calculation: 700 cm-1 x 0.124 meV). The recomputed energy (C-04) is 3e-7 eV, 1e4 times smaller than the first and 3e5 times smaller than the second. With the correct γ and no 2π, h x 2.8 GHz/kOe x 5.2 kOe = 6.0e-5 eV, still about 60 times below 3.7 meV. The printed 10^7 eV is not comparable either.

**Alternatives.** The observed 74 cm-1 (9.2 meV) is of the magnon scale, but it is not what the sentence compares (p. 7 ties it to the energy expression), and that the field causes it is not established (E-03).

**Strongest reading.** None of the energies computed in the paper matches a NiO magnon energy.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 7; Fig. 2b; Fig. 4
- **Would settle it:** A corrected energy set against a stated magnon energy.
- **Summary:** Neither the printed nor the recomputed energy is of the magnon scale.

## Group C summary

- Verdicts: 0 Supported, 0 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
