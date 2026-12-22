# Group D: model

### D-01: BdG Hamiltonian as printed

**Claim (verbatim).** "The Bogoliubov-de Gennes Hamiltonian for the slab model takes the form" (p. 5, Eq. 11)

**Internal evidence.** The lower-right block is printed as H_norm(kx,ky). A BdG matrix needs -H_norm*(-k) there. This review diagonalised the printed form with the paper's parameters (Nz = 25, constant pairing 5): the smallest |E| near the Fermi crossings is about 0.003, so no gap opens; the corrected form gives 5.0. The gapped spectra of Figs. 4-6 are reproduced with the corrected form (05_methods.md), so this is a misprint.

**Literature.** Standard construction; not separately sourced.

**Alternatives.** A different Nambu basis would need it to be stated; none is.

**Standard practice.** P-24.

**Strongest reading.** The intended Hamiltonian is the standard one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (11), Figs. 4-5
- **Would settle it:** the corrected equation or the code.
- **Summary:** As printed the equation gives no superconducting gap; evidently a misprint.

### D-02: decay lengths

**Claim (verbatim).** "We set 𝐿𝑑 = 26 and 𝐿𝑑 = 34 for 5QL Bi2Te3 and 7QL Bi2Te3" (p. 5)

**Internal evidence.** No basis is given. Ld is different for the two thicknesses, although a decay length set by the material would be the same; with these choices the top-layer gap stays near a quarter of the interface value in both. The pairing amplitude in meV and the broadening η are not stated.

**Literature.** Ref. 18 [C-011], cited for the decaying gap, assumes a proximity function plotted in its Fig. 1(b) and says its concrete form is unknown; it supplies neither the tanh form nor values of Ld for this system.

**Alternatives.** Not applicable.

**Standard practice.** State and vary free parameters (P-26).

**Strongest reading.** These are adjustable values chosen for the simulations.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (12), p. 5; C-011
- **Would settle it:** the fitting rule and the spectra for a range of Ld.
- **Summary:** Per-thickness parameter choice with no stated basis.

### D-03: model trend with chemical potential

**Check.** This review's rebuild of the slab model (05_methods.md) reproduces outer peaks near 0.64-0.66 and inner features near 0.34-0.38 with the inner weight falling as μ rises, as in Figs. 4 and 5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4(c-h), 5(c-h)
- **Summary:** The stated trend is a reproducible property of the model.

## Group D summary

- Verdicts: 1 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-03
- Registry changes made in this phase: none
