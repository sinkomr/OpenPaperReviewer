# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: single-crystal time-of-flight INS; linear spin-wave fit of peak centres; stochastic Landau-Lifshitz simulation; dimer structure-factor comparison. Ad hoc items were written for all four.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data, and the analysis or code, available? | C-AVAILABILITY | Data availability |
| P-2 | Do headline quantities carry uncertainties that include model assumptions? | C-UNCERTAINTY | J0, J', Δ', A/A0 |
| P-3 | Is the spectrometer resolution and any normalization stated? | C-UNCERTAINTY | Sec. II.B |
| P-4 | Are controls or background measurements shown (empty can, spurious lines)? | C-CONTROLS | Figs. 1–3 |
| P-5 | Is every ordinary alternative to a headline interpretation tested? | C-CONTROLS, C-EVIDENCE | Secs. III.B, IV |
| P-6 | Are processing steps (integration ranges, Gaussian fits) described and robust? | C-PROCESSING | Figs. 1–4 |
| P-7 | Do conclusions match results and scope? | C-EVIDENCE | Abstract, Sec. V |
| P-8 | Does any value or formula break a known limit (for example the defect-free limit)? | C-EVIDENCE | Sec. IV.C |
| P-9 | Are samples, values and panel labels consistent throughout? Can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-10 | Is the independent sample unit stated, and is the composition that of the measured crystals? | C-STATISTICS | Sec. II |
| P-11 | INS: are peak widths compared with resolution before broadening is assigned to disorder? (benchmark: C-005) | ad hoc | Sec. III.A |
| P-12 | Dimer analysis: are several bond vectors tested against the measured S(Q), and isolated levels sought? (benchmark: C-003) | ad hoc | Sec. III.B, App. B |
| P-13 | LSWT: are fitted couplings compared with independent determinations and stated with the virtual-crystal limitation? (benchmark: C-001) | ad hoc | Sec. IV.B |
| P-14 | LLD: is the simulation validated against TN and dispersions quantitatively? (benchmark: C-001, unverified judgement beyond that example) | ad hoc | Sec. IV.C, App. A |

No core card was dropped.

## Part B: Reference triage

Record check: all 48 references with a DOI (all but [49]) were looked up with verify_citations.py: 48 match. Title strings with markup were not machine-compared. No retraction or correction notice was reported by the lookup.

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| [25] Islam 2023 | J' comparison; precedent for linear-bond dimers | III.B, IV.B, V | high |
| [26] Lai 2021 | Msat; J' from magnetization | I, III.A, IV | high |
| [27] Liu 2021 | composition and TN of the AFM sample; FM interlayer tendency | II.A, V, Fig. A1 | high |
| [40] Li 2021 | MBT data and couplings | Fig. 1, III.A, IV.B | high |
| [42] Li 2020 (arXiv record lists J.-Q. Yan first) | MBT couplings | III.A, IV.B | medium |
| [44] Vaknin 2020 | dimer levels; linear-bond precedent | III.B, V | medium |
| [45] Li 2025 | J0 comparison | IV.B, App. C | medium |
| [49] | data deposit | Data availability | high (placeholder) |

| [29] Murakami 2019 | interlayer FM tendency | V | medium |

Background, low priority, records match: [1]–[24], [28], [30]–[39], [41], [43], [46]–[48].

Incomplete citations: [49] reads "Spin dynamics in dilute MnSb2Te4, [Link Here]".
Relevant work not cited: none named.
