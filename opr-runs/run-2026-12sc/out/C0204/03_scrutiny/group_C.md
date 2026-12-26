# Group C: Simulation and agreement

### C-01: Simulated couplings

**Claim (verbatim).** "From simulation, the flux coupled to the SQUID loop inductor is 0.14Φ0 per fluxon in the left and right moats, 0.147Φ0 for the center moat, and -0.043Φ0 for the Pearl vortex" (Sec. III, p. 4)

**Check.** Inverting measured Ic gives 0.145 (d), 0.264 (e, simulated 0.28), 0.415 (g, simulated 0.427) Φ0. Layer thicknesses, penetration depth and solver settings are not given, so the run cannot be repeated (P-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** Couplings agree with values inverted from measured Ic; solver inputs are unstated.

### C-02: Agreement of simulation and data

**Claim (verbatim).** "The simulated and measured results agree very well, which confirms that pinned vortex does indeed have a significant influence on the SQUID." (Sec. III, p. 4)

**Internal evidence.** Recomputed from the simulated couplings: model minus-measured magnitudes are d 0.6, e 5.1, f 3.5, g 3.9, h 7.4, i 0.0 µA. The vortex effect (h-g, 18 µA) is many times the quoted 1-2 µA.

**Alternatives.** The residuals exceed the quoted uncertainties in several states and are all of one sign (measured at or above model), so a small systematic (L, Ic or couplings) remains; no simulation uncertainty is given.

**Strongest reading.** As written, "very well" meaning about 2% of Ic.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Fig. 3b
- **Summary:** Six states agree to within 7.4 µA (1.9%) with no fitted flux.

### C-03: Validation of the field solver

**Claim (verbatim).** "to validate the three-dimensional field-solver calculation of the coupling of fluxons trapped in moats and as Pearl vortices to superconducting circuits." (Sec. IV, p. 6)

**Internal evidence.** Six Device 1 states agree within 7.4 µA. The vortex coupling inferred from data is -0.038 to -0.053 Φ0 against -0.043 simulated.

**Literature.** The abstracts of refs. 26 and 40 report earlier electrical validation of moat couplings [C-002, C-003].

**Alternatives.** Only one circuit and one off-moat position are tested; Device 2 is not simulated.

**Strongest reading.** As written, read as a demonstration on one circuit primitive, which the sentence before it names.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-002; C-003
- **Summary:** Supported for Device 1 and one vortex position, to about 2% of Ic.

## Group C summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
