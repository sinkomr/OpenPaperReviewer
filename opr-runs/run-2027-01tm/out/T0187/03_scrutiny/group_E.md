# Group E: calculations and layer stacking

### E-01: single-layer edge states

**Check.** Fig. 5b shows crossing edge branches in the gap for both terminations, as predicted earlier [C-006]. DFT settings are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** agrees with earlier calculations

### E-02: conductance per channel

**Check.** "Each of these" refers to each of a counter-propagating pair. A helical edge (the pair) carries e²/h in total [C-010]; 2e²/h is for two edges of a sample.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-010
- **Would settle it:** say e²/h per helical edge.
- **Summary:** e²/h is per helical pair, not per mover

### E-03: two-layer spectrum

**Check.** Fig. 5d shows a second pair of edge branches, clearly split for the Te2 termination and nearly overlapping for ZrTe3. No functional, spin-orbit or geometry settings are given (P-19).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** visible in Fig. 5d

### E-04: conductance grows with layer number

**Claim (verbatim).** "We anticipate that this effect extends to higher-layer terminations, where stacking further increases the number of spin channels and, consequently, the total conductance at taller edges." (p. 11)

**Internal evidence.** Only one and two layers are computed; no conductance is computed or measured. The support offered is Fig. 4d (B-08).

**Literature.** A weak topological insulator's side faces are expected to host surface states from stacked layers [C-006]; two coupled helical pairs are not protected by time reversal, so channel counting does not give conductance under disorder.

**Alternatives.** Not applicable.

**Standard practice.** Calculation or transport for several thicknesses.

**Strongest reading.** In the weak-coupling limit the number of edge channels is expected to grow with layers; conductance is not shown to.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-08
- **Basis:** paper: Fig. 5, Fig. 4d
- **Would settle it:** transport or AC conductivity versus edge height.
- **Summary:** extrapolation from two layers; near-field amplitude is not conductance

### E-05: no Dirac cone on the (010) terrace

**Check.** Fig. 5 shows edge spectra of ribbons, not a (010) surface spectrum, and no relaxed-parameter details. The statement itself agrees with STM/ARPES [C-004, C-005].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5; C-004
- **Would settle it:** show the slab spectrum or cite the STM work for it.
- **Summary:** true per STM, but not shown by Fig. 5

### E-06: gaps do not disrupt individual-layer edge states

**Claim (verbatim).** "providing compelling evidence that magnetic-field-induced gaps do not disrupt individual-layer edge states at energies of ∼100 meV." (Abstract)

**Internal evidence.** The inference runs from linear layer scaling (B-08, not established) to preserved layer identity. The DFT (Fig. 5) has no magnetic field, although p. 9 introduces it to explain the absence of field-induced hybridisation. Step-edge contrast is present at 3-4 T.

**Literature.** A gap of order 10 meV is expected to matter little for a 116 meV response; that is an expectation, not a measurement here.

**Alternatives.** Any edge contrast, including topographic, that survives in field gives the same observation.

**Standard practice.** Layer-resolved spectra or a calculation with B (P-19).

**Strongest reading.** Edge-localised contrast at about 116 meV is not suppressed up to 4 T. Whether each layer keeps a separate channel is not tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-08
- **Basis:** paper: Fig. 4d, Fig. 5, p. 9
- **Would settle it:** field-dependent calculation for stacked edges and thickness series in field.
- **Summary:** persistence of contrast is shown; per-layer preservation is not tested

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
