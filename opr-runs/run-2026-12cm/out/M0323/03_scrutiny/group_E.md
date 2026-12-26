# Group E: Simulated band structure and mechanism

### E-01: Degenerate metal-like spot

**Claim (verbatim).** "At the position of photoexcitation, the electron quasi-Fermi level is located far above the conduction band edge energy, rendering the semiconductor locally degenerated and metal-like." (pp. 12-13; Fig. 4a)

**Internal evidence.** Fig. 4: EFn - EC about 0.6 eV, n = 2×10^20 cm^-3. Recombination rate C n² = 5.8×10^23 cm^-3 s^-1; with a 1 ns lifetime the same generation would give n about 6×10^14. The profile of n to x = 6 µm ends at 3×10^19, far above the 10^13 an ideal flat-band contact fixes, which the text does not explain (the 3D model wraps the contacts round the wire, so a line inside it need not reach the boundary value).

**Literature.** Ref. 6 reports 1 ns lifetime in CdS nanowires [C-002]. Auger recombination at such densities is expected to be fast (recalled, not verified).

**Alternatives.** Trap-assisted and Auger recombination would hold n far lower; surface potential could then be fitted with different C.

**Standard practice.** Justify the recombination model and statistics at the simulated density (P-19).

**Strongest reading.** True as a description of the fitted model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-002
- **Would settle it:** Power-dependent measurements or lifetime data testing the simulated density.
- **Summary:** This is the model output, but 2×10^20 cm^-3 follows from a 0.3 ms lifetime and omission of other recombination channels.

### E-02: Concentration asymmetry

**Check.** Read from Fig. 4b and its inset.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 13; Fig. 4b
- **Summary:** Fig. 4b shows about 5×10^13 against 1×10^13 cm^-3 on the source side.

### E-03: Holes negligible in the current

**Check.** log10(22.8/7.69×10^-11) = 11.47. Any mobility near or below the published hopping bound [C-004] leaves holes negligible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 13; C-004
- **Summary:** The conclusion follows, although the ratio of the fitted values is 11.5 orders, not 12.

### E-04: Diode shape from diffusion

**Claim (verbatim).** "It is this difference in diffusion current that explains the diode-like shape of the measured I-V curve." (p. 14; Fig. 4b)

**Internal evidence.** Current is the same through every cross-section. At x = 1 µm (Figs. 4a,b): +2 V, q n µ E A with n = 5.3×10^13, E about 6.5×10^3 V/cm gives about 11 pA; -2 V, n = 1.0×10^13, E about 7×10^3 gives about 2.3 pA; diffusion with dn/dx about 10^17 cm^-4 is about 0.1 pA. These match the measured 10 and 2.5 pA. The diffusion term is large only in the 0.1 µm layer at the contact, where it compensates the lower n; choosing that plane makes diffusion look causal. At the contact plane itself (n about 1.4×10^13 and 0.95×10^13) drift is only about 3.4 and 2.5 pA, so there diffusion does carry the difference; it is the boundary layer's response, not the cause. The paper calls its 1D argument qualitative (p. 14), refers to a 3D decomposition in the SI, and opens the passage by attributing the shape to the voltage-dependent electron concentration (p. 13), which holds.

**Literature.** None needed.

**Alternatives.** Bias-dependent electron accumulation in the source-side segment (injection), which drift alone expresses.

**Standard practice.** The decomposition should be shown along the whole wire (P-6).

**Strongest reading.** At the contact plane, diffusion contributes to the difference.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b; Fig. 3
- **Would settle it:** Drift and diffusion currents integrated over cross-sections against position.
- **Summary:** Away from the source contact the current is almost all drift, and the asymmetry follows from the 5-fold higher electron density there.

### E-05: Light reshapes the fields

**Check.** Measured directly, independent of the fit. SPCM interpretations that assume unperturbed bands would not apply at this excitation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 15; Fig. 2
- **Summary:** Figs. 2a and 2b show illumination changing the potential by 0.7 V and reshaping the biased profile.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
