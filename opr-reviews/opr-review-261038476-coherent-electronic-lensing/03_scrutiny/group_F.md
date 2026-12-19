# Group F: Spatial maps and simulations

Passages re-read: p. 7–8, Fig. 3 (rendered at 400 dpi), SI p. 13–15, Table S1, Fig. S5.

### F-01: Background and intricate pattern in G(Vtip, xtip)

**Check.** Fig. 3a shows lower G (light) at positive and higher G (dark) at negative Vtip, strongest near xtip = 0 and weaker towards ±2.5 µm, and arcs that evolve with both xtip and Vtip, as described. Attributing the arcs to tip-modified FP interference is supported in the broad sense of D-05 (tip acts on FP phase); no stronger mechanism is asserted in this sentence.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-02: Line cuts show that the SGM fringes are tip-tuned FP interference

**Claim (verbatim).** "These curves share the same oscillatory behavior, demonstrating that the fringe pattern observed in SGM maps is ascribable to tip-tuned FP interference." (p. 7)

**Internal evidence.** Fig. 3b compares G(xtip) at Vtip = 10 V, ytip = 0 from the Vtip–xtip scan with the same line from the 2D map (Fig. 3f). The envelopes agree and four or five of the marked extrema coincide (the one near −0.3 µm less clearly). This shows that two separate measurements at the same tip settings give the same fringes, a reproducibility result. It does not by itself show the fringes are FP interference: that attribution comes from the tip-parked analysis of Fig. 2, which was done with the tip at the junction centre only, and is extended to all tip positions by argument and by the simulations (F-05). A direct control, the same maps in the electron-doped regime where there is no n-p-n cavity and FP should be weak (as on the electron side of Fig. 2a), is not shown.

**Literature.** Herbschleb et al. [C-004] attributed SGM halos over a graphene p-n-p junction to FP resonances by tracking them against the back-gate; a similar VBG dependence of the map fringes would test the FP origin here.

**Alternatives.** Tip-induced modulation of disorder-related interference (puddle resonances) would also give arcs; it would not depend on the n-p-n cavity.

**Standard practice.** A control in which the claimed mechanism is absent (P-6): maps at VBG above the CNP.

**Strongest reading.** The fringes in the SGM maps are reproducible between measurements and coincide with the Vtip–xtip pattern that, at the junction centre, is FP-like; that they are FP interference at all tip positions is plausible but not shown by a control.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3b, 3f, Fig. 2a; C-004
- **Would settle it:** SGM maps at VBG > VCNP (unipolar n-n-n junction) at the same Vtip, showing whether the fringes vanish or weaken

### F-03: Circular fringes follow equipotentials of ⟨Vtip⟩

**Claim (verbatim).** "Equipotential lines of the ⟨Vtip (xtip , ytip )⟩ term have a circular shape, which means that along such lines the renormalization of the Fermi momentum is the same. This gives rise to the circular shape of conductance fringes observed experimentally" (p. 7)

**Internal evidence.** For a radially symmetric tip potential averaged over the junction, tip positions with equal ⟨Vtip⟩ form closed curves around the junction, so a global FP shift gives closed fringes around it. The averaging area is a 3 µm × 0.6 µm strip, so close to the junction the contours are elongated along x rather than circular; the measured fringes (Figs. 1c, 3c–f) are indeed elongated ellipses. No computed ⟨Vtip⟩ contours are overlaid on the data.

**Literature.** Concentric fringes following tip iso-potentials are a standard SGM signature [C-007].

**Alternatives.** None needed for the shape.

**Standard practice.** An overlay of computed contours would make the statement quantitative; optional.

**Strongest reading.** The closed, roughly elliptical fringe shape follows from the global ⟨Vtip⟩ term.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1c, 3c–f, Eq. 1; C-007

### F-04: Lensing makes the pattern deviate from ⟨Vtip⟩ equipotentials

**Check.** Asserted; the paper shows neither computed ⟨Vtip⟩ contours to compare with the measured fringes nor a simulation with the local term switched off. The intersecting fringe families (Fig. 1c) do show that the pattern is not a single set of nested contours, which is compatible with the claim but also with disorder or with interface effects (D-05).

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7, Figs. 3c–f
- **Would settle it:** the Kwant simulation repeated with the tip replaced by its spatial average ⟨Vtip⟩ only, compared with the full simulation and the data

### F-05: Numerical simulations reproduce the fringe pattern

**Claim (verbatim).** "Besides the global background modulation of G, the numerical simulations effectively reproduce the fringe pattern observed in the experimental maps." (p. 8)

**Internal evidence.** Figs. 3i,j show simulated maps over the junction footprint only (about 3 × 0.9 µm), on a coarse grid (pixels of roughly 100 nm, against 20 nm for the data). They show bright clusters in a row along x with darker edges. The measured zooms (Figs. 3g,h) show smoother vertical arcs. A resemblance in the number and spacing of features along x can be seen; a fringe-by-fringe correspondence cannot. The background also differs: the simulated edges reach ≈85–90 e²/h while the data stay near ≈75–78 e²/h on the same colour scale, which the paper acknowledges ("Besides the global background modulation"). Parameters (R = 436 nm, β = 21.6 meV V^−1/2, µleads, m, disorder strength, correlation length and coverage) are listed (Table S1) but how they were chosen is not stated, and the disorder is a random puddle configuration (whether one realization or an average is not stated, P-42). A particular disorder realization determines much of a simulated map's fine structure. No quantitative comparison (correlation, line cuts) is given, and the circular fringes outside the junction, which are the most visible feature of the data, are not simulated.

**Literature.** The Lorentzian tip and coarse-grained lattice follow [58] and [57] (records checked, not opened).

**Alternatives.** A simulation with no local term (⟨Vtip⟩ only), or with different disorder realizations, would show which features come from the lensing term; not done.

**Standard practice.** Quantitative comparison and parameter sensitivity (P-35, P-36).

**Strongest reading.** A tight-binding model with a Lorentzian tip and smooth contact doping produces tip-position-dependent conductance structure inside the junction footprint with a spacing comparable to the measured one.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g–j, Table S1, SI p. 14–15
- **Would settle it:** simulated maps over the full measured area with line-cut comparisons to Figs. 3e,f, for several disorder realizations and with the local term removed

### F-06: Simulations exclude non-tip-induced effects

**Check.** The fringes move with the tip by construction, so the claim, as written, is either trivially true (any SGM fringe is tip-induced) or too vague to test, because the "other non-tip-induced effects" are not named. A simulation that resembles the data (F-05) does not exclude alternatives unless they are simulated too; the simulation itself includes disorder. To be testable it would need to name the alternative effects and show simulations in which they produce different maps.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8
- **Would settle it:** a named list of alternatives (e.g. disorder resonances, interface displacement) with simulations showing they give different maps

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-05 (G-01, G-08), F-03, F-04 (G-10)
- Registry changes made in this phase: none
