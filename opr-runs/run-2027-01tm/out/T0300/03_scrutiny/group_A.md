# Phase 3: Group A, Device, bands and filling calibration

### A-01: Dual-gated rhombohedral bilayer

**Check.** Figs. 1(d) and 2(a) are maps in n and D, which needs two gates. Gate thicknesses and the n, D conversion are not stated (P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d); Fig. 2(a)
- **Summary:** The n–D maps show independent control; device details are in an unavailable supplement.

### A-02: Flat C = −1 band, gapped

**Claim (verbatim).** "The first and second valence moiré bands are separated by an interaction gap, with the first flat moiré band carrying a non-zero Chern number of C = −1." (Results, p. 5; Fig. 1(b))

**Internal evidence.** Fig. 1(b) is a single-particle band structure (top band width about 4.5 meV, second band about 8–9 meV below). It shows a band gap, not one produced by interactions. Model parameters are not given.

**Literature.** A Chern top band near this twist angle agrees with prior work [C-005] [C-007].

**Strongest reading.** A flat, isolated single-particle top band with |C| = 1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b); C-005
- **Would settle it:** State the continuum-model parameters and call the gap a single-particle gap.
- **Summary:** A single-particle band structure shows a single-particle gap, not an interaction gap; C = −1 agrees with prior calculations.

### A-03: Moiré density and twist angle

**Claim (verbatim).** "From the positions of the integer filling states at ν = ±1, we extract a moiré density 𝑛𝑛 moiré = 3.59×1012 cm-2, corresponding to an effective twist angle of 3.5°." (Results, p. 7)

**Internal evidence.** Marker positions read from the figures (10^12 cm^-2, ±0.05) for ν = −1/3 / −1: Fig. 1(c) 1.37 / 3.32; Fig. 1(d) 1.62 / 4.24; Fig. 2 1.20 / 3.72; Fig. 4(a) 1.70 / 3.76. The PL maps do not share a zero: the neutrality gap sits near n ≈ −0.07 in Fig. 1(c) and −0.7 in Fig. 4(a), and the PL edge near −0.3 in Fig. 1(d). Measured from these, −1 lies at about 3.25, 3.9, 3.7 (Fig. 2, taking zero as drawn) and 3.06, against the stated 3.59. The −1/3 to −1 ratio is then close to one third in Figs. 1(d), 2 and 4(a), but about 0.40 in Fig. 1(c). Twist angle for 3.59×10^12 cm^-2 with a = 0.352 nm: θ = (√3 n a²/2)^(1/2) = 3.56°, consistent with 3.5°.

**Alternatives.** Different gate offsets or cooldowns between data sets; the paper states none.

**Standard practice.** One calibration with an uncertainty (P-2, P-7).

**Strongest reading.** A moiré density of roughly 3.1–3.9×10^12 cm^-2 (θ about 3.3–3.7°). The filling labels in Fig. 2, which carries the ferromagnetism result, agree with 3.59.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c); Fig. 1(d); Fig. 2(a); Fig. 4(a)
- **Would settle it:** One gate calibration with offsets, applied to every figure, and an uncertainty on n_moiré.
- **Summary:** The figures imply moiré densities differing by about 25% and have unstated offsets in n; the Fig. 2 labels agree with the quoted value.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03
- Registry changes made in this phase: none
