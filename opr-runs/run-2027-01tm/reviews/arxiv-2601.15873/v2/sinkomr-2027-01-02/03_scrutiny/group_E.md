# Group E: superconducting modulation and model

### E-01: gap modulation outside cores and at zero field

**Claim (verbatim).** "spectroscopic signatures, such as modulations of the superconducting gap and coherence-peak intensity, are also observed both outside vortex cores … and in the Meissner state of BFCA" (p. 6)

**Internal evidence.** Fig. S12b's leading edge wiggles by about 0.2 meV: on the positive side the bumps are about 1.4 nm apart, on the negative side about 2 nm, against λ ≈ 1.30 nm. Fig. S13 is a different, underdoped film (x ≈ 0.045), near impurities; Δl varies from about 3.65 to 4.35 meV and its FFT has a modest, several-point-wide bump at 0.49 Å⁻¹, called a sharp peak. One line cut each.

**Alternatives.** Impurity-induced inhomogeneity; leading-edge shifts from overlapping core-state tails.

**Standard practice.** P-2, P-5: a 2D gap map with its Fourier transform, in the film used for the vortices.

**Strongest reading.** Gap features vary with position, with some weight near Q in an underdoped film.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S12, S13
- **Would settle it:** zero-field Δ(r) maps on the optimally doped film.
- **Summary:** Gap variation is shown; a periodic modulation at Q in the studied films is weakly shown.

### E-02: node-centred vortices keep the zero mode by symmetry matching

**Claim (verbatim).** "the mirror-odd symmetric ∆Q(x) with x = 0 matches the vortex order parameter |∆(r)|eiθ in symmetry … preserving the integer-quantized CdGM bound states and MZMs" (p. 7)

**Internal evidence.** |Δ(r)|e^{iθ} is odd under inversion r → -r, but not odd under the mirror x → -x, which takes e^{iθ} to -e^{-iθ}. Fig. S14b does keep a zero level. The reviewer's lattice version reproduces it (Topic 5).

**Alternatives.** The zero mode survives because one flux quantum with a gapped bulk carries an odd number of zero modes, whatever the registry: it also survives at d = λ/4 once fermion doubling is removed (E-03).

**Standard practice.** P-15.

**Strongest reading.** In the model a zero level remains for a node-centred vortex.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S14b; SM Sec. 7
- **Would settle it:** the lattice Hamiltonian and doubling treatment used.
- **Summary:** The zero mode survives, but not for the symmetry reason given.

### E-03: dislocations remove the zero mode and destroy integer quantization

**Claim (verbatim).** "the resulting symmetry mismatch can induce phase dislocations [58-62], introducing phase discontinuities that destabilize the integer quantization sequence and remove the zero-energy modes" (p. 7)

**Internal evidence.** Fig. S14c has levels near ±0.05, ±0.19, ±0.22, ±0.28Δ: not a half-odd ladder (which would be 1:3:5), so the model does not reproduce the conventional class. The dislocation is inserted by hand.

The reviewer rebuilt the SM Sec. 7 Hamiltonian (90×90 sites, stated parameters; Topic 5). With the momentum operator discretized as sin k and no doubler removal, every zero level is fourfold (four Dirac cones) and the core levels reproduce Fig. S14 to within about 0.01Δ: (a) ±0.212, (b) ±0.298, (c) ±0.051, ±0.179, ±0.211. With a Wilson term that gaps the three extra cones, the same d = λ/4, dislocated case has a core zero mode (|E| = 0.0004Δ, shared with the edge partner), at 90×90 and 130×130, and for ΔP from 0.08 to 0.22 (|E| ≤ 0.0021Δ).

**Reply from the paper.** p. 7 and SM Sec. 6 call the model phenomenological and qualitative, not self-consistent. That caveat concerns how the modulation is put in, not the lattice; it does not cover a result that depends on extra Dirac cones. Panels (a) and (b) are reproduced with or without the Wilson term; only panel (c), with its ±0.05Δ pair, singles out the doubled lattice.

**Alternatives.** The authors' lattice treatment may differ; it is not stated, but the numerical match to the doubled version is close.

**Standard practice.** P-15.

**Strongest reading.** In a model with four copies of the Dirac cone, the inserted dislocation splits the zero levels.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S14; SM Sec. 7
- **Would settle it:** rerunning the authors' Kwant code with a Wilson term.
- **Summary:** The zero-mode removal reproduces as a fermion-doubling effect and disappears when doublers are removed.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
