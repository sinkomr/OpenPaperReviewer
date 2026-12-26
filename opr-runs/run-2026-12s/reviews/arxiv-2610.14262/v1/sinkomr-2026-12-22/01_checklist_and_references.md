# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: EPR, photoluminescence/PLE/XEOL, defect-association (mass-action) modelling. Ad hoc items written for all three. No core card was dropped.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | all |
| P-2 | Do quantities carry uncertainties, carried through to derived values? | C-UNCERTAINTY | Fig. 5, 7, Eq. 1, Table S3 |
| P-3 | Are instruments and calibrations described (EPR spin standard, PL response)? | C-UNCERTAINTY | Sec. V |
| P-4 | Is there a control where the effect should be absent? | C-CONTROLS | Mn-only series, 0 %Mn |
| P-5 | Is each headline alternative excluded by measurement? | C-CONTROLS | Sec. III |
| P-6 | Are integration, decomposition and normalization described and robust? | C-PROCESSING | Figs. 5-7, S4, S7 |
| P-7 | Is evidence in proportion to each tier-3 claim, with independent lines? | C-EVIDENCE | Abstract |
| P-8 | Do conclusions match results? | C-EVIDENCE | Sec. IV |
| P-9 | Same samples and values everywhere? | C-CONSISTENCY | Methods, figures, tables |
| P-10 | Can derived numbers be recomputed? | C-CONSISTENCY | Kd, Table S3, ratios |
| P-11 | Do figures show what the text says, and separate measurements separate data? | C-CONSISTENCY | all figures |
| P-12 | Is the unit of replication stated; does scatter fit the noise? | C-STATISTICS | Figs. 5, 7, S3 |
| P-13 | EPR: are spin numbers referenced to a standard and normalized per mass, including zero-field-splitting limits for S=3/2 powder lines? | ad hoc | Fig. 7, Table S4. Benchmark: the paper's own method statement (DPPH); unverified judgement |
| P-14 | EPR: is pair silencing justified against the multiplet structure of an exchange-coupled pair? | ad hoc | Sec. III. Benchmark: derivation from the Heisenberg Hamiltonian; unverified judgement |
| P-15 | PL: are lifetimes, quantum yield or absolute intensities and replicates used to establish enhancement and transfer? | ad hoc | Figs. 4-6. Benchmark: Su et al. 2018 use lifetimes for the same pair [C-003] |
| P-16 | Mass action: is Kd constant across compositions with one consistent concentration basis? | ad hoc | Eq. 1. Benchmark: the law itself (logic) |
| P-17 | Are nominal dopant contents verified by elemental analysis? | ad hoc | Table S2; unverified judgement |

## Part B: Reference triage

Record check: `scripts/verify_citations.py` was run on the 92 references carrying a DOI; its outcome is given below the table. Refs 53 and 56 were not parsed or carry no DOI ([53] checked by hand against Crossref: matches; [56] is a book, not checked).

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| 92 | source of the 44 kJ/mol MnCr2O4 value and, with 93, of the 19-25 kJ/mol preference | Sec. IV | high |
| 53 | sole support that A-B coupling is ten times weaker | Sec. III | high |
| 19 | literature inconsistency motivating the work (lifetime) | Sec. I, III | high |
| 24 | exchange coupling and lifetime in ZnGa2O4:Mn,Cr | Sec. I, III | high |
| 18 | Mn4+ 678 nm assignment | Sec. II.C | medium |
| 44 | octahedral Mn2+ 650 nm assignment | Sec. II.C | medium |
| 36 | previous ZnAl2O4:Cr,Mn report | Sec. II.C | medium |
| 35, 38 | cited for Cr3+ R/N lines and for electron-phonon effects, although their titles concern Mn-doped calcium aluminate and Zn4B6O13:Mn2+ | Sec. II.C | medium |

All other references: background, low priority.

Incomplete or placeholder citations: none found. Ref [49], cited for Spearman correlation, is a materials paper on silicon carbide synthesis and not a statistics source (title only; not opened).

Relevant work not cited: none named.

## Record-check outcome

(completed after the script finished; see the end of this file)

The script was run in parallel batches. No correction or retraction notice was reported. Refs 27, 7 and 71 were flagged for a year difference, which was not followed up. Refs 41, 59 and 72 were reported not found because text extraction dropped a hyphen from the DOI (ref 41 confirmed by hand on Crossref); refs 47, 48 and 51 matched once the hyphen was restored. Refs 50 and 90: lookup failed (rate limit). Refs 53 (checked by hand) and 56 (book, no DOI) were not in the run. All other references looked up matched their records.
