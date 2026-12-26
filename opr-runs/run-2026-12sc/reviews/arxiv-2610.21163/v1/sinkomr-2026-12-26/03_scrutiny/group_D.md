# Phase 3: Group D, Tc, comparison with experiment and interpretation

### D-01: Values of λ

**Claim (verbatim).** "the calculated EPC constant λ for bulk RuO2 is 0.50, while that for 20-nm RuO2 (110) film and 28-nm RuO2 (100) film are 0.78 and 0.63, respectively." (Sec. V.C, p. 13)

**Internal evidence.** Eq. (3) with Table V λ and ω_log and µ* = 0.25 gives 0.045, 2.85 and 0.79 K against 0.06, 2.77 and 0.83 K listed, consistent with λ rounded to two digits. The smearing used for the electron-phonon delta functions is not stated and no convergence test is reported.

**Literature.** Ruf et al. obtain λ = 0.685 for bulk and 1.97 for commensurately strained (110), -4.7% along [001], from a 2x2x3 DFPT q grid interpolated to 8x8x12, omitting imaginary modes [C-001]. The matching cell here is the 3 nm film (λ = 0.95): a factor of 2.1.

**Alternatives.** Smearing, q grid, U and spin-orbit coupling, and the treatment of imaginary modes, can each move λ; none is tested.

**Standard practice.** λ against k, q and smearing (P-11). Needed, since Tc depends exponentially on λ.

**Strongest reading.** These are the values obtained with one set of settings.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, Table V; C-001
- **Would settle it:** Convergence table of λ and ω_log with k mesh, q mesh and both smearing widths.
- **Summary:** No convergence evidence; an independent calculation gives about twice the λ at full strain.

### D-02: Calculated against measured Tc

**Claim (verbatim).** "The calculated Tc for the films with thickness of ≥ 20 nm agree well with the experimental Tc." (Abstract; Sec. V.C; VI; VII)

**Internal evidence.** Table V: 30 nm 1.28 against 1.97 K (-35%); 20 nm 2.77 against 1.97 K (+41%); 28 nm (100) 0.83 against 0.97 K (-14%). The calculation gives Tc(20)/Tc(30) = 2.2, the measurement about 1.0. The 17 nm (100) film (1.84 against 0.94 K) falls outside the stated range. Matching each film exactly needs µ* = 0.23 (30 nm), 0.24 (28 nm), 0.27 (20 nm). µ* = 0.25 was chosen with these data in view.

**Literature.** Wadehra et al. give 0.9-1.0 K for (100) films [C-003].

**Alternatives.** With µ* free within its range, agreement to a factor of about 1.5 is obtainable for many values of λ; at µ* = 0.20 the same inputs give 5.7 K (20 nm).

**Standard practice.** A prediction with µ* fixed in advance and stated uncertainties (P-2, P-13).

**Strongest reading.** With µ* = 0.25 the calculated Tc is of the measured size, within about 40%, and does not reproduce the equality of the 20 and 30 nm values.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table V, Fig. 9; C-003
- **Would settle it:** A converged calculation with µ* fixed independently, compared for all superconducting films.
- **Summary:** Order-of-magnitude agreement with a chosen µ*; errors of -35% and +41% and a wrong 20/30 nm ratio.

### D-03: Experimental points in Fig. 8

**Claim (verbatim).** "The experimental data from this work and from Wadehra et al. [23], are also plotted for comparison." (Fig. 8 caption, p. 14)

**Internal evidence.** In Fig. 8(a) the points labelled "Exp. [This work]" sit at about 2.53 K (30 nm) and 2.45 K (20 nm), read ± 0.03 K. Table V and the text give 1.97 K and Fig. 1(b) shows 1.94-1.98 K. The 2.5 K values also exceed the onsets (about 2.2 K). The 3 nm point is at about 4.7% strain against 4.54% for theory.

**Literature.** In Fig. 8(b) the Wadehra data include the 64, 42, 28, 17, 9, 6 and 3 nm films; Wadehra's Fig. 2(e) also has a superconducting 46 nm film (about 0.87 K) that is not plotted [C-003].

**Alternatives.** A different Tc criterion cannot give 2.5 K, since the resistance is already normal there.

**Standard practice.** Figure regenerated from the tabulated values (P-6).

**Strongest reading.** The (100) points agree with the source; the (110) points do not agree with the paper's own data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8(a), Fig. 1(b), Table V; C-003
- **Would settle it:** A corrected Fig. 8 plotted from Table V, with all of the source films.
- **Summary:** Fig. 8(a) plots 2.45-2.53 K where the paper measured about 1.97 K.

### D-04: (100) strain values in Table V

**Claim (verbatim).** "17-nm (100)        1.914 0.71 344.2" (Table V, p. 13)

**Internal evidence.** Table V lists ε[001] = 1.914% for both (100) films. Table III gives [001] strains of -2.241% (28 nm) and -2.885% (17 nm); 1.914% is the [010] strain. Fig. 8(b) plots about 2.2% and 2.6%.

**Literature.** No outside source needed.

**Alternatives.** None: the value matches the other strain column of Table III.

**Standard practice.** Consistent tables (P-6).

**Strongest reading.** The λ, ω_log and Tc entries stand; the strain column is wrong for both (100) films.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table III; Table V; Fig. 8(b)
- **Would settle it:** Corrected strain column.
- **Summary:** The [010] strain was entered as the [001] strain.

### D-05: Bulk RuO2 reference

**Claim (verbatim).** "No superconductivity has been observed in bulk RuO2 down to 0.3 K [7], while the calculated Tc is 0.06 K." (Sec. V.C, p. 13)

**Internal evidence.** Table V gives 0.06 K for bulk.

**Literature.** Lin et al. report no sign of superconductivity down to 0.3 K in single crystals [C-004] (abstract).

**Alternatives.** None material.

**Standard practice.** Consistency with a null result only bounds µ* from below.

**Strongest reading.** The calculation is compatible with the bulk null result.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004; paper: Table V
- **Summary:** The cited null result is as stated.

### D-06: Choice of µ*

**Claim (verbatim).** "This supports that 𝜇∗= 0.25 provides a reasonable description of the superconducting properties of strained RuO2 thin films." (Sec. VI.A, p. 15)

**Internal evidence.** Bulk gives only an upper bound on Tc, so any µ* above about 0.215 (computed here from Table V) satisfies it. At µ* = 0.215 the 20 nm value would be 4.7 K. The support offered for 0.25 is the agreement with the data it is then used to explain.

**Literature.** Ruf et al. use the same bound and obtain µ* > 0.30 with their λ [C-001].

**Alternatives.** Errors in λ can be absorbed into µ*.

**Standard practice.** µ* from an independent calculation, or results shown as a band (P-13).

**Strongest reading.** 0.25 is one allowed value that brings the calculation near the data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. VI.A, Fig. 9; C-001
- **Would settle it:** An ab initio Coulomb pseudopotential for bulk and strained cells.
- **Summary:** The bulk bound does not fix µ*; 0.25 is tuned within the allowed range.

### D-07: Robustness to µ*

**Claim (verbatim).** "All these results thus demonstrate that although the absolute value of Tc depends on the choice of μ*, our predicted strain enhancement of superconductivity in RuO2 (110) and (100) films remains robust." (Sec. VI.A, p. 15)

**Internal evidence.** Fig. 9 keeps the order 20 nm > 28 nm > bulk from µ* = 0.10 to 0.30; recomputing Eq. (3) gives the same order for all films at fixed µ*.

**Literature.** No outside source needed.

**Alternatives.** A strain-dependent µ* is not considered; it is unlikely to reverse the order with these λ differences.

**Standard practice.** Complete for µ*.

**Strongest reading.** At equal µ*, strained films have higher calculated Tc than bulk.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9, Table V
- **Summary:** The ordering holds across the µ* range.

### D-08: Coupling rather than density of states

**Claim (verbatim).** "indicating that the enhanced superconductivity in the strained RuO2 films originates mainly from the increased EPC constant λ caused by the softening of the phonon modes near the R point" (Sec. V.C, p. 13)

**Internal evidence.** N(EF) rises at most 5% while λ rises 26-90%. The split into modes near R and others is not quantified; no q-resolved λ is shown. Calculations omit U and spin-orbit coupling.

**Literature.** Ruf et al. and Occhialini et al. argue that strain raises the density of states near EF [C-001; C-007].

**Alternatives.** With U or spin-orbit coupling N(EF) may change more.

**Standard practice.** q- and mode-resolved λ (P-14 optional).

**Strongest reading.** In this calculation λ, not N(EF), accounts for the higher Tc.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table V; C-001; C-007
- **Would settle it:** q-resolved λ, and N(EF) with U and spin-orbit coupling.
- **Summary:** Holds for this GGA calculation; the weight of the R-point modes is not quantified.

### D-09: Disorder in ultrathin films

**Claim (verbatim).** "The suppression of the superconductivity may be attributed to large disorder and strong interface scattering in these ultrathin RuO2 films" (Sec. V.C, p. 14)

**Internal evidence.** ρ3K rises to about 50 and 130 µΩ cm at 8 and 3 nm. The statement is worded as a possibility.

**Literature.** Ruf et al. and Wadehra et al. give the same explanation [C-001; C-003].

**Alternatives.** Low-dimensional effects on phonons, noted by Uchida et al. [C-002], are not excluded, and the wording allows for them.

**Standard practice.** A disorder series at fixed thickness (optional for a hedged claim).

**Strongest reading.** Disorder is a plausible cause, as the sentence says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b); C-001; C-003
- **Summary:** A hedged explanation consistent with the resistivity and earlier work.

### D-10: Coherence length and dimensionality

**Claim (verbatim).** "The superconducting coherence lengths in RuO2 films are around 15 nm [18] and superconductivity here is three-dimensional. Consequently, the superconductivity in the RuO2 films with t ≤ 10 nm tends to be significantly suppressed." (Sec. VI.B, p. 16)

**Internal evidence.** No coherence length or dimensionality measurement is made here. A 20 nm film with ξ near 15 nm is not clearly three-dimensional, and three-dimensionality alone does not imply suppression below 10 nm.

**Literature.** Ruf et al. give ξ = 12-22 nm [C-001]; Wadehra et al. give 28.7 nm for a (100) film [C-003].

**Alternatives.** Disorder, interface layers or finite-size pair breaking.

**Standard practice.** Angle-dependent critical field to establish dimensionality.

**Strongest reading.** The quoted coherence length is supported; the "consequently" is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-003; paper: Sec. VI.B
- **Would settle it:** Parallel and perpendicular critical fields against thickness.
- **Summary:** The cited length is right; the inference to suppression is not established.

## Group D summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
