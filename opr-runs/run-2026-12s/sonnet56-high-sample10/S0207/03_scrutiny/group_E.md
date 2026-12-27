# Group E: Energy analysis

### E-01: the zone-centre magnon splitting energy

**Claim (verbatim).** "This results in an energy difference given by ΔE αβ = hΔfαβ = ΔEmagnons = 2.6 x 10⁷ eV" (p. 5)

**Internal evidence.** Calculation: Fig. 2b gives Δf ≈ 1.07 − 0.14 = 0.93 ± 0.04 THz (reading uncertainty). ΔE = hΔf = (4.136 × 10⁻¹⁵ eV s)(0.93 × 10¹² s⁻¹) = 3.8 × 10⁻³ eV = 3.8 ± 0.2 meV. The printed value is 2.6 × 10⁺⁷ eV = 26 MeV. A dropped minus sign would give 2.6 × 10⁻⁷ eV, still 15000 times too small. No sign change reproduces the number.

**Literature.** The 1.07 THz and 140 GHz modes are measured [C-001].

**Alternatives.** Typographical error in exponent and mantissa.

**Standard practice.** Recompute (P-11, P-13).

**Strongest reading.** The splitting is about 3.8 meV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b, p. 5; C-001; C-016
- **Would settle it:** correcting the value.
- **Summary:** The paper's own frequencies give 3.8 meV, not 2.6 × 10⁷ eV.

### E-02: the gyromagnetic factor

**Claim (verbatim).** "γ = 2π x 2.8 MHz/kOe is the gyromagnetic factor [21-30]" (p. 7)

**Check.** The electron value γ/2π is 28 025 MHz/T [C-016], that is 2.8 MHz/Oe or 2800 MHz/kOe. The printed unit is 1000 times too small. Moreover, with h (not ħ) the factor 2π should not appear: the energy is h(γ/2π)H. None of [21–30] was needed for, or checked as a source of, the printed unit.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-016; paper: p. 7
- **Would settle it:** correcting the unit and redoing the energy.
- **Summary:** The unit is wrong by a factor of 1000 and the 2π is misplaced.

### E-03: Planck's constant

**Claim (verbatim).** "h = 4.3 x 10⁻¹⁵ eVs is Planck’s constant" (p. 7)

**Check.** h = 4.135 667 696… × 10⁻¹⁵ eV s exactly [C-016]; the printed value is 4% high.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-016
- **Would settle it:** using 4.136 × 10⁻¹⁵ eV s.
- **Summary:** Planck's constant is 4.136 × 10⁻¹⁵ eV s.

### E-04: the magneto-optical energy formula

**Claim (verbatim).** "ΔEM-O = γhΔλΔH/λLaser = 1.1 x 10⁷ eV [41-50], which yields ΔEM-O = 1.6 x 10⁷ eV." (p. 7)

**Internal evidence.** Calculation with the paper's own inputs: γh = (2π × 2.8 × 10⁶ s⁻¹/kOe)(4.3 × 10⁻¹⁵ eV s) = 7.57 × 10⁻⁸ eV/kOe. Times ΔH = 5.2 kOe: 3.93 × 10⁻⁷ eV. Times Δλ/λ = 400/532 = 0.752: 3.0 × 10⁻⁷ eV. The paper prints 1.1 × 10⁺⁷ and 1.6 × 10⁺⁷ eV: two values for one expression, neither matching the mantissa, both of the wrong sign of exponent. With the correct γ and h but the same form (keeping 2π): 2.9 × 10⁻⁴ eV. Without the spurious 2π: 4.5 × 10⁻⁵ eV.

**Literature.** No derivation is given. The cited works opened ([43], [44], [49], [50]) do not show this expression in their abstracts or, for [44], text; the others in the range were not all opened.

**Alternatives.** The expression multiplies a Zeeman-like energy by the ratio of a shift near 7 μm to a laser wavelength of 532 nm, two unrelated quantities, so it has no evident physical meaning.

**Standard practice.** Derive the expression and check the arithmetic (P-3, P-13).

**Strongest reading.** None: the formula as written gives 3 × 10⁻⁷ eV and no justification.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 7; C-016
- **Would settle it:** a derivation of the energy from a stated Hamiltonian, with correct constants.
- **Summary:** The paper's own inputs give 3 × 10⁻⁷ eV, not either printed value, from an underived expression.

### E-05: energy variation of order 10⁷ eV

**Claim (verbatim).** "Quantitative analysis shows that the associated magneto-optical energy variation is on the order of 10⁷ eV" (Abstract)

**Internal evidence.** 10⁷ eV is 10 MeV, a nuclear energy scale, from a 5 mW visible laser and a 0.5 T field. The formula behind it gives 3 × 10⁻⁷ eV (E-04), more than 13 orders of magnitude less. The same exponent appears on pp. 1, 5 and 7, so it is not one isolated misprint.

**Literature.** Photon energy of the laser is 2.3 eV.

**Alternatives.** A systematically dropped minus sign. That reading gives 10⁻⁷ eV, which still differs from the paper's mantissas, and which contradicts E-06.

**Standard practice.** Order-of-magnitude check (P-11, P-13).

**Strongest reading.** None; even the sign-corrected value is not an established energy of the system.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Abstract, p. 7; C-016
- **Would settle it:** a corrected calculation.
- **Summary:** The printed energy is impossible and does not follow from the paper's formula.

### E-06: comparable to the magnon energy scale

**Claim (verbatim).** "The observed energy shift demonstrates that the magneto-optical energy variation is comparable in magnitude to the magnon energy scale" (p. 8)

**Internal evidence.** The paper's formula gives 3 × 10⁻⁷ eV (E-04). The magnon energy the paper names for comparison, ΔE_magnons (p. 5), is the zone-centre splitting, 3.8 meV (E-01): 13 000 times larger. The two-magnon energy the paper measures, 1400 cm⁻¹ = 174 meV, is larger still. With the correct γ the formula would give 0.3 meV, still more than ten times below the splitting, though within a factor of two of the lower mode alone (0.14 THz, 0.58 meV). That reading needs a corrected input and a different comparison quantity, and the formula has no physical basis (E-04).

**Literature.** NiO spin-wave energies reach about 117 meV [C-013].

**Alternatives.** One might compare the 74 cm⁻¹ Raman displacement (9.2 meV) with the splitting instead. That is not the paper's ΔE_M-O, and the displacement itself is not established (D-05).

**Standard practice.** Compare like quantities (P-10, P-13).

**Strongest reading.** None.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 5, p. 7, Fig. 2b; C-016; C-013
- **Would settle it:** a correct energy estimate compared with a stated magnon energy.
- **Summary:** By the paper's own formula the energy is four orders of magnitude below the magnon scale.

### E-07: the shift as a measure of coupling strength

**Claim (verbatim).** "with the magnitude of the wavelength shift serving as a quantitative measure of the interaction strength." (Summary)

**Internal evidence.** No relation between Δλ and any coupling constant is given beyond E-04.

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** A model linking observable to coupling (P-10).

**Strongest reading.** A larger shift would mean a larger response, if the shift were established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: p. 9
- **Would settle it:** a derivation relating shift to a magneto-optical coefficient.
- **Summary:** No model connects the shift to a coupling strength.

## Group E summary

- Verdicts: 0 Supported, 0 Partially Supported, 1 Unsupported, 6 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-04
- Registry changes made in this phase: none
