# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: temperature-dependent Raman, polarization-resolved Raman, magneto-Raman, Klemens/spin-phonon fitting. Ad hoc items were written for Raman T-dependence, selection rules and spin-phonon fitting.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Does each frequency carry an uncertainty, carried into fit parameters? | C-UNCERTAINTY | Fig. 1, Table 2 |
| P-3 | Is the spectrometer calibration described, including between setups and data sets? | C-UNCERTAINTY | Fig. 1E, 2B |
| P-4 | Is there a control where the effect should be absent? | C-CONTROLS | Ag mode, PM phase |
| P-5 | Are ordinary alternatives tested (calibration offset, heating, unresolved overlapping peaks)? | C-CONTROLS | Fig. 1 |
| P-6 | Is peak fitting described and robust, especially for Eg/Tg(3)? | C-PROCESSING | Fig. 1D, E |
| P-7 | Is evidence in proportion to claims, and are conclusions matched to results? | C-EVIDENCE | abstract, conclusions |
| P-8 | Are values consistent across text, tables, figures and cited sources? | C-CONSISTENCY | Table 1, 2; Fig. 1 |
| P-9 | Is replication shown, and does scatter fit the measurement? | C-STATISTICS | p. 3, Fig. 1G |
| P-10 | Is the anharmonic baseline constrained by PM data and held fixed below TN? Benchmark: phonon anharmonicity fits [C-010] | ad hoc (T-dependence) | Table 2 |
| P-11 | Is the spin term tied to an independently known spin correlation function (mean field: ∝ M²)? Benchmark: [C-014], [C-009] | ad hoc (spin-phonon) | Eq. (4) |
| P-12 | Can the fit function produce the observed sign of each shift from the spin term? Benchmark: [C-009] | ad hoc (spin-phonon) | Eq. (4), Table 2 |
| P-13 | Are intensity-vs-angle formulas consistent with the Raman tensors? Benchmark: [C-001] | ad hoc (selection rules) | Table 1 |

Dropped: none of the seven core cards; the blinding item of C-CONTROLS does not apply.

## Part B: Reference triage
Record checks by `verify_citations.py`: 25 references with identifiers match; [22] (doi:10.5169/seals-113910) has no record at the DOI registry it queries (marked not found); [10], [18] have no identifier (not checked). Title of [19] differs from the arXiv record ("Towards the First Realization of Weyl Magnons…"). No notices reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [15] | source of data (open circles) and PM Klemens baseline | Fig. 1, pp. 2–4 | matches | high |
| [16] | support for magnon anisotropy, phonon symmetry | pp. 2, 3, 6 | matches | high |
| [19] | prior MnTe2 Raman; M2 splitting | pp. 2, 6 | title differs | high |
| [12] | basis of symmetry-lowering discussion | p. 7 | matches | high |
| [13] | magnetic structure | p. 2 | matches | high |
| [7], [8] | basis of model; MnF2 numbers | pp. 4–7 | match | high |
| [14] | unconventional magnetism of MnTe2 | p. 2 | matches | medium |
| [17], [20] | prior MnTe2 Raman below TN | p. 2, Fig. 2A | match | medium |
| [26], [27], [28] | magnon–phonon anticrossing analogues | p. 7 | match | medium |
| [18] | M1/M2 data; earlier phonon observations | pp. 2, 4, 6 | not checked | medium |

Background, low priority: [1]–[6], [9]–[11], [21]–[25] (only [22] not found by the lookup; [19] title as above).

Incomplete citations: [14] "a. et" in the author list; [24] has the authors inside the title quotes. No placeholder citation found.
Uncited work: none named.
