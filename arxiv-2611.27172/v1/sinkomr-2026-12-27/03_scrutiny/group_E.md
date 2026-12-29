# Group E: Interpretation and significance

### E-01: field-level manifestation of hydrodynamic memory

**Claim (verbatim).** "These findings reveal a field-level manifestation of hydrodynamic memory in fluctuating low-Reynolds-number flows" (Abstract)

**Internal evidence.** Rests on the slow decay (B-08), the sustained correlations (B-04) and the model (C-01, C-03). None isolates a memory effect.

**Literature.** Vortex flow with fluid-inertial memory has been resolved at microseconds by pair correlation [C-003], the scale on which it acts.

**Alternatives.** Instantaneous coupling plus a lag-dependent single-particle MSD, or position noise, gives the observed decay (B-08, B-02). Not excluded.

**Standard practice.** P-4, P-6, P-11.

**Strongest reading.** Brownian particles in a suspension are hydrodynamically coupled.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-08, B-04
- **Basis:** paper: p. 7, Fig. 3(a); C-003
- **Would settle it:** The lagged correlation of B-08, with a memoryless coupled simulation as comparison.
- **Summary:** No observable in the paper distinguishes memory from instantaneous coupling.

### E-02: mechanism of the ultraslow decay

**Claim (verbatim).** "driving the ultraslow vorticity decay reported here." (p. 5, after proposing an effective power-law memory kernel in the forcing)

**Internal evidence.** No kernel is measured or derived; the model inserts an fBM velocity with H taken near the MSD value.

**Literature.** See C-06 and C-07 for the basis of H < 1/2.

**Alternatives.** As B-08 and B-02.

**Standard practice.** P-4.

**Strongest reading.** The decay exponent is numerically close to 2H from the single-particle motion.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-08
- **Basis:** paper: p. 4, p. 5, Fig. 3(a)
- **Would settle it:** A Stokesian-dynamics run without fluid memory, analyzed identically.
- **Summary:** The proposed memory mechanism is not tested against a memoryless one.

### E-03: lifetime extended far beyond tau_p

**Claim (verbatim).** "many-body hydrodynamic backcoupling can sustain and enhance the collective vortical response, extending its observable lifetime to timescales of order 0.01–1 s, orders of magnitude beyond τp" (p. 6)

**Internal evidence.** 0.01-1 s are the averaging windows, not a measured lifetime. No dependence on coupling strength is shown in the main text, and no single-particle vorticity is measured for comparison.

**Literature.** A time-integrated response with the steady-flow form is expected from ordinary coupling [C-008].

**Alternatives.** The window length sets the timescale. Not excluded.

**Standard practice.** P-4, P-11.

**Strongest reading.** A conditional vorticity is resolvable with windows of 0.05-2 s.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-08
- **Basis:** paper: p. 7, Fig. 3(a); C-008
- **Would settle it:** Delayed correlations at two or more densities.
- **Summary:** The quoted lifetimes are averaging windows.

### E-04: solvent vorticity has remained invisible

**Claim (verbatim).** "the solvent vorticity field itself−the actual carrier of this memory−has remained largely invisible" (p. 1)

**Internal evidence.** Asserted.

**Literature.** [C-003] resolved the short-time vortex around a bead and its diffusive spread from pair correlations. The paper's own field is also a tracer proxy (p. 8).

**Alternatives.** Not applicable.

**Standard practice.** P-6.

**Strongest reading.** Direct imaging of the solvent field in colloidal suspensions is rare.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; paper: p. 8
- **Would settle it:** A discussion of prior flow-field reconstructions.
- **Summary:** Earlier pair-correlation work resolved the vortex flow and is not cited.

### E-05: beyond delta-correlated or Markovian models

**Claim (verbatim).** "This behavior suggests that moderately dense passive suspensions support collective, fluctuation-generated flow structures that cannot be captured by models assuming δ-correlated forcing or Markovian dissipation." (p. 6)

**Internal evidence.** No such model is run with coupling: the control has delta-correlated noise but no hydrodynamics.

**Literature.** Correlated pair motion of this kind is routinely used in two-point microrheology [C-002].

**Alternatives.** Brownian dynamics with instantaneous pair mobility is delta-correlated and Markovian, and gives a conditional field k d/t with the same spatial form (calculation, B-08). Its lag dependence is t^-1 when pair and single-particle displacements grow alike; the paper's t^-0.8 departs from this, but position noise or the single-particle MSD could produce the departure (B-02), and no such model is compared.

**Standard practice.** P-4, P-11.

**Strongest reading.** Models without any hydrodynamic coupling cannot produce the field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-08
- **Basis:** paper: p. 5, p. 8
- **Would settle it:** Stokesian or Rotne-Prager Brownian dynamics analyzed identically.
- **Summary:** The excluded model class with coupling was never tested.

### E-06: implications for Stokes-Einstein

**Claim (verbatim).** "Such long-lived correlations may imply modifications to transport relations, such as deviations from the Stokes–Einstein relation" (p. 6)

**Internal evidence.** Speculative; nothing on rotational or translational transport coefficients is measured.

**Literature.** Not checked: [33]-[37] were not opened.

**Alternatives.** Not applicable.

**Standard practice.** P-6.

**Strongest reading.** A question for later work.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** Measured diffusivity and viscosity showing a deviation, tied to the correlations.
- **Summary:** Offered as a possibility without evidence.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none (Phase 7 set E-05 to not headline)
