# Group C: Dielectric mechanism

Re-read for this group: p.5 para 3 to p.6 para 1; S1 (layer stack).

### C-01: The dielectric environment provides an additional degree of control

**Claim (verbatim).** "The larger λ observed with HfO₂ suggests that the dielectric environment provides an additional degree of control over helical-edge transport." (p.5)

**Internal evidence.** Rests on B-06: one device per dielectric. The paper notes that "the actual electrostatic environment depends on the full multilayer structure, the metallic gate, and the etched mesa geometry" (p.6), and that the relative contributions "remain unclear". In these devices the oxide sits above 5 nm GaSb and 40 nm AlSb (S1), so the QW's immediate dielectric surroundings are the semiconductor in both devices; the oxide permittivity changes the screening only of fluctuations on length scales comparable to or larger than ≈45 nm.

**Literature.** That dielectric surroundings change disorder and interaction strength is established in general (C-02, C-03).

**Alternatives.** Same as B-06: device-to-device variation, and differences in thickness, process and trap density between the two dielectrics. A thinner (75 nm) high-κ gate is also closer, so the metal gate itself screens more; this is a gate-distance effect, not a permittivity effect. None of these is tested.

**Standard practice.** Several devices per dielectric; ideally a capacitance-matched comparison (P-28, P-7).

**Strongest reading.** One HfO₂-gated device showed longer λ than one SiO₂/Si₃N₄-gated device; the dielectric is a plausible but untested cause.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: S1; p.6 para 1; 03_scrutiny/group_B.md B-06
- **Would settle it:** Several Hall bars per dielectric, with matched gate capacitance, from one fabrication run.

### C-02: Higher permittivity suppresses Coulomb-potential fluctuations

**Check.** A general screening statement. Ref. [36] makes the disorder-derived energy scale depend on α = e²/(κħv) and names κ = 4 for SiO₂ and 20 for HfO₂ [C-002]; Ref. [54] shows that dielectric and metallic environments manipulate Coulomb interactions in layered materials [C-011]. The claim is phrased as a possible contribution ("potentially modifying"), which is how it is supported.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-03: Dielectric screening weakens edge interactions, as in WTe₂

**Check.** Ref. [55] reports that "the many-body interactions in such helical Luttinger Liquid can be effectively controlled by the edge state's dielectric environment" [C-006], from tunnelling spectroscopy on WTe₂ edges. The citation is used correctly; its application to these buried TQW edges is offered as a possibility.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (F-03)
- Registry changes made in this phase: none
