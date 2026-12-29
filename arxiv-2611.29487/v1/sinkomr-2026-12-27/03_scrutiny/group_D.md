# Group D: self-consistent calculation

### D-01: only one parameter in the calculation

**Claim (verbatim).** "The only parameter in this calculation was the dielectric constant in the quantum well κQW." (p. 2)

**Internal evidence.** Stated without detail. Barrier composition (x = 0.5–0.7) and the gate-voltage origin are not given either.

**Literature.** C-003, which the paper cites as [1], sets the donor density equal to n_sym, the density at which the well is symmetric, an experimentally determined value (1.5×10^11 cm^-2 for its 32 nm structure).

**Strongest reading.** κQW may be the only adjusted parameter; it is not the only input.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; paper: p. 2
- **Would settle it:** A list of all inputs, with n_sym and x.
- **Summary:** The cited method also takes the symmetric-well density as an input.

### D-02: κ = 40 fits better than 20.5 above the band edge

**Claim (verbatim).** "a good agreement with the experimental results is achieved at κQW = 40, rather than at the value of 20.5, which corresponds to bulk mercury telluride" (p. 2, Fig. 3)

**Internal evidence.** In Fig. 3 at 3.75 V the branches are 2.5 and 1.75×10^11; κ = 40 gives about 2.45 and 1.6, while κ = 20.5 gives about 2.9 and 1.15. κ is fitted to these data, so this is a calibration of the model and not an independent test.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** The solid curves follow the branch densities; the κ = 20.5 curves do not.

### D-03: good agreement on both sides

**Claim (verbatim).** "A comparison of the experimental data with the results of self-consistent calculations using κQW = 40 shows good agreement both at negative values of Vg, where electrons at the Fermi level coexist with valence-band states, and at positive values" (p. 4, Figs. 3, 8; restated in conclusions)

**Internal evidence.** Positive side: see D-02. Negative side (Fig. 8, 10^11 cm^-2): at −1.5 and −0.75 V the calculated sum is 0.90 and 1.06 against two-carrier 1.08 and 1.14. At −3.25 V it is 0.43 against 0.54 (sum) and 0.65 (two-carrier); at −3.75 V, 0.28 against 0.49 and 0.55, a ratio near 0.5. The calculated curves end near −4.5 V at about 0.07, while at −4.75 V the measured n is 0.45. At −2.25 V the upper branch is 0.56 measured and about 0.45 calculated.

Branch by branch at −3.75 V the measured 0.31 and 0.18 compare with calculated values of about 0.17 and 0.11, both outside the plotted ±0.05.

**Literature.** C-003 concludes for the same method that standard self-consistent calculations agree only qualitatively with experiment.

**Alternatives.** A biased two-carrier n at small overlap (stated on p. 3) could account for part of the gap at −4.75 V, but not for the SdH sum at −3.75 V, which is 1.75 times the calculation with a ±0.10 error bar.

**Strongest reading.** With κ = 40 the calculation reproduces the positive side and agrees to within about 0.2×10^11 cm^-2 from about −2.5 to −0.75 V; below about −3 V it underestimates the electron density.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3, 8
- **Would settle it:** Residuals with uncertainties over the whole range, and a calculation that reaches −4.75 V.
- **Summary:** The calculation falls well below the data at strong negative gate voltage.

### D-04: reasons for the dielectric constant discussed in [10–12]

**Claim (verbatim).** "Possible reasons for the difference between the dielectric constant in the quantum well (κQW = 40) and that of the parent bulk material (κ = 20.5) were discussed in [10–12]." (p. 4)

**Internal evidence.** The paper adds one qualitative suggestion (D-05).

**Literature.** C-004 ([11]) takes 21 for bulk HgTe and proposes about 3 for surface states, the opposite direction. C-002 ([12]) uses 80 as a fit value and notes it exceeds the real one of about 20. [10] (C-008) was not reached.

**Strongest reading.** Effective dielectric constants differing from the bulk value have been discussed; no explanation of κQW = 40 was found in [11] or [12].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-002
- **Would settle it:** The passage of [10] relied on.
- **Summary:** The two sources read discuss other effective constants but give no reason for 40 in this system.

### D-05: valence-band-top quantization may raise κ

**Claim (verbatim).** "One such reason may be the spatial quantization of the valence-band top." (p. 4)

**Internal evidence.** A qualitative sentence; 'a noticeable change in its polarizability' has no sign or magnitude. A factor of two is needed.

**Literature.** C-006 (same group, not cited) finds that the electron contribution to polarizability in HgTe wells is negative and lowers κ by up to 10–15 %, for narrower wells. That does not test the valence-band mechanism.

**Alternatives.** Other inputs (n_sym, barrier composition, gate origin) could be absorbed into a fitted κ.

**Strongest reading.** A possibility worth calculating.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-006
- **Would settle it:** A calculation of the well's dielectric response giving about 40.
- **Summary:** No estimate of the sign or size of the effect is given.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
