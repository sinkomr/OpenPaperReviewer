# Phase 3: Group A, Device, model and zero-field state

### A-01: twist angle

**Claim (verbatim).** "The final twist angle of the device was determined by the Landau level degeneracies following Ref. 20." (Methods, Device fabrication, p.10)

**Internal evidence.** No Landau-level degeneracy analysis is shown. Check (calculation): a = 0.328 nm (assumed monolayer value) and θ = 2.29° give a moiré period 8.2 nm and density n_M = 1.71×10¹² cm⁻². With this n_M the Streda shift C·eB/h/n_M at 9 T is 0.51 for νLL = −4 and 0.13 for νLL = +1, which matches the dashed lines in ED Fig. 8 (ν = −3.51, −2.87), and the dashed slope in ED Fig. 8c is about −1.7×10¹² cm⁻² per unit ν. These lines show what was drawn, not an independent fit.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods, p.10
- **Would settle it:** Show the Landau fan analysis, the fitted density and its uncertainty.
- **Summary:** The determination and its uncertainty are not shown; the fan lines are consistent with the stated angle.

### A-02: spin Chern numbers

**Check.** ED Fig. 2 gives the values at 2.29° and 2.89°. Ref. 22 [C-001] states the same values and the same parameter set (9 meV, −128°, −18 meV, m* = 0.43 me), taken from Devakul et al. [C-006]. The sign of V printed here (−9 meV) differs from both.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: ED Fig. 2; C-001; C-006
- **Summary:** Matches published continuum calculations with the same parameters.

### A-03: continuum Hamiltonian

**Claim (verbatim).** "The Hamiltonian for the K valley states of WSe2 is given by" (Methods, Continuum Model, p.11)

**Internal evidence.** The matrix has +ħ²k²/2m* on both diagonal entries and the text calls m* an "effective electron mass". Devakul et al. [C-006], whose parameters are used, write −ħ²(k−κ)²/2m*, with the momentum offsets that the printed form also omits. The bands plotted in ED Fig. 2 are valence bands falling from zero, so the calculation evidently used the usual sign; this is a transcription error.

**Strongest reading.** The model is the standard one with the printed form mis-transcribed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Methods, p.11; C-006
- **Would settle it:** Correct the equation, including the layer momentum offsets and the sign of V.
- **Summary:** The printed kinetic terms carry the wrong sign for valence (hole) bands.

### A-04: ν = −1 insulator

**Check.** ED Fig. 1b: Rxx rises from about 110 kΩ at 15 K to about 7.5 MΩ at 1.4 K. "Diverges" means a steep insulating rise; no activation fit is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: ED Fig. 1
- **Summary:** ED Fig. 1 shows about 7.5 MΩ at 1.4 K, rising steeply on cooling.

### A-05: QSH at ν = −2

**Claim (verbatim).** "confirming helical edge-dominated transport for the single (𝑣 = −2)" (Results, p.4; Fig. 1d–f)

**Internal evidence.** Fig. 1 (digitised, E = 0): Rxx ≈ 10 kΩ and Rnl/Rxx ≈ 0.8–0.9 at B = 0; ratio at the 3 % floor between integer fillings. Fig. 3b: nearly B-independent.

**Literature.** Ref. 22 [C-001] established this state in 3.0° and 3.5° tWSe2 with compressibility and in-plane-field data.

**Alternatives.** Geometric (ohmic) nonlocality would not give a ratio near 1 while incommensurate fillings give a ratio at the floor.

**Standard practice.** P-16: the schematic geometry predicts h/2e² = 12.9 kΩ locally (see B-06); the measured value is about 75 % of it, so transport is not ideally quantised.

**Strongest reading.** Edge-dominated transport consistent with the known QSH state.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d-f, Fig. 3b; C-001
- **Summary:** A large, field-independent resistance and a nonlocal ratio near unity at B = 0, as in ref. 22.

### A-06: nonlocal ratio at −2 and −4

**Claim (verbatim).** "In contrast, the nonlocal ratio is on the order of unity at 𝑣 = −2 and −4" (Results, p.4; Fig. 1f)

**Internal evidence.** Digitising Fig. 1f at E = 0 against its logarithmic colour bar (3–100 %): ν = −2 gives 80–95 %, ν = −4 gives 8 % at ν = −4, at most 14 % near ν = −4.15 and about 17 % at E ≈ 0.05–0.15 V/nm. The difference is visible by eye. For ideal edges in one contact set the ratio does not depend on the number of helical pairs, so ν = −4 should resemble ν = −2.

**Strongest reading.** Order unity at ν = −2; about 0.1–0.17 at ν = −4, above the background.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f
- **Would settle it:** Line cuts of Rnl/Rxx at E = 0.
- **Summary:** Fig. 1f gives about 0.1–0.17 at ν = −4, five to ten times below ν = −2.

### A-07: double QSH at B = 0

**Claim (verbatim).** "combined local and nonlocal transport measurements reveal single and double QSH phases at filling factors 𝑣 = −2 and −4, respectively" (Introduction, p.3)

**Internal evidence.** The single-QSH half stands (A-05). At ν = −4 and B = 0, Fig. 3b and Fig. 1d give Rxx ≈ 1.5 kΩ; it reaches about 4 kΩ only above 2 T. The paper itself says the phases at −3 and −4 "emerge only for B⊥ > 2 T" (p.5), which conflicts with this sentence. Calculation: two helical pairs in the schematic geometry give h/4e² = 6.45 kΩ.

**Literature.** Ref. 22 [C-001] finds a near-quantised h/4e² state at ν = 4 at zero field in 3.0° devices; that does not transfer to this 2.29° device, where it is not seen.

**Alternatives.** A conducting bulk shunting two edge pairs at B = 0 would explain the low value; nothing shows that edges carry the current there.

**Strongest reading.** A weak resistance maximum and weak nonlocal signal at ν = −4 at B = 0.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-06
- **Basis:** paper: Fig. 3b, Fig. 3c, Fig. 1d, Fig. 1f; C-001
- **Would settle it:** Gap and quantisation data at ν = −4, B = 0.
- **Summary:** At B = 0 the ν = −4 resistance is about 1.5 kΩ, under a quarter of the two-pair value.

### A-08: trivial insulator ratio

**Claim (verbatim).** "For the correlated insulating phase at 𝑣 = −1, a sizable nonlocal resistance is observed, but the normalized ratio remains below 1%" (Results, p.4; Fig. 1f)

**Internal evidence.** At ν = −1 the map sits at the floor of the 3–100 % scale. Below 3 % is consistent; below 1 % is not shown. No line cut is given.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f
- **Would settle it:** A line cut of the ratio at ν = −1.
- **Summary:** The colour scale of Fig. 1f stops at 3 %, so a value below 1 % cannot be read.

### A-09: second nonlocal geometry

**Claim (verbatim).** "Similar nonlocal transport behavior has also been observed in a different measurement geometry" (Results, p.4; ED Fig. 3)

**Internal evidence.** ED Fig. 3 is labelled "Rnl/Rxx (%)" with a scale ending at 1. Read literally, the ratio at ν = −2 is at most 1 %, which by the paper's own 3 % background level would be negligible; if the axis is a fraction, the label is wrong.

**Strongest reading.** A nonlocal signal at ν = −2 and a much weaker one near −4 appear in a second geometry.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 3
- **Would settle it:** Correct the scale label.
- **Summary:** The map shows signals at −2 and weakly −4, but its colour bar, as labelled, tops out at 1 %.

## Group A summary

2: Cannot Evaluate, 3: Supported, 2: Partially Supported, 1: Contradicted, 1: Unsupported.
