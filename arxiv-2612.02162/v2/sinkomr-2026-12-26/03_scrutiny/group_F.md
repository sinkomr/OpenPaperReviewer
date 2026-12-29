# Scrutiny, group F: Instanton interpretation and significance

### F-01: Decoherence channel isolated

**Claim (verbatim).** "Here we isolate this channel through thermoelectric measurements on nanopatterned YBa2Cu3O6.9 films." (Abstract, p.1)

**Internal evidence.** The measurements give two null signals with resolution limits and two finite ones. No channel is identified by a positive signature: nothing predicted by instantons and not by the alternatives is measured.

**Literature.** The companion theory [C-007] lists the tests it considers discriminating (thermopower temperature dependence, Lorenz ratio); the paper reports neither as a test.

**Alternatives.** Low-entropy vortex motion (D-05) and a low-mobility parallel quasiparticle channel (D-10) give the same nulls.

**Standard practice.** Isolation needs each alternative predicted to differ measurably (P-10, P-13).

**Strongest reading.** Thermoelectric measurements constrain vortices carrying appreciable transport entropy.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3; Discussion; C-007
- **Would settle it:** A discriminating positive prediction, for example the thermopower form or Lorenz ratio of [C-007], tested over 2-25 K.
- **Summary:** No positive signature singles out a channel.

### F-02: Instanton phase slips drive the metal

**Claim (verbatim).** "instead support phase decoherence in Bose metal driven by quantum phase slips, known as instantons." (Abstract, p.1; Introduction p.3; Discussion p.9)

**Internal evidence.** Support is by elimination. No resistance, thermopower or Nernst value is computed for instantons in this paper, and the Discussion itself says a complete theory "should therefore explain" the phase and its residual resistance. No measurement detects a phase slip. The quantum regime where R saturates (below about 10 K for AM) has almost no Nernst data (C-02).

**Literature.** Warps are established as a construct of the dissipative XY model [C-010]. The companion preprint predicts S/T proportional to ln(omega_c/T) and zero linear-in-B Hall and Nernst [C-007]. Above 25 K the paper attributes transport to vortices, so S/T there is no test. At 10-25 K, Fig. 2f shows S/T about 0.07-0.09 uV/K^2 at four temperatures, nearly flat with a slight rise at 10 K: too few to test a logarithm.

**Alternatives.** Low-entropy (quantum or weak-link) vortex motion; low-mobility quasiparticles in parallel with a pair channel; quantum phase slips in individual links described as ordinary single-junction events. None is excluded by a measurement.

**Standard practice.** P-10, P-13.

**Strongest reading.** The observed pattern is not inconsistent with a warp-based theory.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Discussion p.9; Fig. 2f; C-007; C-010
- **Would settle it:** Test the theory's quantitative predictions (S(T) form below 25 K, Lorenz ratio, independence of S from R_sat) on samples with different plateaus.
- **Summary:** Argued by elimination, with alternatives left open and no prediction tested.

### F-03: Instantons shed entropy locally

**Claim (verbatim).** "An instanton is fundamentally different: as a local temporal phase slip2, it can generate a longitudinal electrical response, while the associated entropy relaxes locally into the coupled dissipative environment" (Introduction, p.2; Fig. 1a)

**Internal evidence.** No derivation, equation or estimate is given for the entropy statement; Fig. 1a is a drawing.

**Literature.** Ref. 2 (preprint) introduces warps; no passage on local entropy relaxation was found in a keyword search [C-011]. The companion preprint instead obtains a finite pair thermopower and thermal conductivity from the fluctuations [C-007], that is, they carry heat in the longitudinal direction, and derives the Nernst null from the absence of a Lorentz force, not from entropy loss to a bath.

**Alternatives.** Absence of orbital coupling (the companion argument) rather than local entropy loss.

**Standard practice.** P-13.

**Strongest reading.** A temporal phase slip produces a voltage by the Josephson relation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Introduction p.2; Fig. 1a; C-007; C-011
- **Would settle it:** A calculation of the entropy current of the proposed excitation.
- **Summary:** Entropy-to-bath mechanism is drawn, not derived.

### F-04: No vorticity, no transverse response

**Check.** Warps have zero net vorticity by construction [C-010], and the companion preprint derives vanishing linear-in-B Hall and transverse thermoelectric vertices for them [C-007]. This shows compatibility with the nulls, not that warps are present (F-02); the theory was not checked independently.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-010; C-007
- **Summary:** Follows within the model cited.

### F-05: Unequal slip weights give Seebeck

**Claim (verbatim).** "under a thermal gradient, unequal thermoelectric weights of these events could therefore generate a finite longitudinal Seebeck response." (Discussion, p.9)

**Internal evidence.** A possibility stated with "could"; no weights are defined or computed here.

**Literature.** The companion preprint gives a calculation leading to S/T ~ ln(omega_c/T) [C-007], which the paper does not quote or test.

**Alternatives.** Normal-fluid thermopower, with or without vortex counterflow (E-04, D-10).

**Standard practice.** P-13.

**Strongest reading.** A possible mechanism, not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Discussion p.9; C-007
- **Would settle it:** Quote the predicted S(T) and compare it with Fig. 2f.
- **Summary:** Offered as a possibility without calculation.

### F-06: Disorder yields finite resistance

**Check.** The companion preprint sets out this mechanism with a current-relaxation rate from disorder [C-007]; the statement is worded as "can". Its derivation was not verified here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** C-007
- **Summary:** Matches the cited preprint; derivation not checked.

### F-07: Dissipation strength controls instantons

**Claim (verbatim).** "The effective dissipation strength 𝛼𝛼 = 𝑅𝑅Q /𝑅𝑅N controls the unbinding and proliferation of instantons and the associated loss of temporal phase coherence (Fig. 3e)." (Discussion, p.9; Fig. 3e)

**Internal evidence.** Fig. 3e plots T_AM and T_N0 against R_Q/R_N. No instanton density or other instanton observable appears. alpha is 1/R_N rescaled, so etch damage changes disorder, link coupling and any dissipation together. Fig. 3e also puts the SC/AM boundary at alpha about 2.5 (R_N about 2.6 kOhm) while Figs. 3b,c put it at about 5 kOhm, and its T_N0 at alpha about 0.6 (25 K) and near alpha 2.6 (at most 35 K) differ from the Fig. 1 values for AM (30 K) and SC (45 K).

**Literature.** In the model, alpha is the coefficient of a dissipative term [C-010]; identifying it with R_Q/R_N is an assumption about the array.

**Alternatives.** Weaker links (smaller Josephson energy), more disorder and lower superfluid density all scale with R_N and would move T_AM and T_N0 without instantons.

**Standard practice.** P-8, P-13.

**Strongest reading.** T_AM and T_N0 both rise as R_N decreases.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e, 3b, 1d,e; C-010
- **Would settle it:** Vary dissipation at fixed R_N, for example with a nearby conducting plane.
- **Summary:** A correlation with R_N; no instanton quantity measured.

### F-08: Route to better qubits and detectors

**Check.** A hedged outlook; no experiment or estimate in the paper bears on qubits or detectors. Would be testable with a stated device and coherence or dark-count figure.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Discussion p.9
- **Would settle it:** A stated device-level prediction.
- **Summary:** No evidence offered; worded as possibility.

## Group F summary

- Verdicts: 2 Supported, 0 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
