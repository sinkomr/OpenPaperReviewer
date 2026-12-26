# Phase 1: Checklist and reference triage

## A. Checklist
Techniques: DFT band structure and Z+1 core-level calculation; XPS; magnetotransport with two-carrier fit; FIB devices. Ad hoc items were written for XPS and magnetotransport. No core card was dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline numbers carry uncertainties and calibration? | C-UNCERTAINTY | XPS shift, ρ, n, µ, gap |
| P-3 | Are there controls in which the effect should be absent? | C-CONTROLS | XPS (Au reference), soft chemistry |
| P-4 | Are ordinary alternatives tested? | C-CONTROLS | XPS shift, Hall nonlinearity, Kohler |
| P-5 | Is every processing step described? | C-PROCESSING | transport averaging, (anti)symmetrization |
| P-6 | Do conclusions match results in strength? | C-EVIDENCE | abstract, summary |
| P-7 | More than one independent line per headline claim? | C-EVIDENCE | band topology, charge transfer |
| P-8 | Are values and samples consistent everywhere, and recomputable? | C-CONSISTENCY | n, p, gaps, shifts |
| P-9 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-4, S9, S10 |
| P-10 | Is the number of independent samples stated? | C-STATISTICS | transport, XPS |
| P-11 | Does the fitted carrier model obey the charge-neutrality condition of the band structure (even electron count gives ne = nh)? | ad hoc (electron counting; unverified judgement, shown by derivation) | two-carrier fit |
| P-12 | Are Hall and longitudinal data taken on consistent current paths and geometry? | ad hoc (unverified judgement) | Fig. 4a,b |
| P-13 | Is the XPS sample surface representative of the bulk compound? | ad hoc (unverified judgement) | Fig. 1c, Fig. S6 |

## B. Reference triage

| Ref | Role | Record | Notices | Priority |
|---|---|---|---|---|
| [9] Rangel 2012 | comparison: elemental Au bands | matches | none | high |
| [20] Harms thesis 2008 | structure, lattice constants, prior electronic structure | not checked (no identifier; not found by web search) | - | high |
| [25] Wertheim 1979 | positive Au 4f shifts; benchmark values | matches | none | high |
| [24] Carley 1997 | positive Au 4f shifts | DOI checked through Crossref: record is 10.1021/jp971780+, "Interaction of oxygen and carbon monoxide with CsAu surfaces" | none seen | medium |
| [26] Johansson 1980 | Z+1 method | matches | none | medium |
| [32] Chan 2016 | mirror-protected nodal lines, topology | matches | none | medium |
| [34] Kim 2015 | line nodes, topology | matches | none | medium |
| [10] Jansen 2008 | Au as anion | matches | none | medium |
| [12] Liu 2017 | honeycomb gold, SOC gap at K | matches | none | medium |
| [14] Kashiwaya 2024 | goldene | matches | Author Correction (doi:10.1038/s44160-024-00700-8), supplementary information completed | low |

Background, low priority, record matches: [1]-[8], [11], [13], [15], [17]-[19], [21], [23], [27]-[31], [33], [35]. [16] found in Crossref (title search) as a record with no page string. [22] handbook: not checked.

Incomplete citations: the SI reference list has garbled entries ([3] "Y. M. S. M. K. Katada"; [10] "J. F. M. W. F. S. P. E. S. K. D. Bomben"). The SI methods cite [4,5] for the Z+1 picture and [7,8] for charge analysis, which point to Quantum ESPRESSO, PBE and pseudopotential papers.

Relevant uncited work: none named as required.
