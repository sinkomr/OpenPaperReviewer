# Group A: Framework and definitions

### A-01: Parallel locking along B20 rotation axes

**Check.** Point group 23 forces spin parallel or antiparallel to k on the ⟨100⟩ and ⟨111⟩ axes, and a linear k·σ-type term is radial everywhere. Off the axes the cubic terms allowed for point group T break radiality [C-002], so 'all directions' holds only as k→0, which the sentence's context states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4; C-002
- **Summary:** Symmetry argument holds in the small-k limit.

### A-02: NECD = 1 for the Γ-point Weyl fermions

**Claim (verbatim).** "resulting in an NECD of 1 (the largest possible value) over the entire iso-energy surface enclosing the Weyl fermion" (Introduction, p. 4)

**Internal evidence.** Symmetry fixes the direction of ⟨σ⟩, not its length, and Eq. (1) includes the length. I rebuilt the SI Section 2 Hamiltonian (spin-1 L ⊗ spin-1/2, ħv = 1 eV·Å fitted to the Fig. S2 radii, λ = 0.05 eV, zero of energy at the quartet); it reproduces Fig. 1c (response 0.958, 0.862, 0.754 at α = 10, 20, 30). In it, the Kramers-Weyl band has k̂·⟨σ⟩ = 0.35 at k = 0.001 Å⁻¹ (exactly 1/3 at k = 0, because it is a J = 1/2 doublet), 0.73 at 0.05, 0.92 at −0.2 eV (k = 0.143) and 0.98 at k = 0.3 Å⁻¹. The outer Weyl band has 1.00.

**Literature.** The cited symmetry work concerns the direction of radial textures [C-002].

**Alternatives.** Strongest reply: 'normalized' means the direction cosine. Fig. 1c supports that usage (its integrated |NECD| is 1.00 at α = 0; in my rebuild the cosine gives 1.00 and k̂·⟨σ⟩ gives 0.97), but Eq. (1) is written with σ. The real orbital content may differ from the model; no DFT |⟨σ⟩| is given.

**Standard practice.** A metric built on k̂·⟨σ⟩ needs the magnitude from calculation (P-8, P-9).

**Strongest reading.** The spin is parallel or antiparallel to k near Γ, so the direction cosine is ±1; in the model Eq. (1) itself gives 1.00 on the outer Weyl band.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Section 2 Hamiltonian with Eq. (1)
- **Would settle it:** Tabulate DFT |⟨σ⟩| on both cones versus energy.
- **Summary:** The direction locks as claimed, but in the paper's k·p model Eq. (1) gives 1/3 to below 1 on the Kramers-Weyl band; 1 holds for the direction cosine.

### A-03: Electron chirality as k·σ

**Claim (verbatim).** "electron chirality, defined as proportional to k · σ for linear bands in the non-relativistic limit" (Introduction, p. 3)

**Internal evidence.** Imported definition.

**Literature.** Miki et al. define electron chirality from γ⁵; its non-relativistic form is (1/2mc)ψ†(p↔·σ)ψ with the momentum operator p, and for Bloch states a matrix element of p·σ over the cell [C-003]. That is not crystal momentum k̂ times ⟨σ⟩.

**Alternatives.** For a model in which p is proportional to k the two coincide in form; for d-p bands in RhSi this is not shown.

**Standard practice.** State the approximation that replaces p by ħk.

**Strongest reading.** k·σ is a proxy for electron chirality in a linear-band model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** A calculation of ⟨p·σ⟩ beside k̂·⟨σ⟩ for RhSi.
- **Summary:** The cited definition uses the momentum operator; k·σ is a model proxy.

### A-04: |NECD| = cos(deviation angle)

**Claim (verbatim).** "The spin deviation angle is calculated as the angle between the actual spin state and a spin state with perfect parallel SML, and the absolute value of NECD, |NECD|, is equal to cos(spin deviation angle)." (Results, p. 13)

**Internal evidence.** Eq. (1) gives NECD = k̂·⟨σ⟩ = |⟨σ⟩| cos θ. Setting |NECD| = cos θ assumes |⟨σ⟩| = 1. The measured polarizations are of order 0.1 (Fig. 3d) and are used only as a ratio, so the length is never measured. The paper's own model gives |⟨σ⟩| = 0.92 on the Kramers-Weyl band at −0.2 eV (claim A-02). Fig. 1c's integrated |NECD| also follows cos θ, not Eq. (1) with its length (my rebuild: 1.00 against 0.97 at α = 0). Table 1's cos values are arithmetically right (cos 38° = 0.79, cos 40° = 0.77).

**Literature.** Miki et al. define a density that carries magnitude and momentum matrix element [C-003].

**Alternatives.** None needed; this follows from Eq. (1).

**Standard practice.** Either measure an absolute polarization, which spin-ARPES does poorly, or state that the quantity is a direction cosine (P-4).

**Strongest reading.** cos θ is the direction cosine between spin and momentum.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (1), p. 13, SI Section 2
- **Would settle it:** Rename to a direction cosine, or supply |⟨σ⟩| from DFT and propagate it.
- **Summary:** cos θ equals NECD only if |⟨σ⟩| = 1, which is neither measured nor true in the paper's own model.

### A-05: Never quantified before

**Check.** Spin textures of chiral crystals have been measured (Te, PtGa) [C-002, C-001], but I found no earlier report of an electron-chirality value from data in the sources opened. The search was limited.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Summary:** No earlier chirality value found in a limited search.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-04
- Registry changes made in this phase: none
