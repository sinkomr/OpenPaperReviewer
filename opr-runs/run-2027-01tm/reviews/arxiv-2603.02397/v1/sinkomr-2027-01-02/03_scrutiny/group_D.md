# Phase 3: Group D (Edge states)

### D-01: Gap fills toward the boundary

**Claim (verbatim).** "the bismuthene band gap gradually decreases and eventually vanishes as the STM tip approaches the island boundaries" (Sec. II C, Fig. 4c-d)

**Internal evidence.** The two end spectra of Fig. 4d have much more weight between +0.1 and +0.6 V than the interior spectra. One island and one line; the setpoint protocol along the line is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c-d
- **Summary:** Edge points show filled in-gap weight on the one line scan shown.

### D-02: Higher conductance at boundaries

**Claim (verbatim).** "the overall conductance (dI/dV intensity) measured at the island boundaries is higher than that of the island interior, confirming the metallic character of the bismuthene edges" (Sec. II C, Fig. 4d)

**Internal evidence.** In Fig. 4d, which the sentence cites, the edge curves lie above the interior curves over almost the whole bias range, and the normalized edge curve of Fig. 5f is higher too. In Fig. 5b, however, the edge curve is lower than the interior curve below −0.1 V and above +0.55 V. The edge has finite dI/dV at E_F (about 0.25 axis units) where the interior is near zero. Methods say 'constant-height mode' while captions give setpoints; how tip height was fixed between positions is not stated.

**Alternatives.** A tip-height change at the 2 Å topographic step, or lifting of graphene's momentum restriction at a boundary (which would fill the phonon gap without metallic edge states).

**Standard practice.** Compare normalized spectra, or show the same contrast on a graphene step without bismuthene (P-3).

**Defence (Phase 7).** For the data cited (Fig. 4d, also Fig. 5f) the comparison holds, and the finite edge dI/dV at E_F against a near-zero interior supports the metallic reading. Fig. 5b and the unstated tip protocol call for a caveat, not a changed conclusion; the strength of "demonstrated" is judged in D-09.

**Strongest reading.** Edge positions have extra in-gap weight and a non-zero dI/dV at E_F.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4d, 5b, Sec. IV
- **Would settle it:** z-stabilization protocol plus (dI/dV)/(I/V) profiles across the edge.
- **Summary:** Holds in Fig. 4d and at E_F, but not across Fig. 5b, and the tip protocol is unstated.

### D-03: Edge contrast in conductance maps

**Claim (verbatim).** "a pronounced and spatially localized enhancement of tunneling conductance is observed along the edge, in stark contrast to the suppressed conductance within the island interior (white arrow) and the HQFMLG region (blue arrow). This clear contrast indicates the metallic nature" (Sec. II D, Fig. 5c-d)

**Internal evidence.** The maps at +0.5 V and +1 V both show the enhanced edge; +1 V lies above the quoted conduction onset, where the interior also has states. Neither map is at E_F. The signal is uneven along the edge, with streaks.

**Alternatives.** Constant-current setpoint and topographic contrast can produce edge-localized dI/dV at any bias.

**Strongest reading.** Enhanced dI/dV along the imaged edge segment at two positive biases.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5c-d
- **Would settle it:** A constant-height map at zero bias and one far from the gap as a null.
- **Summary:** Localized contrast is shown, but at +0.5 and +1 V it says nothing about metallicity at E_F.

### D-04: Edge states inside the bulk gap

**Claim (verbatim).** "Spectroscopic measurements demonstrate that the edge states reside inside the bulk band gap" (Abstract, p. 1)

**Internal evidence.** Extra edge weight spans +0.1 to +0.6 V (D-01). The paper places the S1 maximum above E_F (Fig. 3a, Fig. 3c at about +0.1 V). At E_F and in the whole ±80 mV window of the TLL analysis the energy is therefore below the bulk valence maximum, not in the gap.

**Literature.** Tilgner et al. report strong p-doping of this system, which puts the Dirac-cone gap out of reach of ARPES without further doping [C-006].

**Alternatives.** The finite dI/dV at E_F at the edge may include bulk valence states, although the interior spectrum is near zero there.

**Defence (Phase 7).** The sentence is about the energies of the edge states, not about E_F. Figs. 4c-d show edge weight across the in-gap window above the valence maximum, where the interior stays low, which is what the claim states. What follows from E_F lying in the valence band is judged where the paper relies on it (D-06, E-03, F-05).

**Strongest reading.** As written, for energies inside the gap; E_F itself is about 0.1 eV or less below them.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a, 3c, 4d; C-006
- **Summary:** Edge weight spans the in-gap energies; E_F itself is below the valence maximum.

### D-05: Band warping toward edges

**Claim (verbatim).** "the observed band warping toward the edges suggests that the edge states lie within the bulk band gap" (Discussion, p. 8)

**Internal evidence.** Fig. 4c shows intensity changes near both ends and near defects, but no monotonic shift of a band edge; no edge positions against x are extracted.

**Strongest reading.** Spectra change near the boundary.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** Band-edge energies fitted against position.
- **Summary:** No band-edge shift toward the boundary is shown or quantified.

### D-06: Edge states charge neutral

**Claim (verbatim).** "The Dirac point coincides with the chemical potential, i.e., the edge states are effectively charge neutral." (Discussion, p. 8; Abstract)

**Internal evidence.** No figure locates a Dirac point of the edge states. The only Dirac point labelled on an island (V_D = −0.16 V) is attributed to graphene. A zero-bias suppression pinned at E_F, if it is a Luttinger anomaly, occurs at E_F for any filling and does not mark a Dirac point; Stühler 2022 warns against reading the dip as a gapped Dirac point [C-005]. Jia et al. note that a linear 1D Dirac dispersion gives a constant density of states, so the V shape of a suppression does not trace a Dirac cone [C-008].

**Literature.** ARPES finds this and similar capped bismuthene hole-doped, about 10^13 cm^-2 [C-006, C-007].

**Alternatives.** The V-shaped minimum at E_F has at least two readings other than neutrality: a correlation anomaly and graphene's inelastic gap.

**Standard practice.** Neutrality needs a measured dispersion or Dirac-point feature, for example from quasiparticle interference in a Landau-level or confinement measurement.

**Strongest reading.** Nothing about the edge-state charge state is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 3c-d, 5; C-006; C-007; C-008
- **Would settle it:** A measurement that locates the edge Dirac point, or a gating series.
- **Summary:** No edge-state Dirac point is measured, and the bulk is hole-doped.

### D-07: Edge periodicity

**Claim (verbatim).** "The STM images reveal an enhanced tunneling signal with a characteristic periodicity of 3aBi = 0.92 nm, consistent with armchair edges in pristine bismuthene [25]." (Sec. II D, Fig. 5c)

**Internal evidence.** The printed expression is √3·a_Bi (the radical is lost in text extraction): √3 × 0.532 nm = 0.921 nm. The arrow in Fig. 5c matches the 5 Å scale bar to that length.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5c; C-004
- **Summary:** The marked period matches √3 × 5.32 Å = 9.21 Å.

### D-08: V-shaped edge spectra

**Claim (verbatim).** "The spectra exhibit the characteristic V-shaped line shape with a finite offset at EF , in agreement with previous measurements on uncovered bismuthene edge states [20]." (Sec. II D, Fig. 5e)

**Internal evidence.** All four curves are V-shaped with non-zero minimum, over about 3 nm of one edge. Their minima sit at −14 to −19 mV, the same offset as the interior and EG/H/SiC gaps in Fig. 5f.

**Literature.** Uncapped edges in [20] also show in-gap weight with a dip [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e; C-001
- **Summary:** Four spectra along one edge show the same shape.

### D-09: Metallic edge channels demonstrated

**Claim (verbatim).** "These dI/dV results unambiguously demonstrate the presence of metallic edge channels in the intercalated bismuthene islands" (Sec. II C)

**Internal evidence.** Filled gap and finite zero-bias conductance at edge points support edge states. Number of islands and edges is not given, and there is no null edge.

**Literature.** Gehrig et al. independently report enhanced, periodic armchair-edge signal under graphene [C-007], which strengthens the existence of edge states.

**Alternatives.** Boundary-induced opening of elastic tunneling through graphene. Bulk valence states alone do not explain the edge excess at E_F, since the interior is near zero there.

**Defence (Phase 7).** Finite edge dI/dV at E_F against a near-zero interior (Figs. 5b, 5f), the √3 period (Fig. 5c) and the independent report [C-007] make edge states likely. The headline word is "unambiguously", and without a null boundary that has to be weakened; the severity stays.

**Strongest reading.** Edge-localized electronic states with weight in the bulk gap, most likely the expected bismuthene edge states.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4c-d, 5b; C-007
- **Would settle it:** Edge spectroscopy with E_F inside the gap, and a control boundary without bismuthene.
- **Summary:** Edge-localized states are indicated, but "unambiguously" metallic one-dimensional channels are not.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-06, D-08, D-09
- Registry changes made in this phase: none
