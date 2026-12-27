# Checklist and reference triage

## Part A: Checklist

Techniques used: DC magnetron sputtering, GI-XRD, Raman, SEM, four-probe R(T) and I-V, thermal simulation. Ad hoc items were written for critical-current (I-V) measurements, GI-XRD phase identification and thermal modelling, the techniques the headline claims and the identity of the film rest on.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Do reported quantities (Tc, switching currents, eta, cooling power) carry an uncertainty and a stated origin? | C-UNCERTAINTY 1-3 | Fig. 1, 4; Eq. 1 |
| P-2 | Can the quoted numbers be recomputed from the figures, and is each processing or acquisition step described? | C-CONSISTENCY 2, C-PROCESSING 1-3 | Eq. 1; Fig. 1b, 4 |
| P-3 | Do cited works match the statements? | C-CONSISTENCY 1 | Introduction; Sec. 3.2 |
| P-4 | Do the figures show what the text says, and do separate panels show separate data? | C-CONSISTENCY 3, 4; C-STATISTICS 4 | Fig. 1b, 2b, 3, 4a, 4d |
| P-5 | Are samples, contacts and conditions the same where a comparison needs them to be? | C-CONSISTENCY 1; C-CONTROLS 1 | Fig. 4a, b |
| P-6 | Is each ordinary alternative tested by a measurement, by more than one independent method? | C-CONTROLS 3; C-EVIDENCE 2 | mechanism claims |
| P-7 | Does the control sample differ in one variable only? | C-CONTROLS 1 | NbN, Fig. 4c, d |
| P-8 | Are the superconducting-to-normal switching currents of the two polarities compared like with like? Benchmark: C-001 | ad hoc | Fig. 1b, c; 4; Eq. 1 |
| P-9 | Is self-heating tested directly (film temperature, sweep rate or pulses)? Benchmark: C-002, C-003 | ad hoc | Sec. 3.2.4 |
| P-10 | Is the phase identification backed by a wavelength, reference patterns and composition, with nitrides excluded? Benchmark: C-006 | ad hoc | Fig. 3a |
| P-11 | Does the thermal model use the temperature, properties and heat load of the experiment? Benchmark: none found; unverified judgement | ad hoc | Fig. 6 |
| P-12 | How many samples and repeats, and how were the curves shown chosen? | C-STATISTICS 1, 3 | all |
| P-13 | Are data and simulation files available? | C-AVAILABILITY 1, 2 | all |
| P-14 | Do the conclusions match the results in strength, and are values beyond limits explained? | C-EVIDENCE 1, 3, 4 | Conclusion |

Dropped: blinding and randomization (C-CONTROLS 2) and significance tests (C-STATISTICS 2); the paper makes no statistical inference.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [3] Nadeem 2023 | background; defines the efficiency the paper adapts without citing it at Eq. 1 | p. 1 | matches | none found | high |
| [31] Wu 2018 | sole support for the Raman assignment | p. 6 | matches | none found | medium |
| [32] Gurevich and Mints 1987 | theoretical basis of the heating argument | p. 8 | matches | none found | high |
| [33] Viña 2003 | support for heating hysteresis | p. 8 | matches | none found | high |
| [15] Hu G. 2025 | cited for a 2007 proposal | p. 1-2 | matches as listed; wrong work for the sentence | none found | medium |
| [16] Carapella 2010 | cited for a 2009 observation | p. 2 | matches as listed; year in the text differs | none found | low |
| [34] Xie 2012 | simulation tool | p. 9 | matches | none found | low |
| [35]-[37] | material properties | p. 9 | match (37: online year 2010, cited as 2011) | none found | low |

Background, low priority: [1], [2], [4]-[14], [17]-[30]. Records were found for all except [29], for which the lookup returned no match, and which is marked not checked; no notice was seen. [2] and [7] are printed without a year. [21] has an online year of 2021 and a volume year of 2022.

Incomplete citations: Eq. 1, the cryostat cooling powers and the claim that NbN resists oxidation have no source.

Relevant work not cited:

- S. Sharma et al., Physica B 514, 89 (2017) [C-004]: the same growth method, with Tc up to 5.5 K and its dependence on grain size. A reader would expect it beside the claim of enhanced Tc.
- S. Sharma et al., arXiv:2007.13094 [C-005]: granular Mo with an oxide-containing matrix.
- N. Haberkorn et al., arXiv:1708.05219 [C-006]: sputtered cubic Mo2N with Tc of 4.2 to 8 K, the obvious alternative phase.
- W. J. Skocpol et al., J. Appl. Phys. 45, 4054 (1974) [C-002]: heating hysteresis in superconducting films.
