# Checklist and reference triage

## Part A: Checklist

Techniques: MBE growth and SEM morphometry; TEM/STEM/EDS; nanowire field-effect mobility; ballistic (point-contact) magnetotransport; quantum-dot transport. Ad hoc items are written for the first four. None for quantum-dot transport, whose data are not in the supplied material. No core card dropped as a whole; the randomization/blinding item of C-CONTROLS is dropped (not applicable to growth and single-device physics).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Are calibration and uncertainty given for headline quantities and carried into derived ones? | C-UNCERTAINTY | lengths, diameters, C, μ, g |
| P-3 | Is there a comparison where the effect should be absent? | C-CONTROLS | flux study, catalyst swap |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | mechanism, plateaus |
| P-5 | Is each processing step described (series resistances, fits)? | C-PROCESSING | Fig. 5 |
| P-6 | Is the evidence in proportion to the claim, with independent lines where needed? | C-EVIDENCE | headlines |
| P-7 | Do conclusions match results? | C-EVIDENCE | abstract, summary |
| P-8 | Are samples and values the same everywhere and recomputable? | C-CONSISTENCY | growth, EDS |
| P-9 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2, 3, 5 |
| P-10 | Are numbers of wires and devices and selection rules stated? | C-STATISTICS | all |
| P-11 | Are length and diameter given as distributions over many wires at three or more times before a growth law is stated? | ad hoc (growth kinetics; benchmark C-004, time series with length and diameter vs time) | Fig. 2 |
| P-12 | Is phase purity checked along the wire on several wires, in a zone axis where {111} planar faults are edge-on? | ad hoc (TEM; benchmark: geometry of zone axes, unverified judgement) | Figs. 3, 4 |
| P-13 | Is the capacitance model (geometry, contacts, dielectric, quantum correction) stated? | ad hoc (FET mobility; benchmark C-001) | p. 15 |
| P-14 | Is mobility given for several devices and both sweep directions? | ad hoc (FET mobility; benchmark C-001) | p. 15 |
| P-15 | Are quantized plateaus and g-factor supported by bias spectroscopy (lever arm) and more than one field cut? | ad hoc (ballistic transport; benchmark C-014) | p. 16 |

## Part B: Reference triage

Record check by identifier/bibliographic lookup (`verify_citations.py` on all 36): 35 match; [28] was reported as a first-author mismatch, which is the compound surname "Noor Mohammad" against "Mohammad, S. N." (matches). Notices: [10] carries an author correction (data-availability statement only; read, affects no claim).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [36] | basis of the capacitance method | p. 15 | matches | high |
| [31] | prior self-catalyzed MBE InSb (context for novelty) | p. 5 | matches | high |
| [30] | prior self-catalyzed InAs/InSb growth study | p. 5 | matches | medium |
| [32] | prior self-catalyzed InSb | p. 5 | matches | medium |
| [16] | direct growth of InSb | p. 4 | matches | medium |
| [33] | support for Ga droplets trapping In | p. 10 | matches | medium |
| [34], [35] | flux-dependence mechanism | p. 11 | matches | medium |
| [10] | MOCVD/Majorana context | p. 4, 5 | matches, correction | medium |
| [25], [26] | foreign-catalyst impurities | p. 4 | matches | medium |
| [20], [22] | MBE InSb context | p. 4 | matches | low |

Background, low priority, records match: [1]-[9], [11]-[15], [17]-[19], [21], [23], [24], [27]-[29].

Incomplete citations: none. Relevant work not cited: Kammhuber et al., Nano Lett. 16, 3482 (2016) [C-014], which shows the bias spectroscopy and lever arm normally used to extract a g-factor from InSb point-contact plateaus.
