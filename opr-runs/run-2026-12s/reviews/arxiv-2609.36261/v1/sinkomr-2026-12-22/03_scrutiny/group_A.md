# Phase 3: Group A

### A-01: what the cited tomography gives access to

**Claim (verbatim).** "True uninhibited three-dimensional access to bulk skyrmion systems was only recently achieved via a small angle neutron scattering tomography technique presented in [21, 51]." (Introduction, p.2)

**Internal evidence.** Asserted in the introduction and relied on throughout: every structure is read voxel by voxel as an object in the sample.

**Literature.** [21] reconstructs a bulk lattice but calls the result a mean scattering feature reconstruction, says no portion of the sample looks exactly like it, and says many such reconstructions minimize the objective [C-001]. [51] demonstrates scalar tomography of periodic gratings at about 300 nm [C-002].

**Alternatives.** Not applicable: a statement about a method.

**Standard practice.** Real-space access would need a resolution statement and a uniqueness test (P-16, P-17).

**Strongest reading.** SANS tomography with free-energy regularization gives a statistically representative bulk magnetization model, from which types and densities of structures may be estimated [C-001].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; C-002
- **Would settle it:** A digital-phantom test at the present angular range showing which individual features are recovered.
- **Summary:** The cited method yields statistical reconstructions, not unrestricted access to actual structures.

### A-02: neutron wavelength

**Check.** The main text gives 8 Å; the supplement gives a central 10 Å with Δλ/λ ≈ 0.13 for all measurements (p.11).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.3 and p.11
- **Would settle it:** State the wavelength used.
- **Summary:** 8 Å in the main text against 10 Å in the supplement.

### A-03: static configuration during rotation

**Check.** Co-rotating sample and field keeps the field direction fixed in the sample frame. No repeat of the first projection or time check is shown, so stability over the whole sequence is not demonstrated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.11, Supp. Fig. 1
- **Would settle it:** Repeat a projection at the start and end of each scan.
- **Summary:** Co-rotation preserves field direction; time stability is not shown.

### A-04: rocking ranges

**Check.** No rocking curve or fit is shown for any state, so capture of the peak and its tails cannot be judged (P-7).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp.11-12
- **Would settle it:** Show rocking curves per state with the angular limits.
- **Summary:** No rocking curves are shown.

### A-05: Zeeman weight fixed by ⟨mz⟩

**Check.** A description of an input choice, consistent with the method in [21] [C-001]. The paper quotes ⟨mz⟩ from 0 to −0.66, while the backgrounds in Figs. 3 and 5 slices appear at positive mz; the sign convention is not stated (Q-9).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Stated procedure, consistent with the published method.

### A-06: reconstruction volume

**Check.** dx = 2π/(3.3 µm⁻¹ × 128) = 14.9 nm; 128 dx = 1.90 µm; 512 dx = 7.62 µm. This is a voxel grid, not a resolution (see P-16).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The arithmetic agrees.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
