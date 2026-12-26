# Checklist and references

## Part A: Checklist

Core cards (all apply):

- P-1 (C-AVAILABILITY): Are data for Figs. 1 and 4 available? (whole paper)
- P-2 (C-AVAILABILITY): Is the fitting and photon-number analysis described well enough to redo? (p. 3-4)
- P-3 (C-UNCERTAINTY): Does each Q value carry a defined uncertainty? (p. 4)
- P-4 (C-UNCERTAINTY): Are photon number and XRD resolution calibrated? (Figs. 1d, 4)
- P-5 (C-CONTROLS): Is the stripper effect separated from chip, frequency and run variation? (Fig. 4d,e)
- P-6 (C-CONTROLS): Are ordinary explanations tested for the headline interpretations? (p. 2-6)
- P-7 (C-PROCESSING): Are fit and MEP processing steps described, with raw traces for headline Q values? (Figs. 2b, 4)
- P-8 (C-EVIDENCE): Does the tier-3 record claim have evidence in proportion, and do conclusions match results? (abstract, conclusion)
- P-9 (C-CONSISTENCY): Do numbers and samples agree between text, figures and benchmark? (p. 1-6)
- P-10 (C-STATISTICS): How many independent samples stand behind each result? (Figs. 2b, 4)

Techniques given ad hoc items: high-resolution XRD, and hanger-resonator loss measurement. STEM/MEP and dc transport got none.

- P-11 (ad hoc, XRD): Is the rocking curve shown over a range wide enough to see a diffuse component, with the instrument width stated? Benchmark: two-component TiN rocking curves and resolution-limited cores (arXiv:2609.31721).
- P-12 (ad hoc, XRD): Is a φ scan and a wide 2θ-ω scan given to support single-crystal or epitaxial statements? Benchmark: the same work, and arXiv:2111.04227.
- P-13 (ad hoc, resonators): Is Qc reported and near Qi where Qi is quoted? Benchmark: McRae et al., arXiv:2006.04718.
- P-14 (ad hoc, resonators): Does the Qi extraction use the real part of 1/Qc as DCM requires? Benchmark: Khalil et al., arXiv:1108.3117.

## Part B: Reference triage

Record check used verify_citations.py on 24 references with identifiers.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [4] Gao 2022 | previous best RC width; benchmark point; phi-scan benchmark | p. 2, Fig. 5b | matches | high |
| [13] Olszewski Nb | prior stripper effect (main outside support for D-01) | p. 4, 6 | matches (read arXiv:2503.13285) | high |
| [29] Olszewski Ta | sole support for "translate to qubits" | p. 5-6 | matches | high |
| [20] Khim | RC lower on sapphire than MgO | p. 3 | no identifier in paper; found by title | medium |
| [8] Takiguchi | TiN/MgO mismatch; RRR benchmark | p. 1, 5 | no identifier in paper; found by title | medium |
| [2] Vissers | benchmark point | Fig. 5b | matches | medium |
| [15] Ganjam | sapphire annealing numbers | p. 1 | matches | medium |
| [23] Khalil | basis of the fit | p. 4 | matches | medium |
| [17] Richardson 2020 | morphology comparison; benchmark | p. 2, Fig. 5 | matches | medium |
| [6] Smart | background | p. 1 | matches (published title differs from the cited one) | medium |
| [11] McRae | method background | p. 1 | matches | low |

Background, low priority, record matches: [1], [3], [9], [10], [12], [16], [19], [22], [24], [28], [31], [44]. Not checked (no identifier looked up): [5], [7], [14], [18], [21], [25]-[27], [30], [32]-[43], [45], [47], [48]; [46] identifier not confirmed. Differences between a reference entry and the found record are noted above; no notices were found.

Incomplete citations: none; [45] lacks an article number that [35], the same paper, gives (duplicate entry).

Relevant work not cited: Welander and Eckstein, epitaxial Al2O3 barriers on Nb(110) (doi:10.1063/1.2747675), bearing on the statement that no crystalline-barrier approach exists for Nb.
