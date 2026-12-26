# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all applied): C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS. Dropped items: C-CONSISTENCY 4 found no repeated panels to question beyond the declared reuse of Rb data; C-CONTROLS 2 (randomization, blinding) does not apply to this kind of measurement. No user concerns (standard review).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and analysis for the new results available? | C-AVAILABILITY | whole paper |
| P-2 | Do fitted values and derived field equivalents carry uncertainties, and are they carried into T* and the area ratios? | C-UNCERTAINTY | Figs. 1, 3, S1 |
| P-3 | Are the samples' own TCDW and Tc given? | C-UNCERTAINTY | p. 2, p. 11 |
| P-4 | Is there a comparison in which the effect should be absent, and is every ordinary alternative tested by measurement? | C-CONTROLS | ALC area and shift |
| P-5 | Is every processing step (normalization, background, excluded runs) described, and do the features survive other choices? | C-PROCESSING | Eq. 2, S1, S2, refs. [4], [63] |
| P-6 | Is the evidence for a new electronic charge modulation in proportion to the claim, with an independent line of evidence? | C-EVIDENCE | abstract, conclusion |
| P-7 | Do abstract and conclusion match the body? | C-EVIDENCE | abstract, p. 7 |
| P-8 | Are numbers the same in text, figures and SM, and can derived numbers be recomputed? | C-CONSISTENCY | TCDW, field shift, ZF rates, area factors |
| P-9 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1, 3, 4, 6 |
| P-10 | Is the point-to-point scatter consistent with the error bars, and how many samples and runs are behind each result? | C-STATISTICS | Fig. 3, S1 |
| P-11 | Are the temperature onsets (T*, T1*, T2*) defined by a stated criterion? | ad hoc (ALC) | Figs. 1, 3 |
| P-12 | Is the fractional change of the resonance field consistent with the change of the 51V quadrupole frequency measured by NMR? | ad hoc (ALC); benchmark: Song et al., Sci. China Phys. 65, 247462 (2022), arXiv:2104.09173 | Fig. 3c |
| P-13 | Does the parameter set of the resonance fit (area, width, background) stay stable, and does the authors' earlier analysis of the same technique treat width the same way? | ad hoc (ALC); benchmark: Bonfà et al., PRResearch 7, L032046 (2025), arXiv:2411.04848 | Fig. 3 |
| P-14 | Is an added static field combined with the nuclear width in the right way (quadrature or convolution), and does LF decoupling support staticity? | ad hoc (ZF); benchmark: unverified judgement (standard Kubo–Toyabe line-width addition) | p. 2 |
| P-15 | Are the λ and Δ changes robust to their fit correlation and larger than other steps in the same curve? | ad hoc (ZF); benchmark: Shan et al., PRResearch 4, 033145 (2022), arXiv:2203.05770 | Fig. 1 |
| P-16 | Does the parameter-free simulation agree within a stated metric, and is any added mechanism (second site) energetically and thermally plausible? | ad hoc (DFT+µ); benchmark: unverified judgement | Figs. 4, S5 |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on the references that carry a DOI or arXiv identifier.

| Ref. | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [53] Bonfà 2025 | basis of method and of the charge-redistribution argument; source of Rb data | throughout | matches | none | high |
| [20] Luo 2022 | NMR: no frequency shift at T*; literature support | p. 6; SM S6 | matches | none | high |
| [71] Song 2022 | NMR accuracy bound; 35 K anomaly | p. 6, Fig. 6 | matches | none | high |
| [74] Wang 2025 | NMR accuracy bound on V local field | p. 6 | matches | none | high |
| [24] Wang 2023 | SM NMR/EFG comparison | SM S4, S6 | matches | none | medium |
| [54] Shan 2022 | source of Cs ZF data | p. 2 | matches | none | high |
| [55] ISIS data set | source of Cs ZF data; "dynamic" statement in [56] | p. 2 | not found in the DOI registry queried | none | medium |
| [12] Mielke 2022, [35] Kenney 2021 | prior K ZF results | p. 2 | matches | none | medium |
| [64] Zhang 2024, [65] Jiang 2023 | K anomaly at about 60 K in Fig. 6 | Fig. 6 | matches | none | medium |
| [72] Feng 2026 | Cs anomaly near 45 K | Fig. 6 | matches | none | medium |
| [47] Liu 2024 | Cs anomaly near 20 K | Fig. 6 | matches | none | medium |
| [37] Graham 2024 | muon sites | p. 4; SM S3 | matches | none | medium |
| [52] Kreitzman 1986, [51] Cox 1992 | ALC theory (area) | p. 1, p. 7; SM | matches | none | medium (no open copy found) |
| [61] Celio, [62] UNDI | simulation method | p. 5 | matches | none | low |
| [21] Frassineti 2023 | Rb CDW, NMR | p. 6 | matches | none | low |

Background, low priority (all others, [1]–[11], [14]–[19], [22], [23], [25]–[34], [36], [38]–[46], [48], [49], [59], [66]–[70]): records match. Exceptions: [13] does not match (the entry has no authors and duplicates [36], Khasanov et al., PRResearch 4, 023244); [40] carries a correction notice on its record (doi:10.1103/physrevb.110.195109), and nothing the review relies on leans on it. References [50], [57], [58], [60], [63], [73], [75] are a book or notes and were not checked. The Supplementary reference list was not checked separately; its entries largely repeat the main list.

**Placeholder or incomplete citations:** [13] (no authors). Main text cites "Fig. S3 of SM" for Rb area data that are in Fig. S1.

**Uncited relevant work:** none named.
