# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: two-terminal vdW tunneling dI/dV (ad hoc items P-20 to P-23), DFT band structure and valley DOS (P-24), electroluminescence spectroscopy (P-25). No core card was dropped as a whole; blinding and allocation items are listed as not applicable where closed out.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis code or processing described well enough to redo? | C-AVAILABILITY | dI/dV |
| P-3 | Do bias positions and shifts carry uncertainties and an extraction method? | C-UNCERTAINTY | Figs. 2-4 |
| P-4 | Are uncertainties carried into derived separations? | C-UNCERTAINTY | p. 5 |
| P-5 | Is instrument calibration described? | C-UNCERTAINTY | p. 10 |
| P-6 | Is there a control where the claimed effect should be absent? | C-CONTROLS | p. 6 |
| P-7 | Were ordinary alternatives tested by measurement? | C-CONTROLS | Figs. 2-5 |
| P-8 | Is every processing step described? | C-PROCESSING | dI/dV, EL map |
| P-9 | Is unprocessed data shown? | C-PROCESSING | I-V curves |
| P-10 | Do features survive other processing choices? | C-PROCESSING | weak shoulders |
| P-11 | Is evidence proportionate to the claims? | C-EVIDENCE | abstract |
| P-12 | Do independent lines of evidence support headline claims? | C-EVIDENCE | assignments |
| P-13 | Are conclusions matched to results? | C-EVIDENCE | abstract, conclusions |
| P-14 | Do quoted values exceed established limits? | C-EVIDENCE | Figs. 2, 4 |
| P-15 | Are samples and values consistent everywhere? | C-CONSISTENCY | whole paper |
| P-16 | Can derived numbers be recomputed? | C-CONSISTENCY | pp. 4-5 |
| P-17 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-5 |
| P-18 | Do separate measurements show different data? | C-CONSISTENCY | Figs. 3, 4 |
| P-19 | Is the number of independent devices stated? | C-STATISTICS | whole paper |
| P-20 | Is bias converted to energy, including graphene's quantum capacitance? (benchmark C-001, Supplementary Eq. S3) | ad hoc | Figs. 2, 4 |
| P-21 | Are features compared with a TMD-free or monolayer reference junction? (benchmark C-001) | ad hoc | p. 6 |
| P-22 | Are inelastic (exciton, phonon) tunneling channels excluded as sources of dI/dV structure? (benchmark C-001) | ad hoc | pp. 3-6 |
| P-23 | Are band-edge assignments supported by more than peak position, with stated errors? (benchmark C-002) | ad hoc | p. 4 |
| P-24 | Is the DFT geometry (stacking, registry) stated and matched to the sample? (unverified judgement) | ad hoc | p. 10 |
| P-25 | Are EL spectra shown unnormalized with temperature and conditions stated? (unverified judgement) | ad hoc | Fig. 5 |

## Part B: Reference triage

Record check: all 40 references were looked up with `verify_citations.py` (identifiers for [21], [28], [38]-[40] taken from the reference text or supplied by the reviewer); 40 records match. One difference found by reading: [37] is printed with "few-layer ws2" in its title; the record says few-layer WSe2. The record for [9] carries a correction notice (doi:10.1103/physrevb.103.155142); only background use leans on it.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [25] | basis of the device geometry; comparison for EL barrier thickness; exciton comparison | pp. 2, 3, 6 | matches | none | high |
| [28] | outside support for the Γ assignment | p. 4 | matches | none | high |
| [29] | sole citation for the defect-state exclusion | p. 4 | matches | none | high |
| [37] | support for twist insensitivity of Γ resonances | p. 6 | title says ws2 instead of WSe2 | none | medium |
| [23], [24] | sole support for STM band bending | p. 1 | matches | none | medium |
| [20]-[22] | STM limitation | p. 1 | matches | none | low |
| [3], [6], [17] | Γ hybridization from chalcogen p states | p. 5 | matches | none | low |

Background, low priority, records match: [1], [2], [4], [5], [7], [8], [9] (correction notice), [10]-[19], [26], [27], [30]-[36], [38]-[40].

**Incomplete citations in the text:** none with a missing entry; p. 3 has a broken sentence about Figure S12.

**Relevant work not cited:** Zhang et al., STS critical-point energies of monolayer and bilayer TMDs on graphite, including the Γ splitting of bilayer MoSe2 (C-002); it is the direct benchmark for the Γ splittings.
