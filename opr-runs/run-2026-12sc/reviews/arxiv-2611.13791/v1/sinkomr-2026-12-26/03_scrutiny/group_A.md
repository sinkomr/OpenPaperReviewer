# Group A: Device, design and model

### A-01: 33-resonator honeycomb array

**Check.** Fig. 1c shows the lattice; the site maps of Figs. 2, 4, 6 and 7 all carry 33 sites (18 on the edge sublattice, 15 on the other, 42 nearest-neighbour bonds, counted from the site positions).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c-e; paper: Table I
- **Summary:** Micrograph and all site maps show the 33-site honeycomb array.

### A-02: Lattice hosting edge states

**Claim (verbatim).** See registry.

**Internal evidence.** A triangular zigzag flake of this size has a sublattice imbalance of 3. The reviewer's tight-binding check gives three states at 3.405 GHz localized entirely on the majority sublattice; with J′/J = 0.13 and J″/J = 0.045 they move to 3.381–3.383 GHz and keep a sublattice polarization of 0.99–1.00. The simulated map of Fig. 2g (digitized polarization 0.97) and the NV map of Fig. 4f agree.

**Literature.** Zigzag flat edge modes of photonic graphene are described as topological in the literature [C-006].

**Alternatives.** Boundary states from unequal edge-site frequencies; the ghost resonators are designed to prevent this, and the measured NV state sits on the designed sublattice.

**Standard practice.** No topological invariant is computed, and J′ breaks the chiral symmetry; the word "topological" is used in the field's loose sense for these states.

**Strongest reading.** The designed lattice has three edge-sublattice states, and measurements show edge-sublattice weight.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2g, 4f; C-006
- **Summary:** Edge-sublattice states follow from the geometry and are seen; no protection is demonstrated or needed.

### A-03: Internal quality factors

**Claim (verbatim).** See registry.

**Internal evidence.** A linewidth of about 10 MHz at 3.4 GHz matches Q ≈ 300. No data show the temperature dependence. App. A gives Qi = 5.9×10⁴ for one single resonator at 20 mK (1/QL = 1/Qc + 1/Qi gives QL = 746.9 against the quoted 747.2).

**Alternatives.** Loss from the unshielded environment is named but not tested.

**Strongest reading.** Q ≈ 300 in the measurement cryostat; a similar single resonator exceeds 10⁴ at 20 mK. "Temperature-independent" is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II; paper: App. A, Fig. 5
- **Would settle it:** Q against temperature over 5–6 K.
- **Summary:** Values are consistent, but temperature independence is asserted without data.

### A-04: Linear regime

**Check.** No power sweep or frequency shift against power is shown, at either the VNA power or the −8 dBm used for NV imaging, although the film has a Kerr nonlinearity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II
- **Would settle it:** A resonance against drive power up to the powers used.
- **Summary:** Linearity is stated without data.

### A-05: Calculated spectrum agrees

**Check.** Read from Fig. 1f at 300 dpi, calculated and measured peak positions agree to about 10 MHz over 3.22–3.69 GHz; amplitudes differ, which the paper states and attributes. The paper does not say whether ω0 and J were adjusted to the data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f
- **Summary:** Peak positions agree closely; amplitude differences are acknowledged.

### A-06: Scattering-matrix formula

**Claim (verbatim).** See registry.

**Internal evidence.** With Eqs. 3 and 5, take one mode and one port at resonance: G = 1/(−iκ/2) = 2i/κ, so iKGKᵀ = −2κe/κ. Eq. 4 then gives S11 = −1 − 2κe/κ (κe the loss rate into that port, κ the total), whose magnitude exceeds 1 for a passive device: up to 2 with two equal ports, up to 3 if one port dominates. S = 1 + iKGKᵀ gives 1 − 2κe/κ, as it should.

**Alternatives.** A different phase convention would change the sign of the whole expression, not of one term.

**Standard practice.** The identity term does not enter S21 or δS, so no plotted result depends on it.

**Strongest reading.** The transmission elements are right; the reflection elements as written are not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 3-5
- **Would settle it:** Correct the sign to S = 1 + iKGKᵀ (or state the convention that makes Eq. 4 hold).
- **Summary:** Sign error in the identity term; transmission results unaffected.

### A-07: LSM signal proportional to mode weight

**Check.** The Sherman–Morrison step and first-order δS (Eqs. D2–D6) were redone and hold, with the small caveat that the expansion D4 of a non-Hermitian matrix needs left eigenvectors, not Hermitian conjugates. The result assumes an isolated mode and a probe on one site; the paper states both, and treats non-locality and degeneracy separately.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The derivation holds under its stated single-mode, single-site assumptions.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-05, A-07
- Registry changes made in this phase: none
