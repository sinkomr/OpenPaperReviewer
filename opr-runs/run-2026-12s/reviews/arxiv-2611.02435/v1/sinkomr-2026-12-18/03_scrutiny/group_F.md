# Group F: Interpretation, headline and significance

### F-01: Experimental realization of loss-induced quadrupole topology

**Claim (verbatim).** "Here, we experimentally realize loss-induced quadrupole topology in a square-octagon RLC circuit whose ideal Hermitian limit is a gapped trivial insulator." (Abstract; title; Conclusion)

**Internal evidence.** Measured: on one board at λ = 10 there is no corner concentration without resistors (Fig. 4(b), all |Zi| ≤ 1.5 Ω); with 6.61 mΩ grounding, a corner-enhanced response near ωc (corners 42–58 Ω in Fig. 3(c); 3.87 times the lossless noncorner mean in Fig. 4(d)); with 100 mΩ, a weaker one (1.45 times, interior nodes as large as corners, Fig. 4(c)). Predicted: γ̄c = 19.8, with both settings above it; I reproduced the gap closing at γ̄c (A-02).

Not measured: the bulk gap, its closing and reopening, any invariant, or any point between γ̄ = 0 and 150. The nearest loaded point is 7.6 times γ̄c and the other 118 times. The paper says its corner criterion is not the bulk invariant (p. 5). Calculation: at γ̄ ≫ λ the four lossy sites per cell are clamped to ground and the corner site keeps one bond to a grounded neighbour; its impedance is about 1/(ω²C2²R), 363 Ω at 6.61 mΩ and 24 Ω at 100 mΩ for an isolated corner at ωc (measured ≈ 44 and ≈ 8 Ω). That is the atomic limit of the quadrupole phase, so it agrees with the model, but it is also what any lattice with shorted neighbours would show.

**Literature.** Luo and Zhang [C-002] show that on-site loss drives a trivial Hermitian phase to a corner-state phase through gap closing. Gao et al. [C-003] realized a loss-induced higher-order phase in acoustics from a gapless Hermitian start; the new element here is the gapped-trivial start in an RLC circuit. Corner impedance is the accepted circuit observable [C-001], which notes that the bulk quadrupole moment has no direct circuit analogue and includes a corner without the mode as a negative control.

**Alternatives.** (1) Boundary-node detuning: partly excluded by Fig. 4(b). (2) Corner decoupling by shorted neighbours: the same physics as the strong-loss limit, with no test that separates it from a trivially dangling node (no negative-control termination, no perturbation of the corner node). (3) Residual loss and spread set the height (the measured corners are about 8 times below the ideal model, C-03).

**Standard practice.** Data on both sides of the predicted threshold on the same lattice (P-26; with R_c = 0.78 Ω, resistors of about 0.1 to 5 Ω would do), and a negative-control termination as in [C-001] (P-8). Neither is present.

**Authors' likely reply (Phase 7 defence pass).** Markers B (γ̄ = 0, trivial), C and D (above γ̄c, quadrupole) straddle the predicted boundary on one lattice, Fig. 1(b) codes them unresolved/resolved, and p. 5 says the corner criterion "characterizes response visibility, not the bulk topological invariant". That answers the charge that the experiment does not cross the predicted boundary at all, and it supports the narrower statement below; it does not supply the gap, the invariant or any point near γ̄c, and the title and conclusion ("We have experimentally realized loss-induced quadrupole topology") go beyond it. Severity stays Major.

**Strongest reading.** Adding mΩ-scale patterned grounding to sublattices b, c, f, g of a λ = 10 RLC board with no corner response at γ̄ = 0 produces a corner-enhanced impedance response near ωc (3.9 times the lossless noncorner mean at 6.61 mΩ; 1.45 times at 100 mΩ), in the region that the authors' model assigns to q_xy = 1. The loss-driven transition and the bulk invariant were not measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b) markers A–D, Fig. 4(b)–(d), p. 5–6; C-001; C-002
- **Would settle it:** sweep the grounding resistance on the same board across R_c ≈ 0.8 Ω (for example 0.1, 0.4, 0.8, 1.5, 3, 6 Ω), show the corner ratio against γ̄ with uncertainties, and add a termination that the model predicts has no corner mode.
- **Summary:** Loss switches on a corner response in the predicted region; the transition, gap and invariant are not measured and no data lie within a factor 7 of the threshold.

### F-02: Corner-localized responses consistent with the predicted phase

**Claim (verbatim).** "Impedance spectroscopy and spatial maps reveal corner-localized responses consistent with the predicted quadrupole phase." (Abstract; Conclusion)

**Internal evidence.** Corner responses: Fig. 3(c) and 4(d) (R = 6.61 mΩ): the four corners are the four largest nodes (42–58 Ω), 3.9 times the lossless noncorner mean. Fig. 4(c) (R = 100 mΩ): the corner mean is 1.45 times the lossless noncorner mean and several interior nodes (≈ 9–10 Ω) match or exceed the corners (≈ 7–8.5 Ω), which the paper acknowledges ("Substantial noncorner responses limit the contrast in (c)"; "markedly different degrees of corner contrast at the two loss strengths", Conclusion). So the response is corner-dominated in one configuration and corner-enhanced on average in the other. The spectra support the maps only in envelope (C-05). The claim is a statement of consistency and carries its own qualifier in the conclusion.

**Literature.** As F-01 ([C-001]).

**Alternatives.** As F-01 and C-03.

**Standard practice.** Quantitative corner/edge/bulk ratios with uncertainty, on more than one board (P-20, P-21).

**Strongest reading.** At the strongest loss the four corners are the largest node impedances, about four times the typical lossless noncorner node, consistent with the predicted phase; at the weaker loss the corner enhancement is modest (1.45 times).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c), 4(c), 4(d); p. 5–6
- **Summary:** Corners are the largest nodes at the stronger loss (about 4 times the typical lossless node); at the weaker loss the contrast is 1.45 times, as the paper says.

### F-03: Loss-controlled higher-order boundary responses and the role of modal contributions

**Claim (verbatim).** "These observations demonstrate loss-controlled higher-order boundary responses and show that their visibility depends on modal contributions as well as the bulk topological phase." (Conclusion, p. 6)

**Internal evidence.** The corner response is absent at γ̄ = 0 (Fig. 4(b)), present at γ̄ = 1.5×10² (Fig. 4(c)) and stronger at 2.3×10³ (Fig. 4(d)); within the same predicted phase the contrast differs by a factor 2.7, so visibility is not set by the phase alone. "Depends on modal contributions" is true by construction because Eq. (3) writes the impedance as a sum over modes; the paper says the measurements "do not isolate a unique cause" and calls the mechanism "a qualitative explanation, not a quantitative fit". The sentence "show that" is stronger than that hedge but what it asserts, dependence on modal weights, follows from Eq. (3) and not from the data.

**Literature.** None needed.

**Alternatives.** As D-02.

**Standard practice.** To show a mechanism one needs a fit or a measurement that isolates it; not claimed in the text.

**Strongest reading.** Corner visibility is controlled by the patterned loss, and within the predicted phase it varies with the loss; the identification of which modes cause the variation is not tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b)–(d), Eq. (3), p. 6
- **Summary:** Corner visibility switches on with loss and varies within the predicted phase; the modal-weight dependence is an identity, and the mechanism is untested.

### F-04: Connection of dissipation-driven topology to observable boundary responses

**Claim (verbatim).** "These results connect dissipation-driven topology to observable boundary responses in RLC circuits." (Abstract)

**Internal evidence.** The boundary response is observable (F-02). The link to dissipation-driven topology is through the model's phase diagram (Fig. 1(b)), not through a measurement of the transition or of an invariant (F-01). The paper itself separates the two: its corner criterion "characterizes response visibility, not the bulk topological invariant".

**Literature.** As F-01.

**Alternatives.** As F-01.

**Standard practice.** As F-01.

**Strongest reading.** The results show corner-enhanced responses in a circuit whose parameters the model places in the loss-induced quadrupole phase; the connection is by consistency, not by an observed transition.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-01
- **Basis:** paper: Fig. 1(b), p. 5–6
- **Would settle it:** the resistance sweep across R_c described under F-01.
- **Defence note (Phase 7):** the authors can reply that "connect" is met by Fig. 1(b) (markers A–D on the computed phase diagram, coded by observed corner enhancement) and that the paper words the link as "consistent with the predicted quadrupole phase" (abstract; Conclusion, p. 6). That reply holds only for the narrower statement above; the sentence in the abstract stands beside "we experimentally realize loss-induced quadrupole topology" and inherits its gap, so the headline needs the same narrowing. Severity stays Major (a headline claim judged Partially Supported).
- **Summary:** Boundary responses are observed in the predicted phase; the link to the dissipation-driven transition is by consistency, not by a measured transition.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-02
- Registry changes made in this phase: none
