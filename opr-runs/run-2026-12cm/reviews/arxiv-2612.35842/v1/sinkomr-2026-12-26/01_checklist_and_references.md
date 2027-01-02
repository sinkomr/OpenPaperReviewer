# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: STM topography with FFT periodicities (ad hoc items), STS dI/dV mapping (ad hoc items), ball-and-stick structural modelling (ad hoc item), UHV sputter-anneal preparation.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available, and is the analysis described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do lattice periods and step heights carry uncertainties, and is lateral (x, y) as well as z calibration described? | C-UNCERTAINTY | §3, §4 |
| P-3 | Is there a control that separates sample structure from tip, drift, processing or contamination? | C-CONTROLS | §4 |
| P-4 | Is each processing step (FFT peak selection, plane subtraction, filtering, I/V normalization, creep correction) described and shown against raw data? | C-PROCESSING | App. B, G; Figs. 10, 13 |
| P-5 | Is the evidence proportionate to tier-3 claims (compressed lattice, rotated columns)? Is there a second independent method? | C-EVIDENCE | §4.3 |
| P-6 | Are sample lists, values and units consistent across text, figures, table and appendices, and do derived numbers recompute? | C-CONSISTENCY | whole paper |
| P-7 | How many areas, terraces, preparations and tips support each structure; how were examples chosen? | C-STATISTICS | §4 |
| P-8 | Is the surface chemistry (cleanliness, etch residues, mount materials) verified? Benchmark: unverified judgement (surface-science practice of checking composition by XPS or Auger). | ad hoc (STM) | §3 |
| P-9 | Are FFT periods corrected or bounded for thermal drift and piezo creep, e.g. with forward/backward or rotated-scan images? Benchmark: unverified judgement. | ad hoc (STM) | §4 |
| P-10 | Is tip-induced band bending considered when reading gaps and state energies from STS on a semiconductor? Benchmark: Feenstra, Dong et al. (2006), doi:10.1088/0957-4484/18/4/044015 [C-010]. | ad hoc (STS) | §4.5 |
| P-11 | Are spectra taken at several stabilization setpoints to separate state features from setpoint effects? Benchmark: unverified judgement. | ad hoc (STS) | §4.5 |
| P-12 | Is a proposed atomic model tested for short contacts and by total-energy calculation or simulated images? Benchmark: unverified judgement. | ad hoc (modelling) | §4.3, App. E |

No core card was dropped. No user concerns (standard review).

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [12] Andersson et al., LEED 1968 | sole support for the 2×1 benchmark and the cleaning recipe | abstract, §1, §4.4, §5 | matches | none found | high |
| [20] Jamieson and McWhan 1965 | support for the proposed structure | §4.3 | matches | none found | high |
| [13], [14] | bulk lattice parameters | §2 | matches | none found | medium |
| [2], [3], [4] | theory and ARPES background on surface states | §1 | matches | none found | medium |
| [5], [6] | theory of in-gap states | §1 | matches | none found | low |
| [7]–[10] | prior STM/LEED of Te films | §1 | matches | none found | low |
| [1] | bulk gap 0.36 eV | §1 | matches | none found | low (value cross-checked in [3]) |

Other references ([11], [15]–[19]) are background or method, low priority. [15] does not match as cited: the record's first author is "El Azab", the paper prints "M. E. Azab" (cosmetic). [17] has no identifier in the paper and was not checked.

- Incomplete or placeholder citations: none. The arXiv listing abstract contains a stray "\hl{}" command.
- Relevant work not cited: Aoki, Shimomura and Minomura, J. Phys. Soc. Jpn. 48, 551 (1980), which reports a structure for the 40–70 kbar phase that the paper calls undetermined.
