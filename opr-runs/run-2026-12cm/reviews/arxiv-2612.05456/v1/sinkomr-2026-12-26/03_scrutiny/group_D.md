# Group D: Phase-field simulation

### D-01: Simulated tree in single layers

**Check.** The L channel is shorter at matching frames. The L domain is drawn homogeneous, so the difference comes from input values that are not given; times, applied voltage and material parameters are missing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** A table of model parameters and their measured sources.
- **Summary:** The snapshots show slower growth in L, but no cellulose phase or input parameters are shown.

### D-02: Interface and platelets in the simulation

**Check.** In 3L the channel forks and follows a platelet; in 2L a separate channel grows from a platelet to the bottom electrode. Delay at the interface is visible. A blocking action is not what these frames show.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Field maps and runs with platelets removed.
- **Summary:** Delay and deflection appear, but platelets also start or carry damage, and carrier transport is not modelled in what is shown.

### D-03: More tortuous path in 3L

**Check.** As a description of the simulation output it holds; it is one idealized geometry with three platelets.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** The 3L snapshot shows a forked, deflected channel.

### D-04: Interfaces redistribute field and retard trees

**Claim (verbatim).** "the multilayer interfaces redistribute the local electric field and retard electrical-tree propagation" (Abstract)

**Internal evidence.** Fig. 4 shows delayed growth in layered geometries. No field distribution is plotted, no parameters are given, and no measurement observes trees. The text states that the model ignores roughness and dispersion. The measured Eb gain of 3L over L at 200 °C is 2 %.

**Literature.** References 33, 39 and 40 are cited for barrier action; not tests of this film.

**Alternatives.** The delay could follow from assigned layer properties or platelet placement.

**Standard practice.** An insulation mechanism needs model inputs from measurement and an experimental check (P-3, P-5).

**Strongest reading.** In an idealized phase-field model, layered structures with platelets delay and deflect the simulated channel.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Publish parameters and field maps; compare predicted Eb ratios for L, 2L, 3L with measured ones.
- **Summary:** Shown only in an idealized, unparameterized simulation; no field map and no experiment.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
