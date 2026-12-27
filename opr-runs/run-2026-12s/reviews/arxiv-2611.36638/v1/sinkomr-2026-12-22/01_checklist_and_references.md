# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: scanning SQUID AC susceptometry, FIB micropillar compression, strain tuning of SrTiO3. Ad hoc items were written for all three.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, with a repository? | C-AVAILABILITY | data statement |
| P-2 | Is the analysis (baseline, stress conversion, extremum picking) described well enough to repeat? | C-AVAILABILITY | Figs. 2, 4a |
| P-3 | Do values and sample lists agree across text, captions and figures? | C-CONSISTENCY | whole paper |
| P-4 | Can quoted percentages be recomputed from plotted values? | C-CONSISTENCY | p. 5, Fig. 4 |
| P-5 | Do figures show what the text says, with labelled, correct scales? | C-CONSISTENCY | Figs. 2–4 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY | Figs. 2, 3 |
| P-7 | Is there a matched control in which the effect is absent? | C-CONTROLS | Fig. 3 |
| P-8 | Were run order or selection protected against expectation? | C-CONTROLS | Fig. 2 |
| P-9 | Is each ordinary alternative tested by measurement? | C-CONTROLS | interpretation |
| P-10 | Is every processing step described and raw data shown? | C-PROCESSING | Figs. 2, 4a |
| P-11 | Do tier-3 claims have evidence strong enough to exclude ordinary explanations? | C-EVIDENCE | H2–H6 |
| P-12 | Is there a second, independent kind of measurement? | C-EVIDENCE | H4 |
| P-13 | Do abstract and summary stay within the results? | C-EVIDENCE | abstract, summary |
| P-14 | Do any values exceed established limits or sensitivities without comment? | C-EVIDENCE | Tc change per unit strain; positive susceptibility |
| P-15 | Is the number of pillars and load cycles stated? | C-STATISTICS | methods |
| P-16 | Are effect sizes given with uncertainties? | C-STATISTICS | Tc, stress, ratios |
| P-17 | Are selection and exclusion rules for data disclosed? | C-STATISTICS | Fig. 2 |
| P-18 | Is the scatter in keeping with the method's noise? | C-STATISTICS | Figs. 2, 3 |
| P-19 | Are stress, temperature and susceptibility calibrated, with uncertainties carried through? | C-UNCERTAINTY | p. 5 |
| P-20 | Is susceptibility compared at a fixed sensor–sample geometry, with background separated from the pillar signal? | ad hoc, SQUID (unverified judgement) | Figs. 2, 4a |
| P-21 | Is the sample temperature under contact checked, given sensor self-heating? | ad hoc, SQUID (unverified judgement) | p. 5 |
| P-22 | Are contact, alignment and load–unload reversibility of the flat-punch test documented? | ad hoc, micropillar (unverified judgement) | p. 5 |
| P-23 | Are the crystal orientation and domain state established? | ad hoc, STO strain; benchmark Herrera et al. 2019 [C-002] | p. 11 |
| P-24 | Is strain or stress measured well enough to compare with known Tc sensitivity? | ad hoc, STO strain; benchmark Herrera and Sochnikov 2020 [C-001] | p. 5, p. 7 |

No core card was dropped as a whole.

## Part B: Reference triage

Record checks by identifier (verify_citations.py) or by Crossref/OpenAlex bibliographic search on 2026-12-22. No retraction or correction notice was reported for any record checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [37] Herrera, Sochnikov 2020 | carrier density; comparison; key premise on past results | pp. 2, 3, 12, 13 | matches | high |
| [39] Pfeiffer, Schooley 1970 | past contradictory results | pp. 2, 12, 13 | matches | high |
| [65] Müller et al. 1970 | domain alignment; monodomain small samples | pp. 10, 12, 13 | matches | high |
| [66] Chang 1972 | domain alignment under stress | p. 10 | matches | high |
| [4] Edge et al. 2015 | theoretical basis | pp. 2, 11 | matches (title search) | high |
| [11] Dunnett et al. 2018 | theoretical basis | pp. 2, 11 | matches | high |
| [36] Herrera et al. 2019 | tensile-strain enhancement | p. 2 | matches | high |
| [41] Hameed et al. 2022 | compressive enhancement | p. 2 | matches | medium |
| [40] Rowley et al. | hydrostatic suppression | p. 2 | arXiv record matches apart from a missing year | medium |
| [82] Huang et al. 2016 | domain-pinning statistics | p. 13 | matches (lookup rate-limited; opened at publisher) | medium |
| [78] Gao et al. 2014 | free-surface domain mobility | pp. 12, 13 | matches | medium |
| [91] Uwe, Sakudo 1976 | ferroelectric stress | p. 14 | matches | medium |
| [72] Li et al. 2021 | micropillar domain switching | p. 10 | matches | medium |
| [16] Gastiasoro et al. 2020 | background, Debye/Fermi ratio | pp. 1, 2 | matches | medium |
| [77] Thiemann et al. 2018 | Ti control basis | p. 12 | matches | medium |
| [54] Lytle 1964 | c/a value | p. 10 | matches | medium |
| [17] Franklin et al. 2021 | tensile enhancement | p. 2 | matches | medium |
| [42] Pfeiffer, Schooley 1967 | compressive suppression | p. 2 | matches | medium |

Background, low priority (record not checked unless listed): all others. Other notes: [70] has no Crossref record; its DOI 10.2314/IWPMA_31 does resolve through doi.org to a TIB library catalogue entry, which was not opened. [25] repeats [2] exactly.

- Incomplete or placeholder citations: none seen.
- Relevant uncited work: Collignon et al., Phys. Rev. B 96, 224506 (2017) [C-017], penetration depth of Nb-doped SrTiO3, which a reader needs to judge the susceptibility of a 6 µm pillar.
