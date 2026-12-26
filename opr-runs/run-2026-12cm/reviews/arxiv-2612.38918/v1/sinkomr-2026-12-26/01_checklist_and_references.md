# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS. Techniques with ad hoc items: DSC, CD thermal melts.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and fit details available? | C-AVAILABILITY | whole paper |
| P-2 | Do measured and derived values carry uncertainties that include all main contributions? | C-UNCERTAINTY | Tables 2, 3 |
| P-3 | Are solvent-only controls measured under matched conditions (pH, ionic strength, concentration)? | C-CONTROLS | Table 1, Figs. 1–5 |
| P-4 | Are processing steps (baseline, model fit) described and their effect shown? | C-PROCESSING | §2.3 |
| P-5 | Is the evidence in proportion to each claim? | C-EVIDENCE | §3, §4 |
| P-6 | Do numbers agree between text, tables and figures? | C-CONSISTENCY | whole paper |
| P-7 | Are replicates and differences judged against scatter? | C-STATISTICS | Tables 2, 3 |
| P-8 | Is DSC reversibility shown before equilibrium thermodynamics are applied? | ad hoc; Blumlein and McManus 2013 (abstract: degree of reversibility of lysozyme varies with pH and Tm) | §3.2 |
| P-9 | Is ΔCp from a single scan consistent with published lysozyme values? | ad hoc; Seelig and Seelig 2023 (literature 1.54–2.27 kcal/mol/K) | Table 2 |
| P-10 | Is the resolution of Tm sufficient for the expected low-concentration salt shifts? | ad hoc; Bye and Falconer 2013 (sub-kelvin shifts at 2–10 mM) | Table 2 |
| P-11 | Is CD-melt analysis reversible and quantified (transition midpoints)? | ad hoc; Greenfield 2006, doi:10.1038/nprot.2006.204 (abstract) | §3.1 |
| P-12 | Is pD converted and compared with pH consistently? | ad hoc; unverified judgement | Table 1 |

No core card was dropped.

## Part B: Reference triage

Record checks: `verify_citations.py` on 30 references with a DOI (ref. 25 is a vendor technical note without DOI). No correction or retraction notice was reported.

| Ref. | Role | Cited at | Record | Priority |
|---|---|---|---|---|
| 4 | support: D2O raises unfolding T; "consistent with" mechanism | §1, §3.2 | matches | high |
| 5 | sole support: mechanism (surface area) | §1 | matches | medium |
| 8 | sole support: compensation and flexibility | §1 | matches | high |
| 13, 14 | exclusion of anions from protein surface | §1, §3.1 | matches | high |
| 15 | sole support: clathrates, D2O | §3.3 | matches | high |
| 16 | Hofmeister series correlates with hydration free energy | §1 | matches | medium |
| 21 | sole source of the net charge −2 and charge-constancy | §2.1 | matches | high |
| 22, 23, 24 | stability of HEWL at pH 11 | §2.1 (23 also §3.1) | match | high |
| 30 | concentration range of ion effects | §3.3 | matches | high |
| 31 | source of hydration free energies | §3.1, Fig. 5 | matches | medium |
| 26, 27 | thermodynamic relations | §2.3.2 | match | medium |
| 6, 7 | D2O bond strength and hydrophobic effect | §1, §3.2 | 6 matches; 7 year mismatch (registry 2022, paper 2002) | medium |
| 29 | method for reversibility | §3.2 | matches | medium |

Background (low): 1, 3, 9, 10, 11, 12, 17, 18, 19, 20, 27, 28 match; 2 could not be looked up by the script (the DOI contains semicolons), not checked.

**Incomplete citations:** none found. **Uncited relevant work:** none named beyond sources the paper already lists.
