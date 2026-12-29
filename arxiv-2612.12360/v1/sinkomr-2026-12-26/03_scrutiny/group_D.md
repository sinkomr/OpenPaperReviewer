# Group D: First-principles results

### D-01: Pnma slab energy rises when thinner

**Check.** Both Pnma curves in Fig. 3k rise monotonically from bulk to 4 unit cells, as expected from a surface energy. The plotted quantity is total energy per formula unit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3k shows the monotonic rise for both terminations.

### D-02: R3c favoured at nanometre thickness

**Claim (verbatim).** "the former becomes more stable than the latter as the specimen thickness becomes finite at the nanometer scale (Figure 3k)" (Sec. 2.1, p. 10)

**Internal evidence.** Read from Fig. 3k (±0.02 eV): E(R3c) − E(Pnma 100) is about -0.14, -0.11, -0.07, -0.05 eV/f.u. at 4, 6, 8, 10 unit cells and +0.17 in bulk; Pnma (001) lies higher still in the slabs. Slab terminations and electrostatic boundary conditions are not stated (a caveat). How far the ordering extends is judged under D-03.

**Literature.** Size-induced loss of the antiparallel state is predicted for PbZrO3 at a few nanometres [C-011].

**Alternatives.** The ordering between phases can change with termination, compensation and strain.

**Standard practice.** State terminations and boundary conditions. (P-13)

**Strongest reading.** For the computed slabs, R3c is lower in energy than Pnma from 4 to 10 unit cells.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3k; paper: Sec. 5, p. 18; C-011
- **Summary:** For the computed slabs of 4-10 unit cells, Fig. 3k shows R3c below Pnma, with terminations unstated.

### D-03: DFT corroborates experiment

**Claim (verbatim).** "Qualitatively, this corroborates the experimental data and unveils that the AFE (Pnma) phase of DyScO3 can transform to the FE (R3c) phase featured by a huge spontaneous polarization" (Sec. 2.1, p. 10)

**Internal evidence.** The DFT polarization uses nominal charges. Fig. S7 expansions of 1.3-1.8% agree with the stated 1.5-2%. Bulk Pnma is lower by 172 meV/f.u.

**Literature.** None needed.

**Alternatives.** A metastable R3c solution exists for many Pnma perovskites; existence is not evidence it occurs.

**Standard practice.** Compare at the measured thickness. No slab between 10 unit cells and bulk is computed, so no crossover is established; the lamella is about 63 cells (25 nm). A 1/N approach to the bulk value would favour Pnma there, but the four slab points do not follow one such law. The 2-5 nm films are within or near the computed range. (P-13)

**Strongest reading.** DFT permits a polar R3c state and favours it in computed slabs of 4-10 unit cells, which is relevant to the thinnest films.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3k; paper: Fig. S7
- **Would settle it:** Slabs with stated terminations up to the experimental thickness, or a justified crossover estimate.
- **Summary:** DFT favours polar R3c in slabs of 4-10 unit cells; nothing computed reaches the 25 nm lamella.

### D-04: Volume inflation of 5.4%

**Claim (verbatim).** "the volume of the FE R3c phase is inflated by ~5.4% with respect to the AFE Pnma phase (Figure S7)" (Sec. 2.2, p. 11)

**Internal evidence.** Read from Fig. S7a (±0.1 Å³): bulk 62.15 vs 60.02 Å³ (+3.6%); at 6 unit cells 62.55 vs 59.65 (+4.9% against Pnma-100); at 2 units 62.9 vs 60.8 (+3.5%). No pair gives 5.4%.

**Literature.** None.

**Alternatives.** A different pair of structures not plotted.

**Standard practice.** Tabulate the values. (P-6)

**Strongest reading.** R3c is 3.5-4.9% larger in volume.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S7a
- **Would settle it:** The tabulated volumes.
- **Summary:** Fig. S7a gives about 3.6% in bulk and at most 4.8% in slabs.

### D-05: SrTiO3 gives tensile strain

**Claim (verbatim).** "the tensile-strained substrates will be favorable for growth of the FE R3c phase. Therefore, we selected (001)-plane terminated Nb-SrTiO3 as substrates" (Sec. 2.2, p. 11)

**Internal evidence.** Calculation: (3.905 − 3.95)/3.95 = −1.1%, using SrTiO3 a = 3.905 Å and the DyScO3 pseudocubic value of 3.947-3.954 Å (paper Fig. S12e). The paper gives no substrate lattice constant and an unsigned mismatch range of 0.04-2.53% that is not derived. R3c at 3.96-3.97 Å would be compressed more.

**Literature.** DyScO3 lattice: [C-001]. The reverse system, SrTiO3 on DyScO3, is under biaxial tension of 0.94% [C-002], so DyScO3 on SrTiO3 is under compression.

**Alternatives.** Fully relaxed films would have no strain; no XRD shows the strain state.

**Standard practice.** Reciprocal space maps of the films. (P-6)

**Strongest reading.** Films were grown on a substrate with about 1% smaller lattice.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S12e; C-001; C-002
- **Would settle it:** XRD reciprocal space maps giving in-plane and out-of-plane film parameters.
- **Summary:** SrTiO3 is smaller than DyScO3, so the film is under compression of about 1%, not tension.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
