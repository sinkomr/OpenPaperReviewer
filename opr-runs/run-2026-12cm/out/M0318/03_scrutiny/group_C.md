# Phase 3: Group C: Biexciton comparisons and interpretation

### C-01: Earlier WS2 value on SiO2

**Check.** The preprint of [44] reports 26 ± 2 meV by two-quantum multidimensional spectroscopy on exfoliated WS2 on 285 nm SiO2 [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Source reports 26 ± 2 meV on 285 nm SiO2.

### C-02: Screening explains the higher SiO2 value

**Claim (verbatim).** "This is consistent with the reduced dielectric screening in the absence of h-BN encapsulation, which leads to larger exciton and BX binding energies [45, 46]." (p. 2)

**Internal evidence and literature.** [45] states that biexciton binding depends only weakly on the dielectric constant: for WS2 it gives 23.9 meV in vacuum and 20.9 meV at kappa = 2 [C-004]. The h-BN to SiO2 step should then change the value by a few meV, while the observed difference is 7.4 meV between two different techniques. [46] could be read only as an abstract.

**Alternatives.** Different technique, doping or sample quality.

**Standard practice.** Checklist items P-10; answers are in 05_methods.md.

**Strongest reading.** The sign of the difference agrees with screening; its size is not accounted for.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** A calculation for both actual stacks, or the same technique applied to WS2 on SiO2.
- **Summary:** Direction is right, but the cited calculation gives only a weak environment dependence for biexcitons.

### C-03: Earlier MoS2 value of 60 meV

**Check.** [47] reports 60 meV for the intervalley biexciton in CVD-grown MoS2 on sapphire [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Source reports 60 meV on CVD MoS2 on sapphire.

### C-04: Environment alone unlikely to explain 60 meV

**Claim (verbatim).** "In contrast to WS2 , this discrepancy is unlikely to be explained by the different dielectric environment alone, but might be related to the lack of charge control." (p. 2)

**Internal evidence and literature.** [45] computes 22.7 meV for MoS2 in vacuum and 20.3 meV at kappa = 2 [C-004], far below 60 meV, so screening alone is an unlikely source of a 38 meV difference. The charge-control explanation is offered only as a possibility.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The weak calculated environment dependence supports this hedged statement.

### C-05: Perturbative prediction

**Claim (verbatim).** "For the 1s-1s BX, a perturbative treatment of the intervalley exchange interaction predicts binding energies comparable to our observations in the Mo-based monolayers (13–24 meV), but values an order of magnitude smaller in the W-based monolayers (≈ 1.5 meV) [46]." (p. 2-3)

**Internal evidence and literature.** The abstract of [46] describes a semianalytical biexciton theory but gives no values [C-005]. The publisher's full text returned errors in this run and no arXiv copy was found.

**Alternatives.** Not applicable.

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-005
- **Would settle it:** Read the values in the full text of [46].
- **Summary:** Only the abstract of the source could be read; the numbers are not checked.

### C-06: Quantum Monte Carlo agreement

**Claim (verbatim).** "Quantum Monte Carlo calculations yield values of about 20 meV for all four materials [45, 48, 49], in agreement with our values for WSe2 , WS2 , and MoS2 ." (p. 3)

**Internal evidence and literature.** [49] gives 22.7, 17.7, 23.3 and 20.2 meV (MoS2, MoSe2, WS2, WSe2) for monolayers suspended in vacuum and says substrate screening would lower binding [C-008]. [45] gives lower values at kappa = 2: 20.3, 17.4, 20.9, 18.1 meV [C-004]. h-BN screens more strongly than kappa = 2. So the like-for-like theory is probably somewhat below 20 meV; the agreement stays within a few meV, but it is not the comparison made. The paper itself uses screening to explain the SiO2 value (C-02).

**Alternatives.** Not applicable.

**Standard practice.** Checklist items P-8; answers are in 05_methods.md.

**Strongest reading.** Measured values for WSe2, WS2 and MoS2 are within a few meV of published QMC values computed for weaker screening.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-008; C-004
- **Would settle it:** Evaluate the published interpolation formulas at the h-BN screening of these devices.
- **Summary:** Quoted values are for vacuum, not for the h-BN encapsulated devices measured.

### C-07: Trions bind more strongly in theory

**Check.** The abstract of [48] states that trion binding is generally larger than biexciton binding in 2D semiconductors [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Source states trion binding is generally larger.

### C-08: MoSe2 points beyond the calculations

**Claim (verbatim).** "The exceptionally large 1s-1s BX binding energy observed in MoSe2 , which also exceeds its trion binding energy (see the SM), points to effects not included in these calculations." (p. 3)

**Internal evidence and literature.** Table S2 gives 29.1 meV against trion energies of 25.0 and 23.1 meV, and the QMC values for MoSe2 are 17-19 meV [C-004] [C-008]. The 29.1 meV is from [36] [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 29.1 meV exceeds both the trion values and every cited QMC value.

### C-09: 2s-1s binds more than 1s-1s

**Claim (verbatim).** "The 2s-1s BX binding energy exceeds the 1s-1s BX binding energy in WS2 , MoS2 , and WSe2 (Table I)." (p. 3)

**Internal evidence and literature.** Table I gives differences of 6.5 (WS2), 7.8 (MoS2) and 4.3 meV (WSe2), larger than the combined quoted errors of about 0.8, 1.7 and 1.2 meV.

**Standard practice.** Checklist items P-11; answers are in 05_methods.md.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Differences are 6.5, 7.8 and 4.3 meV, each several times its error.

### C-10: Kinetic-energy picture

**Claim (verbatim).** "The larger extent of the 2s exciton reduces this cost, resulting in a larger BX binding energy, even though the 2s exciton itself is less tightly bound." (p. 3)

**Internal evidence and literature.** The estimate for WS2 is reproduced: with M = 0.70 m0 and R = 3.6 nm, hbar^2/(M R^2) = 8.4 meV. The change of the attractive potential between 1s-1s and 2s-1s is not estimated, so the sign of the net change does not follow. The same reasoning would apply to MoSe2, where the two energies are nearly equal (29.1 and 29.7 meV). The paper calls this a possible explanation.

**Alternatives.** The 2s-1s interaction potential itself, or coupling to other two-exciton states.

**Standard practice.** Checklist items P-6, P-8; answers are in 05_methods.md.

**Strongest reading.** A larger 2s radius lowers the confinement energy; whether that raises the binding is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; Table I
- **Would settle it:** A four-body or effective two-exciton calculation including the 2s-1s potential.
- **Summary:** Only the kinetic term is estimated, and MoSe2 shows no such increase.

### C-11: No prior theory for 2s-1s

**Claim (verbatim).** "To our knowledge, no theoretical prediction for the 2s-1s BX in TMDC monolayers exists so far." (p. 3)

**Internal evidence and literature.** One search on 2026-12-26 found no calculation of a 2s-1s biexciton energy in TMD monolayers. A search cannot establish absence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** One search found no such calculation.

### C-12: Positronium analogy

**Check.** [50] reports a bound L = 1 state of Ps2 with 0.5961 eV binding against 0.4355 eV for the ground state, and finds it in 2D as well [C-009]. The excited partner is a p state, so this is an analogy and not a calculation of the 2s-1s case.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Source gives 0.60 eV for the excited state against 0.44 eV for the ground state.

## Group C summary

- Verdicts: 8 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
