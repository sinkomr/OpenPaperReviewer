# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: MBE growth and flux calibration; XRD; AFM; STEM/EDS; RBS channelling; magnetometry; magnetotransport; Shubnikov-de Haas (SdH) FFT analysis; k.p modelling. Ad hoc items written for flux calibration, magnetometry, SdH analysis and the exchange-splitting estimate.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available or re-describable? | C-AVAILABILITY | whole paper |
| P-2 | Are composition, n, mobility, frequencies, moments given with uncertainties and calibration? | C-UNCERTAINTY | Table 1, Figs. 3, 4 |
| P-3 | Is there an undoped or blank control for each effect, and are ordinary alternatives tested? | C-CONTROLS | Figs. 3, 4 |
| P-4 | Are the FFT and background-subtraction steps stated, raw data shown, and features robust to them? | C-PROCESSING | Fig. 4e, Fig. 3 |
| P-5 | Are abstract and conclusion statements no stronger than results, with independent support? | C-EVIDENCE | abstract, Sec. 4 |
| P-6 | Do sample lists, values and figures agree; can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-7 | How many films per composition; do replicates agree? | C-STATISTICS | Fig. 4 |
| P-8 | Is Mn content measured in the film, not only inferred from flux (assumes unit sticking)? Benchmark: the paper's own EDS profile; no external benchmark verified, so unverified judgement. | ad hoc | Table 1 |
| P-9 | Is the Mn signal separated from substrate and buffer by a blank, and is a ferromagnetic secondary phase excluded by temperature dependence? Benchmark: Munekata et al. 1989 (MnAs clusters give ferromagnetism). | ad hoc | Fig. 3 |
| P-10 | Is the frequency splitting larger than the FFT resolution set by the 1/B window, and do undoped samples show the same? Benchmark: Zhao et al. 2015 (two frequencies in undoped Cd3As2). | ad hoc | Fig. 4e |
| P-11 | Does the exchange splitting scale with Mn concentration times aligned moment? Benchmark: Dietl and Ohno 2014 (virtual-crystal, molecular-field exchange term proportional to Mn magnetization). | ad hoc | SI Note 3 |

No core card was dropped.

## Part B: Reference triage

Bibliographic records were checked with verify_citations.py for the references with a looked-up identifier (listed in citations.json or in the deep-dive files); the others are "not checked". [21] is used only in this table; its entry is an arXiv lookup.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [7] Ness 2025 | theoretical basis; source of 72 meV | Results, SI 3 | matches (arXiv 2505.06662; DOI 10.1103/ww7d-qsg9) | none seen | high |
| [18] Xiao 2022 | prior negative MBE result | Intro, Results, SI | matches (arXiv 2112.12117) | none seen | medium |
| [19] Wang 2020 | prior low-mobility films | Intro | matches (10.1088/1674-4926/41/7/072903) | none seen | medium |
| [12] Munekata 1989 | sole support for "Mn p-type in GaAs" | Intro | matches | none seen | medium |
| [28] Leahy 2024 | quasi-quantum Hall attribution | Results | matches (arXiv 2412.05273) | none seen | medium |
| SI [2] Sadowski 2001 | support for growth temperatures | SI 1 | matches (arXiv cond-mat/0103134) | none seen | medium |
| [21] Nelson 2023 | As-rich single-phase window | Results | arXiv 2206.10023 found (preprint dated 2022); not opened | none seen | medium |
| [22], [25] Rice | growth method, morphology, dislocations | Results, Methods | not checked | - | low |
| [26], [31] Kulatov | theory of Mn pairs and Weyl splitting | Results | not checked | - | low |
| [32]-[35] | alternative origins of transport signatures | Discussion | not checked | - | low |

Background, low priority, record not checked: [1]-[6], [8]-[11], [13]-[17], [20], [23], [24], [27], [29], [30], [36]-[44], SI [1].

Placeholders: none in this paper. Relevant uncited work: Zhao et al., Phys. Rev. X 5, 031037 (2015), which reports two SdH frequencies in undoped Cd3As2 and is directly relevant to reading a second frequency as Mn-induced.
