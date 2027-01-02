# Group C: melting of the stripe state

### C-01: three stripe directions

**Check.** Fig. 3B shows all three wavevectors and Fig. 3C separate patches with overlap at their borders. The overlap width is set by the unstated filter (P-13).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Domains of three orientations visible

### C-02: dislocation pair causes the boundary

**Claim (verbatim).** "We observe a pair of dislocation and anti-dislocation; they are responsible for the sharp boundary that separates two patches of the stripes" (p. 6)

**Internal evidence.** Fig. 3D shows ±2π winding at two marked points. Fig. 3E shows the q1 amplitude near zero along a line crossing the whole map, through both points; across it the phase differs by about π and Fig. 3F shows a half-period shift (one moiré row).

**Literature.** Aishwarya et al. identify dislocations with localized amplitude zeros and test that correspondence [C-004].

**Alternatives.** A period-two order locked to the moiré lattice goes into its sign-reversed partner under a moiré translation, so its locked phase takes two values differing by π per orientation. Its natural defect is then an antiphase domain wall: a line of vanishing filtered amplitude and a π step. Along such a line the sense in which the filtered phase rotates can reverse with noise or filter width, producing ±2π points. Nothing in the main text excludes this. The authors could answer that a ±2π winding is a genuine dislocation; but in Fig. 3E and 3F the suppressed line and the offset continue beyond both marked points to the map edges, so the two points do not by themselves account for the boundary.

**Standard practice.** P-19: filter width and its effect on the defect positions are not given (possibly in section S12). P-20.

**Strongest reading.** The stripe order has two regions offset by one moiré row, separated by a line of suppressed q1 amplitude on which the filtered phase winds at two points.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3D-F; C-004
- **Would settle it:** Phase and amplitude near the line for several filter widths, and the raw map showing two terminating stripes.
- **Summary:** The boundary looks like an antiphase wall; the pair need not be its cause

### C-03: defects not pinned

**Claim (verbatim).** "The topological defects are not pinned to specific topographic features, such as lattice point defects. Instead, we observe that the topological defects change locations when doping the SBCI" (p. 6)

**Internal evidence.** Fig. 3H shows positions changing with V_G. No topograph with defect positions overlaid is shown in the main text, and it is not stated that the maps are drift-registered.

**Literature.** None.

**Alternatives.** Movement could come from processing noise where amplitude is low.

**Standard practice.** P-14, P-15.

**Strongest reading.** The marked positions differ between gate voltages.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3H
- **Would settle it:** Topograph of the same field with registered defect positions.
- **Summary:** Motion is shown; absence of pinning to topography is not

### C-04: defect count grows away from the gap centre

**Claim (verbatim).** "We observe a trend of increasing the total number of (anti-)dislocations as the system is doped away from the center of the incompressible gap" (p. 6)

**Internal evidence.** Fig. 3I: 15, 12, 5, 5, 6, 6, 9, 11 from V_G = -0.176 to -0.148 V. Marker counts in Fig. 3H give 15, 12, 9, 11 for four columns but 4, not 5, at -0.168 V. Several markers sit at the map edge, and visible distortions at -0.168 V carry no marker. One map per voltage is implied; no uncertainty, filter width or counting rule is given.

**Literature.** Aishwarya et al. count paired defects against field and correlate them with amplitude zeros [C-004].

**Alternatives.** The authors could reply that the rise is smooth on both sides over eight gate voltages, which random miscounting would not easily give; but it is a single series with one filter choice, and a steady loss of stripe amplitude or signal would also raise filtered singularities smoothly. Lower signal-to-noise or weaker stripe amplitude away from the centre would raise the number of spurious phase singularities in filtered maps; this is also what weakening order looks like, but it does not by itself show unbound dislocations. Tip gating: a parallel-plate estimate (tip 0.5-1 nm away) gives of order 10^10 cm⁻² per mV of V_B, larger than the ≈3×10^9 cm⁻² between the -0.168 and -0.176 V maps; it is an upper estimate, and equal V_B in all maps (not stated for Fig. 3H) would keep it constant.

**Standard practice.** P-5, P-15, P-21, P-22 are not addressed in the main text.

**Strongest reading.** In one analysed series, the number of marked phase singularities is larger, by a factor of two to three, at the ends of the V_G window than near its middle.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3H-I
- **Would settle it:** Counts against filter width and amplitude threshold, on repeated maps, with error bars.
- **Summary:** Trend seen once; robustness to processing unshown

### C-05: proliferation mediates the transition to a compressible phase

**Claim (verbatim).** "the quantum phase transition for this SBCI to a compressible phase is mediated by proliferation of topological defects" (p. 6)

**Internal evidence.** Fig. 3G shows a zero-bias gap over the whole plotted range, about -0.21 to -0.13 V, which contains every defect map (-0.176 to -0.148 V). The spectra have a tunneling threshold (Fig. 4A keeps a zero-bias suppression in the region labelled compressible), so a dark zero-bias region is not proof of incompressibility. The paper identifies incompressible gaps as peaks in the threshold gap (p. 3), and in Fig. 3G the gap edges do draw in away from about -0.17 V, mostly on the electron-doped side; the authors could argue that the outer maps approach the compressible side. The paper extracts no gap value for this state and names no transition voltage, and clear stripes remain in every map of Fig. 3H, so neither a compressible state nor loss of stripe order is shown.

**Literature.** Defect-driven loss of a density wave was shown for a field-tuned CDW with amplitude falling as defects multiply [C-004].

**Alternatives.** The order may disappear by amplitude collapse, by a first-order transition with phase separation as the paper reports for Fig. 4, or by domain-wall proliferation; none is distinguished, since the transition is not reached.

**Standard practice.** P-1, P-2, P-6: a tier-3 mechanism rests on one counted series.

**Strongest reading.** What remains is the observation judged in C-04: marked defects increase as density moves away from the gap centre. This motivates a defect-mediated picture but is not a narrower form of the mediation claim, since neither a transition nor a measured loss of stripe order is shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3G-I
- **Would settle it:** Maps and spectra followed through the density where the gap and the stripe peak vanish.
- **Summary:** The compressible phase and the transition are not observed

### C-06: Kosterlitz-Thouless consistency

**Claim (verbatim).** "consistent with a Kosterlitz-Thouless (KT) transition(36, 37)." (p. 6)

**Internal evidence.** The only quantity is the total count. No bound-pair to free-defect change, correlation function, or scaling is analysed; defects are present at the gap centre and their total there (5) is odd, including edge defects.

**Literature.** The BKT transition as described in [C-004] is the thermal generation and proliferation of defect pairs in a two-dimensional XY system.

**Alternatives.** Here temperature is fixed at 210 mK and density is tuned, and a commensurate period-two order has a discrete, not XY, phase (see C-02). Disorder-induced defects would also increase as order weakens.

**Standard practice.** P-20 not addressed. A quantum transition would need an argument for which effective classical or quantum model applies.

**Strongest reading.** Defects multiply away from the gap centre; no universality class is identified. Treated as non-headline: the abstract does not name KT, and the melting mechanism it does name is judged in C-05.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: p. 6, Fig. 3; C-004
- **Would settle it:** A finite-size, temperature- and density-dependent analysis of correlations and pair binding, with the order-parameter symmetry stated.
- **Summary:** A defect count alone does not indicate KT

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
