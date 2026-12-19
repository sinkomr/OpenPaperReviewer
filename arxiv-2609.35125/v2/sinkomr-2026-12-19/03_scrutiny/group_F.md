# Group F: Framing and significance

### F-01: Gate reflectometry established as scalable and powerful for topological phases and charge dynamics

**Claim (verbatim).** "This work establishes gate reflectometry as a highly scalable and powerful methodology for exploring topological phases and internal charge dynamics in van der Waals heterostructures." (Abstract; Conclusion)

**Internal evidence.** What is shown is one device (one cool-down; no second device is shown, P-19): the RF response follows the n = 0 gap line (B-01), a 6 fF difference is extracted (D-01), and the response is compared with DC (B-10). "Scalable": the circuit is a wire-bonded NbTiN chip beside the sample on a PCB; the paper says on-chip resonators "can be" scalable (Conclusion) but shows none and multiplexing only by simulation (E-01). "Topological phases": none is observed, no field-induced edge states, correlated or superconducting phase. "Internal charge dynamics": the layer polarizability is a calculation (E-01, E-02). "Powerful": the sensitivity (capacitance resolution, averaging time) is not given, and the resistive cutoff (B-09) limits what the signal measures.

**Literature.** Gate-coupled microwave readout of BLG was shown in C-002 and source-contact reflectometry in C-005; the extension to topological phases is not tested in any of them in the sources I opened.

**Alternatives.** Not applicable (a claim of significance).

**Standard practice.** A claim that a method "establishes" a methodology for a class of systems usually has data on more than one case or a demonstrated figure of merit (P-12, P-19).

**Strongest reading.** In one BLG/WSe2 device a gate-coupled lumped-element resonator tracked the displacement-field gap and gave a capacitance change consistent with a screening-penetration model; use for topological phases, scaling and layer charge dynamics is proposed, not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** none
- **Basis:** paper: whole paper, Conclusion p. 7 ("can be an effective, scalable option")
- **Would settle it:** Data on a second device and on a correlated or topological phase, a stated capacitance resolution, and a measured CdB.
- **Summary:** The demonstrated result is gap and capacitance sensing in one device; scalability, topological phases and layer dynamics are not demonstrated.

### F-02: An alternative readout method based on gate reflectometry

**Check.** The paper demonstrates a lumped-element gate-coupled reflectometer on a BLG device, with a simultaneous DC cross-check, as an alternative to bridge and source-drain readouts. Gate-coupled microwave readout of BLG was already reported by C-002, which the paper cites ("In gate reflectometry [56]"), and the paper does not claim to be first. As a demonstration of an alternative method, it stands.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2-4; C-002
- **Summary:** A working gate-reflectometry readout is shown, with prior gate-coupled work cited.

### F-03: Capacitance methods in bilayer graphene use bridge and source-drain setups

**Check.** C-006 uses a capacitance bridge on bilayer graphene and C-005 uses reflectometry through the source contact; both are as described. Opened in Phase 7: [62] (C-015) and [58] (C-012) use a cryogenic capacitance bridge; [59] (C-013) connects an RF tank circuit to the source of a bilayer graphene device; [61] (C-014) measures the penetration-field capacitance by a low-frequency AC current, which fits "bridge type" only loosely.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005; C-006; C-012; C-013; C-014; C-015
- **Summary:** All six sources, opened in this run, use bridge or source-contact reflectometry methods; one is a low-frequency AC method.

## Group F summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
