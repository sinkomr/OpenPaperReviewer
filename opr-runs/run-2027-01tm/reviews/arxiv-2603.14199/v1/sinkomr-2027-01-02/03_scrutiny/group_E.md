# Group E: Scanning tunneling spectroscopy

### E-01: About 0.1 eV gap in STS

**Claim (verbatim).** "our dI/dV curves in both Regions 1 and 2 of the 2-QL BT are consistent with a ∼0.1 eV gap" (p. 9; SI Fig. S14)

**Internal evidence.** Fig. S14 gives 0.090 ± 0.031 and 0.084 ± 0.029 eV from straight-line fits whose two inner windows are only 50 mV wide and hold a few points. The bias axis is V - V_dp, with V_dp 'practically defined by the dips', and its value is never stated. ARPES puts the gap between about -0.45 and -0.36 eV below E_F (Fig. 1c), so a reader cannot check that the STS dip is that gap. The paper states that quantitative extraction is challenging.

**Literature.** No outside source needed.

**Alternatives.** A dip pinned at zero sample bias (zero-bias anomaly, tip density of states) would look the same on a V - V_dp axis; the missing V_dp prevents excluding it.

**Standard practice.** State the absolute bias of the gap and the number of positions (P-23). The first is needed to tie STS to ARPES.

**Strongest reading.** Both 2 QL regions show a conductance suppression of roughly 0.1 V width.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; paper: SI Fig. S14
- **Would settle it:** Quote V_dp for each region and compare with the ARPES gap window near -0.4 eV; repeat with finer bias steps and lower modulation.
- **Summary:** A dip is visible, but its width is poorly fixed and its energy is not given.

### E-02: Edge states confirmed absent at a trivial edge

**Check.** Fig. S15d shows edge, 1 QL and substrate sharing a noise floor near 2×10^-3 in the gap, roughly twenty times the floor of Fig. 3 (about 1×10^-4, arbitrary units in both), and a 1 QL gap of 0.4-0.5 V. It shows no large in-gap edge signal, but an enhancement of the size seen in Fig. 3 (about 10^-3) would be hidden. The SI also notes the edge gap looks slightly smaller.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Fig. S15; paper: Fig. 3
- **Would settle it:** The same measurement at a 0/3 QL or 0/4 QL edge, with the noise floor of Fig. 3.
- **Summary:** The 1 QL control has a much larger gap and a higher noise floor.

### E-03: STS resolves topological edge states

**Claim (verbatim).** "scanning tunneling spectroscopy resolves topological edge states, characteristic of the 2D topological insulator phase" (Abstract; p. 8-9; Fig. 3)

**Internal evidence.** Fig. 3 shows one line scan across one boundary. In a narrow strip (the red marker, under 1 nm) dI/dV exceeds the 2 QL value, including near V_dp where the 2 QL curves dip. The excess extends well beyond the gap, which the paper says. The edge curve still dips toward V_dp and is featureless otherwise. No second edge, no map along the edge and no spatial decay into the 2 QL side are shown. The body states that 'experimentally verifying the topological nature of these states is challenging'; the abstract does not carry that limit.

**Literature.** Edge spectroscopy on WTe2 reports states filling the bulk gap at a monolayer edge [C-007]; that paper supports the method, not this identification.

**Alternatives.** (a) Trivial states at a 2 nm step from dangling bonds or local band bending. (b) Tip convolution and changed tunneling geometry at the step. (c) Substrate or interface states at the film boundary. The 0/1 QL control (E-02) has a different step height, gap and noise floor and does not exclude these.

**Standard practice.** Edge-state identification normally shows in-gap weight continuous along edges of several orientations and localized on a stated length (P-22). Needed for 'topological'.

**Strongest reading.** At the imaged 0/2 QL step, conductance near the film's gap energy is higher than in the 2 QL interior, as a 1D edge state would produce.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b-d; paper: p. 9; paper: SI Fig. S15
- **Would settle it:** Maps at fixed in-gap bias along several edges of different orientation, a film edge with a trivial comparable gap, and the decay length into the film.
- **Summary:** One step edge shows broadband enhanced dI/dV; its topological origin is not tested.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
