# Group D: Modelling

### D-01: Two-region model results for diagonal and edge-parallel B

**Check.** Fig. 3b–d show step-function ρ(T) curves: identical in both configurations for a diagonal B stripe, and single- vs two-step for a stripe parallel to an edge. The diagonal case is identical by symmetry, and the edge-parallel case follows from current crossing or running along B, so the results are what any resistor-network calculation of this geometry gives. How the curves were computed (analytic, network, finite element) and the normal-state resistivity of B are not stated (P-2, P-31), which limits reproduction but not the qualitative result.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-02: Fig. 3b–d captures the key features of Fig. 1

**Claim (verbatim).** "Figure 3b-d therefore captures the key transport features observed in Figure 1." (p.3)

**Internal evidence.** Fig. 3b,c match the classes in Fig. 1b,e and 1c,f. Fig. 3d reaches zero at the B transition, whereas the measured extreme cases Fig. 1d,g are different in shape: in Fig. 1d the red curve falls steeply below ~5 K and is still finite at the lowest temperature shown, and its value between ~30 and 40 K dips and rises relative to the blue curve, features a two-step-function model does not produce. The paper itself later notes that the idealized geometries always reach zero (p.4).

**Literature.** None needed.

**Alternatives.** Any two-Tc stripe geometry gives the same qualitative classes (see D-04).

**Standard practice.** A qualitative-match claim needs only the side-by-side figures, which are given (P-5).

**Strongest reading.** The model reproduces the three anisotropy classes qualitatively (identical, single vs two-step, B-dominated), not the non-monotonic shape or the incomplete zero resistance of the extreme cases.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d,g vs Fig. 3d; p.4 para 8
- **Would settle it:** a model run that reproduces Fig. 1d,g quantitatively, or a statement of which features are outside the model.

### D-03: Simple model and finite-element simulations reproduce essential features

**Claim (verbatim).** "Modeling the films as pristine (weak-link) regions with higher (lower) transition temperature reproduces essential features of the two-step transition using both a simple model and finite-element simulations." (Abstract)

**Internal evidence.** Fig. 4b reproduces the ordering of Fig. 4a (largest low-temperature tail for current across steps, decreasing toward along-step); Fig. 4d reproduces the plateau and sharp lower step for long across-step separations in Fig. 4c, though the ordering of the teal and purple curves below 20 K differs. Inputs (geometry in S3a, ρ(T) of A and B in S3b) are not supplied (P-2, P-31). Fig. 2d and Fig. 4a use different contact configurations of what appears to be the same device and the curves differ, so they are not duplicated data (P-6).

**Literature.** Not applicable.

**Alternatives.** Not an issue for "reproduces"; see D-04 for what reproduction implies.

**Standard practice.** Input parameters and whether they were fixed independently of the data (P-31) are needed to judge whether reproduction is a test; for "reproduces essential features" the outputs suffice.

**Strongest reading.** The claim as written, at the qualitative level the paper states.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs 3, 4

### D-04: Agreement supports the weak-link interpretation

**Claim (verbatim).** "The close qualitative agreement between the experimental data (Figure 4a,c) and the simulations (Figure 4b,d) supports the validity of our weak-link–based interpretation." (p.4)

**Internal evidence.** The simulation assigns region B a lower-Tc resistivity; it contains no Josephson physics, so agreement supports "stripes of lower-Tc material along the steps", which a weak link is one realization of. Parameters were adjusted to match Fig. 1c,f (S4), so agreement is partly by construction. No competing geometry (random patches, P-33) is simulated.

**Literature.** C-004 used the known step geometry to interpret anisotropy, as here.

**Alternatives.** Lower-Tc strips of secondary phase or oxygen-deficient material at steps reproduce the same simulation output.

**Standard practice.** A discriminating prediction (e.g. scaling with electrode separation fixed before measurement) or a failed alternative model would make the agreement a test (P-32, P-33).

**Strongest reading.** The data are consistent with step-aligned stripes of lower transition temperature.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; p.4 para 7
- **Would settle it:** simulations with randomly placed low-Tc patches showing they cannot reproduce Fig. 4c.

### D-05: Measurement geometry explains variation in Fig. 1 and the literature

**Claim (verbatim).** "The magnitude of the lower-Tc transition is strongly modulated by the measurement geometry, providing a natural explanation for the wide variations observed in Figure 1 and reported across the literature" (p.4)

**Internal evidence.** Strong geometric modulation is shown on one device (Fig. 4c). For Fig. 1, the step directions of the six samples are not given, so the explanation is not tested there. For the literature, neither step orientation nor contact geometry of the cited samples is known.

**Literature.** Refs 3 and 4 relate the presence or absence of a two-step drop to annealing and crystallinity (C-002, C-008); ref 15 to oxygen distribution (C-005). These are other variables that differ across the literature.

**Alternatives.** Differences in anneal completeness, RP intergrowth fraction and thickness between laboratories; nothing in the paper separates them from geometry.

**Standard practice.** Comparison with other laboratories should state how conditions differ (P-29).

**Strongest reading.** Measurement geometry relative to steps strongly changes the size of the lower step in this device and is a plausible contributor to variation elsewhere.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; Fig. 1; C-002; C-008
- **Would settle it:** AFM step directions for the Fig. 1 samples, showing that the configuration carrying the lower step is the across-step one in each.

### D-06: Fig. S4 simulations of Fig. 1c,f

**Check.** Evidence only in Fig. S4, not supplied.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p.4; Fig. S4 not supplied
- **Would settle it:** Fig. S4 with its parameters.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-03, D-05 (G-01, G-02, G-04)
- Registry changes made in this phase: none
