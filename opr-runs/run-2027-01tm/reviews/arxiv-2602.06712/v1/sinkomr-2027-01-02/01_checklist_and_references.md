# Phase 1: Checklist and reference triage

## A. Checklist

Techniques behind the headline: powder XRD/Rietveld, resistivity and Hall/MR, magnetization, heat capacity. Ad hoc items were written for all four.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Data and analysis detail available? | C-AVAILABILITY | whole paper |
| P-2 | Values consistent across text, figures, table? | C-CONSISTENCY | whole paper |
| P-3 | Derived numbers reproducible from inputs? | C-CONSISTENCY | pp. 5–11 |
| P-4 | Figures show what the text says? | C-CONSISTENCY | Figs. 1–4 |
| P-5 | Ordinary alternatives tested by measurement? | C-CONTROLS | pp. 7–10 |
| P-6 | Conclusions no stronger than results; independent lines? | C-EVIDENCE | abstract, conclusion |
| P-7 | Values beyond established limits? | C-EVIDENCE | p. 7 inset, p. 5 |
| P-8 | Processing steps described (backgrounds, symmetrisation, fits)? | C-PROCESSING | Methods |
| P-9 | Fits robust to window choice? | C-PROCESSING | Figs. 2, 3, 4 |
| P-10 | Number of samples and replication stated? | C-STATISTICS | whole paper |
| P-11 | Scatter consistent with quoted uncertainties? | C-STATISTICS | Figs. 2–4 |
| P-12 | Uncertainties stated and propagated? | C-UNCERTAINTY | quoted values |
| P-13 | Refined atomic positions give physical bond lengths and match reports? (benchmark: Tsvyashchenko 2016) | ad hoc (XRD) | p. 5 |
| P-14 | Quantum-correction fit has the theoretical magnitude? (benchmark: 3D EEI formula, Lakhani and Kumar) | ad hoc (transport) | p. 7 |
| P-15 | Susceptibility sign and background compared with prior reports? (benchmark: DiTusa 2014) | ad hoc (magnetization) | p. 8 |
| P-16 | Debye-fit window inside the T³ regime and residuals acceptable? (unverified judgement) | ad hoc (heat capacity) | p. 11 |

Core-card items on blinding and randomisation were dropped (not applicable to single-material characterisation).

## B. Reference triage

Record lookups were made on Crossref (`verify_citations.py`); 24 records matched. DOIs were found by title search because the reference list has none.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [35] Tsvyashchenko 2016 | source of prior SC/FM claim, composition and γ comparison | pp. 4, 5, 7, 12 | matches | none found | high |
| [37] Dong 2025 | sole support for "preliminary results" and SC absence | pp. 4, 7 | matches | none found | high |
| [42] DiTusa 2014 | CoGe comparison (χ, MR, γ) | pp. 8, 10–12 | matches | none found | high |
| [44] Xu 2019 | CoSi MR and carrier density | p. 10 | matches | none found | medium |
| [46] Stishov 2012 | CoSi γ | p. 11 | matches | none found | medium |
| [47] Magnitskaya 2019 | band structure | p. 11 | matches | none found | medium |
| [19] Li 2019 | RhSn row of Table 1 | p. 12 | matches | none found | medium |
| [32] Mardanya 2024 | theory of topological superconductivity | p. 4 | matches | none found | low |
| [38] Lee and Ramakrishnan 1985; [39] Kondo 1964 | cited (also) for CoGe properties | pp. 4, 5, 7, 12 | matches | none found | medium |
| [52] | RhSn row of Table 1 | p. 12 | not found: the list ends at [51] | — | medium |

Background, low priority (records matched where looked up): [1]–[14], [17], [18], [20], [21], [27], [29] (not checked); [15], [16], [22], [23], [25], [26], [28], [31], [33], [34], [41], [43], [48], [49] (match); [24], [30], [36], [40], [45], [50], [51] (not checked: lookup refused by rate limit or no reliable hit).

**Incomplete or misnumbered citations.** [52] has no entry. [38, 39] (reviews on disordered electrons and on the Kondo effect, by their records) are cited for CoGe Pauli paramagnetism, and [38-40] for lattice and transport values of polycrystalline CoGe and MnGe. [51] has no author field in the list.
