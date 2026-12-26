# Group B: Out-of-plane field and vortex lattices

### B-01: Peaks at rational fillings

**Claim (verbatim).** "Under an out-of-plane field, critical current peaks emerge at rational filling factors, reflecting stable vortex configurations in the lattices." (Abstract)

**Internal evidence.** Fig. 1d shows peaks at f = 1/2 and 1; Fig. 1e shows clear peaks at f = 1–4; a colour-scale reading gives Ic ≈ 0.11–0.14 µA at f = 1, 2, 3 against 0.05–0.06 µA at f = 1.5, 2.5, 3.5. Fig. 1f shows weaker modulation at integer f.

**Literature.** Commensurate peaks in junction arrays are long established; the cited works were not reopened.

**Alternatives.** None competes for a periodicity that matches three different unit-cell areas.

**Standard practice.** Adequate; traces of Ic(B) would help for Fig. 1f (P-1).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d–f
- **Summary:** Peaks at f = 1/2 and 1 (square) and integer f (super-honeycomb) are visible.

### B-02: Periods match unit-cell areas

**Check.** Φ0/A gives 2.80 mT for 0.738 µm² and 0.471 mT for 4.39 µm² (and 7.41 mT for the square's 0.279 µm²); these match the two axes of Fig. 1d–f. The large-array peaks are weaker.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e,f
- **Summary:** Recomputed periods agree with the axes.

### B-03: Feature near f = 2/3

**Claim (verbatim).** "A less prominent feature also appears near f = 2/3, but we do not observe a similar feature around f = 1/3." (p. 2)

**Internal evidence.** A colour-scale reading of Fig. 1d (25% of the scale, about ±0.01 µA) gives Ic = 0.17 µA at f = 0.52, 0.14–0.15 µA from 0.56 to 0.88 with no maximum above that scatter near 0.67, then 0.25 µA at f = 1. None is visible by eye either.

**Literature.** Not needed.

**Alternatives.** Noise or slope from neighbouring peaks.

**Standard practice.** A weak feature is normally shown as a line cut (P-1).

**Strongest reading.** Peaks at f = 1/2 and 1; nothing resolved at 2/3 or 1/3. The raw data may show more than the colour map.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Would settle it:** A line trace of Ic(f) with repeated sweeps.
- **Summary:** No peak near 2/3 is distinguishable in the colour map.

### B-04: Suppression from zero to one flux

**Claim (verbatim).** "In Fig.1 (d, e) we observe a suppression between the 0-flux and 1-flux fields by roughly a factor of 1/2π" (p. 2)

**Internal evidence.** Colour-scale reading, 25% threshold: Ic(f=1)/Ic(0) = 0.25/0.66 = 0.38 (square) and 0.14/0.45 = 0.31 (small array) in Fig. 1; Fig. 3 gives 0.29 and 0.19. The zero-field peak is very sharp, so Ic(0) is uncertain. 1/2π = 0.16.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Give the numbers.

**Strongest reading.** Ic at one flux is suppressed by a factor of roughly 3 to 5.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d,e; Fig. 3
- **Would settle it:** Tabulated Ic(f=0) and Ic(f=1).
- **Summary:** Measured ratios are about 0.3, not 0.16.

### B-05: Origin of the Fraunhofer-like envelope

**Claim (verbatim).** "this pattern presumably originates from trajectories passing through the metallic semiconducting regions at the center of the plaquettes" (p. 2–3)

**Internal evidence.** None beyond the envelope itself.

**Literature.** None cited.

**Alternatives.** Single-junction Fraunhofer interference enhanced by flux focusing from the islands, and self-field effects, would give a decaying envelope; nothing separates them.

**Standard practice.** A reference junction.

**Strongest reading.** The envelope is observed; its origin is open. The paper words it as a presumption.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2–3
- **Would settle it:** A single reference junction from the same chip measured against B⊥, or a calculation of the plaquette-path contribution.
- **Summary:** Stated as a presumption with no test.

### B-06: Resistance tracks critical current

**Claim (verbatim).** "for all arrays presented, when the critical current is large, the normal-state resistance is also large" (p. 3)

**Internal evidence.** Fig. 1d–f shows darker (higher dV/dI) patches just above Ic at the commensurate fields. The maps stop within a few times Ic, so a normal-state value is not shown.

**Literature.** Not needed.

**Alternatives.** Overshoot of dV/dI at the switching edge grows with Ic sharpness.

**Standard practice.** Define and measure Rn at high bias.

**Strongest reading.** dV/dI just above Ic is enhanced at commensurate fields.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d–f
- **Would settle it:** dV/dI at a bias far above Ic, plotted against f.
- **Summary:** What is visible is a finite-bias differential-resistance enhancement, not a measured normal-state resistance.

### B-07: Flux-addition symmetry argument

**Claim (verbatim).** "for the super-honeycomb array at f = 1, uniformly adding Φ0 to every plaquette forces vortices from the 6 JJ plaquettes to the 3 JJ plaquettes" (p. 2)

**Internal evidence.** In Eq. (1) adding 2π of flux to every plaquette leaves the energy unchanged and only adds one vortex everywhere (f → f + 3). The swap of occupied plaquettes shown in Fig. 4a,c is between f = 1 and f = 2, related by f → 3 − f.

**Literature.** Standard periodicity of the frustrated XY model.

**Alternatives.** Not applicable.

**Standard practice.** State the symmetry operation used.

**Strongest reading.** f = 1 and f = 2 ground states occupy complementary plaquettes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. 4a,c
- **Would settle it:** Rewording in terms of f → 3 − f.
- **Summary:** Adding one quantum to every plaquette is a symmetry of Eq. (1); what moves vortices is f = 1 → 2.

### B-08: Vortex localisation on distinct plaquettes

**Claim (verbatim).** "In the super-honeycomb lattice, vortices localize to distinct non-identical plaquettes at different filling factors, as predicted by frustrated XY model simulations." (Abstract)

**Internal evidence.** Fig. 4a,c (calculated) places vortices on 6-junction plaquettes at f = 1 and 3-junction plaquettes at f = 2. The measurement is Ic(B), which peaks at both fields but does not say where vortices sit.

**Literature.** The f = 1 preference is attributed to lower circulating current [43]; that source was not opened.

**Alternatives.** Any commensurate state gives a peak.

**Standard practice.** Separate a simulated configuration from an observed one (P-3).

**Strongest reading.** XY simulations predict distinct plaquette occupation, and the measured integer peaks are consistent with commensurate states.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1e, Fig. 4a,c
- **Would settle it:** Vortex imaging (scanning SQUID), or a transport observable that differs between the two occupations.
- **Summary:** Shown in simulation; transport peaks at integer f do not locate vortices.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
