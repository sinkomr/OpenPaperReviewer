# Phase 3: Group F, Quantifying the coupling

### F-01: Value of the coupling

**Claim (verbatim).** "Combining these values in Eq. (1) gives … = 0.10(1) GPa−1." (Sec. IV.C, Eq. 11)

**Internal evidence.** Recomputed with V0 = 10.193×7.725×13.510/4 = 266 Å³ [24]: 2×2.66e-28×2.40e-5/(0.8 meV) = 0.100 GPa^-1. V0 is not given in the paper. Sensitivities (reviewer calculations): the quantum correlator change (XYZ chain, 0.854 against 0.80) with J4 = 0.135 meV gives 0.086, with J = 0.5 meV [28] gives 0.093. A J1 strain term with log-derivative ratio r changes it to 0.10/(1+0.23 r): 0.081 for r = +1, 0.13 for r = -1.

**Literature.** (1+δ)J̃4 = 1.6×0.5 meV = 0.8 meV matches [28] [C-003]; 1.6×4×0.135 = 0.86 meV with [25].

**Alternatives.** J1 and anisotropy striction (E-02).

**Standard practice.** A systematic uncertainty for the model (P-2).

**Strongest reading.** An effective J4-only coefficient of 0.10 GPa^-1; the true ∂lnJ4/∂pb is known to perhaps ±30% or worse.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 11; C-003
- **Would settle it:** A measurement or calculation of ∂J1/∂p_b and ∂D/∂p_b.
- **Summary:** The arithmetic is right for a J4-only classical model; the ±0.01 omits the model assumptions, which move the value by tens of percent.

### F-02: Joint ultrasound-striction analysis

**Claim (verbatim).** "A simultaneous analysis of ultrasound and striction data allows us to quantify the strength of magnetoelastic coupling." (Abstract)

**Internal evidence.** Eq. (11) uses only dilatometry and literature J. Ultrasound enters through room-temperature v22 (for c22) and Eq. (19), which assigns all of Δv22 to the second-derivative term, although the paper says that term does not reproduce the field dependence.

**Standard practice.** A joint fit of both data sets to one model (P-12).

**Strongest reading.** Striction gives an effective first-derivative coupling; ultrasound gives a rough curvature estimate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. 11, 19
- **Would settle it:** Fit ΔL(H) and Δv(H) together with stated parameters and uncertainties.
- **Summary:** The first-derivative coupling comes from striction alone; ultrasound supplies c22 and an order-of-magnitude curvature that rests on an unreproduced term.

### F-03: Volume derivative and Bloch

**Claim (verbatim).** "about half of the Bloch value." (Sec. IV.C, p.9 (Eq. 12: -1.5 to -2.1))

**Internal evidence.** With K = 15.0 GPa (Cu chloride, confirmed [C-007]) 0.10 GPa^-1 gives 1.5; -2.1 needs K ≈ 21 GPa (19 with 0.11). The Co chloride value could not be opened (C-008, C-009). The assumption on p_a is said to be supported by c-axis data, which say nothing about a. Chloride moduli are applied to a bromide.

**Literature.** Bloch's law was not opened (C-011).

**Alternatives.** A significant ∂J4/∂p_a changes the volume derivative in either direction.

**Standard practice.** a-axis dilatometry; a bromide bulk modulus (P-2).

**Strongest reading.** ∂lnJ4/∂lnV is of order -1 to -2 if a-axis stress is irrelevant.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.C, IV.E; C-007
- **Would settle it:** Measure a-axis striction and cite a measured K for Cs2CoBr4.
- **Summary:** The volume derivative assumes J4 does not respond to a-axis stress, which was not measured; the quoted range is not reproducible from the values checked.

### F-04: Smaller than Bloch law

**Claim (verbatim).** "The strength of magnetoelastic coupling for the b-direction, where it can be quantitatively analyzed, is somewhat smaller than given by Bloch’s law." (Sec. V, p.12)

**Internal evidence.** Depends on F-01 and F-03. With the sensitivities of F-01 (0.081-0.13 for r = ±1) and K = 15-17 GPa the volume exponent spans about 1.2-2.2, still below 10/3, but a-axis response is unbounded.

**Strongest reading.** Probably smaller than Bloch's value, under stated assumptions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 12
- **Would settle it:** As F-03.
- **Summary:** The estimate is below Bloch only under the J4-only and a-axis assumptions; the conclusion states a volume-law comparison as a b-direction result.

### F-05: Bound on susceptibility term

**Check.** (1.9)²×(5 T)²×1 µB/T /(2×19.3 GPa×266 Å³) = 8.1e-5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 14-18
- **Summary:** Recomputed: about 8e-5 at 5 T for χ = 1 µB/T, below 1e-4.

### F-06: Large curvature

**Claim (verbatim).** "The implication is that in Cs2CoBr4 the curvature of J̃4 is much larger than its slope." (Sec. IV.D, p.11)

**Internal evidence.** 2×19.3 GPa×0.10 GPa^-1×7e-4/2.4e-5 = 112. A J ∝ r^-10 bond would have a slope of 10, but the measured slope corresponds to about 2.

**Alternatives.** Other couplings and anisotropy strain (which the paper mentions).

**Strongest reading.** A second-derivative effect of this size is needed if only J4 contributes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.D
- **Would settle it:** As F-02.
- **Summary:** Order 100 follows only if all of Δv22 is the second-derivative term, which the paper says does not reproduce the data in detail.

### F-07: No J4 trace along c

**Claim (verbatim).** "Fig. 3 shows no trace of the J4 response seen along b, even at a 1 % level." (Sec. IV.E, p.11)

**Internal evidence.** c-axis steps of about 4e-7 to 5e-7 occur at the same transitions; nothing separates a 1% J4 part from them. The shapes differ, which bounds a J4 part only at roughly the 5-10% level.

**Alternatives.** Cancellation between J4 and J1/J5 or anisotropy terms.

**Standard practice.** A decomposition with an error bar.

**Strongest reading.** The c-axis curve does not look like the b-axis one; a J4 admixture above roughly 10% is unlikely.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3
- **Would settle it:** Fit c-axis data with a term proportional to the b-axis curve and quote its bound.
- **Summary:** 1% of the b response is 2.4e-7, several times smaller than the structured c-axis signals, so such an admixture cannot be excluded.

### F-08: c33 softening mechanism

**Claim (verbatim).** "The observed effect is therefore likely due to the firstderivative term, which is consistent with its negative sign, i.e., with the observed field-induced softening of the lattice [39, 53]." (Sec. IV.E, p.11)

**Internal evidence.** The text argues from the size of the second term and the negative sign of the first. The first term is negative in absolute value, but the field-induced change depends on how the bond susceptibility of J1 or J5 changes with field, which is not computed. Eq. (16), H²χ, holds for J4 as the only scale and does not give it. A reviewer exact diagonalization (zigzag ladder, 12 and 16 sites, J1 only) gives a J1 bond susceptibility of 0.031-0.035 at zero field, 0.11-0.18 at intermediate fields and 0.005 deep in saturation: by itself it would harden, not soften, the mode between the two ends. Fig. 7: c33 is -3.0e-4 at 6 T and -3.7e-4 at 9 T; the paper assigns the saturated-phase slope to doublet admixture (F-09). On curvature, c33 shift ≈0.5 of c22, J1/J4 = 0.45 and a J1 correlator change about half that of J4 imply a J1 log-curvature about 2-3 times the J4 value of Eq. (19), not ten times.

**Literature.** Ref. [54] decomposes c33 in DTN into both terms [C-005].

**Alternatives.** Anisotropy (D) strain terms through admixture of the upper doublet, which the paper mentions for the residual slope; second-derivative terms of weaker bonds with negative sign.

**Standard practice.** Evaluate both terms against field (P-12).

**Strongest reading.** The first-derivative term is a candidate, notably near transitions; its assignment to the whole softening is not shown.

**Severity.** The assignment is hedged ("likely") and appears in neither abstract nor conclusion; Sec. V (p.12) states only that the velocity changes are comparable along both axes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 13-16, Fig. 7, Sec. IV.E
- **Would settle it:** Compute the J1, J5 and anisotropy bond susceptibilities for c-axis strain against field and compare with Fig. 7.
- **Summary:** Neither the sign nor the size argument establishes the assignment: the relevant bond susceptibility is not computed, and the curvature needed for the other term is overstated.

### F-09: Doublet admixture

**Claim (verbatim).** "The field-induced admixing of the higher-energy Co2+ Kramers doublet must also play a role, as it alone can account for the residual velocity slope in the pseudospin-saturated phase." (Sec. IV.E, p.11)

**Internal evidence.** The saturated-phase slope is real (Fig. 7); the attribution is not computed.

**Alternatives.** Residual quantum fluctuations in an XYZ magnet; cell or transducer background.

**Strongest reading.** Something beyond J4 static correlations acts in the saturated phase.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.E
- **Would settle it:** SU(4) or single-ion calculation of the slope.
- **Summary:** No calculation shows that admixture produces the slope or its size.

### F-10: DTN velocity comparison

**Check.** [54]: Δv/v = 7e-4 between 0 and above 12.6 T [C-005]; [14]: 0.022% length change [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-005; C-004
- **Summary:** [54] gives a 7e-4 increase and [14] a striction of order 2e-4.

### F-11: Cs2CuCl4 volume derivative

**Check.** 5.7/4.75 = 1.20 [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-007
- **Summary:** [52] gives dJc/dV = 5.7 K with Jc = 4.75 K, a ratio of -1.2.

## Group F summary

- Verdicts: 3 Supported, 5 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
