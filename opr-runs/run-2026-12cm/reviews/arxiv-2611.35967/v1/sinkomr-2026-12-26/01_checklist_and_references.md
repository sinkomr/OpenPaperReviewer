# Checklist and reference triage

## Part A: Checklist

Techniques: LEED/LEEM-IV, XPS/XAS, XMCD-PEEM, ARPES, DFT+U. Ad hoc items are written for XMCD-PEEM, ARPES, thickness determination and DFT. All seven core cards apply.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Does each headline and derived quantity carry an uncertainty and its origin? | C-UNCERTAINTY | Figs. 1, 3 |
| P-2 | Are uncertainties carried into derived values and calibrations described? | C-UNCERTAINTY | velocities, t_eff, n, a, W |
| P-3 | Are sample identities, doses and values the same everywhere? | C-CONSISTENCY | all |
| P-4 | Is there a control where each claimed effect should be absent? | C-CONTROLS | graphene selectivity, ARPES changes, XMCD |
| P-5 | Are fits and assignments of spectra described and referenced? | C-PROCESSING | Fig. 1f, Fig. 2a,b |
| P-6 | Can quoted numbers be reproduced from the figures? | C-CONSISTENCY | Fig. 1g,h |
| P-7 | Does XMCD-PEEM include asymmetry checks (off-resonance, rotation, regions), a temperature dependence and field response? | ad hoc (benchmark for temperature dependence: proximity study [30], C-003; the rest is unverified judgement) | Fig. 2 |
| P-8 | Are band velocities, gap and density from MDC fits with stated windows, density checked against Fermi area? | ad hoc (MDC analysis as in [41], C-007; density check is unverified judgement) | Fig. 3 |
| P-9 | Is structure and location under graphene shown by more than one method? | C-EVIDENCE | Figs. 1-3 |
| P-10 | Is thickness measured, not only dosed? | ad hoc (LEEM thickness counting as in [34], C-006) | thickness claim |
| P-11 | Do independent lines support each headline claim? | C-EVIDENCE | headline claims |
| P-12 | Are data, code and supplementary material available? | C-AVAILABILITY | whole paper |
| P-13 | Does the DFT model match the measured structure, with convergence parameters given? | ad hoc (unverified judgement) | Fig. 4 |
| P-14 | Is the number of independent samples and regions stated, and analysis choices disclosed? | C-STATISTICS | all |

Dropped from the core cards: protection against expectation (randomization, blinding), not applicable to this materials study; scatter-against-noise applies only to spectra.

## Part B: Reference triage

Records were checked by DOI with verify_citations.py (DOIs supplied by the reviewer; the paper gives none). No notices were reported for any checked record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [20] | O 1s comparison; T_C | XPS, magnetism | matches | none | high |
| [29] | T_C of thin EuO | Introduction | matches | none | high |
| [30] | Proximity order above T_C | Introduction, magnetism | matches | none | high |
| [32] | Parent system, work function, gap | growth, LEEM, ARPES | matches | none | high |
| [7], [8] | vHs caveat, oxygen intercalation | ARPES, XPS, Methods | matches | none | medium |
| [21], [27], [33], [34], [36], [39], [41], [42] | supports for single claims | various | matches (DOIs of [36], [39] corrected from the reviewer's first guess) | none | medium |
| [25] | comparison splitting | Calculations | matches | none | medium |

Background, low priority: [2], [3], [9]-[11], [13], [18], [22]-[24], [26], [35], [40], [43], [44] match; [1], [4]-[6], [12], [14]-[17], [19], [28], [31], [37], [38], [45]-[52] not checked (no identifier in the paper).

Incomplete or placeholder citations: none seen. Uncited relevant work: none claimed.
