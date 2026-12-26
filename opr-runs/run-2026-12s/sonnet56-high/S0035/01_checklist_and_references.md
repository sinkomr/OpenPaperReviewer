# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven used). Dropped: C-CONTROLS item 2 (randomization and blinding), which has no meaningful counterpart in single-device transport measurements.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available, or described well enough to redo? | C-AVAILABILITY | whole paper; "Supplementary files available online", p. 12 |
| P-2 | Does each headline quantity carry an uncertainty? | C-UNCERTAINTY | VBO, delta-V, n, critical field, 70% |
| P-3 | Are uncertainties and assumptions carried into derived quantities? | C-UNCERTAINTY | n (Fig. 1f), E = VBO/W |
| P-4 | Are calibrations described (optical power, spot size, temperature)? | C-UNCERTAINTY | pp. 10, 12 |
| P-5 | Is there a control in which switching should be absent (single junction, no n1-p2 junction, no light away from J2)? | C-CONTROLS | Figs. 1-4 |
| P-6 | Is each ordinary alternative to regenerative p-n-p-n avalanche switching tested by a measurement (contact barriers, traps, heating, oxide/substrate leakage, breakdown damage)? | C-CONTROLS | pp. 5-9 |
| P-7 | Is every step from raw data to plot described (M, fit window, ON-state voltage, delta-V)? | C-PROCESSING | Figs. 1f, 2f inset, 3c, 3d, 4d |
| P-8 | Do features survive other processing choices (Miller fit window)? | C-PROCESSING | Fig. 1f |
| P-9 | Is the evidence for the tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE | H2, H3, H5, H6 |
| P-10 | Does more than one independent measurement support each headline claim? | C-EVIDENCE | H3, H6, H7 |
| P-11 | Does each abstract and conclusion statement correspond to a result, no more strongly? | C-EVIDENCE | abstract, p. 10 |
| P-12 | Do any values exceed established limits or best reported values without comment (spot size below diffraction limit, n far above reported)? | C-EVIDENCE | pp. 5, 9, 10 |
| P-13 | Same samples and values everywhere (text, captions, figures, listing)? | C-CONSISTENCY | VBO, breakover current, spot size |
| P-14 | Can derived numbers be recomputed? | C-CONSISTENCY | 1 MV/cm, n, 70%, delta-V |
| P-15 | Do figures show what the text says, with readable axes? | C-CONSISTENCY | all figures |
| P-16 | Do panels presented as separate measurements show different data? | C-CONSISTENCY | Figs. 2a, 2f, 3a |
| P-17 | Number of devices and the unit of replication stated? | C-STATISTICS | box plots |
| P-18 | Effect sizes with intervals? | C-STATISTICS | Figs. 2d, e, g, 3d, e, 4c |
| P-19 | Are choices of which device or trace is shown disclosed? | C-STATISTICS | Fig. 1d versus Fig. 2d |
| P-20 | Is the scatter what the measurement should give? | C-STATISTICS | Figs. 2, 3 |

Techniques that matter to the headline: (a) current-sourced I-V characterisation of a four-layer switching device (snapback, latching, holding); (b) Miller-formula analysis of avalanche multiplication; (c) scanning photocurrent mapping and optical triggering; (d) KPFM estimate of potential step and depletion width. Ad hoc items were written for all four.

| Id | Question | Source and benchmark | Where |
|---|---|---|---|
| P-21 | Is M defined with a stated reference current, and is the fit ln(1-1/M) = n ln V - n ln VB made below VB, on data from the same curve as the quoted breakover? | ad hoc (b); Verma et al., npj 2D Mater. Appl. 9, 23 (2025), doi:10.1038/s41699-024-00521-5 | p. 5, Fig. 1f |
| P-22 | Are latching current (stays on after the trigger is removed) and holding current (turns off on the way down) measured by removing the gate and by a descending sweep? | ad hoc (a); the paper's own definitions on p. 7; otherwise unverified judgement | Figs. 2c, 2h |
| P-23 | Does a gate or optical trigger change the breakover relative to the untriggered case in the same device and protocol? | ad hoc (a); unverified judgement | Figs. 2a, 2c |
| P-24 | Is the current-source step and compliance consistent with the current scale of the curves, and is instability on the negative-resistance branch considered? | ad hoc (a); unverified judgement | p. 12 |
| P-25 | Is the laser spot and power consistent with the optics, and are positions away from J2 illuminated as a control for heating and photoconduction? | ad hoc (c); diffraction limit (physics, derived in the review) | pp. 9-12, Fig. 4 |
| P-26 | Are the KPFM data shown, with a stated way of obtaining a depletion width under bias? | ad hoc (d); unverified judgement | pp. 3, 5 |

## Part B: Reference triage

Record checks were made with `verify_citations.py` on Crossref/arXiv records on 2026-12-23. No retraction or correction notice was reported for any record.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| 36 Verma et al. 2025 | basis of the avalanche analysis (empirical model) | p. 5 | matches | high |
| 33 Sahoo et al. 2018 | basis of the growth method | p. 2 | matches | medium |
| 37 Rosati et al. 2025 | support for high avalanche multiplication at the 1D interface (with 36) | p. 5 | matches | medium |
| 38 Baliga 1981 | sole support for linear VBO at low temperature from space-charge-limited conduction | p. 7 | matches | medium |
| 34 Vandoolaeghe et al. 2025 | support for built-in potential enabling thyristor function | p. 3 | matches on author and year; title of the arXiv record ("Dipolar excitonic quantum wires at atomically sharp lateral interfaces") differs from the title cited | medium |
| 35 Ramshaw 1973 | support for J2 as the controlling junction | p. 3 | matches | low |
| 22 Sawano et al. 2005 | one of several supports for "conventional thyristors based on Si, GaAs, and SiC" | p. 2 | matches | low |
| 28, 29 | same sentence | p. 2 | match | low |

Background references, low priority: 1-9, 11-16, 18, 20, 21, 23-27, 30-32 match; 10 differs in year only (record 2023, cited 2024, online-first); 17 (record year 2002, none cited); 19 not checked (book without identifier).

References 39-45 (Miller 1957; Sze and Gibbons; Miller 1955; Logan et al.; van Opdorp and Vrakking; Li et al.; Kim et al.) match their records but are not cited anywhere in the text. Low priority; they appear to belong to the material comparison that p. 9 mentions and that is not shown.

Incomplete or placeholder citations: none of the "[ref]" kind; reference 17 has no publisher, year or edition; seven listed references (39-45) have no in-text citation.

Relevant work not cited: none named. Searches for an earlier 2D-material p-n-p-n thyristor (three queries, 2026-12-22/23) found none; this is not proof that none exists.
