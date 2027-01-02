# Phase 3: Group E, numerics and bond nematicity

### E-01: Psi ground state

**Claim (verbatim).** "Numerical calculations establish that the high-field ground state is a quantum-fluctuation-stabilized Ψ-type SS rather than the V-type." (Sec. IV, p. 17; Sec. II E, p. 12)

**Internal evidence.** No iDMRG data are in the main text. The energy difference is said to be of sixth order, so convergence in bond dimension and width decides the result; W = 6 and W = 9 disagree and no third width is mentioned.

**Literature.** iPEPS to D = 5 gives Ψ for Jxy/Jz ≤ 0.4 with D ≥ 2 [C-003]. A 2D DMRG study of the same model draws the high-field coplanar phase with parallel canted spins on two sublattices (V-type) [C-004]; the paper does not discuss it as conflicting.

**Alternatives.** Cylinder-geometry or convergence selection.

**Standard practice.** Energy difference against bond dimension and width (P-12).

**Strongest reading.** Available iPEPS work favours Ψ at this anisotropy; the question is model-level and not tested experimentally.

**Severity (Phase 7).** Minor: Sec. II E (pp. 12-13) rests the result also on the independent iPEPS work [25], which was checked and gives Ψ for Jxy/Jz ≤ 0.4 with D ≥ 2 [C-003], and explains the W = 6 result. What remains is to word the statement as 'favour' and to discuss the DMRG result; no other conclusion depends on it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II E; C-003; C-004
- **Would settle it:** The supplement's energies against bond dimension at W = 6, 9, 12.
- **Summary:** Ref. [25] supports Ψ for the model, but the paper's own iDMRG evidence is not available and an earlier DMRG study reports V.

### E-02: why V was previously favoured

**Claim (verbatim).** "Semiclassical and cluster mean-field treatments resolve this small splitting in favor of V [23, 24]" (Sec. II E, p. 12)

**Literature.** [23] uses DMRG [C-004]; the cluster mean-field article (Phys. Rev. Lett. 112, 127203) reports the V-type (0-coplanar) state for easy-axis anisotropy [C-005].

**Standard practice.** Cite the article and describe [23] as DMRG.

**Strongest reading.** Earlier work, including a DMRG study, found V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004; C-005
- **Would settle it:** Correct the attribution.
- **Summary:** Ref. [23] is a 2D DMRG study, not a semiclassical or mean-field one, and Ref. [24] is the erratum of the cluster mean-field article.

### E-03: calculation reproduces phase diagram

**Check.** Fig. 5(a,b) show the same dome and isentrope shapes. The statement is 'broadly'; the calculated map has visible numerical structure at low temperature and low field, and the low-field crossover is not examined.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a,b)
- **Summary:** Dome, high-field minimum of the isentropes and saturation side agree qualitatively.

### E-04: calculated two-peak structure

**Claim (verbatim).** "At h = 2.84 and 2.86, which are close to the high-field boundary of the UUD phase, the ch(t) curves exhibited a two-peak structure consistently with the experimental data plotted in Fig. 5(c)." (Sec. II E, p. 14; Fig. 5(c,d))

**Internal evidence.** At h = 2.86: sharp peak near t = 0.035 (1.15 K) and hump near t = 0.063 (2.1 K), separation about 0.95 K; data at 19.4 T: 1.07 and 1.55 K, 0.48 K. At h = 2.84 (18.65 T) the features (about 1.75 and 2.2 K) match 19.0 T. A rounded hump is not the signature of a three-state Potts transition. h = 2.50 is 16.4 T, compared in the text with 18 T although Fig. 5(c) shows 17.0 T.

**Alternatives.** Finite bond dimension rounding.

**Standard practice.** Bond-dimension dependence (in SI, unavailable).

**Strongest reading.** Both show two features near the upper end of the plateau.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(c,d)
- **Would settle it:** Convergence of both features with bond dimension.
- **Summary:** The pattern is similar, but at h = 2.86 the calculated upper feature is a broad hump with twice the measured separation.

### E-05: rounded anisotropy

**Claim (verbatim).** "a rounded value that lies within the range 0.07–0.08 reported for this compound and does not alter the physics of the strong easy-axis limit" (Sec. II E, p. 14)

**Internal evidence.** The sentence can be read as saying the rounded 0.1 lies within 0.07-0.08; it does not. Jxy is 33 % larger than fitted (0.1/0.075), and the paper puts the nematic scale at order Jxy.

**Standard practice.** Repeat one cut at α = 0.075.

**Strongest reading.** The easy-axis regime is retained.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 14
- **Would settle it:** One cut at α = 0.075.
- **Summary:** 0.1 is outside 0.07-0.08 and no calculation at the fitted value is shown.

### E-06: bond-nematic phase from simulations

**Claim (verbatim).** "Finite-temperature tensor-network simulations establish this high-field regime as a bond-nematic phase, formed by the melting of the diagonal and off-diagonal orders of the high-field SS." (Introduction, p. 4; abstract; Sec. II E; Fig. 5(e-g))

**Internal evidence.** Evidence shown: one snapshot at h = 2.86, t = 0.05 with horizontal bonds stronger (Fig. 5(f)). No nematic order parameter against temperature or field, no bond-dimension study, no other initial states in the main text. In Fig. 5(g) (t = 0.032, labelled UUD), the six bonds at the central down site are two dark-red horizontal bonds and four pink diagonal ones; the same pattern repeats on the other up-down horizontal bonds. A three-sublattice UUD state is invariant under 120° rotation about that site, so all six must be equal. Either the low-temperature state is not the UUD state described, or the ansatz or optimisation imposes a preferred (horizontal) direction. The rendering's lighting darkens horizontal rods somewhat (compare Fig. 5(e)), far less than the dark-red to pink contrast in (g). Matched against the colour bar under Fig. 5 (approximate, shading included), the up-down bonds in (g) are about -0.054 to -0.060 horizontal and -0.014 to -0.031 diagonal; in (f) about -0.048 to -0.056 and -0.028 to -0.033. The contrast is at least as large in (g) as in (f).

**Literature.** Refs. [38, 39] concern three-state nematicity in other models and materials and are not evidence about this calculation; [40] is unpublished.

**Alternatives.** Directional bias of the tensor-network update or unit cell; incomplete convergence.

**Defence (Phase 7).** (1) Rotation symmetry might stay broken in the up-up-down state (coexisting order). The paper neither says nor allows for this: it calls the t = 0.032 state UUD, draws UUD as three-fold symmetric (Fig. 1(c)) and describes a three-state Potts line into it; the preference would then not mark an intermediate regime, nor survive only where the supersolid has melted. (2) The abstract says 'potential' and the summary 'putative', with further study called for. The Introduction says 'establish', Sec. II B and Fig. 3(c) present the phase as identified, and the hedged wording rests on the same snapshot, so it is not a supported narrower form. (3) The supplement may hold an order parameter and convergence checks; it was not available, hence Medium confidence.

**Standard practice.** Order parameter for C3 breaking against t with bond-dimension scaling, showing it vanishes in the UUD and PM states (P-3, P-12).

**Strongest reading.** The calculation gives two specific-heat features and, at one temperature between them, direction-dependent transverse bond correlations; it also shows direction dependence where there should be none.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(g); paper: Fig. 5(f)
- **Would settle it:** Bond energies of all three directions against t at h = 2.86 for several bond dimensions and random initial states.
- **Summary:** The state labelled UUD in Fig. 5(g) already favours the same bond direction as the 'nematic' state, so the anisotropy does not identify a separate bond-nematic regime.

### E-07: nematic as remnant of the Psi state

**Claim (verbatim).** "It thus constitutes the composite order left behind when the superfluid coherence of the Ψ-SS melts" (Sec. II E, p. 15; Sec. III, p. 16; Introduction, p. 3)

**Internal evidence.** Derivation: the √3×√3 orders sit at wavevectors ±K, and a 120° rotation about a site maps each of K and -K onto itself (modulo a reciprocal vector), so it preserves every sublattice label. Each bond direction then contains A-B, B-C and C-A bonds equally. Uniform (q = 0) composites of the condensates, |ψ_K|² and |ψ_-K|², are rotation scalars. The statements that Ψ 'breaks the C3 rotational symmetry' (p. 3) and that nematic order 'partially breaks' the C3 'inherent to the Ψ-SS phase' (p. 16) confuse the Z3 choice of sublattice (a translation) with lattice rotation. The domain-wall mechanism is deferred to unpublished work.

**Literature.** Ref. [25] uses 'C3 lattice symmetry' for the sublattice imbalance of the Ψ state [C-003]; that is not the rotation a bond nematic breaks.

**Alternatives.** Spontaneous rotation breaking by a fluid of oriented domain walls would be an independent order, not a remnant of the Ψ state; it is not demonstrated.

**Standard practice.** Identify the composite order parameter explicitly.

**Strongest reading.** A bond-nematic order, if it existed, would be a new spontaneous symmetry breaking, not a vestige of Ψ order.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1(d); paper: p. 3; paper: p. 16
- **Would settle it:** Write the composite operator in terms of the Ψ order parameter and show its transformation.
- **Summary:** A three-sublattice Ψ state keeps the lattice C3 rotation, so it has no broken rotation symmetry for a bond-nematic order to inherit.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-06, E-07
- Registry changes made in this phase: none
