# Group E: Emergent O(2) symmetry and criticality

### E-01: Proximity to a QCP could drive the response and the O(2) symmetry

**Claim (verbatim).** "We suggest that enhancement of the response and its observed near O(2) symmetry could both be driven by proximity of the localized moments to a quantum critical point where the dimer excitation gap closes and gives place to incommensurate helical order." (Abstract)

**Internal evidence.** The proposed mechanism (Sec. 4.7, Eq. 9) is that incommensurability δ_c washes out the in-plane Ising term t when δ_c > (4/π)√(t/J_yy(Q*)). The criterion is never evaluated: J_yy(Q*) is not given and no number for the margin appears. The inputs conflict. (i) δ_c = 0.077 comes from the measured peak at 0.577; the model's own exchange maximum and nesting vector are at 0.48 (Fig. 4), a distance of 0.02 from the half-integer, and the required J_yy scales as 1/δ_c², so the model's own δ_c needs about (0.077/0.02)² ≈ 15 times more curvature (my calculation). (ii) The anisotropy parameters used for the susceptibilities are D^γ/(J2d²ρ) = {0.088, −0.034, 0.0076} (p. 9), which have D_a/D_c = 11.6; the source, Scott et al. [C-003], fixes D_a ρ ≈ 2.2 against D_c ρ = 0.19 (constraint D_a = 2.92 D_c − 1.92 D_b, D_bρ = −0.85, D_cρ = 0.19). An a–c splitting of that size is of the same order as the b-to-plane splitting, not 1/34 of it. The paper sets D_a = D_c by hand and says the parameters "were extracted through fits to higher energy phenomena … which we suspect are largely unaffected" (p. 11). (iii) Eq. 9 is the field theory of the ordered state (max J̃ > Δ1/2), whereas the paper assumes the system is still gapped (p. 9). (iv) "Proximity to the QCP" is not measured: no Δ1 from the spectrum, no field, pressure or temperature dependence of the gap. The paper itself notes the isotropy "could be a limitation of experimental resolution" (p. 11).

**Literature.** Pokrovsky–Talapov scaling [47] and the RG of [46] are cited for the criterion; neither was opened (records checked only).

**Alternatives.** (a) An accidentally small D_a − D_c at low energy. (b) A crystal-field ground doublet that is XY-like. (c) Limited resolution of M_a/M_c (1.0 ± 0.2, B-02). Nothing in the paper excludes these.

**Standard practice.** A mechanism for an observation is normally accompanied by a test with a different observable, e.g. the dependence on pressure, where the paper cites the AFM order at higher pressure [51].

**Strongest reading.** Incommensurability can in principle wash out an in-plane Ising term, and the paper shows the form of the criterion; it does not show that UTe2 satisfies it. The wording "We suggest … could" is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 9, p. 9, p. 11, Fig. 4; C-003
- **Would settle it:** the numerical value of J_yy(Q*) and of t for the model's own δ_c, and the dependence of the in-plane anisotropy on pressure or field.
- **Summary:** The criterion is not evaluated, the model's own δ_c is about four times smaller and the source's D_a/D_c is 11.6; the paper words it as a suggestion.

### E-02: In-plane anisotropy more than 30 times smaller than out-of-plane

**Claim (verbatim).** "The low-temperature anisotropy between a and c, parametrised by t, is more than 30 times smaller than the out-of-plane anisotropy, parametrised by ∆1 , in agreement with INS data" (p. 11)

**Check.** 42.5/1.25 = 34 and 5.5/0.16 = 34.4, so "more than 30" follows from the quoted numbers (my calculation). The numbers are the low-temperature limit of the anomalous part of the inverse susceptibility from Refs. 42 and 48; the paper notes that the uniform susceptibility along a is about four times that along c, so the ratio is of the non-Curie–Weiss part only, which depends on the subtraction of a Curie–Weiss fit. The values were not rederived here. The "agreement with INS data" is loose: the INS ratio is M_c/M_a = 1.0 ± 0.2 (B-02), which would also agree with a ratio of 5 or 10. The anisotropy parameters of the same source give an in-plane splitting of the order of the out-of-plane one (E-01).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11; C-003
- **Would settle it:** the Curie–Weiss subtraction and the resulting 1/χ_anom values shown for a, b, c.
- **Summary:** The ratio 34 follows from the quoted values; "in agreement with INS" is only qualitative and the source's own D^γ differ.

### E-03: Values of Δ1 and t in meV

**Claim (verbatim).** "≈ 42.5 mol/emu ∼ 5.5meV and t = … ≈ 1.25 mol/emu ∼ 0.16 meV in the low-temperature limit, where we have assumed an underlying spin-1/2 magnetic moment of 2µB to estimate the corresponding energies."

**Check.** The conversion E = λ N_A μ² with μ = 2 μ_B = 1.855 × 10⁻²⁰ emu gives 5.50 meV and 0.16 meV (my calculation), as stated. The energy scale goes as μ²: for the moment of 1 μ_B that an S = 1/2, g = 2 spin has, the values are 1.37 and 0.04 meV. The text does not say why 2 μ_B is assumed for a spin-1/2 moment (g ≈ 4, or the moment of the S = 1 dimer). The ratio is independent of it. The absolute Δ1 is not compared with any measured energy, and the INS peak is at ≈ 1 meV, so with Δ1 = 1.4 meV the system would sit much closer to the gap-closing condition than with 5.5 meV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11
- **Would settle it:** a stated justification of the 2 μ_B and the uncertainty on Δ1.
- **Summary:** The conversion reproduces; the absolute energies depend on the assumed moment squared (a factor of 4).

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 depends on B-02 and E-03; F-group inputs use the O(2) assumption
- Registry changes made in this phase: none
