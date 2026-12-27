# Phase 3: Group E, Isotope model and DFT

### E-01: prior spring model

**Check.** [14] Fig. 6 compares the spring-and-ball model with eleven lines and the agreement is close [C-001]. The sentence cites [15], a submitted manuscript with no title or identifier; citing [14] or a preprint would let readers check it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The model and agreement are shown in [14]; [15] could not be identified.

### E-02: weighted means in Table I

**Claim (verbatim).** "Weighted mean energies are also shown." (Table I caption)

**Internal evidence.** Recomputed from the fifteen printed entries with weights a_i^2 and 2 a_i a_j, abundances 20.38, 27.31, 7.76, 36.72, 7.83% (the values in [14] and [16]):

| Mode | Printed | Recomputed |
|---|---|---|
| A3g | 131.306 | 131.311 |
| Eg5 | 225.153 | 225.352 |
| A5g | 275.789 | 276.173 |

Leaving out the factor of two (276.12) or all weights (275.67) does not reproduce the printed row either. A linear check: the mean mass is 2.72 per atom above that of 70Ge, and A5g falls by (281.268-270.239)/6 = 1.84 cm^-1 per mass unit, giving 281.268 - 4.99 = 276.28.

**Literature.** Abundances [C-001, C-004].

**Alternatives.** A different abundance set would have to be far from natural germanium.

**Standard practice.** Derived values should recompute (P-8).

**Strongest reading.** The pair entries stand; the mean row is wrong for Eg5 and A5g. The predicted 70-versus-natural shifts become 3.28 (Eg5) and 5.10 (A5g) cm^-1, still close to the measured ones.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; C-001, C-004
- **Would settle it:** The weights used for the printed row.
- **Summary:** The abundance-weighted mean of the table entries is 276.17 for A5g, not 275.79.

### E-03: mass effect reproduces the data

**Check.** A5g pair spacings: DFT 1.85-1.89 cm^-1, measured 1.9-2.0 (Fig. 3c fit: 292.72, 294.74, 296.75, 298.65). The absolute offset, about 19 cm^-1 or 6%, is stated; [20] reports that GGA functionals underestimate phonon frequencies [C-006]. The calculation amounts to mass scaling with 97% of the dimer value (A-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Calculated spacings agree with experiment to within about 10% and shifts to within about 0.5 cm^-1.

### E-04: correspondence of the other lines

**Check.** Offset 300.56 - 281.268 = 19.29. Predicted 70-72 298.66 (seen 298.65-299.0), 72-72/70-74 296.67-296.85 (296.75-296.8), 72-74 294.90 (294.74-294.86), 74-74 293.06 (292.72-292.8). The strongest pair, 72-74, has no visible guide in Fig. 3f (its bar fills the axis height), while the guides at 272.0 and 279.4 have no matching mark in 3c.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** One rigid offset places all four visible natural lines within 0.35 cm^-1.

### E-05: isotope origin of the multiplet

**Claim (verbatim).** "confirming that the multi-line profile originates from Ge isotope distribution." (Abstract)

**Internal evidence.** D-05 and E-04: one line in the enriched crystal, and the natural lines at the pair positions measured from it. Eg5 narrows as well (D-04).

**Literature.** [13] attributes the same equidistant lines to a phonon frequency comb from cubic anharmonicity [C-002]; [14] and [16] to isotopes [C-001, C-004].

**Alternatives.** *Anharmonic comb:* it depends on the potential, not on the isotope mixture, so it should survive enrichment; it does not. *Magnetic splitting:* both samples are at 10 K. *Stacking or defect variants:* would not scale with mass. *Difference between two growths:* not excluded by replication, but it would not place the natural lines at the isotope positions.

**Standard practice.** The paper never states that [13] offers a competing explanation (the authors' earlier work [14] does mention it [C-001]), which is the strongest reason its experiment matters (P-5). This is a gap of discussion, not of evidence.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3; C-002
- **Summary:** Removing the isotope mixture removes the multiplet and leaves a line at the 70-70 position.

### E-06: alignment with DFT

**Claim (verbatim).** "These observations align precisely with density functional theory calculations" (Abstract)

**Internal evidence.** Shift from natural to 70Ge: DFT 3.28 (Eg5) and 5.10 (A5g) with the recomputed means (E-02); measured 3.4-3.8 and 5.2-5.5 (the upper value from the centroid of the four resolved 10 K lines, which omits weak ones). Absolute frequencies differ by about 6%, which the text states.

**Literature.** GGA underestimation is documented [C-006].

**Alternatives.** The calculation is close to pure mass scaling, so it is a consistency check and adds little independent evidence.

**Standard practice.** Error bars on the measured shifts would let "precisely" be tested (P-2, P-13).

**Strongest reading.** The isotope shifts agree well; absolute energies do not, as stated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I; Figs. 1, 3; C-006
- **Summary:** Isotope shifts agree to within about 0.5 cm^-1 and pair spacings to within about 10%.

### E-07: Eg5 components unresolved

**Check.** DFT Eg5 spans 6.4 cm^-1 against 11.0 for A5g, neighbouring strong pairs about 1.1-1.3 apart, below the measured natural width of about 2. Shift 3.3 calculated against 3.4-3.8 measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The calculated Eg5 spread is smaller and the shift is reproduced.

### E-08: little broadening of A3g

**Check.** Table I: A3g spans 131.229-131.379. Fig. 3a shows no resolvable structure; the natural line is about 0.2 cm^-1 wider than the enriched one (1.01 against 0.77), of the order of the calculated spread. The sentence compares with "previously analyzed modes", meaning Eg5 and A5g discussed earlier in the paragraph sequence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All A3g pair frequencies lie within 0.15 cm^-1.

### E-09: other low modes in the calculation

**Check.** Table I lists only A3g, Eg5 and A5g. The experimental counterpart is supported (C-01, D-01), but the calculated isotope dependence of the other modes, including A4g and Eg4 near 213-220 cm^-1, is not shown (P-7).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I
- **Would settle it:** A table of all Raman-active modes for 70-70 and 76-76.
- **Summary:** Calculated values for those modes are not given.

## Group E summary

- Verdicts: 7 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
