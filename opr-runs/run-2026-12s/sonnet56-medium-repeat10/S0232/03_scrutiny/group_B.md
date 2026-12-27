# Group B: Skyrmionium observation

### B-01: skyrmioniums seen in three dimensions

**Claim (verbatim).** "skyrmioniums manifest in three dimensions as double-core cylindrical mz = −0.5 contours" (p. 3)

**Internal evidence.** Fig. 2a shows a nested mz = −0.5 surface over 72 nm, and Fig. 2b one slice with a ring texture. So the reconstructed volume contains such an object. No scattering data, residuals or repeat reconstruction show that the data require it.

**Literature.** The paper takes its method from [21]. The arXiv version of [21] [C-001] calls its output a "mean scattering feature reconstruction", states that no portion of the sample looks exactly like it, that many such volumes can minimise the objective, and that free parameters usually outnumber data points, with a free-energy term added to the fit. The present paper says none of this.

**Alternatives.** (a) A feature favoured by the free-energy regularizer or by the initial guess: not excluded. (b) Poor depth information: with q0 = 0.0052 Å⁻¹ and ±10° rotation the largest longitudinal wavevector sampled is q0 sin 10° ≈ 9×10⁻⁴ Å⁻¹, so variation along the field finer than a few hundred nanometres is essentially unconstrained by the data (Topic 1). The object is shown over 72 nm. (c) A closed three-dimensional texture such as a hopfion, which the paper says looks alike in 2D: the surface is shown only over 72 nm.

**Standard practice.** Phantom validation at this geometry, several seeds and h values, and fit residuals (P-23, P-24, P-25).

**Reply for the authors.** [21] validated the method with phantoms at an even smaller angular range (5.8°) and found reasonable agreement for two of three [C-001]. That comparison was of averages and defect densities, not of individual objects or their positions along the field, and no phantom is shown here.

**Strongest reading.** A free-energy-regularized volume consistent with the SANS data contains a skyrmionium-like object. It is a plausible local texture for the sample, not an image of a particular one.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2; paper: Supp. p. 2–4; C-001
- **Would settle it:** Independent reconstructions (different seeds, h and regularization weight), plus phantoms with and without skyrmioniums under ±10°/±5° sampling.
- **Summary:** The object is in a model-regularized reconstruction; the data are not shown to require it.

### B-02: separation of inner and outer skyrmions

**Claim (verbatim).** "inner and outer contours represent opposite topological charge skyrmions separated by a distance equal to the characteristic skyrmion diameter for the system—approximately 140 nm" (p. 3)

**Internal evidence.** Fig. 2a has no scale bar, so the separation cannot be read from it. q0 = 0.0052 Å⁻¹ gives a helical period 2π/q0 = 121 nm and a triangular-lattice spacing 4π/(√3 q0) = 140 nm. The quoted 140 nm equals the lattice spacing, not necessarily a measured contour separation or a core diameter.

**Literature.** Not needed.

**Alternatives.** The number may be carried over from the diffraction peak.

**Standard practice.** A measured separation with scale bar and uncertainty (P-5, P-20).

**Strongest reading.** The object's size is of the order of the lattice spacing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; paper: Supp. p. 2
- **Would settle it:** The contour separation measured on the reconstruction, with a scale bar.
- **Summary:** 140 nm matches the lattice spacing from q0; no separation is measured in a figure.

### B-03: zero net charge

**Check.** A core and surroundings with the same mz separated by one reversed ring gives Q = 0, and the slice value 0.006 (Fig. 2 caption) agrees. The integration boundary and other depths are not stated. This applies to the reconstructed object (see B-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The reconstructed slice has Q close to zero, as its geometry implies.

### B-04: width of the skyrmionium

**Check.** Fig. 2c spans about 15–300 nm, about twice the 140 nm lattice spacing. No boundary criterion is given, so "roughly" is as precise as it gets.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted span is about twice 140 nm.

### B-05: symmetric double peaks

**Claim (verbatim).** "Symmetric double-peak structures characterize the transition between opposite in-plane spin rotations when traversing the boundary between inner and outer skyrmions with opposite topological charge." (p. 3)

**Internal evidence.** Read from Fig. 2c, the exchange curve has three maxima, about 0.28, 0.34 and 0.36 (±0.02) at 60, 130 and 215 nm. They are not symmetric about the centre of the trace, and the free-energy curve is also uneven.

**Literature.** Not needed.

**Alternatives.** An off-centre line cut or an irregular object.

**Standard practice.** Mark the boundaries on the trace (P-5).

**Strongest reading.** The exchange density has several maxima across the object.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Would settle it:** The line cut plotted with mz on the same axis.
- **Summary:** The trace has three unequal maxima and is not symmetric as described.

### B-06: locations of energy minima

**Claim (verbatim).** "Local minima coincide with locations where the skyrmion polarity is reversed, while a global minimum is observed only at the core of the skyrmionium." (p. 3–4)

**Internal evidence.** The free-energy minima are near 30, 85, 172 and 260 nm, with the lowest, about −0.47, near 172 nm. mz is not plotted on the same axis, so coincidence with polarity reversal cannot be checked. The energy axis has no units.

**Literature.** The free energy is the regularizer minimised in the reconstruction [C-001], so its minima are not an independent observation.

**Alternatives.** Structure imposed by the energy model.

**Standard practice.** Overlay mz and state units (P-13, P-25).

**Strongest reading.** The reconstructed energy density is lowest near the middle of the trace.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-001
- **Would settle it:** mz and energy density on one axis, with units.
- **Summary:** A central minimum is visible; the link to polarity reversal cannot be checked.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
