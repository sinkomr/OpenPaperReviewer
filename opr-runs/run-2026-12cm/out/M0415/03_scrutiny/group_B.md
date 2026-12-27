# Group B: Transport analysis of Sample A

### B-01: Sample A transport

**Claim (verbatim).** "the electron mobility increases from 922 cm² V⁻¹ s⁻¹ at 298 K to approximately 1800 cm² V⁻¹ s⁻¹ at 10 K." (p. 9, Fig. 2a, Table I)

**Internal evidence.** R_s = 1/(q n mu) gives 283 ohm/sq (298 K) and 144 ohm/sq (10 K), matching 283 and 143. Density is flat near 2.4e13.

**Literature.** Not needed.

**Alternatives.** Single-field van der Pauw analysis assumes one carrier channel; a flat n(T) gives no sign of a second.

**Standard practice.** No uncertainty or field stated; a note.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2, Table I
- **Summary:** Sheet resistance, density and mobility are mutually consistent.

### B-02: IR and DIS excluded

**Claim (verbatim).** "These results indicate that neither interface roughness nor direct dislocation scattering alone can explain the substantial mobility degradation in Sample A." (p. 11, Fig. 2a)

**Internal evidence.** Fig. 2a shows IR near 2.0e4 and DIS near 3.9e4 cm^2/Vs. Delta = 0.53 nm and Lambda = 9 nm are stated without a measurement; AFM gives a surface RMS of 0.43 nm only. The IR-limited value scales roughly as 1/Delta^2 and depends strongly on Lambda, so an 11x gap needs those bounds. The paper's own introduction says the result depends critically on the buried-interface morphology.

**Literature.** The dislocation strain-field theory [35] exists for 2DEGs [C-005].

**Alternatives.** Rougher buried interfaces or a shorter Lambda would raise IR scattering. With the roughness [18] fitted (about 0.52 nm, 4.1 nm) it found 6980 roughness-limited at 10 K [C-001], still well above 1800, so the exclusion may well hold; the paper does not show it.

**Standard practice.** Parameter sensitivity is needed.

**Strongest reading.** With the assumed inputs, IR and DIS are not limiting.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 11, Fig. 2a
- **Would settle it:** Section S2, and a measured buried-interface roughness with its sensitivity.
- **Summary:** The model and its inputs are in unsupplied Section S2, and the roughness parameters are assumed, not measured at the buried interface.

### B-03: Alloy scattering dominates

**Claim (verbatim).** "Instead, the experimental mobility is primarily constrained by alloy-disorder scattering, as evidenced by the close proximity of the dashed-blue curve (Fig. 2a) to the measured low-temperature plateau." (p. 11, Fig. 2a)

**Internal evidence.** Proximity is built in: V0 was chosen (30 eV) to reproduce the data. Between the GaN channel and the Sc-containing barrier are 2 nm AlN and 1.5 nm GaN (Fig. 1a). Estimate: kappa = sqrt(2 m* dEc)/hbar with m* = 0.3 m0 and dEc = 2 eV (assumed) is 4.0 nm^-1, so |psi|^2 falls by exp(-2 kappa x 2 nm) = 1e-7 across the AlN alone. The estimate fails if the AlN is discontinuous or if electrons occupy the 1.5 nm GaN layer next to the barrier; the paper examines neither.

**Literature.** Casamento et al. [18] report that a 2 nm AlN interlayer minimises alloy scattering in AlScN/GaN, leaving interface roughness as the low-temperature limit [C-001].

**Alternatives.** Interface roughness with other parameters; charged impurities or interface charge (not modelled); carriers in the 1.5 nm GaN interlayer or a mixed AlN layer (Fig. 1c peaks near 80 % Al), neither claimed nor calculated by the paper; a regrowth or template channel; other inhomogeneity.

**Standard practice.** A band diagram and a spacer-thickness series are the usual tests (P-11).

**Strongest reading.** Sample A has a temperature-independent scattering mechanism far stronger than the authors' IR and dislocation estimates; its identity is not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, Fig. 2a; C-001
- **Would settle it:** A Schrodinger-Poisson wavefunction for the actual stack with the computed barrier overlap, and control samples varying the AlN thickness.
- **Summary:** The alloy curve sits near the data because its potential is free, and the 2 nm AlN plus 1.5 nm GaN spacer is not accounted for.

### B-04: 30 eV potential

**Claim (verbatim).** "an effective alloy scattering potential of approximately 30 eV is required" (p. 11)

**Internal evidence.** No equation or inputs are in the main text. V0 enters as V0^2 times a penetration factor, so it depends exponentially on the spacer treatment.

**Literature.** Casamento et al. note that a potential this far above band offsets points to a limitation of the model [C-001]; reported AlGaN values are about 1.8 eV [C-003].

**Alternatives.** A wrong penetration factor or a wrong mechanism both inflate V0.

**Standard practice.** Inputs needed.

**Strongest reading.** A large fitted number is needed within an unstated model.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 11
- **Would settle it:** Section S2 with all inputs; the fitted V0 as a function of the assumed conduction offset.
- **Summary:** The alloy-scattering expression, composition, penetration factor and barrier mass are not given.

### B-05: V0 implies inhomogeneity

**Claim (verbatim).** "This extraordinarily large effective potential points to strong local potential fluctuations tied to alloy inhomogeneity within the Sc-containing barrier." (p. 11)

**Internal evidence.** 30 eV is about 15 times the AlScN/GaN conduction offset of 2 eV used in [18].

**Literature.** Casamento et al. suggest the model limitation may lie in Sc d-orbital perturbations beyond the Born approximation [C-001], an explanation the paper does not discuss.

**Alternatives.** Model breakdown; penetration underestimate; a different scatterer.

**Standard practice.** A forward calculation is needed.

**Strongest reading.** The standard short-range alloy model fails for this sample.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 11; C-001
- **Would settle it:** A scattering calculation using the measured domain geometry and composition.
- **Summary:** A potential above any band offset signals that the model does not describe the structure; it does not identify inhomogeneity.

## Group B summary

- Verdicts: 1 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: see registry 'Depends on' lines
- Registry changes made in this phase: none
