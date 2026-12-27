# Group E: Spatial pattern and simulations

### E-01: background follows the sign of Vtip

**Check.** Fig. 3a shows lower G for positive and higher G for negative Vtip, strongest near the centre.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Plain in Fig. 3a.

### E-02: line cuts show the pattern is tip-tuned FP interference

**Claim (verbatim).** "These curves share the same oscillatory behavior, demonstrating that the fringe pattern observed in SGM maps is ascribable to tip-tuned FP interference." (p.7)

**Internal evidence.** The cuts in Fig. 3b agree in background and several bumps. They measure the same quantity at the same settings, so this shows repeatability, not mechanism. The FP attribution rests on Fig. 2.

**Literature.** Not needed.

**Alternatives.** Any reproducible tip-dependent effect gives agreeing cuts.

**Standard practice.** Show fringes vanish where FP is absent, e.g. electron doping (P-3).

**Strongest reading.** The two acquisitions reproduce one another.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** the same maps at an electron-doped gate voltage.
- **Summary:** Agreement shows repeatability, not FP origin.

### E-03: circular shape from circular equipotentials of the average tip potential

**Claim (verbatim).** "Equipotential lines of the ⟨Vtip (xtip , ytip )⟩ term have a circular shape … This gives rise to the circular shape of conductance fringes" (p.7)

**Internal evidence.** Asserted. Calculation: averaging 1/(1 + ρ²/R²), R = 0.43 µm, over a 3 × 0.53 µm junction, the contour through (0, 0.8 µm) crosses the x axis at 1.68 µm (ratio 2.1), and the one through (0, 1.5 µm) at 2.2 µm (ratio 1.5). The contours are ovals elongated along the junction. The outer arcs in Figs. 1c and 3c-f are also somewhat wider than tall (rough visual judgement), less so than computed. The paper itself says the local term makes each pattern deviate from the equipotentials (p.7).

**Literature.** Not needed.

**Alternatives.** A longer-ranged tip potential would give rounder contours; arcs centred at different points would arise from local features or the junction ends.

**Standard practice.** Overlay computed contours on a map (P-8).

**Strongest reading.** The average shift gives closed, rounded, elongated contours that bend fringes around the junction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.7, Figs. 1c, 3c-f
- **Would settle it:** computed <Vtip> contours with the fitted tip profile over the measured arcs.
- **Summary:** The computed contours are elongated ovals rather than circles.

### E-04: simulations reproduce the fringes

**Claim (verbatim).** "the numerical simulations effectively reproduce the fringe pattern observed in the experimental maps." (p.8)

**Internal evidence.** At 600 dpi, Fig. 3i,j against 3g,h: the simulations show a blocky, nearly left-right symmetric pattern of spots and a strong dark rim reaching the top of the scale (about 85-90 e²/h), where the data show curved streaks and values near 75-78 e²/h. The central reduction is reproduced; arcs are not. Only the zoomed window is simulated, although arcs lie mainly outside it.

**Literature.** The same group's earlier simulation of this device type included a tip-dependent barrier term and reports good agreement for Isw background maps [C-004]; this says nothing about fringes here.

**Alternatives.** Background agreement follows from any Lorentzian local gate.

**Standard practice.** Full-area simulation, matched scale, a correlation value (P-13).

**Strongest reading.** The simulations reproduce the central background reduction and its growth with Vtip.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3g-j
- **Would settle it:** full-map simulations compared after identical background removal.
- **Summary:** The simulated maps do not show the measured fringe pattern.

### E-05: simulations exclude non-tip-induced origins

**Claim (verbatim).** "This allows us to exclude other non-tip-induced effects as the origin of our experimental observations." (p.8)

**Internal evidence.** A simulation that contains a tip cannot exclude other causes, and the match is poor (E-04). The data themselves, changing with Vtip and tip position, show the tip is involved.

**Literature.** Not needed.

**Alternatives.** Not excluded by this step.

**Standard practice.** Measured controls (P-3).

**Strongest reading.** The tip's involvement is shown by the experiment.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** E-04
- **Basis:** paper: p.8
- **Would settle it:** a tip-grounded or retracted control.
- **Summary:** The inference does not follow from simulations.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
