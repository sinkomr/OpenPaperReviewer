# Phase 3: Group E: Temperature dependence

### E-01: Arrhenius energy of k_d

**Claim (verbatim).** "An Arrhenius fit to 𝑘d (𝑇) yields an activation energy of 3.2±0.4 meV, comparable to the exciton Rydberg energy 𝑅𝑦 determined above. This agreement supports that the temperature dependence of 𝑘d arises from thermally activated exciton dissociation." (p. 11)

**Internal evidence.** Four points, three parameters. Refit to values read from Fig. 4b: constant prefactor gives E_a = 3.4 meV (range 2.6-4.3), reproducing the paper.

**Literature.** Detailed balance with the three-dimensional Saha relation (textbook statistical mechanics, not taken from an opened source; [C-004] gives only the two-dimensional form) gives k_d = k_f (mu m0 kT/2 pi hbar^2)^(3/2) exp(-E_b/kT); with k_f roughly constant (Fig. S7, stated) the prefactor goes as T^(3/2).

**Alternatives.** Refit with T^(3/2): E_a = 1.6 meV (range 0.9-2.5). Order of magnitude of the thermal rate at 20 K with mu = 1 is 3e9 s^-1, close to the measured excess, so thermal dissociation remains well supported by the size of the rate and by the loss of the resonance (Fig. 4c,d). The quenching fit of Fig. 4d is not independent of this choice: a rough refit of points read by eye gives about 4 meV with constant c and about 2 meV with c proportional to T^(3/2).

**Standard practice.** State the prefactor and test alternatives (P-11).

**Strongest reading.** k_d rises with temperature on a meV scale.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** More temperatures between 8 and 25 K and a fit with the detailed-balance prefactor.
- **Summary:** With a T^(3/2) detailed-balance prefactor the same points give about 1.6 meV, so the energy match depends on the fit form.

### E-02: Non-thermal dissociation at low T

**Check.** Using the three-dimensional Saha relation in detailed balance (textbook, see E-01): with k_f = 9e-8 cm^3/s, E_b = 3.1 meV and mu = 1, the thermal rate at 3 K is about 7e3 s^-1 against 4e8 s^-1. 'Non-thermal' here includes carriers hotter than the lattice: about 12 K would suffice for mu = 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** Detailed balance at 3 K predicts a thermal rate many orders below the fitted 0.4 per ns.

### E-03: Resonance unresolvable above 26 K

**Check.** Fig. 4c shows the peak fading with temperature into the background by the low 20s of kelvin.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Summary:** Fig. 4c shows the progressive loss.

### E-04: Thermal quenching fit

**Claim (verbatim).** "The fit gives 𝐸a = 3.8± 0.3 meV." (p. 11-12)

**Internal evidence.** Points scatter by ±0.2-0.3e16 about the curve against error bars of about 0.05.

**Literature.** Eq. 6 is the usual quenching form; c depends on temperature in a detailed-balance treatment.

**Alternatives.** Line-width or probe-field effects also reduce the fitted density on warming.

**Standard practice.** Goodness of fit should be given (P-7). The later words that agreement with E-01 'confirms' the interpretation are stronger than two model-dependent fits allow.

**Strongest reading.** A meV activation scale.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Would settle it:** Fit with inflated errors and report chi-square and the parameter c.
- **Summary:** Scatter far exceeds the error bars, so the quoted uncertainty is likely too small and the form is phenomenological.

### E-05: k_f independent of temperature

**Check.** The values are not given in the main text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S7 (not supplied)
- **Would settle it:** Fig. S7.
- **Summary:** Evidence is only in Fig. S7.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
