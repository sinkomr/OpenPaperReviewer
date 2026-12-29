# Checklist and reference triage

## Part A: Checklist

Core cards used: all seven. Dropped: protection against expectation (blinding) and biological sample-size items, which do not apply to a single-chip device study. Ad hoc items were written for: resonator thermometry noise, transient thermal relaxation, and time-of-arrival velocity measurement.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Does each quantity carry an uncertainty with its origin? | C-UNCERTAINTY | Tc, deltaT, tau, v |
| P-3 | Is each thermometer's calibration described and shown? | C-UNCERTAINTY | Figs. 1, 3-5 |
| P-4 | Is there a control where the thermal effect is absent? | C-CONTROLS | Fig. 5 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Figs. 4, 5 |
| P-6 | Do results survive other fit windows and onset definitions? | C-PROCESSING | Figs. 3-5 |
| P-7 | Does each conclusion match a result? | C-EVIDENCE | abstract, Sec. VI |
| P-8 | Do values agree between text, figures and equations? | C-CONSISTENCY | whole paper |
| P-9 | Is scatter compatible with the fit and quoted error? | C-STATISTICS | Fig. 5b |
| P-10 | Is noise quoted with bandwidth, and resolution distinguished from noise density? Benchmark: definition in Noah et al. [C-001] | ad hoc | Eq. 3, Fig. 2 |
| P-11 | Is the transient shown to be single-exponential over the range used? Benchmark: multi-time-constant cooling seen in on-chip thermometry [C-007] | ad hoc | Figs. 3, 4 |
| P-12 | Is a thermal-bottleneck attribution backed by a conductance estimate or measurement? Benchmark: Savin et al. [C-005] | ad hoc | Sec. IV |
| P-13 | Is detection-threshold delay separated from flight time? Benchmark: Moshel et al. [C-002] | ad hoc | Sec. V |

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [23] Swift et al. | source of the device, Lk values | pp. 1, 2 | matches (arXiv:2507.13202) | none found | high |
| [43] Coumou et al. | source of the QP-lifetime number | p. 5 | matches by title and authors (arXiv:1212.4434) | none found | high |
| [44] Moshel et al. | basis for v = d/t and for the QP-delay attribution | pp. 5, 6 | matches by title and authors (arXiv:2501.03011) | none found | high |
| [37] Savin et al. | theoretical basis of the thermal model | p. 4 | matches by title and authors (arXiv:cond-mat/0509318) | none found | high |
| [15] Noah et al. | definition of deltaT; prior integrated thermometry | pp. 1, 3 | matches by title and authors (arXiv:2308.00392) | none found | medium |
| [19] Champain et al. | comparison: fast sub-kelvin thermometry | p. 1 | matches by title and authors (arXiv:2308.12778) | none found | medium |
| [36], [45] | sound velocities | pp. 5, 6 | not checked (no identifier) | not checked | medium |

Background, low priority, records not checked (no DOI or arXiv identifier given): [1]-[14], [16]-[18], [20]-[22], [24]-[35], [38]-[42].

Incomplete citations: none found as placeholders. [22] has a lower-case author initial (cosmetic).

Relevant work not cited: H. G. Leduc et al., Titanium nitride films for ultrasensitive microresonator detectors, Appl. Phys. Lett. 97, 102509 (2010), which gives TiN quasiparticle lifetimes against Tc [C-004].
