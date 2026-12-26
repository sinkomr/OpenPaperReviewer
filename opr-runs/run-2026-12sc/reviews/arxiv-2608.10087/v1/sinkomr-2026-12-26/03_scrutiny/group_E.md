# Group E: Context, novelty and implications

### E-01: Long charge relaxation only seen elsewhere before

**Claim (verbatim).** "Previously, such long timescales for charge relaxation have been only observed in other platforms such as single-electron transistors [25]." (p. 4)

**Internal evidence.** The paper offers only reference [25].

**Literature.** Reference [25] does report slow charge relaxation in single-electron transistors [C-004]. But Meißner et al. (the paper's [22]) measured individual fluctuators switching on scales from hours to minutes with a superconducting qubit [C-001]; Klimov et al. ([5]) report defect jump rates of about 50 µHz to 5 mHz on a transmon [C-002]; Lisenfeld et al. ([30]) describe slow bistable charge fluctuators causing hysteresis in electric-field sweeps [C-003].

**Alternatives.** The sentence may intend charge relaxation after a voltage step, as distinct from equilibrium telegraph switching. For a two-state fluctuator the two times are the same quantity (1 over the sum of the rates), and the paper's model uses it that way.

**Standard practice.** A priority statement needs a comparison with the defect-switching literature (P-12).

**Strongest reading.** Seconds-scale fluctuator relaxation measured under electric-field ramps on a transmon; not the first long fluctuator timescale in superconducting circuits.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002; C-003
- **Would settle it:** Restating the sentence to say what is new relative to references [5], [22] and [30].
- **Summary:** Fluctuators switching over minutes to hours have been measured with superconducting qubits, including work the paper cites.

### E-02: Typical TLS timescales and the 10-100 ms works

**Claim (verbatim).** "coherence times are typically measured in microseconds, with only a few recent works demonstrating relaxation times in the 10-100 ms range [16, 26]" (Introduction, p. 1)

**Internal evidence.** Background statement.

**Literature.** Reference [26] reports a longest T1 exceeding 5 ms [C-005]. Reference [16], read as arXiv v1, sets the TLS decay rate to zero in its fits because it is too small to resolve and states no 10-100 ms value [C-006]. Reference [15], cited elsewhere in the paper, reports more than 50 ms [C-007].

**Alternatives.** A published or later version of [16] might give values; only v1 was listed on arXiv on 2026-12-26, and it is the preprint the paper cites.

**Standard practice.** Not applicable.

**Strongest reading.** Long-lived TLS with lifetimes of milliseconds [26] to more than 50 ms [15] have been reported.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-006; C-007
- **Would settle it:** Citing [15] for the tens-of-milliseconds range and giving [26] as milliseconds.
- **Summary:** Neither cited work, in the versions read, states a TLS relaxation time of 10-100 ms; the longest in [26] is about 5 ms.

### E-03: TLS-phonon rates in the kHz range

**Check.** Faoro and Ioffe estimate a phonon relaxation rate of 10^2 to 10^3 s^-1 for 5 to 10 GHz TLS [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-008
- **Summary:** The cited paper estimates 100 to 1000 per second for 5-10 GHz defects.

### E-04: Hysteresis previously attributed to slow fluctuators

**Check.** [22] shows hysteresis of defect energies from slow fluctuators under strain [C-001]; [30] states that field-tunable fluctuators can cause hysteresis in electric-field sweeps [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; C-003
- **Summary:** [30] states the electric-field mechanism; [22] shows the strain analogue.

### E-05: Memory can introduce correlated noise

**Claim (verbatim).** "the associated memory effects which can introduce temporally correlated noise." (Abstract)

**Internal evidence.** A qubit's relaxation at a given voltage depends on the earlier ramp, which is a temporal correlation when fields are changed.

**Literature.** Not needed for the modal statement.

**Alternatives.** At a fixed bias far from the fluctuator's symmetry point the model itself gives no switching, so the statement applies mainly to field-driven operation.

**Standard practice.** A noise autocorrelation at static bias after a step would measure the effect.

**Strongest reading.** The claim as written ("can introduce").

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 4
- **Summary:** History-dependent defect positions under field changes imply correlated relaxation; noise at fixed bias was not measured.

### E-06: Method maps bath dynamics in detail

**Claim (verbatim).** "Our method enables detailed mapping of the dynamics of the bath's coupled microscopic degrees of freedom and the associated memory effects" (Abstract)

**Internal evidence.** The maps resolve individual sweeps and show discrete switching of a defect position, from which the state of a coupled fluctuator is inferred.

**Literature.** Fast tracking of relaxation and TLS with switching up to about 10 Hz has been demonstrated [C-009]; Meißner et al. resolve fluctuator rates up to 125 Hz by statistics [C-001].

**Alternatives.** Not applicable.

**Standard practice.** The reach of the method (fluctuators coupled to strong defects only; rates set by the sweep) could be stated.

**Strongest reading.** The claim as written, for fluctuators that shift a strongly coupled defect.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2-4
- **Summary:** Fast repeated field sweeps do resolve single-sweep switching of a strong defect and, through it, a coupled fluctuator.

### E-07: Use for stabilization and error correction

**Claim (verbatim).** "This information may be used to improve qubit-stabilisation and quantum error correction protocols." (Abstract)

**Internal evidence.** No simulation, protocol or measurement addresses it.

**Literature.** The references concern field-based stabilization and were not opened.

**Alternatives.** Not applicable.

**Standard practice.** An outlook would normally name what would be changed in a protocol, such as the approach direction of a field setting.

**Strongest reading.** The observation is relevant to field-tuning protocols (approach a bias from a fixed direction, as [30] already recommends [C-003]).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract, Discussion
- **Would settle it:** A test of a stabilization protocol with and without use of the measured history dependence.
- **Summary:** No protocol is proposed or tested; it is an outlook statement.

## Group E summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
