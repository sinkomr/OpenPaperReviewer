# Group G: Prior work and significance

### G-01: A route from a gapped trivial insulator by patterned loss [59]

**Check.** [61] (opened, C-002) says "non-Hermitian potentials can drive a quantum phase transition from normal insulators to QQIs, even when the system is topologically-trivial in the Hermitian limit" for the same model, with on-site loss on b, c, f, g. [59]'s bibliographic record (title "Analogous quadrupole topology induced by non-Hermiticity") matches and its abstract (read in Phase 7, C-001) states the loss-induced route ("the trivial lattices can also give rise to nontrivial quadrupole topology"); its full text was not opened, so the closure and reopening of the gap rests on [61] and the paper's own formula.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** An opened earlier paper on the same model states the route; the abstract of [59] says the same; its full text was not read.

### G-02: Prior loss-induced experiments with a gapless Hermitian limit

**Check.** [57] (opened, C-003): "Here, we report the experimental realization of a higher-order TI in an acoustic crystal, whose nontrivial topology is induced by deliberately introduced losses", with "a gapless phase" in the Hermitian limit. So the statement is right for [57] and it fixes the novelty claim of the present paper: a gapped trivial Hermitian limit. In Phase 7 the abstract of [58] (C-008), a circuit experiment in which resistive loss induces second-order topology with gapped edge states and corner states, and of [55] (C-009), a dissipation-stabilized edge state in a 1D lattice, were read; neither abstract states whether the Hermitian limit is gapless, so that clause is confirmed for [57] only. [56] (C-010) was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** [57] reports loss-induced higher-order topology from a gapless Hermitian system, as stated; [55] and [58] abstracts do not state the Hermitian limit; [56] not opened.

### G-03: Connecting dissipation-driven topology to observable boundary responses

**Claim (verbatim).** "These results connect dissipation-driven topology to observable boundary responses in RLC circuits." (Abstract)

**Internal evidence.** The results are corner-dominated impedance responses on a board with and without grounding resistors (D-03, E-01). The topology is computed, not measured (D-01), and the paper itself says "a nontrivial bulk index alone does not guarantee a corner-dominated response" and that the corner criterion "characterizes response visibility, not the bulk topological invariant" (pp. 5-6).

**Literature.** [57] measured bulk and edge signatures along with corner states (C-003), which is what a "connection" to topology normally requires.

**Alternatives.** As in D-01.

**Strongest reading.** The measured corner impedance responses appear when patterned loss is added to a trivial-Hermitian circuit and grow as R decreases, in the direction predicted by the loss-induced quadrupole phase; a connection to the topology rests on the calculation and is not tested in the experiment.

**Defence check (Phase 7).** The authors can point to Fig. 1b, which places the four measured configurations A-D on the calculated diagram with resolved and unresolved markers. All lossy points lie at nominal gamma_bar of 1.5e2 or more, far from the boundary at 19.8, and the paper says (p. 5) the criterion "characterizes response visibility, not the bulk topological invariant". Severity stays Major.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Figs. 3-4, p. 5-6; C-003
- **Would settle it:** as for D-01.
- **Summary:** Corner responses are shown, but a link to the topology is by calculation only.

### G-04: Loss-controlled responses and the role of modal contributions

**Claim (verbatim).** "These observations demonstrate loss-controlled higher-order boundary responses and show that their visibility depends on modal contributions as well as the bulk topological phase."

**Check.** "Loss-controlled": the corner response is absent without grounding (4b), weak at R = 100 mohm and clear at 6.61 mohm, which does show control of the corner response by the grounding. "Depends on modal contributions": the only support is Eq. (3) and a qualitative argument (SM S6, E-02), and the paper itself says the measurements "do not isolate a unique cause". The first half stands; the second is argued.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b-d, p. 6
- **Would settle it:** a modal analysis of the measured response.
- **Summary:** Corner contrast is controlled by the grounding; the modal explanation is untested.

## Group G summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
