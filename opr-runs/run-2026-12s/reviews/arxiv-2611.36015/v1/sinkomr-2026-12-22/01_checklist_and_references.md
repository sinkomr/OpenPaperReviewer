# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: ICP-OES/SEM-EDX, SQUID magnetometry, Hall transport, single-crystal neutron diffraction. Ad hoc items were written for Hall transport, neutron refinement and composition analysis. No core card was dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available or described well enough to redo? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties, carried into derived values? | C-UNCERTAINTY | Bc, rho_H, n, moments |
| P-3 | Are instruments calibrated in the regime used? | C-UNCERTAINTY | low-field loops, ICP-OES |
| P-4 | Is there an undoped control measured the same way for each effect? | C-CONTROLS | transport, neutrons |
| P-5 | Are alternatives to headline interpretations tested by measurement? | C-CONTROLS | symmetry, Bc, AHE origin |
| P-6 | Is every processing step described and robust? | C-PROCESSING | Hall antisymmetrization, run exclusion |
| P-7 | Does evidence match the size of the claim, with independent lines? | C-EVIDENCE | record Bc, symmetry |
| P-8 | Do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-9 | One list of samples and one value per quantity throughout? | C-CONSISTENCY | TC, Bc, compositions |
| P-10 | Can derived numbers be recomputed and do figures show what is said? | C-CONSISTENCY | Tables S1-S6, Figs. 3-5 |
| P-11 | Number of independent crystals per result; exclusion rules fixed in advance? | C-STATISTICS | composition, transport |
| P-12 | Is a coercive field of tens of oersted established against the remanent field of the superconducting magnet (field sensor, paramagnetic reference or nulling)? Benchmark: Sawicki and Stefanowicz, arXiv:1101.4764 [C-004]. | ad hoc | Fig. 3b, Table S5 |
| P-13 | Is a single-band carrier density taken from a field range where M(H) is flat, so that the slope is the ordinary term? (unverified judgement) | ad hoc | Fig. S7, Table S6 |
| P-14 | Is a symmetry lowering shown by a fit comparison (both models on the same data, with their quality factors)? (unverified judgement) | ad hoc | Table II |
| P-15 | Do composition methods agree, and is the Cr site checked independently of the site sum? (unverified judgement) | ad hoc | Tables S1-S3 |

## Part B: Reference triage

Record checks: each reference was searched in the Crossref bibliographic index, and some were also opened. For [23] and [29] the Crossref result was an unrelated work; [29] is an arXiv preprint whose record was confirmed by opening arXiv. No update notice was seen on the records returned; a Crossref search does not report every notice.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [1]/[14] Nakatsuji 2015 (listed twice), doi:10.1038/nature15723 | Bc benchmark, carrier density, Czochralski stabilisation | pp. 1, 3, 4, 5, SI | matches | high |
| [10] Yano 2024, doi:10.1021/acs.cgd.4c00104 | Cr-doping comparison, rho_H(T) agreement | pp. 1, 3, 4, 5 | matches | high |
| [12] Zhang 2026, arXiv:2610.09727 (now Phys. Rev. B 114, 204422) | theoretical basis | pp. 4, 6 | matches | high |
| [19] Sung 2018, doi:10.1063/1.5021133 | Bc benchmark | Fig. 3c | matches | high |
| [21] Park 2025, doi:10.1039/d5tc00455a | growth method, Bc benchmark | p. 2, Fig. 3c | matches | high |
| [29] Liu 2026, arXiv:2603.13718 | mechanism | pp. 3, 4 | matches | medium |
| [32] Li 2017, doi:10.1103/PhysRevLett.119.056601 | typical carrier density | p. 5 | matches | medium |

Background, low priority: [2]-[9], [11], [13], [15]-[18], [20], [22], [24]-[28], [30], [31], [33]-[35]; the Crossref result for each matched by title. [23] is 'To be published' with no authors or identifier, so its record could not be confirmed.

- **Duplicate entry:** [1] and [14] are the same Nature paper.
- **Incomplete:** [23] has no authors, venue or identifier.
- **Uncited work a reader might expect:** none required for any verdict.
