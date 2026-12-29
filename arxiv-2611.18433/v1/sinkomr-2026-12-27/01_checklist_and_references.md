# Phase 1: Checklist and reference triage

Techniques that carry the headline: variable-range-hopping transport analysis, ARPES, XPS/STEM sample characterization. Ad hoc items were written for transport and ARPES, and one for XPS.

## Part A: Checklist

Core cards (all apply; C-PROCESSING applies because fits and normalisations are shown):

- P-1 (C-AVAILABILITY 1): Are data available? Whole paper.
- P-2 (C-AVAILABILITY 2): Is the analysis repeatable from the description? S3, S6.
- P-3 (C-UNCERTAINTY 1): Do headline quantities carry realistic uncertainties? Tables S3.2, S6.
- P-4 (C-UNCERTAINTY 2): Are uncertainties propagated (ε, fit range, kF)? ξ_loc, U, p_h.
- P-5 (C-UNCERTAINTY 3): Calibration of instruments, composition. Methods.
- P-6 (C-CONTROLS 1): Are there control comparisons in which localization should be absent or different? Fig. 2, 3.
- P-7 (C-CONTROLS 2): Protection against expectation (fit windows fixed in advance)? S3, S6.
- P-8 (C-CONTROLS 3): Are ordinary alternatives (polaronic, Mott, percolation, vacancies, granularity) tested by measurement?
- P-9 (C-PROCESSING 1): Is every processing step described? MDC fits, Fermi-function division, DOS fit.
- P-10 (C-PROCESSING 2): Is raw data shown for headline results?
- P-11 (C-PROCESSING 3): Do results survive other fit windows? p, T_ES, soft gap.
- P-12 (C-EVIDENCE 1): Is evidence proportionate for tier-3 claims?
- P-13 (C-EVIDENCE 2): Independent lines of evidence for each headline claim?
- P-14 (C-EVIDENCE 3): Are conclusions stated no more strongly than results?
- P-15 (C-EVIDENCE 4): Do any values exceed established limits (ξ below lattice spacing, U above bandwidth)?
- P-16 (C-CONSISTENCY 1): Same samples and values everywhere?
- P-17 (C-CONSISTENCY 2): Do derived numbers recompute?
- P-18 (C-CONSISTENCY 3): Do figures show what the text says?
- P-19 (C-CONSISTENCY 4): Are separate measurements separate data?
- P-20 (C-STATISTICS 1): Number of films per composition?
- P-21 (C-STATISTICS 2): Effect sizes with uncertainties?
- P-22 (C-STATISTICS 3): Are selection choices disclosed?
- P-23 (C-STATISTICS 4): Is the scatter consistent with the errors?

Ad hoc:

- P-24 (transport): Are the hopping length larger than ξ, ξ physically admissible, and T inside the Coulomb-gap regime? Benchmark: Shklovskii, Low Temp. Phys. 50, 1101 (2024), arXiv:2403.19793; Lu et al., APL 105, 082407 (2014).
- P-25 (transport): Is p = 1/2 distinguished from p = 1/4, p = 1 and crossovers over the fitted window? Benchmark: unverified judgement.
- P-26 (transport): Is bulk resistivity compared with the Mott–Ioffe–Regel value and with ARPES k_F ℓ? Benchmark: Hussey et al., Philos. Mag. 84, 2847 (2004), arXiv:cond-mat/0404263.
- P-27 (ARPES): Are momentum widths separated from resolution and k_z broadening before an absolute k_F ℓ threshold is applied? Unverified judgement.
- P-28 (ARPES): Is a soft-gap power law tested against background, temperature, charging and control compositions? Unverified judgement.
- P-29 (XPS): Are valence fractions reported with uncertainties for every cation that can absorb an oxygen deficiency? Unverified judgement.

## Part B: Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 11 Hussey | Ioffe–Regel criterion | Intro | matches | none | medium |
| 26 Lev | LSMO Fermi surface, band | p.7, 10, Results | matches | none | medium |
| 28, 29 Efros–Shklovskii | theoretical basis | Results | matches | none | high (abstract only available for 28) |
| 32 Miertschin | muon result on Sr-free films | p.8, Discussion | not checked (Crossref search did not find the DOI) | not checked | high |
| 36 Consiglio | T_ES benchmark, LiCu3O3 | pp.12, 15 | matches | none | high |
| 37 Lu | T_ES ≈ 7,000 K benchmark | p.12 | matches | none | high |
| 38 Przybytek, 39 Shukla | T_ES up to ~25,000 K | p.12 | matches | 39 has an erratum (axis label of its Fig. 3d) | medium |
| 40 Rodríguez, 41 Shklovskii | ES validity extension | p.12 | matches | none | high |
| 54 Joshi | Anderson in oxygen-deficient HEO | Discussion | matches | none | medium |
| 56 Byczuk 2012, 57 MacKinnon | V/W > 1.5 criterion | Discussion | matches | none | high |
| 8 Mazza | strain, prior LS5B work | Results | matches (DOI 10.1103/PhysRevB.104.094204) | none | medium |

Other references are background, low priority. Record lookups: refs with a DOI found through Crossref were checked with verify_citations.py. Ref. 24 lacks the year in the list; Ref. 22 is an incomplete conference citation; Ref. 21 and 33 DOIs used for lookup did not resolve in the first pass (33 is s42005-022-00983-3, a typing error in the lookup, not in the paper); Refs. 55 and 62 carry published corrections (background).

Incomplete citations: Ref. 22 ("in (2008)"). Missing related work: none named.
