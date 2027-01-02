# Phase 1: Checklist and reference triage

## A. Checklist

Techniques: PLD growth, AFM (morphology and nucleation counting), XRD/XRR, Raman, van der Pauw/Hall, magnetotransport with HLN fitting. Ad hoc items were written for AFM nucleation analysis, Raman, HLN and Hall/defect chemistry.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Is the data or code for the main results available? | C-AVAILABILITY | all |
| P-2 | Do values and samples agree between text, tables, figures and SI? | C-CONSISTENCY | all |
| P-3 | Do derived numbers follow from their inputs? | C-CONSISTENCY | Tables 1, 2; Figs. 5, 6 |
| P-4 | Is each headline effect compared with a control where it should be absent? | C-CONTROLS | Raman, roughness, WAL |
| P-5 | Are ordinary alternatives excluded by measurement? | C-CONTROLS | interpretations |
| P-6 | Do conclusions stay within the results; independent lines of evidence? | C-EVIDENCE | abstract, conclusion |
| P-7 | Are processing and fit ranges described and robust? | C-PROCESSING | AFM thresholds, XRR, HLN |
| P-8 | Number of independent samples stated? | C-STATISTICS | all trends |
| P-9 | Uncertainties stated and propagated? | C-UNCERTAINTY | all quantities |
| P-10 | Is island counting done at comparable coverage below coalescence, and is the benchmark for the same material class? | ad hoc; benchmark: Mortelmans et al. review (arXiv:2010.04657), C-003 | Table 1, Fig. 5a |
| P-11 | Is tip convolution considered for 5-10 nm islands? | ad hoc; unverified judgement | Fig. 4 |
| P-12 | Is the bare-substrate Raman spectrum shown? | ad hoc; benchmark: Gasparov et al. (arXiv:1310.7966), C-010 | Fig. 1 |
| P-13 | Is the HLN form, sign and fit window stated, and is α stable against the window? | ad hoc; benchmark: Chiu and Lin (arXiv:1301.2023), C-004 | Fig. 6 |
| P-14 | Is the carrier-type and defect assignment consistent with Bi2Te3 defect chemistry? | ad hoc; benchmark: Scanlon et al. (arXiv:1204.4063), C-001 | Sec. 3.3 |

No core card was dropped. The randomisation and blinding question of C-CONTROLS is not applicable to this kind of study.

## B. Reference triage

Record check by DOI lookup (verify_citations.py). All references below match their records; none carries a notice reported by the lookup. Volume-level fields were not compared by hand.

| Ref | Role | Cited for | Priority |
|---|---|---|---|
| [29] Mortelmans 2020 | method and benchmark values | Eq. 1-2, Fig. 5a | high |
| [15] Mortelmans 2021 | basis of 30 % normalisation | Eq. 1 | high |
| [31] Ngabonziza 2022 | comparison | mobility | medium |
| [10] Concepción 2018 | Raman assignment of Te-poor phases | Sec. 3.1.1 | high |
| [36] Chiu and Lin 2013 | HLN interpretation | α | medium |
| [37] Steinberg 2011; [38] Chen 2010 | α = -1 means two channels | Sec. 3.3 | medium |
| [39] Taskin 2012 | bulk plus surface reading | Sec. 3.3 | medium |
| [30] Analytis 2010 | bulk coherent contribution | Sec. 3.3 | medium |
| [40] Barthel 2008; [42] Efros and Pollak | dephasing mechanism | Sec. 3.3 | medium |
| [26] Shahil 2010; [25] Rodrigues 2023 | Raman thickness effects | Sec. 3.1.1 | medium |
| [13] Tang 2022 | typical PLD transport values | Sec. 3.3 | medium |
| [17] Netsou 2020 | native defects | introduction | medium |
| [22]-[24], [27], [28], [32]-[35], [41] | method and background | various | low |
| [1]-[9], [11], [12], [14], [16], [18]-[21] | background, low priority; [8], [9], [11], [12], [14], [16], [18], [19], [21] not checked | | low |

Incomplete citations: none in the text. [34] Abramowitz and Stegun and [42] carry no DOI (not checked).

Relevant work not cited: Scanlon et al., Adv. Mater. 24, 2154 (2012), on antisite control of carrier type in Bi2Te3, which bears directly on the Te-vacancy assignment (C-001).
