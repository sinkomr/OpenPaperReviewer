# Group G: Electro-thermal modelling

### G-01: First model reproduces current sharing

**Claim (verbatim).** "A first electro-thermal model reproduces current sharing through the smart-insulation layer." (Abstract; §4.2; §5)

**Internal evidence.** The paper states the case is qualitative: virtual material, TMIT = 25 K, L set by hand to 80 µH against 1.3 µH for the geometry (60×), an 8 J pulse against 40 J stored (and against ½×1.3 µH×(1 kA)² = 0.65 J real). Those are stated limits. Not covered by them: in Fig. 15 (bottom right) current density in the SI segments is at most about 4×10² A/m² against 10⁵–10⁸ A/m² in the conductor. Areas differ, so this is not a current ratio; no SI radial current or terminal-current split is reported. There is no reference run with the layer held insulating, so the decay of the current cannot be attributed to sharing. The maximum temperature also drops from 12 to about 10.7 K at t = 0 before any pulse, which the paper does not explain (no cooling is described).

**Literature.** —

**Alternatives.** Current decays because the normal conductor itself dissipates the stored energy, with little bypass; numerical artefact from smoothing and the fixed time step.

**Standard practice.** Energy balance and a no-bypass control (P-7, P-18).

**Strongest reading.** A working coupled model in which the SI layer heats and becomes weakly conducting near the trigger.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 15; paper: §4.2
- **Would settle it:** Plot radial current through the layer against terminal current, with a run where ρ_SI stays insulating.
- **Summary:** The run shows the layer being heated and the coil current decaying, but not how much current the layer carries.

### G-02: Terminal resistance rises nine orders

**Check.** About 1.5×10⁻¹² to 7×10⁻⁴ Ω, 8.7 decades.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 15
- **Summary:** Matches the plotted curve to within the reading, from an arbitrary numerical floor.

### G-03: Coil returns to within a kelvin by 2 s

**Claim (verbatim).** "The quench self-extinguishes and the coil returns to within about a kelvin of its initial temperature by t = 2 s." (§4.2, p. 14)

**Internal evidence.** Read at 400 dpi: 13.7 ± 0.2 K at 2 s, 12.9 K at 3 s; initial 12 K.

**Literature.** —

**Alternatives.** Reading error is about ±0.2 K, smaller than the 0.7 K excess.

**Standard practice.** P-4.

**Strongest reading.** Within about 2 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 15
- **Would settle it:** Quote the value.
- **Summary:** The plotted maximum temperature at 2 s is about 13.7 K against a 12 K start.

### G-04: Refined model: contrast 10^5 and TMIT below Tcs protect the coil

**Claim (verbatim).** "These results point to a contrast of at least 105 and a transition below the current-sharing temperature, i.e. in the lower part of the 30–70 K window." (§4.3, p. 14; §5)

**Internal evidence.** Only summary temperatures are given; no figure, mesh, inputs or material curves. The conclusions list it among the main results.

**Literature.** [39] is 'in preparation'.

**Alternatives.** —

**Standard practice.** P-2, P-18.

**Strongest reading.** A preliminary design guideline reported without support.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §4.3
- **Would settle it:** Include the 10-turn results and inputs, or move them out of the conclusions.
- **Summary:** The model and its results are not in the paper.

## Group G summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: G-04
- Registry changes made in this phase: none
