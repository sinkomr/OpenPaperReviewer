# Group C: scrutiny

### C-01: Sensitivity confirms reliability

**Claim (verbatim).** "the Si/diamond ITC has good signal sensitivity over the delay-time range used for fitting, confirming the reliability of the extracted thermal properties" (pp. 8–9)

**Internal evidence.** Fig. 3a: ±10 % in G moves the ratio by about ±3 % (as-bonded) and ±1.4 % (annealed), so S = dlnR/dlnG ≈ 0.31 and 0.14. The shift is nearly constant with delay, so G acts on the amplitude of the ratio, as other parameters (Si thickness, conductivities, Al/Si conductance) also do. Sensitivities of those are in Fig. S6, not supplied.

**Literature.** A tutorial on the method separates parameters by their different effects on amplitude and slope of the ratio signal [C-002].

**Alternatives.** A good fit with a wrong fixed input would look the same as Fig. 3a.

**Standard practice.** Sensitivity to all inputs, fit-input table, residuals (P-14).

**Strongest reading.** The signal responds to G; this is necessary for, but does not confirm, a reliable value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-002
- **Would settle it:** Sensitivity curves for every input and a joint confidence region of G(Al/Si), G(Si/diamond) and d(Si).
- **Summary:** Nonzero sensitivity does not establish reliability.

### C-02: ITC of 69.9 and 200.7

**Claim (verbatim).** "Measurements averaged over three randomly selected locations yield Si/diamond ITCs of 69.9 and 200.7 MW m−2 K−1" (p. 9; abstract)

**Internal evidence.** Fig. 3a data follow the model curves; three spots per state (Fig. S8, not supplied). Uncertainties of 16.0 % and 26.7 % are stated on p. 9, giving 70 ± 11 and 201 ± 54 MW m−2 K−1.

**Literature.** As-bonded values of this order match other SAB work [C-006].

**Alternatives.** Errors in the fixed inputs could shift G; the paper assigns 15 % and 25 % systematic uncertainty for this.

**Standard practice.** Fit inputs should be listed (P-4); covered under C-03.

**Strongest reading.** The measured values with the stated uncertainties.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; p. 9, p. 16
- **Summary:** Data, fit and uncertainty are shown; inputs are judged in C-03.

### C-03: Independently measured inputs

**Claim (verbatim).** "we independently measured the Si film and diamond substrate thermal conductivities (Fig. S7) and fitted only the two ITCs" (p. 9)

**Internal evidence.** No value of the Si conductivity, diamond conductivity, Si thickness, Al thickness, heat capacities or fitted Al/Si conductance appears anywhere in the main text; the κ measurements are in Fig. S7, not supplied.

**Literature.** Uncertainty in fixed inputs propagates into the fitted G [C-002].

**Alternatives.** A thin Si film has κ below bulk; using an inappropriate value would bias G strongly. Illustration with assumed d = 0.8 µm and κ = 100 W m−1 K−1: d/κ = 8 m2 K GW−1, larger than the annealed resistance of 5.0.

**Standard practice.** Table of inputs with uncertainties (P-4, P-15).

**Strongest reading.** That the authors report having done this.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9, p. 16; C-002
- **Would settle it:** A table of all fit inputs with values, uncertainties and how each was measured.
- **Summary:** The inputs that fix the headline values are not given.

### C-04: 2.9-fold increase

**Claim (verbatim).** "before and after annealing, respectively—a 2.9-fold enhancement" (p. 9; abstract)

**Internal evidence.** 200.7 / 69.9 = 2.87. The stated intervals (59–81 and 147–254) do not overlap. Adding the stated uncertainties in quadrature gives 2.9 ± 0.9; common systematic errors would partly cancel.

**Literature.** None needed.

**Alternatives.** A difference in Si thickness between the two specimens could bias one value; a factor of ~3 is large against the stated errors.

**Standard practice.** Ratio with uncertainty (P-3).

**Strongest reading.** A clear increase of ITC on annealing, about 2 to 4 fold.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 9, Fig. 3
- **Summary:** Difference is large compared with stated uncertainties.

### C-05: Uncertainty budget

**Claim (verbatim).** "Assuming the two contributions are independent and uncorrelated, the total uncertainty is obtained as" (p. 16)

**Internal evidence.** sqrt(15.0² + 5.5²) = 16.0 and sqrt(25.0² + 9.3²) = 26.7, as stated. The 15 % and 25 % systematic parts are not broken down.

**Literature.** Input-by-input propagation is the usual presentation [C-002].

**Alternatives.** Correlated inputs would change the total.

**Standard practice.** Itemized budget (P-15).

**Strongest reading.** The totals follow from the two components.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 16; C-002
- **Would settle it:** Itemize the systematic term by input.
- **Summary:** Arithmetic is right; components are not shown.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: see Depends on lines in the registry
- Registry changes made in this phase: none
