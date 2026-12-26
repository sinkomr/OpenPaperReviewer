# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: availability, uncertainty, controls, processing, evidence, consistency, statistics. Items dropped: blinding and randomization (C-CONTROLS 2), which does not fit a single-sample physics measurement.

Techniques the paper relies on: field-dependent reflection spectroscopy ("magneto-optical magnetometry"), Raman scattering in a field, MOKE hysteresis, XRD, EDS. Ad hoc items are written for the first two and for MOKE and EDS. XRD is routine here and gets no ad hoc item.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind Figs. 3 and 4 available, with a repository or a reason? | C-AVAILABILITY 1 | p. 10 |
| P-2 | Are peak extraction and spectrum processing described well enough to repeat? | C-AVAILABILITY 2, C-PROCESSING 1 | Figs. 3, 4 |
| P-3 | Do headline numbers carry uncertainties, propagated into derived energies? | C-UNCERTAINTY 1, 2 | Δλ, 74 cm^-1, energies |
| P-4 | Are spectrometer wavelength, Raman shift and field calibrations described? | C-UNCERTAINTY 3 | methods |
| P-5 | Is there a control where the effect should be absent (substrate, Py only, NiO only)? | C-CONTROLS 1 | Figs. 3, 4 |
| P-6 | Are ordinary alternatives (heating, field acting on the apparatus, drift, calibration offset) tested by measurement? | C-CONTROLS 3 | pp. 5–8 |
| P-7 | Are processed and unprocessed spectra shown, and do features survive processing choices? | C-PROCESSING 2, 3 | Figs. 3, 4 |
| P-8 | Is the evidence for a tier-3 claim strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | abstract |
| P-9 | Do independent techniques support each headline claim? | C-EVIDENCE 2 | Figs. 3, 4 |
| P-10 | Do abstract and conclusions stay within the results? | C-EVIDENCE 3 | abstract, summary |
| P-11 | Do quoted or plotted values exceed established limits? | C-EVIDENCE 4 | energies, field shift |
| P-12 | Are samples, values and units the same everywhere? | C-CONSISTENCY 1 | whole paper |
| P-13 | Can derived numbers be recomputed from the inputs given? | C-CONSISTENCY 2 | pp. 5, 7 |
| P-14 | Do the figures show what the text says they show? | C-CONSISTENCY 3 | Figs. 1–4 |
| P-15 | Do traces presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 1d, 3a, 4b |
| P-16 | How many samples and repeat runs are behind each result? | C-STATISTICS 1 | whole paper |
| P-17 | Are the effect sizes given with intervals? | C-STATISTICS 2 | Figs. 3b, 4b |
| P-18 | Are choices of data shown and excluded disclosed? | C-STATISTICS 3 | Figs. 3, 4 |
| P-19 | Is the scatter in the data what the measurement should give? | C-STATISTICS 4 | Fig. 3b |
| P-20 | Reflection spectroscopy: is there a source of light at every wavelength plotted, and a reference spectrum? | ad hoc. Benchmark: energy conservation in linear reflection (logic; no external source) | Figs. 2a, 3 |
| P-21 | Raman in field: is the field-induced shift consistent with the Zeeman energy scale, gμ_BH? | ad hoc. Benchmark: CODATA 2022 constants (arXiv:2409.03787) | Fig. 4b |
| P-22 | Raman of NiO: do mode positions agree with published NiO spectra? | ad hoc. Benchmarks: arXiv:2412.03047, arXiv:2007.11982 | Fig. 4a |
| P-23 | MOKE of exchange-biased bilayers: is the change in coercivity, not only the loop shift, reported and consistent with known behaviour? | ad hoc. Benchmark: arXiv:cond-mat/9701115 | Fig. 1d |
| P-24 | EDS: are stated sensitivity limits and quantification consistent with practice? | ad hoc. Benchmark: Newbury and Ritchie (PMC4555346) | p. 4 |

## Part B: Reference triage

Records were looked up in Crossref and OpenAlex in this run. "Matches" means authors (where given), venue, volume, page and year agree; titles are not printed by the paper.

### References a claim leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [22] Arana et al., PRB 102, 104405 (2020) | zero-field magnon splitting | p. 5 | matches (same work as [14]) | none found | medium |
| [32] Wadley et al., Science 351, 587 (2016) | sole support for NiO spin diffusion length of 7 nm; also for zero-field splitting | pp. 5 | matches | none found | high |
| [33] Satoh et al., Nat. Photon. 9, 25 (2014) | zero-field splitting; speed of AF dynamics | pp. 2, 5 | matches (published online 2014, vol. 9 is 2015) | none found | low |
| [39] Satoh et al., PRL 105, 077402 (2010) | optical control of NiO magnons; Raman methodology | pp. 2, 8 | matches | none found | medium |
| [41]–[50] | the energy formula and its interpretation | p. 7 | see below | none found | high |
| [43] Hildever et al., Next Materials 4, 100209 (2024) | NiO magneto-optical effects; energy formula | pp. 2, 7 | matches, but the work is on Fe3O4/PANI nanostructures | none found | high |
| [44] Cheng et al., PRL 116, 207603 (2016) | "NiO has been demonstrated to generate terahertz radiation" via magneto-optics; energy formula | pp. 3, 6, 7 | matches | none found | high |
| [46] Vidyasagar et al., APL 109 (12) (2016) | magnetoplasmonic surface magnons | p. 6 | matches (122402) | none found | medium |
| [49] Hildever et al., Appl. Opt. 63, 4518 (2024) | "purely of magnetonic origin" | pp. 7, 8 | matches | none found | high |
| [50] Rezende et al., PRB 102, 054435 (2020) | Raman-in-field methodology; optical manipulation | pp. 8 | matches (work is on IrMn3) | none found | medium |
| [51]–[55] | NiO one-, two- and four-magnon Raman | p. 8 | see below | none found | medium |
| [25] Wang et al., PRL 113, 097202 (2014) | spin currents through thin NiO; exchange bias | pp. 3, 4 | matches | none found | medium |

### Background, low priority

[1], [2], [5]–[13], [15], [16], [18]–[21], [23], [24], [26]–[31], [34]–[38], [40]–[42], [45], [47], [48], [52]–[55] (the ones also in the table above are judged there). Records that did not match or could not be found:

- [53] "J. García et al., J. Mater. Chem. C 3 (18), 4688–4697 (2015)": the record at that volume and page is a paper on magnetization reversal in Co–Cu nanowire arrays, cited for NiO magnon Raman scattering.
- [18] real record (effective surface anisotropy in ferromagnetic nanowires), cited among spin Hall effect in metallic antiferromagnets.
- [20]/[29] real record (Rashba–Edelstein magnetoresistance in graphene and MoS2 on YIG), cited for antiferromagnetic spin currents and spin Seebeck effects.
- [23]/[45] volume given as 1; the record is volume 10.
- [17]/[48] "Applied Physics Letters 106 (19)": matches 192403, a paper on three-magnon processes in yttrium iron garnet.
- [6] resolved in Crossref to a publisher's note for the same article; the article number cited is consistent.
- Duplicates: [12]=[24], [14]=[22], [20]=[29], [23]=[45], [17]=[48].
- [3] and [4] are missing from the list: it runs [1], [2], [5].

### Incomplete citations and missing work

- References [3] and [4] have no entry, though "[1–11]" cites them.
- Not cited, and a reader would expect them for this claim: Milano and Grimsditch, "Magnetic field effects on the NiO magnon spectra", PRB 81, 094415 (2010), which measured the field dependence of NiO magnon modes up to 7 T.
