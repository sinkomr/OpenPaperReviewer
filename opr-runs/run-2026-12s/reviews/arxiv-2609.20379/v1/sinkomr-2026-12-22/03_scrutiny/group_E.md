# Group E

### E-01: peak temperature trend

**Check.** Fig. 12(c) gives about 145, 122 and 85 K at 0.30 W for 0.5, 3 and 10 µm. Geometry, boundary conditions, sources and mesh are not given, and no mesh convergence is shown (P-5).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 12
- **Would settle it:** The FEA input description.
- **Summary:** The trend is plotted but the simulation cannot be reproduced.

### E-02: averaged κ underestimates hotspots

**Internal evidence.** Fig. 12(b) changes the heat-source pattern together with κ; no run holds one fixed. The M1 κ spread is small (D-02), so it is unlikely to explain 145 against 85 K; concentrating the same power is the ordinary explanation (hypothesis).
**Literature.** [C-008] attributes hotspots to non-uniform power maps, not κ.
**Strongest reading.** Coarsening source and material together lowers the computed peak.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 12(a-c); C-008
- **Would settle it:** Runs with a fixed heat source and averaged or resolved κ.
- **Summary:** Heat-source localisation and κ resolution change together, so the effect cannot be assigned to κ.

### E-03: importance of realistic κ

**Check.** The confounded comparison of E-02 cannot show the importance of κ detail (P-4).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-02
- **Basis:** paper: Fig. 12
- **Would settle it:** Same as E-02.
- **Summary:** No simulation isolates the κ distribution.

### E-04: extends to future nodes

**Check.** Asserted without evidence; the layout method is shown for one 22 nm chip and the fit fails on the plotted data (P-6).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Sec. V; paper: Fig. 9(a)
- **Would settle it:** Blind prediction for another node followed by measurement.
- **Summary:** No transfer test is shown and the fit misses its own data.

### E-05: gap in literature

**Check.** The nearest prior work opened, [C-007] (abstract) and [C-009], reports measurements and analyses but no structure-to-κ law. The search was not exhaustive. [C-007] already reports layer-by-layer mapping, which the text does not say.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 13; C-007; C-009
- **Summary:** No opened source gives such a law from layer-resolved data.

### E-06: predictive, generalizable framework

**Internal evidence.** TDTR on delayered layers and layout-based maps are real outputs. No held-out prediction is tested (C-02, D-03).
**Strongest reading.** A measurement-plus-layout workflow illustrated on one 22 nm chip.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Abstract; paper: Figs. 9-11
- **Would settle it:** Out-of-sample prediction on another chip.
- **Summary:** A workflow is shown; predictiveness and generality are not.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
