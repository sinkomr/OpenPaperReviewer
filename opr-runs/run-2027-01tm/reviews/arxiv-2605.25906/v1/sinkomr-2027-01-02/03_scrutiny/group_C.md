# Phase 3: Group C, Specific heat and derived parameters

### C-01: Calorimetry shows Se changes γ and lattice

**Claim (verbatim).** "Calorimetric data indicates that even a low Se substitution range is capable of modifying both the electronic contribution and the vibrational modes of the crystal lattice." (Abstract)

**Internal evidence.** Only one Cp curve (x = 0.15) is shown. No β or ΘD is given for ZrTe2, and the ZrTe2 "n(EF)" is a calculated value [C-001]. Table I also lists x = 0.30, but no data for it are shown, and the Fig. 4 fit (β = 0.9446, γ = 1.7547) reproduces the x = 0.30 row (β 0.94, n 0.371), not the x = 0.15 row (β 1.53, n 0.486) (C-03).

**Authors' reply.** The two Se rows of Table I differ, so something changes with Se even if labels are swapped. But p. 4 reports calorimetry on one crystal (x = 0.15), no data stand behind the second set of values, and the x = 0.30 ΘD (201.9 K) follows exactly from the β of Fig. 4.

**Alternatives.** Rows or figure mislabelled; the change cannot then be assigned to composition.

**Standard practice.** Cp for x = 0 and each x, same setup, with fit uncertainties (P-2, P-3).

**Strongest reading.** One crystal's γ and β were obtained; no change with Se is established from shown data.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4, Table I
- **Would settle it:** Show Cp/T vs T² for ZrTe2, x = 0.15 and x = 0.30 with fits and uncertainties.
- **Summary:** No Se-free calorimetry, one measured curve, and table entries that disagree with it.

### C-02: Fit range

**Claim (verbatim).** "The parameters extracted from the linear fit of the specific heat, in the temperature range of 0–180 K, are compiled in Table I." (pp. 5–6, Fig. 4)

**Internal evidence.** T² runs to ≈ 890 K² (30 K); the dashed fit stops near 140 K² (12 K) and the data curve strongly above it. The caption says "180-2 K", possibly meaning T² in K². The y axis is labelled Cp in mJ/mol K², the caption Cp/T in J/mol K.

**Alternatives.** "180" is a T² bound mistaken for T.

**Standard practice.** State the fit window and check γ against it (P-5).

**Strongest reading.** A low-temperature linear fit was made.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** State the window in K and the fit uncertainties.
- **Summary:** The plot ends near 30 K and the fitted line covers only about 2 to 12 K.

### C-03: Table I against Fig. 4

**Claim (verbatim).** "Values of the Sommerfeld coefficient, phonon coefficient, Debye temperature, and electron-phonon coupling constant for the single crystal with the highest critical temperature (ZrTe1.85 Se0.15 )" (p. 7, Table I)

**Internal evidence.** Fig. 4 (x = 0.15): γ = 1.7547 mJ/mol K². Eq. 8 gives n = γ/(4.714 mJ mol⁻¹K⁻² per state/eV) = 0.372 states/eV, the x = 0.30 entry (0.371). The x = 0.15 entry 0.486 needs γ = 2.29. β: Fig. 4 gives 0.945, the x = 0.30 entry is 0.94; x = 0.15 is listed at 1.53. Eq. 9: β = 0.9446 with n = 3 atoms gives ΘD = (5831 J mol⁻¹K⁻¹/β)^(1/3) = 183 K; 201.9 K results only with n = 4. β = 1.53 with n = 3 does give 156.2 K.

**Alternatives.** Rows swapped, or Fig. 4 is from the x = 0.30 crystal; either way one label is wrong, and neither explains n = 4.

**Standard practice.** Table reproducible from the shown fits (P-7, P-8).

**Strongest reading.** If Fig. 4 is correct for x = 0.15: ΘD ≈ 183 K and, with Tc = 4.6 K, λ ≈ 0.73.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4, Table I, Eqs. 8–9
- **Would settle it:** The fits behind each row, and the value of n used.
- **Summary:** The Fig. 4 fit for x = 0.15 matches the x = 0.30 row, not the x = 0.15 row.

### C-04: γ decrease against ZrTe2

**Claim (verbatim).** "the partial substitution of tellurium with selenium leads to a decrease in the electronic contribution (γ) compared to the pure ZrTe2 compound." (pp. 5–6)

**Internal evidence.** No γ of ZrTe2 is measured. Table I compares 1.1 states/eV with 0.486 and 0.371.

**Literature.** In Ref. [15], 1.1 states/eV (ZrTe2) and 2.1 (ZrTe1.75) are calculated total densities of states [C-001].

**Alternatives.** The factor of about two is a convention and method mismatch: Eq. 8 returns a per-spin value if the calculated numbers count both spins. In one convention γ = 1.75 gives 0.74 states/eV, not 0.37. The paper's own calculation gives only 0.985 → 0.931.

**Standard practice.** Compare γ with γ, measured the same way (P-3).

**Strongest reading.** DFT predicts a change of about 5 %; no measured change is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 5; C-001
- **Would settle it:** Measured γ of a ZrTe2 crystal on the same calorimeter.
- **Summary:** The ZrTe2 number is a DFT density of states, compared with values derived from calorimetry.

### C-05: Not driven by DOS

**Claim (verbatim).** "superconductivity in the ZrTe2−x Sex system is not driven by an increase in the density of electronic states at the Fermi level." (p. 6)

**Internal evidence.** The experimental part rests on C-04. The calculation shows a small decrease in an ordered cell.

**Authors' reply.** Fig. 5 itself shows N(EF) falling slightly with Se (0.985 to 0.931), independently of Table I. That establishes the narrower statement for ideal, stoichiometric cells.

**Alternatives.** Te vacancies raise the calculated DOS strongly (Ref. [15]), and were not excluded.

**Standard practice.** Measured γ series.

**Strongest reading.** In calculations for ideal, stoichiometric cells, Se substitution does not raise N(EF). Whether the measured crystals' superconductivity owes to a higher N(EF), for example from Te vacancies, is open.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 5
- **Would settle it:** γ(x) including x = 0, with vacancy content known.
- **Summary:** Holds for calculated ideal cells only; the Table I comparison is mismatched and Te vacancies are not excluded.

### C-06: λ = 0.79

**Claim (verbatim).** "In the optimal composition ZrTe1.85 Se0.15, λ = 0.79, a value very close to that found in other materials of the same class [7, 62]." (p. 6)

**Internal evidence.** McMillan with ΘD = 156.3 K, Tc = 4.8 K, µ* = 0.13 reproduces 0.79. With 183 K and 4.6 K it gives 0.73.

**Literature.** λ ≈ 0.70 (Ni0.04ZrTe2) [C-005] and 0.68 (Cu0.05ZrTe3) [C-004]. The former used a different estimate.

**Alternatives.** The input choice shifts λ by 0.06.

**Standard practice.** Uncertainty on λ (P-2).

**Strongest reading.** λ ≈ 0.7 to 0.8.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, Eq. 10; C-005; C-004
- **Would settle it:** Consistent Tc and ΘD inputs.
- **Summary:** λ is near the cited values, but uses the onset Tc and a ΘD at odds with Fig. 4.

### C-07: Coupling strength

**Check.** The cited Ref. [62] calls λ ≈ 0.68 "intermediate coupling" [C-004]. "Weak to intermediate" is supported, on a McMillan estimate that presumes phonon-mediated pairing, which D-05 questions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; C-004
- **Would settle it:** Use "intermediate", or give ΔC/γTc.
- **Summary:** λ of 0.6 to 0.8 is usually called intermediate coupling.

### C-08: Chemical pressure

**Claim (verbatim).** "This effect likely modifies both the phonon spectrum and the electronic density of states near the Fermi level." (p. 6 ("Se substitution induces chemical pressure"); Summary)

**Internal evidence.** No c or a is reported for any crystal; the effect on phonons rests on C-01. The Summary states that substitution "induces an internal chemical pressure that systematically modulates" γ and β.

**Alternatives.** Disorder, Te vacancies or carrier changes.

**Standard practice.** c(x) from the (00l) positions, which the authors have (P-12).

**Strongest reading.** Smaller Se on Te sites would plausibly contract the lattice.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV.A, Summary
- **Would settle it:** c(x) and a(x) for the measured crystals.
- **Summary:** Chemical pressure is asserted without any lattice parameter against x.

## Group C summary

- Verdicts: 0 Supported, 3 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
