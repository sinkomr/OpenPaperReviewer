# Phase 3: Group A, Framework and material parameters

### A-01: Attenuation and velocity relations

**Check.** Eqs. (1)-(2) match Eqs. (3)-(4) of Müller et al. [C-001]. At 363 MHz with v = 3900 m/s, k = 5.85e5 1/m; k K²/4 = 7.8e3 Np/m = 0.067 dB/µm, and k K²/2 / π = 4.9e-3 π/µm, both as in Fig. 1A. σ_M ≈ 2e-6 S agrees with [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard thin-film acoustoelectric relations; the plotted magnitudes recompute.

### A-02: Electromechanical coupling value

**Check.** Müller et al. [C-001] give (v0 - vsc)/v0 = K²/2 = 0.028 for this cut, i.e. K² = 0.056, close to the 0.053 used; a 6 % difference changes no conclusion. The abstract of ref. 32 [C-008] does not state the value; the book (ref. 3) was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Agrees with the coupling Müller et al. use; the two cited sources were not read for the number.

### A-03: Prior approaches need sustained fields

**Check.** Shao et al. [C-002] (applied voltage) and Zhang et al. [C-003] (continuous dc field on the phase shifter) support it. Müller et al. [C-001] report a hysteretic transition in V2O3, so a state could be held inside the loop at a maintained temperature; this still needs the temperature to be held. Search found no earlier experimental PCM-based SAW control.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The opened sources describe fields or bias that must stay applied; the wording is already qualified by "generally".

### A-04: GeTe sheet conductivity in the map

**Claim (verbatim).** "Electrical properties of Ge2 Sb2 Te5 were taken from (30), while those of GeTe were measured in this work." (Fig. 1 caption; p. 36)

**Checks.** The supplement gives σ = 6.58e-2 S/m for as-deposited amorphous GeTe, i.e. 3.3e-10 S at 5 nm and 2.0e-9 S at 30 nm. The amorphous GeTe band in Fig. 1A, shaded from 5 to 30 nm, reads about 8e-9 to 5e-8 S, about 25 times higher at each thickness, and Fig. 2E marks the 298 K film near 1.4e-8 S. The crystalline band (8e-4 to 6e-3 S) is within a factor of 2 of 1.11e5 S/m (5.6e-4 to 3.3e-3 S). Established: the crystalline GeTe band follows from the reported measurement. Not established: the amorphous band, for which no matching measurement is described. All values lie far below σ_M ≈ 2e-6 S, so the screening argument is unaffected. (checklist P-14, P-15)

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1A, Fig. 2E, p. 36
- **Would settle it:** State the measured amorphous GeTe conductivity, its film thickness and temperature behind Figs. 1A and 2E.
- **Summary:** The crystalline GeTe band matches the reported measurement; the amorphous band lies about 25 times above the stated conductivity.

### A-05: Two materials give two regimes

**Claim (verbatim).** "GeTe, whose amorphous and crystalline states lie on opposite sides of the acoustoelectric attenuation peak" (p. 6, Fig. 1A)

**Checks.** Either conductivity set of A-04 gives amorphous σ/σ_M below 0.03 and crystalline above 400. The measured phase contrast (C-01) confirms the two limits. (checklist P-21)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 6, Fig. 1A
- **Summary:** Stated and plotted conductivities both place the two states on opposite sides, and the measured phase agrees.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-04
- Registry changes made in this phase: none
