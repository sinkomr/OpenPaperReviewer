# Phase 3: Group E, fracture results

### E-01: Fields resolved during crack propagation

**Claim (verbatim).** "The platform is then used in fracture experiments, wherein the evolving crack surface and the surrounding three-dimensional displacement, deformation, and strain energy density fields are resolved during crack propagation." (Abstract, Results)

**Internal evidence.** Fig. 8 shows a surface that advances between three snapshots, particle displacement vectors and W. F is used to compute W but no deformation component is shown. No time stamps, load, crack speed, number of experiments or error estimate appear.

**Literature.** [34] showed static 3D surface and field reconstructions of the same kind [C-001].

**Alternatives.** Three snapshots advancing could come from stepwise (static) loading as well as from continuous recording; only the text says which.

**Standard practice.** A dynamic measurement reports time and speed (P-15).

**Strongest reading.** A crack surface, the surrounding particle displacements and point values of W were reconstructed in 3D for three states of an advancing crack.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8, Sec. 3.3; C-001
- **Would settle it:** Time-stamped sequence with front position against time and a deformation-component map.
- **Summary:** Three snapshots show surface, displacement and W; no times, crack speed, deformation field or uncertainty.

### E-02: Rapid crack evolution resolved

**Claim (verbatim).** "whereas in the dynamic regime volumes are acquired as a strict function of time to resolve rapid crack evolution." (Sec. 2.4, p. 7)

**Internal evidence.** Continuous recording is described; no result states how fast the crack moved or how many volumes it was caught in.

**Literature.** [46] puts this gel's Rayleigh speed at about 5.5 m/s, estimated from the pure gel [C-004].

**Alternatives.** The imaged crack may have crept. Calculation: to get 5 volumes while crossing the roughly 2 mm field needs v below 2 mm / (5 x 20 ms) = 2 cm/s, about 0.4 % of 5.5 m/s.

**Standard practice.** State speed, frame times and the fastest resolvable speed (P-15).

**Authors' reply.** Sec. 2.4 and Fig. 4 show back-to-back scans recorded as a function of time. That part holds; 'resolve rapid crack evolution' is the part not shown.

**Strongest reading.** The system records continuous 20 ms volumes in time order; how rapid an event it resolved is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Secs. 2.4, 3.3; Figs. 4, 8; C-004
- **Would settle it:** Front speed against time from the dynamic sequence.
- **Summary:** Continuous time-based acquisition is described, but no crack speed or snapshot time shows that rapid propagation was resolved.

### E-03: Mechanical response during dynamic processes

**Claim (verbatim).** "present approach provides direct access to displacement, deformation gradients, strain energy density, and mechanical response during dynamic processes." (Sec. 4, pp. 11-12)

**Internal evidence.** Sec. 2.4 and Fig. 4 record the LVDT and force signals in the pause after each static scan; the dynamic mode has no pauses and no mechanical sampling is described. No force or stretch is reported for the fracture experiment.

**Literature.** None needed.

**Alternatives.** Signals might be logged continuously but unreported; the paper does not say. The authors could reply that Sec. 2.1 describes simultaneous recording, and that the gauge is presumably held while the crack runs (Sec. 3.3, stepwise loading then spontaneous advance); no stretch value is reported for that phase, and the force would change as the crack grows.

**Standard practice.** Show synchronized force and stretch with the volumes (P-7).

**Strongest reading.** Displacement and energy fields are obtained optically; far-field response is measured in the static regime.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.4, Fig. 4, Sec. 3.3
- **Would settle it:** Force and gauge traces time-aligned with the dynamic stacks.
- **Summary:** No force or gauge data are shown for fracture, and the protocol logs them only in static-mode pauses.

### E-04: W as a quantitative field

**Claim (verbatim).** "Thus, our measurements provide a quantitative mechanical field that can be analyzed together with the crack geometry." (Sec. 3.3, p. 11)

**Internal evidence.** Calculation: with F = I + H, tr(F F^T) - 3 = 2 tr H + H:H, and det F - 1 = tr H to first order, so Eq. 8 gives W = mu (det F - 1) + O(H^2). Incompressibility is assumed by the law but not imposed on the measured F. With mu = 20 kPa the static percentiles 1.39, 4.86, 8.10 % become about 0.28, 0.97, 1.6 kJ/m^3 (negative as often as positive), on a colour scale of 0 to about 12 kJ/m^3 where most points are low. W also scales linearly with mu, for which cited works give about 30 to 35 kPa [C-002, C-004].

**Literature.** [34] uses the same formula with 35 kPa [C-001].

**Alternatives.** Low-W structure away from the tip may be noise; large values near the tip in Fig. 8f exceed this floor.

**Standard practice.** Use the isochoric invariant or show the W noise floor, and give the mu uncertainty (P-4).

**Strongest reading.** W maps show a rise toward the crack tip well above the static noise; absolute values and weak features are uncertain.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 8, Figs. 7, 8; C-002; C-001
- **Would settle it:** W computed on the translation data (true value zero), and a documented mu.
- **Summary:** W has no error estimate; its scale rests on an undocumented mu and volume noise enters it linearly.

### E-05: Mapping to the reference configuration

**Check.** Each particle has a reference position, and [34] shows rest-state and deformed surfaces.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Each particle has a reference position, and [34] shows rest-state and deformed surfaces.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
