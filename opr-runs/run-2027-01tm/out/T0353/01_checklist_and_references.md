# Checklist and reference triage

## Checklist

Techniques behind the headline: ZF-µSR, TF-µSR with MaxEnt, bulk magnetization and specific heat, DFT. Ad hoc items were written for the first four.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available or reproducible from the text? | C-AVAILABILITY | whole paper |
| P-2 | Do derived values carry propagated uncertainties? | C-UNCERTAINTY | Table S1, p.3, p.6 |
| P-3 | Are instrument calibrations described (field, α, ZF compensation)? | C-UNCERTAINTY | SM p.10 |
| P-4 | Is there a control or null for each effect (background, normal state)? | C-CONTROLS | Figs. 2–5 |
| P-5 | Are ordinary alternatives (background signal, mixed state, freezing) tested? | C-CONTROLS | Figs. 3–5 |
| P-6 | Are MaxEnt and fit steps described and fit results shown? | C-PROCESSING | Figs. 3–5, Eq. 3 |
| P-7 | Does each conclusion match a result, no more strongly? | C-EVIDENCE | abstract, Sec. III |
| P-8 | Is there a second, independent line of evidence? | C-EVIDENCE | type-I, HC |
| P-9 | Do values lie within thermodynamic limits and identities? | C-EVIDENCE | HC, ΔC |
| P-10 | Is one value used per quantity, and do numbers recompute? | C-CONSISTENCY | throughout |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–6 |
| P-12 | Are samples and their number stated? | C-STATISTICS | SM p.10 |
| P-13 | ZF: is an upper limit on a spontaneous field stated? Benchmark C-005 (does so). | ad hoc | Fig. 2 |
| P-14 | TF type-I: does the normal-domain field at fixed T stay independent of applied field? Benchmark C-006, C-007. | ad hoc | Figs. 4, 5 |
| P-15 | TF type-I: are normal/Meissner volume fractions fitted against field? Benchmark C-006, C-007. | ad hoc | Figs. 4–6 |
| P-16 | Bulk: does HC from magnetization agree with the condensation energy from C(T)? Benchmark C-001 (compares them). | ad hoc | Fig. 1 |
| P-17 | Topology: is an invariant or surface-state calculation given? Benchmark C-002 (computes Z2). | ad hoc | Sec. II.c |

No core card was dropped. There are no user concerns.

## Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 21 Bezotosnyi 2019 | debate on type; prior SnAs bulk data | intro, SM | matches | none found | high |
| 22 Sharma 2021 | type-II side of the debate; topology | intro | matches | none found | high |
| 29 Wang 2014 | type-I; single Sn valence | intro, SM | matches | none found | high |
| 30 Sharma and Awana 2022 | debate | intro | matches | none found | medium |
| 41 Kataria 2023 | basis of "mixed valence gives unconventional state" | intro, III | matches | none found | high |
| 35 Karl 2019 | µSR intermediate-state method | intro | matches | none found | high |
| 26 Leng 2019 | µSR on type-I PdTe2 | intro | matches | none found | medium |
| 47 Tütüncü 2015 | comparison for calculations | II.c | matches | none found | medium |
| 51 Sajilesh | comparison for TRS-breaking | II.d | year given as 1979; record is 2024/2025 | none found | low |

Background, record checked by DOI: 1–14, 16–20, 23–25, 27, 28, 31–34, 36–40, 42–45, 48–50, 52–57, 59–66, 68, 70–74. Ref. 15 carries a published correction (doi:10.1038/ncomms2844); no claim leans on it. Refs. 55, 65, 66, 73 were flagged for year only by the script, on reference strings the extraction truncated; not a finding. Refs. 46, 58, 67, 69 have no DOI or arXiv id: not checked.

Incomplete citations: none found beyond ref. 51's year. Uncited work: none named.
