# Phase 3: Group C: Tight binding and topology

### C-01: Transfer integrals

**Check.** 3 x 0.141 = 0.423 eV agrees with -2.16 - (-2.57) = 0.41 eV. The dimer splitting behind t1 is in the SI and was not checked.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Summary:** 3|t0| = 0.423 eV matches the 0.41 eV LUMO/LUMO+1 splitting quoted.

### C-02: Band structure and ordering

**Claim (verbatim).** "two pairs of Dirac bands (n = 2, 3, 5, 6) are formed, with the projected Dirac points located at E = −2.63 and −2.17 eV" (p. 9, Fig. 4(a))

**Internal evidence.** An independent nearest-neighbour calculation with matrix elements +0.141 and +0.096 eV and on-site energy -2.47 eV gives Dirac points -2.635 and -2.17 eV and flat bands at -2.71 and -2.52 eV, matching Fig. 4(a). With the printed negative values as matrix elements the order inverts (flat bands on top), so the convention should be stated.

**Alternatives.** Not applicable.

**Standard practice.** State the Hamiltonian and on-site energy (P-2).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Summary:** Reproduced independently; requires the H = -sum t c†c sign convention, which the main text does not state.

### C-03: Edge states in gaps

**Check.** The recalculated zigzag ribbon has a doubly degenerate (two edges) state at -2.176 eV at ky = pi in the upper gap (-2.201 to -2.142 eV), as in Fig. 4(a).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Summary:** Independent ribbon calculation finds ES5 in the upper gap near |ky| = pi.

### C-04: Edge-state extent

**Check.** Recalculation: at ky = pi, 97% of ES5 is on the outermost molecular column (several site rows inside it); at 0.85 pi, 73%. This agrees with Fig. 4(b) if 'rows' means site rows; the paper does not define them. ES2 was not recomputed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b)
- **Summary:** ES5 at ky = pi sits almost wholly on the outermost molecular column.

### C-05: Hu states precluded

**Claim (verbatim).** "Our TB parameters t0 /t1 > 2/3, t0 , t1 < 0 preclude such states" (p. 12)

**Internal evidence.** Asserted without a calculation of corner states.

**Literature.** Ref. 22 [C-004] classifies this ratio (|t_inter| < 1.5 |t_intra|) as Type III/IV and reports corner states there (Fig. 3; Type IV stated similar in its supplement). With intact-trimer edges it removes the edge state but keeps one group of corner states.

**Alternatives.** The authors may mean only the states of the Kagome-Kagome gap (Type I/II); the sentence names edge states and corner states generally.

**Standard practice.** Compute a finite flake or restrict the statement.

**Strongest reading.** The Type I/II states of the inter-dominated regime are absent for these parameters.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 12; C-004
- **Would settle it:** A finite-flake TB calculation with the paper's parameters and termination.
- **Summary:** Ref. 22 shows corner states for the four-band/Dirac-band regime too, including with intact-molecule edges.

### C-06: Zak phase arithmetic

**Check.** From Fig. 4(d): bands 1 and 4 give pi everywhere, bands 2, 3, 5 give pi only for |ky| > 2pi/3, so the sum is 5 pi outside and 2 pi inside. Band Zak phases were not recomputed; the ES5 range matches the recalculated ribbon. Method follows ref. 43 [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d); C-005
- **Summary:** The sum of the plotted band phases gives the stated range, which matches where ES5 appears.

### C-07: Topologically dictated

**Claim (verbatim).** "These states are topological edge states dictated by the quantization of the Zak phase and the bulk-edge correspondence." (Abstract; p. 11; conclusion)

**Internal evidence.** The paper's own p. 3 notes that no chiral symmetry protects these states. The calculation assumes edge sites identical to bulk sites, although the outermost arm of each edge molecule has no partner. Recalculation: adding an on-site shift U to that arm only, ES5 stays in the gap at ky = pi for U = 0 and +/-0.05 eV and no isolated in-gap state remains for U = +/-0.10 eV or larger, with the bulk (hence Zak phase) unchanged (checked from 0.7 to 1.0 pi; at +/-0.07 eV it survives over part of that range). The gap at ky = pi is 59 meV; at |U| = 0.1 eV the state sits at or just outside its edge.

**Literature.** Ref. 43 [C-005] notes that a uniform energy shift keeps the quantized phase and that the phase can help characterize edge states without chiral symmetry; it does not show that an edge-local potential leaves them in the gap.

**Alternatives.** An edge state of ordinary (Tamm-like) character, or a resonance inside the bulk bands, depending on the real edge potential.

**Standard practice.** Show robustness against an edge potential, or obtain the edge on-site energy from DFT (P-16).

**Strongest reading.** For the ideal nearest-neighbour ribbon with uniform on-site energy, the edge states coincide with the region of nontrivial Zak phase.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a,d); Eqs. (1)-(3); C-005
- **Would settle it:** DFT or fitted on-site energy of the dangling arm, and the edge spectrum recomputed with it.
- **Summary:** In the ideal ribbon the states follow the Zak phase, but without chiral symmetry an edge on-site shift of 0.1 eV removes the in-gap state.

## Group C summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-04
- Registry changes made in this phase: none
