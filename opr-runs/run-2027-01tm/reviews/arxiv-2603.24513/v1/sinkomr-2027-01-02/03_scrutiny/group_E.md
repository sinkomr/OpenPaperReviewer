# 03 Scrutiny, group E: DFT and topology

### E-01: states at E_F

**Check.** At E = 0 the partial DOS of La and As(2,3) are about 4 states/eV each and As1 about 2 (without SOC).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a)
- **Summary:** La and As(2,3) each exceed As1 in the partial DOS at E_F.

### E-02: calculation vs ARPES

**Check.** Fig. 6(f) and Fig. 4 agree in the number and placement of the main pockets; the exceptions are stated. No quantitative overlay is shown, and Fig. 6 is without SOC.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(f); Fig. 4
- **Summary:** Topology of the Gamma hole pockets and zone-edge sheet agrees qualitatively, with exceptions stated.

### E-03: distortion removes square-net bands

**Claim (verbatim).** "the measured electronic structure can be well understood regarding the cis-trans distortion, which transforms the two-dimensional square net-derived Dirac bands into quasi-1D trivial bands." (Abstract; p. 12; Fig. 6)

**Internal evidence.** Fig. 6(c,g) and (b,f) are a controlled comparison: the Gamma hole bands are unchanged and the large As1 sheets are gapped, leaving a sheet at X and small pockets. 'Trivial' here means no remaining linear crossing near E_F; no invariant is computed for these bands.

**Literature.** The cited prediction [14] was not opened [C-007].

**Alternatives.** Other distortions or SOC could also alter the bands; the calculation isolates the chain geometry.

**Standard practice.** Same-method comparison with one structural change (P-3).

**Strongest reading.** The claim as written, as a calculation supported qualitatively by ARPES.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(b,c,f,g)
- **Summary:** Comparison with the hypothetical square net shows the As1 sheets reduced to an anisotropic sheet at X.

### E-04: tiny gap without SOC

**Check.** Fig. 7(a) shows the bands nearly touching at about +0.07 eV; with SOC they separate by about 75 meV. A 0.6 meV value is below what the figure resolves, and no convergence test is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(a,b)
- **Summary:** Fig. 7(a) shows near-touching and Fig. 7(b) a far larger SOC gap.

### E-05: Z2 index

**Claim (verbatim).** "The results indicate that the system exhibits Z2 topologically non-trivial characteristics when it is fully occupied by valence electrons (256 valence electrons)." (p. 13; Supplementary Table S1)

**Internal evidence.** The parity values are only in Table S1. The 256-electron count is right (8 f.u. x 32). For a metal the index is defined only if bands 256 and 257 are separated at every k; the text does not say so.

**Literature.** Fu and Kane give the parity product for inversion-symmetric insulators and note it applies to semimetals with a direct gap everywhere [C-003].

**Alternatives.** A parity assignment error or band overlap at some k would change the conclusion.

**Standard practice.** Parity table, indices (v0; v1v2v3) and direct-gap check, ideally confirmed by a Wilson loop (P-15).

**Strongest reading.** The paper reports a non-trivial parity product; it cannot be checked here.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 13; C-003
- **Would settle it:** Supplementary Table S1 and a plot of the direct gap between bands 256 and 257 over the zone.
- **Summary:** The parity table was not obtained, and the text does not state that a continuous direct gap exists.

### E-06: SOC band inversion and surface state

**Claim (verbatim).** "the SOC induces a band inversion between the valence and conduction bands and leads to a topological surface state (TSS) with spin-momentum locked Dirac-cone located in the gap" (p. 13; Abstract; Fig. 7(b))

**Internal evidence.** The paper draws this conclusion ("Therefore, it can be concluded that...") from the parity analysis in Supplementary Table S1, which was not obtained. The main text adds no independent support: the TSS in Fig. 7(b) is two straight lines, which the caption calls sketches; p. 13 states that the surface-state calculation proved challenging; and Fig. 7(a,b) show SOC opening a gap but no reordering of states that can be read off.

**Literature.** A non-trivial index with a continuous gap implies surface states [C-003], but not their energy, dispersion or spin texture as drawn.

**Alternatives.** The index may be non-trivial without SOC being what inverts the order; the Dirac point of the surface state may lie elsewhere than drawn.

**Standard practice.** Parities with and without SOC, and a slab or Green-function surface spectrum with spin texture (P-15).

**Strongest reading.** If the parity analysis and a continuous direct gap hold, a surface state must exist. Neither can be checked here, and the drawn position and spin texture are illustrative.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(a,b); p. 13; C-003
- **Would settle it:** Supplementary Table S1 with and without SOC, the direct gap between bands 256 and 257, and a slab calculation of the (010) surface spectrum.
- **Summary:** The inference rests on the parity table, which was not obtained; the surface state is drawn as a sketch and was not calculated.

### E-07: bulk 3D Dirac cone

**Claim (verbatim).** "We further notice that two valence bands cross around EF , resulting in a bulk 3D Dirac cone [Fig. 7(b)]." (p. 13; Abstract; Fig. 7(b))

**Internal evidence.** At Gamma the marked 'TDS cone' consists of a band minimum near +0.014 eV and a separate band maximum near +0.003 eV (about 11 meV apart, read at 900 dpi). They do not touch, and neither Gamma-S nor Gamma-X shows a crossing at E_F.

**Literature.** With time reversal and inversion, a crossing on a rotation axis needs the two doublets to differ in rotation eigenvalue; for a two-fold rotation this is impossible, so C3, C4 or C6 is required away from a time-reversal-invariant momentum [C-001]. Pbcm has only two-fold axes, some of them screws. Non-symmorphic phases can change this result on some zone-boundary lines, but not on lines through Gamma, where the marked point lies (the review's own group-theory argument; [C-001] does not treat screw axes). Gamma has the point group mmm, whose double-valued irreducible representations are two-dimensional (textbook group theory, not checked against an opened source), so a symmetry-enforced four-fold point there is not available. The analogy offered, iron-based compounds, relies on C4 protection [C-002].

**Alternatives.** An accidental four-fold degeneracy at a fine-tuned transition is possible in principle but is not what Fig. 7(b) shows. A gapped, Dirac-like pair of bands is the ordinary reading.

**Standard practice.** Irreducible representations of the crossing bands and a dense k-path through the point (P-14).

**Strongest reading.** Two bands approach within about 10 meV of each other near E_F at Gamma, giving a gapped, Dirac-like dispersion.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 7(b); C-001; C-002
- **Would settle it:** The band irreducible representations and a fine k-mesh through the point along all three directions with SOC.
- **Summary:** Fig. 7(b) shows a gap of about 11 meV at the labelled point, and no two-fold axis through Gamma protects such a crossing.

### E-08: unoccupied TDS and TSS

**Claim (verbatim).** "Because both the TSS and TDS states are located well above the Fermi level, they cannot be captured by ARPES measurements" (p. 13)

**Internal evidence.** The 'TDS cone' sits at 0.00-0.01 eV in Fig. 7(b); only the drawn TSS (about +0.13 eV) is well above E_F. The F_alpha assignment needs TDS carriers at E_F, which contradicts 'well above'.

**Literature.** None needed.

**Alternatives.** A calculated-to-measured chemical potential shift could move the levels; no such shift is stated. The authors could say that the abstract and p. 13 place the TDS cone near E_F and that only the explanation of the ARPES non-observation is misworded; correcting it changes no conclusion that the other findings leave standing, hence Minor.

**Standard practice.** State the energies (P-8).

**Strongest reading.** The drawn surface state lies above E_F and is not accessible to ARPES.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7(b); Abstract
- **Would settle it:** The calculated energy of each claimed state relative to E_F.
- **Summary:** Fig. 7(b) places the labelled TDS point at E_F, and the abstract says the states are near E_F.

### E-09: F_alpha from the Dirac cone

**Claim (verbatim).** "Since the TDS cone is located closer to EF than the TSS cone, Fα likely originates from the TDS cone." (p. 13; p. 14)

**Internal evidence.** The argument is that F_alpha is quasi-2D, small and light, and that the TDS cone is nearer E_F than the TSS. No calculated area or mass for the cone is compared with 0.90 nm^-2 and 0.094 m_e. A 3D Dirac point would give a 3D pocket, while F_alpha is quasi-2D.

**Literature.** Oscillation studies normally add a Landau-fan Berry phase before calling carriers Dirac-like [C-004].

**Alternatives.** The 0.5-1 nm^-2 ARPES pocket (p. 10), the small 3D S-Y pockets, or a Gamma pocket at another k_z.

**Standard practice.** Berry phase, area and mass comparison (P-12, P-13).

**Strongest reading.** F_alpha comes from a small, light quasi-2D pocket of unknown origin.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-07
- **Basis:** paper: pp. 10, 13; Fig. 2; Fig. 7(b)
- **Would settle it:** DFT extremal areas for all pockets with SOC, and a Landau-level fan analysis.
- **Summary:** Small size and mass do not show topology; no Berry phase, area match or angular argument ties F_alpha to the disputed cone.

### E-10: topological quantum chemistry cross-check

**Check.** The text reports no result of the cross-check: no elementary band representations, symmetry indicators or database identifier.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 13
- **Would settle it:** The symmetry indicators and compatibility relations used.
- **Summary:** No representations, indicators or database entry are reported.

## Group E summary

- Verdicts: 4 Supported, 0 Partially Supported, 2 Unsupported, 2 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: E-05, E-06, E-07
- Registry changes made in this phase: none
