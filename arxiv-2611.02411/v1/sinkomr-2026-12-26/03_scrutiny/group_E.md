# Phase 3, group E: Interpretation, conclusions and support

### E-01: direct link between coupling and robust ZBPs

**Claim (verbatim).** "Our results establish a direct link between tunable coupling and robust ZBPs" (Abstract; conclusion)

**Internal evidence.** Robust peaks in field scans: VSG 1.5-2.04 V. Absent: the scans at 2.48, 3.45 V and above. In the field scans the robust settings have Δ 0.31-0.36 meV and the weak ones 0.17-0.30 meV, so there is a correlation. But VSG also changes µ (the text's own explanation, C-04), and VTG differs between regimes by up to several volts (3.8-4.9 V against 1.8 to -1.5 V), changing barrier and dot states. Δ is 0.30 meV at both 2 and 3 V, and the peak degrades above 2.2 V on one trajectory. Device 2 has a larger gap at negative VSG and no robust ZBPs (no field data shown). The introduction counts charge transfer, and so µ, among the effects of coupling; a gate also shifts µ directly, and VTG retuning changes the barrier, so this does not isolate coupling.

**Literature.** Electric fields change coupling, g, spin-orbit strength and µ together [C-005].

**Alternatives.** (1) µ leaving the window where coalescence occurs; (2) a different dot or disorder configuration at very different VTG; (3) g or spin-orbit changes. None is excluded.

**Standard practice.** Vary coupling at controlled µ and barrier, repeat in more than one device (P-4, P-12). The paper says reproducibility remains to be shown.

**Strongest reading.** In one device, long near-zero peaks occur at low super-gate voltages, where the gap is on average larger, and not at high ones. A link to the gate setting is shown; that coupling is the controlling variable is not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1d, 2, S5, S6, S7; C-005
- **Would settle it:** Coupling varied at fixed µ and barrier (dual-side gating or simulation-calibrated gate pairs) across several devices.
- **Summary:** A gate-voltage correlation in one device; coupling not separated from µ or barrier.

### E-02: guidelines

**Claim (verbatim).** "providing guidelines on engineering Majorana zero modes and topological qubits." (Abstract)

**Internal evidence.** No design rule (target Δ, spacer thickness, gate window) is derived.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** State the rule.

**Strongest reading.** The observations suggest keeping this device at low super-gate voltage.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: conclusion
- **Would settle it:** A stated, testable design rule.
- **Summary:** No guideline beyond a gate range in one device.

### E-03: consistent with Majoranas, not proof

**Check.** Local tunnelling cannot exclude trivial coalescing states or quasi-Majoranas [C-015, C-010]; the statement is limited accordingly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-015; C-010
- **Summary:** Appropriately limited.

### E-04: interlayer enables robust ZBPs

**Claim (verbatim).** "The presence of PbEuTe interlayer enables the observation of robust ZBPs [42]." (Conclusion; SM growth)

**Internal evidence.** The SM says no robust ZBPs were seen without the interlayer after three years of search; no data or count of devices is shown.

**Literature.** Ref. [42] (read as arXiv:2309.01355v1) reports hard gaps of about 1 meV in PbTe-Pb wires on a Pb0.99Eu0.01Te substrate. It reports no Pb0.97Eu0.03Te spacer and no ZBP search [C-004].

**Alternatives.** Other growth or processing changes over the same period.

**Standard practice.** Show the comparison devices.

**Strongest reading.** The authors' unshown experience is that the spacer was needed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM growth; C-004
- **Would settle it:** Data from devices without the spacer, with their number and gate coverage.
- **Summary:** The cited paper does not address this and no data are shown.

### E-05: consistent with a dot simulation

**Check.** Ref. [17] (arXiv:1203.4488v4) simulates NS junctions with depleted or smoothly varying regions that host Andreev states and crossings before the transition; it does not model a quantum dot as such [C-006].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** Cite a dot-nanowire calculation such as ref. [68].
- **Summary:** Similar physics, but not a quantum-dot simulation.

### E-06: theory on dot robustness

**Check.** Abstracts of [63] and [64] propose a dot at the wire end to quantify non-locality, and [65] shows quasi-Majoranas mimic such signatures [C-008, C-009, C-010].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-008; C-009; C-010
- **Summary:** Sources say what they are cited for.

### E-07: gap visibility theory

**Check.** [67] finds the gap-closing signature essentially invisible in a range of parameters because of the low-energy wave-function amplitude near the wire ends [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007
- **Summary:** Source supports the statement.

### E-08: data and code available

**Claim (verbatim).** "Raw data and processing codes within this paper are available at [71]." (Data availability)

**Internal evidence.** The archive holds raw .dat files with settings for the figures and a plotting notebook; the data could be re-processed. The notebook imports py_analysis_toolkit, which is not included, so it does not run from the deposit alone.

**Literature.** Deposit opened [C-014].

**Alternatives.** Not applicable.

**Standard practice.** Include or cite the analysis package.

**Strongest reading.** Raw data are available; the code is incomplete.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-014
- **Would settle it:** Add the analysis package or a version pin and link.
- **Summary:** Data complete enough to re-process; a needed package is missing.

## Group E summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
