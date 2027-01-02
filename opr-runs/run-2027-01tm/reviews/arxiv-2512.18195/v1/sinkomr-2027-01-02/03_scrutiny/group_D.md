# Phase 3: Group D: Electronic structure

### D-01: Formal Ni valence +2/3

**Check.** 3x + 1 − 3 = 0 gives x = +2/3. It is bookkeeping: fig. S10 shows In-p weight also below the Fermi level. A related preprint reports mostly Ni3+ from X-ray absorption on Ni3InN films [C-003], which a measurement here could address.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Correct as formal electron counting.

### D-02: Bands without and with spin-orbit coupling

**Check.** Fig. 4A and fig. S10 show several bands at E_F and a large multi-sheet Fermi surface, consistent with earlier calculations of a metal [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Bands cross the Fermi level; metallic.

### D-03: Dirac semimetal with high-mobility Dirac band

**Claim (verbatim).** "Band structure calculations reveal a dual character near the Fermi level: a high-mobility Dirac-like band and a Ni-3d manifold" (Abstract; title; Fig. 4A,B)

**Internal evidence.** Calculated linear crossings near M are gapped once SOC is included (Fig. 4A). Many other bands cross E_F, and n = 3–6×10²² cm⁻³ (fig. S14), a good-metal carrier density, not a semimetal. Measured µ = 0.6–1.0 cm² V⁻¹ s⁻¹; with kF = (3π²n)^(1/3) = 1.2×10¹⁰ m⁻¹ (n = 6×10²² cm⁻³) the mean free path ħkFµ/e is about 0.5 nm. No measurement isolates a Dirac carrier: Rxy is nearly linear in field (fig. S13).

**Literature.** SOC gaps graphene-type Dirac points unless symmetry protects them [C-012].

**Alternatives.** A minority high-mobility pocket hidden under the majority carriers cannot be excluded by linear Hall data, but nothing shows one; magnetoresistance of 0.05 % is not evidence for it without a two-carrier analysis.

**Standard practice.** Semimetal claims rest on spectroscopy or quantum oscillations (P-13).

**Strongest reading.** PBE calculations show linearly dispersing, SOC-gapped features near M, as p. 6 itself says, in a metallic band structure. That narrower statement does not carry a semimetal or a high-mobility carrier.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4A, figs. S10, S14; C-012
- **Would settle it:** ARPES or quantum oscillations showing a linear, high-velocity pocket at E_F.
- **Summary:** No high-mobility Dirac carrier is shown: Hall mobility is below 1 cm²/Vs, crossings are gapped by SOC, and many bands cross E_F.

### D-04: Quantum-spin-Hall-like phase

**Claim (verbatim).** "Tight-binding calculations confirm the emergence of boundary states (fig. S10), suggesting Ni₃InN supports a quantum-spin-Hall-like (QSH) phase" (Results p. 6, fig. S10d)

**Internal evidence.** One surface spectral map; the tight-binding model is not described and no invariant is computed.

**Literature.** The cited works concern two-dimensional Dirac systems [C-012, C-013]; QSH is a phase of a two-dimensional insulator.

**Alternatives.** Surface states and resonances occur in ordinary metals.

**Standard practice.** Invariant, gap and model stated (P-13).

**Strongest reading.** A calculated surface spectrum shows surface-localized features near M.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: fig. S10d; C-012; C-013
- **Would settle it:** A stated topological invariant for the three-dimensional band structure with a continuous gap, and the tight-binding model.
- **Summary:** No gap or invariant is established for this three-dimensional metal.

## Group D summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-04
- Registry changes made in this phase: none
