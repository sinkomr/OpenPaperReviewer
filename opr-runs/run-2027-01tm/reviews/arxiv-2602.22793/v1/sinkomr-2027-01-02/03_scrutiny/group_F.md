# Phase 3: Group F, Pairing state and model

### F-01: Single-band instabilities excluded

**Claim (verbatim).** "all symmetry-allowed single-band superconducting instabilities in M T Si are inconsistent with the experimental observations of the fully gapped superconducting state with spontaneous TRS breaking" (Sec. III b)

**Internal evidence.** D2h has only one-dimensional irreps, so a single instability cannot break TRS with strong SOC; with weak SOC the allowed TRS-breaking triplet states have point nodes [27, 56]; nonsymmorphic symmetry adds no multicomponent order parameter [60].

**Literature.** Loop-supercurrent order with on-site pairing, which can break TRS with a full gap, requires a multidimensional irrep besides enough symmetry-related sites [C-004]. It is therefore not an exception for zone-centre order in this point group.

**Alternatives.** Two irreps that are accidentally nearly degenerate would need fine tuning and generically give two transitions, not one instability. The paper does not discuss this. Multiband states are outside a single-band statement and are taken up under F-02.

**Standard practice.** Symmetry classification of the allowed instabilities, which is what is given (P-10).

**Strongest reading.** As written: no single symmetry-allowed instability of D2h is both fully gapped and TRS breaking, given that the data show both (C-01 is provisional).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III b; C-003; C-004
- **Summary:** The one-dimensional irreps of D2h support the exclusion; accidental near-degeneracy is not discussed.

### F-02: INT state as unique ground state

**Claim (verbatim).** "we identify an internally antisymmetric non-unitary triplet pairing state as the unique ground state consistent with the experimental phenomenology" (Abstract; Sec. III b; Sec. IV)

**Internal evidence.** The state is chosen by eliminating single-band options (F-01) and then proposing INT. No gap equation, free energy or interaction model is solved, so "ground state" is not derived; Hund's coupling is named without a calculation. The claim also rests on TRS breaking, which C-01 leaves provisional.

**Literature.** The INT fit to (Ta,Nb)OsSi describes it as "most likely" [C-002], not unique. Multiband s + is states also break TRS [C-003]; in D2h this needs a first-order or a second transition [C-003], which the present data do not exclude, since they do not fix the onset (C-04).

**Alternatives.** s + is or s + id mixtures; conventional s-wave with a non-superconducting origin of the ZF signal. The paper excludes none by measurement or calculation.

**Standard practice.** Compare the candidates against the data and estimate which is favoured (P-10).

**Strongest reading.** INT pairing is a symmetry-allowed candidate compatible with a nodeless TRS-breaking state.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III b; C-002; C-003
- **Would settle it:** A free-energy comparison of candidates, and probes that separate them (spontaneous magnetization direction, impurity response, two-gap search).
- **Summary:** INT is one candidate; alternatives are not excluded and no energetics are computed.

### F-03: Sublattice channel alone is gapped

**Claim (verbatim).** "we find that only the sublattice-based pairing ˆ = κ0 ⊗ (d · s)(isy ) ⊗ (iσy ) ⊗ τ0 yields a fully gapped quasiparticle spectrum" (Sec. III b)

**Internal evidence.** Rebuilding the model (F-07) with µ = 3t and the stated η, the gap was evaluated on the normal-state Fermi contour of the whole (ky,kz) zone. At Δ0/t = 0.02 and 0.005 the chain and node channels have zeros (min gap/Δ0 = 0.0000) while the sublattice channel does not vanish (minimum 0.047 Δ0 at 0.005; at 0.02, close to the transition of F-06, the minimum is below 0.001 Δ0 on a fine grid). The paper shows no spectrum for the other channels. The choice is inter-sublattice, while the text motivates INT as on-site, inter-orbital pairing; the two should be reconciled.

**Strongest reading.** Within this model and parameter set, the claim holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. 14–16, Fig. 5
- **Summary:** Reproduced for the three antisymmetric choices in the weak-pairing regime.

### F-04: INT reconciles isotropy with TRS breaking

**Claim (verbatim).** "This inter-orbital triplet state intrinsically breaks time-reversal symmetry while maintaining a fully open quasiparticle gap, thereby reconciling thermodynamic isotropy with the spontaneous internal fields detected by µSR" (Sec. IV)

**Internal evidence.** The INT state is nonunitary: η = (1, e^{iπ/4}, 0)/√2 gives |q| = sin(π/4) = 0.71, so the nonunitary branches scale as √(1 ± |q|) = 1.31 and 0.54, a ratio of 2.4, on degenerate bands. In the rebuilt model the lowest gap on the Fermi contour, at Δ0/t = 0.005, is 0.05 Δ0 at minimum, 0.13 at the 5th percentile, 0.33 median and 0.54 at the 95th percentile (similar at 0.4t, which matches Fig. 5(c)). No heat capacity or λ(T) is computed from the model.

**Literature.** The INT fit to the OsSi relatives reproduces a single-gap-like heat capacity with |q| = 0.03 [C-002], a regime far from the one used here.

**Alternatives.** A small |q| and a different model could give a nearly single gap; that is not what is shown.

**Standard practice.** Compute Cel(T) and λ⁻²(T) from the proposed state and compare with Figs. 1(f) and 2(d).

**Strongest reading.** A nodeless INT state can break TRS; whether it reproduces the observed single isotropic gap is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5, Eqs. 14–16; C-002
- **Would settle it:** That calculation, with |q| fitted.
- **Summary:** The paper's own model gives a strongly anisotropic gap, and its η implies two very different gaps.

### F-05: Majorana surface modes

**Claim (verbatim).** "Based on Bogoliubov–de Gennes calculations, we further demonstrate that this state supports Majorana surface modes" (Abstract; Fig. 5(d))

**Internal evidence.** An 80-layer slab built from the model at Δ0 = 0.4t has states at |E| ≈ 0.005 Δ0 at kz = 0, localized at the surfaces, so the zero-energy crossing of Fig. 5(d) is reproduced. At Δ0 ≤ 0.02t the model has a nonzero Chern number (F-06, this review's calculation), which by bulk–boundary correspondence implies chiral Majorana edge modes. At the Δ0 ≈ 0.4t of the figure the Chern number is zero, so that invariant does not protect the plotted crossing. The parameters are chosen by hand (µ = 3t), not fitted to the DFT bands; the model is two-dimensional; and Δ0 is not stated.

**Alternatives.** In the material, terms absent from the minimal model could change the phase.

**Standard practice.** A Wannier-based BdG calculation, or a model fitted to DFT, with the protection identified (P-9).

**Strongest reading.** This two-dimensional model, in this pairing state, has Majorana edge modes. Nothing is calculated for TaPtSi's own bands.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(d), Eqs. 14–19
- **Would settle it:** The same calculation on the DFT-derived Hamiltonian with symmetry-breaking perturbations.
- **Summary:** Surface modes follow in a hand-parameterized 2D model, not in a calculation for TaPtSi.

### F-06: Intrinsic topological nature

**Claim (verbatim).** "establishing its intrinsically topological nature" (Abstract, after F-05; Sec. IV)

**Internal evidence.** The paper offers surface states of the minimal model and computes no invariant. This review computed one. The model splits into two decoupled κz = ±1 blocks. For Δ0 = 0.005t, 0.01t and 0.02t each block has Chern number of magnitude 4 (total 8), by an adaptive Wilson-loop integration, cross-checked at 0.01t and 0.02t on a 1600 × 1600 link-variable grid. At 0.03t one block has 2 and the other 0; at Δ0 ≥ 0.04t, including the 0.4t that matches Fig. 5(c), both are 0. So the model's state is topologically nontrivial in the weak-pairing regime, which is the relevant one if the hoppings are of order 0.1–1 eV and the gap about 0.6 meV (an assumption: t is not given). The figure's surface states were computed outside that regime, and the paper does not show the transition.

**Literature.** "A time-reversal-breaking superconductor can be topological in 2D but not in 3D" in the gapped classification [C-011]. TaPtSi is three-dimensional, so a 2D result carries over only as a weak or crystalline invariant, which has to be shown.

**Alternatives.** The material's multiband Hamiltonian may give a different invariant, or a trivial one.

**Standard practice.** State the symmetry class and dimension, compute the invariant, show bulk–boundary correspondence (P-9).

**Strongest reading.** The INT state of the paper's two-dimensional minimal model is topologically nontrivial at weak pairing. For TaPtSi this is a proposal, not a determination.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. 3, 14–16, Fig. 5; C-011
- **Would settle it:** The invariant for a DFT-based three-dimensional BdG Hamiltonian.
- **Summary:** The 2D model is topological at weak pairing (this review's Chern number), but no invariant is given and nothing establishes it for TaPtSi.

### F-07: Minimal model reproduces hourglass

**Claim (verbatim).** "The resulting dispersion of the minimal model explicitly reproduces the characteristic hourglass profile along the ky direction, as shown in Fig. 5(a)" (Sec. III b)

**Internal evidence.** The ky dependence of Eq. 3, with the constant (m1+m2)/2 outside κz as in Eq. 14 and µ = 3t subtracted, reproduces Fig. 5(a) (1.15 and −0.85 at ky = 0, −1.9 near 0.63π) and the bulk gaps of Fig. 5(b). Two printed equations do not: Eq. 4 multiplies the constant by κz, and Eq. 15 as printed gives ta(1 + cos ky) σxτz + ta sin ky σyτz, against ta(1 − cos ky) σxτz − ta sin ky σyτz in Eq. 3. Taken literally, Eqs. 14–15 give a different spectrum and a zero Chern number. The BdG panel matches Δ0 ≈ 0.4t, which the paper does not state.

**Strongest reading.** The figures follow from Eq. 3 plus the constant of Eq. 14; these are typographical errors in the equations.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 3, 4, 14, 15, Fig. 5(a–c)
- **Would settle it:** Correct Eqs. 4 and 15 and state Δ0.
- **Summary:** Fig. 5(a) is reproducible, but not from Eqs. 4 or 15 as printed, and Δ0 is not given.

## Group F summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02, F-06
- Registry changes made in this phase: none
