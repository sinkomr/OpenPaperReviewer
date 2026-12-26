# Phase 3: Group F, Calculations

### F-01: flat bands and van Hove features from Mo-4d

**Check.** Fig. 4a,b show Mo-4d-weighted bands about 0.1 eV wide near EF and a sharp DOS peak at −20 meV. The saddle character is indicated by arrows and not analysed by curvature. No calculation settings beyond the Methods are needed for this level of statement.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.8; Fig. 4a,b
- **Summary:** Narrow Mo-d bands and DOS peaks are shown.

### F-02: Kramers nodal lines

**Claim (verbatim).** "the Kramers degeneracy extends along some path … presenting a Kramers nodal line44, making Mo4PtGa17 a topological nodal line metal candidate" (p.8)

**Internal evidence.** No figure follows a degenerate line, but Fig. 4a shows bands near EF at Γ and L.

**Literature.** [C-005] shows that all non-centrosymmetric achiral crystals with spin–orbit coupling have Kramers nodal lines, and lists R3m with lines Γ–T and (L, FA).

**Alternatives.** None for existence: it follows from symmetry. Whether the lines cross the Fermi surface in a measurable way is not addressed.

**Standard practice.** A figure along the nodal path would be expected (P-15).

**Strongest reading.** The compound must host Kramers nodal lines in bands near EF.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.8, Fig. 4a; C-005
- **Summary:** Symmetry guarantees the lines for R3m.

### F-03: proximity to magnetic instability from DFT

**Claim (verbatim).** "The negligible energy difference between the two phases and the pronounced band sensitivity to exchange splitting support that Mo4PtGa17 is near a magnetic instability" (p.8; Fig. S8b)

**Internal evidence.** Fig. S8b compares nonmagnetic and weakly ferromagnetic solutions; the energy difference is ~10 μeV per cell. The moment, which solution is lower, and convergence with the 9×9×9 mesh are not given.

**Literature.** Not citation-dependent.

**Alternatives.** A difference of 10 μeV is at or below usual numerical accuracy, so it may show only that the two are unresolved.

**Standard practice.** Convergence tests or fixed-spin-moment E(M) (P-2).

**Strongest reading.** DFT finds no resolvable energy cost for a small moment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.8, Fig. S8b
- **Would settle it:** Fixed-spin-moment energies on converged k-meshes.
- **Summary:** Energy difference is too small to interpret without convergence tests.

### F-04: features persist with U

**Check.** Fig. 4c keeps a DOS peak just below EF from U = 0 to 4 eV and N(EF) near 20; the second peak moves from −0.09 to −0.16 eV. Fig. S9 compares 0 and 2 eV. This shows robustness within static DFT+U, as the paper notes.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.9; Fig. 4c, S9
- **Summary:** Peaks persist across U.

### F-05: breathing pyrochlore as origin of flat band

**Claim (verbatim).** "The DFT and tight-binding results therefore identify the Mo breathing pyrochlore lattice as the geometric origin of the flat band feature associated with the near-EF vHS" (p.9; Fig. 4d–h)

**Internal evidence.** The four-band model (t1 = −0.24, t2 = −0.15, ε = −0.49 eV) gives a flat band at ε − t1 − t2 = −0.10 eV (Fig. 4f,g). With t3, t4 (Fig. 4h) it spans about +0.1 to −0.2 eV, wider than the ~0.1 eV DFT bands it is meant to reproduce. How the parameters were chosen is not stated; the comparison (Fig. 4e,h) is by eye among many DFT bands.

**Literature.** Flat bands on breathing lattices with nearest-neighbour hopping are a known result (refs. 17, 45, not opened).

**Alternatives.** Narrow Mo-d bands from large Mo–Mo separations (5.1 Å) and Ga hybridization, without destructive interference being the cause.

**Standard practice.** A Wannier downfolding with orbital-resolved hoppings, or a compact-localized-state analysis (P-14).

**Strongest reading.** A Mo-sublattice toy model can place a nearly flat band near EF; it is a plausible, not demonstrated, origin.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.9, Fig. 4d–h
- **Would settle it:** Wannier tight-binding from the DFT showing that the near-EF states carry the interference pattern.
- **Summary:** Toy model is not fitted or projected onto the DFT bands.

## Group F summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-05
- Registry changes made in this phase: headline flags set to no where neither title nor abstract states the claim (among B-02, C-01, C-04, C-06, C-07, D-06, D-10, E-03, E-04); no splits or merges
