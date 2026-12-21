# Group C: Coherence length, penetration depth and critical-field analysis

Recomputations in this group were made with the paper's own inputs (Φ0 = 2.0678e-7 G cm², CGS). They are listed in 07_verification.md. Benchmark values for Nb are from Alekseevskii et al., arXiv:2506.01330, full text (C-006, Table III): ultrapure Nb T_c = 9.22 K, H_c(0) = 1990 Oe, ⟨H_c2(0)⟩ = 4160 Oe, H_c1(0) = 1860 Oe, κ0 = 0.702, λ_L = 34.3 nm, ξ0 = 47.0 nm, ⟨v_F²⟩^½ = 6.3e7 cm/s.

### C-01: BCS coherence length of 1220 Å

**Check.** Eq. 6 with the stated v_F = 1e8 cm/s, 2Δ = 3.5 k_B T_c and T_c = 8.2 K gives ξ0 = ħ v_F/(πΔ) = 169 nm, not 122 nm. The printed step ξ·T_c ≈ 1 μm K is a rounding of 1.38 μm K, and 122 nm follows only from the rounded 1 μm K. The benchmark for ultrapure Nb is ξ0 = 47.0 nm with v_F = 6.3e7 cm/s (C-006), so the stated v_F is 1.6 times, and the resulting ξ 2.6 times, the benchmark values. The BCS formula for ξ0 holds for a clean metal; the paper's own later analysis (C-03, C-06) and its depressed T_c describe a dirty sample, where ξ is shorter, not longer, than ξ0 (P-4, P-15, P-17, P-26). The paper's "typical value for LTSC's" is loosely true across LTSC but is not the right comparison for Nb.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs 6-8, p. 15-17 (recomputed); C-006
- **Would settle it:** the Fermi velocity of the sample from a transport or specific-heat measurement.
- **Summary:** The stated inputs give 169 nm, not 122 nm; both exceed the 47 nm of the pure-Nb benchmark.

### C-02: "21 Å" difference

**Check.** The difference between ξ(T_cJ) = 1430 Å and ξ = 1220 Å is 210 Å, not 21 Å (p. 17). A factor of 10 arithmetic slip. The comparison with "bulk pure Nb" is also not a comparison with pure Nb, since 1220 Å is the paper's own estimate (C-01) and the pure-Nb benchmark is 470 Å (C-006).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 17, Eqs 8-10 (1430 − 1220)
- **Would settle it:** the corrected subtraction.
- **Summary:** The difference is 210 Å by the paper's own numbers, and neither length is a pure-Nb value.

### C-03: ξ(T = 2 K) = 187.5 Å from H_c2 = 15 kOe

**Check.** The numerical step of Eq. 13 is not printed. With H_c2 = 15 kOe, ξ = [Φ0/(2π H_c2)]^½ = 148 Å, and 129 Å if the factor (1 − T/T_c) of Eq. 12 is applied to ξ². Neither is 187.5 Å. The value is used later (κ = 535.94/187.5 = 2.858, an arithmetic that is right given the inputs). Using 15 kOe (B-05) as given, the value does not reproduce (P-4, P-17).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-05
- **Basis:** paper: Eqs 12-13, p. 18 (recomputed)
- **Would settle it:** the printed numerical step of Eq. 13 with its inputs.
- **Summary:** The paper's formula and H_c2 give 148 Å (129 Å with the temperature factor), not 187.5 Å.

### C-04: ξ_J(2 K) = 1248 Å from H_c2J

**Check.** With H_c2J = 199.25 Oe, [Φ0/(2π H_c2J)]^½ = 1285 Å, and 1118 Å with the temperature factor. The paper's 1248 Å is within 3 % of the first value, which is within the precision of a hand calculation. The quantity is a length derived from a field that is itself read from a loop (B-06); the Ginzburg-Landau meaning of an upper critical field for a Josephson network is not discussed, so ξ_J is a rescaling of H_c2J (P-4, P-17).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: Eq. 14, p. 18 (recomputed)
- **Would settle it:** the printed numerical step of Eq. 14.
- **Summary:** Arithmetic agrees to about 3 % with the simple formula; whether it is a coherence length of the network is not argued.

### C-05: λ0 = 535 Å as the mean of 600 Å and a tabulated value

**Check.** Eq. 15 with n_s = 1e22 cm⁻³ gives 532 Å with e in esu, not 600 Å (the paper writes e = 1.6022e-19 C into a CGS formula). The tabulated Nb value of 470 Å is taken from Table 2. Averaging a free-electron estimate with a tabulated value has no physical basis, though the average (600 + 470)/2 = 535 is arithmetically right. For comparison, the Nb benchmarks are λ_L = 34.3 nm (C-006) and 29.1 nm (C-007, abstract only), well below both inputs (P-4, P-15, P-17).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 15, Table 2, p. 19 (recomputed); C-006; C-007
- **Would settle it:** a measured λ(0) for the sample, from the low-field M(T) or a surface-impedance measurement.
- **Summary:** The average is right arithmetically; one of its inputs is mis-computed and the average itself has no physical meaning.

### C-06: Very small differences from pure Nb

**Check.** The paper gives no pure-Nb values for κ, ξ or λ in the text (they are cited to [38] and [36]). The result κ = 2.858 is compared by the paper with pure Nb as "very small differences". Pure Nb has κ0 = 0.70 at T_c, rising to κ1 = 1.48 at T = 0 (C-006, Table III), against 2.86 here: a factor of 2 to 4. The paper's ξ = 187.5 Å (18.8 nm) is 2.5 times shorter than the pure-Nb ξ0 of 47 nm. Both ratios differ from the benchmark by more than a factor of 2 (P-15, P-26).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 18, p. 19; C-006
- **Would settle it:** a table of the paper's and the pure-Nb λ, ξ and κ side by side.
- **Summary:** κ = 2.86 is 2 to 4 times the pure-Nb value; the differences are not "very small".

### C-07: Defects have no impact whatsoever on the superconductivity

**Check.** The argument is Eq. 5, an energy of a coherence volume. Recomputing it with the paper's inputs (n = 1e22 cm⁻³, Δ = 1 meV, E_F = 5 eV, ξ = 1000 Å) gives 2.0 eV, not 1.0 eV. In any case the comparison U ≫ Δ says that the volume holds many pairs; it says nothing about whether a defect changes the order parameter locally. The paper's own results point the other way: it attributes a depression of T_c by 1.05 K to dissolved Cu (A-07, p. 19-20), a point defect effect, and its coherence length (C-03) is far shorter than the clean-metal value, which is what impurity scattering does. That T_c, H_c1 and J_c of Nb depend on interstitials, dislocations and grain boundaries is general knowledge, not something I checked in a source (P-8, P-14, P-17).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 5, p. 7-8 against p. 19-20
- **Would settle it:** the same samples before and after an anneal that changes the defect density, with the superconducting properties compared.
- **Summary:** The energy estimate does not address defects, is off by a factor of 2, and the paper itself attributes its T_c depression to a defect effect.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 5 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (C-02), C-03 (C-06), C-05 (C-06)
- Registry changes made in this phase: none
