# Phase 3: Group A, Sample and normal-state electronic structure

### A-01: Phase identification

**Check.** The refinement in Fig. 6 has no visible unindexed peaks and a flat residual. No detection limit for secondary phases is stated, and no T_c or shielding measurement of this batch is shown (a note, not a reason to lower the verdict).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Rietveld fit with a flat residual; lattice parameters given.

### A-02: Orbital character

**Claim (verbatim).** "The low-energy electronic states are mainly derived from Sr-4p, Pd-4d, and Pd4p orbitals, in order of decreasing contribution" (Sec. III A, p. 3)

At E_F in Fig. 1(c), read from a 600 dpi crop, the As-4p curve is about 0.9 and Pd-4d about 0.75; Pd-4p is about 0.2 and Sr-4p about 0.1 in the plot's units. The sentence names Sr-4p first and omits As-4p. The paper's own figure therefore gives the opposite ordering. This looks like swapped labels in the text or legend; either way it should be corrected. No later argument uses it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(c)
- **Would settle it:** Tabulated partial DOS at E_F.
- **Summary:** Fig. 1(c) shows As-4p and Pd-4d dominating at E_F; Sr-4p is the smallest.

### A-03: SOC gap between band sectors

**Check.** Fig. 1(e) shows the two sectors separated along the plotted paths, with small anticrossing gaps. A gap along lines does not prove a gap everywhere in the zone; the text asserts it and the figure is consistent with it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Purple and green sectors do not touch along the plotted paths.

### A-04: Z2 index

**Claim (verbatim).** "The computed WCC evolution yields a Z2 index of (1; 111), thereby identifying SrPd2 As2 as a Z2 topological metal." (Sec. III A, p. 3; title; abstract)

The index is stated without the Wannier-charge-centre plots or the parity eigenvalues at the TRIM points, either of which would let a reader check it; the crystal is centrosymmetric, so the parity table is short. The surface spectrum of Fig. 1(f) is suggestive but is not a determination of the index. Nothing seen contradicts it.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III A
- **Would settle it:** Publish the parity products at the eight TRIM points or the six Wilson-loop spectra.
- **Summary:** The Wannier-charge-centre evolution is not shown and parities are not given.

### A-05: Fermi-sheet shape

**Claim (verbatim).** "Note that all the three Fermi surface sheets are ”open” or have necks at the two ”poles”." (Sec. III A, p. 3; Fig. 1(d))

Figs. 1(d) and 4 show the third sheet as small pockets centred on the top and bottom zone faces, which is where the k_z axis leaves the zone. Fig. 1(e) shows why they may still miss the axis: at M the highest occupied band is about 0.04 eV below E_F and reaches E_F only off the axis, and no band crosses E_F on the Γ–M segment. The narrower statement that holds is that none of the sheets appears to intersect the k_z axis. The margin is tens of meV, comparable to typical DFT uncertainty, and Fig. 1(d) is computed without SOC.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d), Fig. 1(e), Fig. 4
- **Would settle it:** Fermi sheets with SOC, viewed down k_z, with the minimum k_perp of each sheet stated.
- **Summary:** The third sheet is small pockets at the top and bottom faces, not an open or necked sheet; no band crosses E_F on the axis itself.

### A-06: Surface states at E_F

**Claim (verbatim).** "Electronic structure calculations identify SrPd2 As2 as a Z2 topological metal with surface states crossing the Fermi level." (Abstract; Fig. 1(f))

Fig. 1(f) shows bright surface branches near Γ̄ that cross E_F. They run through the bulk continuum there, so they are surface resonances at those momenta. The claim as written (surface states cross E_F, in a calculation) holds; their topological origin rests on A-04.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(f)
- **Summary:** Surface branches near Γ̄ cross E_F in the calculation.

### A-07: Isolated surface states at E_F

**Claim (verbatim).** "its topological surface states that are well-separated from the bulk bands and disperse across the Fermi level" (Sec. IV, p. 8)

Read from a 600 dpi crop of Fig. 1(f): the branch that is clearly separated from the bulk (around M̄) has its minimum about 0.05 eV above E_F before it enters the continuum. The branches that reach E_F near Γ̄ sit on a bright bulk background. The figure therefore does not show states that are both well separated and crossing E_F, and the proposed route to a distinct surface gap (which ARPES or point-contact spectroscopy would resolve) is not supported by it. The other conclusions do not depend on the isolation: surface branches crossing E_F are shown (A-06), and the bulk candidacy rests on the Z2 metal state (F-01).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(f)
- **Would settle it:** Surface-weight-resolved spectra at E_F along the full surface zone, showing an isolated surface Fermi contour.
- **Summary:** The isolated branch near M̄ stays above E_F; the branches that cross E_F are inside the bulk continuum.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05
- Registry changes made in this phase: none
