# Checklist and reference triage

## Part A: Checklist

Techniques used: low-temperature four-terminal transport, dV/dI spectroscopy, Shubnikov-de Haas fermiology, TMD proximity spin-orbit engineering, Hartree-Fock modelling. Ad hoc items were written for superconductivity identification, proximity SOC, fermiology, modelling and pairing-symmetry inference.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Do the line cuts scatter as the measurement noise allows? | C-STATISTICS | Fig. 1k-m |
| P-2 | Are data and analysis code available? | C-AVAILABILITY | Data statement |
| P-3 | Are Tc, Ic, Bc defined, with uncertainties? | C-UNCERTAINTY | p. 3, Fig. 1 |
| P-4 | Do captions, text, methods and figures agree? | C-CONSISTENCY | whole paper |
| P-5 | Do the figures show what the text says? | C-CONSISTENCY, C-EVIDENCE | Figs. 1-3 |
| P-6 | Do quoted values follow from the plotted data? | C-CONSISTENCY, C-PROCESSING | p. 3 |
| P-7 | Are Hall data and hysteresis shown where valley state is argued? | ad hoc (fermiology); benchmark: C-002 practice | p. 3-7 |
| P-8 | Is there a control in which the SOC effect is absent (bare or two-sided device)? | C-CONTROLS; benchmark C-003 | main asymmetry |
| P-9 | Is zero resistance shown versus T, and are anomalies (field modulation) addressed? | ad hoc (superconductivity); benchmark C-009 | Fig. 1 |
| P-10 | Are FFT frequencies quoted and checked with sum rules, with window and field range stated? | ad hoc (fermiology); benchmark C-001 | Figs. 2, 3 |
| P-11 | How many devices; were alternatives excluded by measurement? | C-STATISTICS, C-CONTROLS | headline claims |
| P-12 | Is the induced SOC measured in the device and the WS2 twist stated? | ad hoc (proximity SOC); benchmarks C-004, C-008 | D-02 |
| P-13 | Does the model contain the layer-selective coupling it is used to argue about, and is it converged and varied? | ad hoc (modelling); benchmark C-004 | Eq. 12, Fig. 3b |
| P-14 | Is pairing-symmetry inference supported by an observable that separates singlet from triplet? | C-EVIDENCE; ad hoc | p. 5-8 |
| P-15 | Do citations support the sentences they are attached to? | C-CONSISTENCY | introduction, conclusions |

Core-card items dropped: blinding and randomization (not applicable to a single-device transport study); image duplication (no micrographs presented as separate measurements beyond one optical image).

## Part B: Reference triage

| Ref | Role | Cited where | Record | Priority |
|---|---|---|---|---|
| [15] | sole support (with [16]) for pristine D-symmetry | asymmetry paragraph | matches | high |
| [16] | pristine symmetry; B-induced SC; canting comparison | several | matches | high |
| [28] | value of λ_I; SOC-enhanced SC | Methods, intro | matches | high |
| [33] | rhombohedral SOC background | intro | matches | high (closest precedent) |
| [47], [48] | support for "TMD-induced SOC enhances SC" | Conclusions | matches | high |
| [12] | electron-like pocket assignment | pp. 5, 7 | matches | high |
| [10], [13] | parent state, gate tracking | pp. 3-7 | matches | medium |
| [17] | field-induced triplet SC comparison | pp. 7-8 | matches | medium |
| [27], [45] | symmetry argument | p. 5 | matches | medium |
| [41] | anomalous-metal comparison | p. 3, 7 | matches | medium |
| [46] | band inversion caveat | p. 7 | matches | low |
| [55], [56] | model parameters and screening | Methods | matches | low |

Records looked up (identifiers taken from the PDF's links, via `verify_citations.py`): background refs 1-4, 7-9, 11, 14, 18, 19, 29-32, 34-40, 42, 50. All match except [9], whose year as cited (2026) differs from the arXiv record (2025; a preprint year, no effect on any claim). [40] carries a publisher correction (doi:10.1038/s41565-024-01604-6); only background leans on it. Refs 5, 6, 20-26, 43, 44, 49, 51-54, 57: not checked (background).

- Placeholder citations: none found.
- Relevant work not cited: none identified that was opened in this run. The closest precedents ([16], including an R5G/WS2 device in its published version, and [33]) are cited but their results on one-sided devices are not compared.
