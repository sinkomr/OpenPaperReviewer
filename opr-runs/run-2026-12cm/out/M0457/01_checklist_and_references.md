# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: MHz sequential XPCS with AGIPD (ad hoc items written); rolling three-pulse XPCS (ad hoc); analytical and Monte Carlo noise modelling (ad hoc). No core card dropped; C-CONTROLS 2 (blinding) applies only weakly to an instrument study.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data available and identified? | C-AVAILABILITY 1 | p. 21 |
| P-2 | Is the analysis reproducible from the description or code? | C-AVAILABILITY 2 | Sec. 3.1, 3.2 |
| P-3 | Do samples, numbers and wording agree between sections? | C-CONSISTENCY 1 | whole paper |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | Table 1, Eqs. 21, 26 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 4, 5, 7 |
| P-6 | Are separate measurements separate data? | C-CONSISTENCY 4 | Table 1, Fig. 6 |
| P-7 | Is there a null or control correlation? | C-CONTROLS 1 | off-correlation |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | Secs. 3.1–3.2 |
| P-9 | Is evidence proportionate and independent for each headline? | C-EVIDENCE 1–2 | headline claims |
| P-10 | Are conclusions stated no more strongly than results? | C-EVIDENCE 3 | abstract, Sec. 4 |
| P-11 | Does any value lie beyond established limits? | C-EVIDENCE 4 | SNR ratios > 1; D0 |
| P-12 | Is every processing step and parameter given? | C-PROCESSING 1 | App. B, C |
| P-13 | Do results survive other processing choices? | C-PROCESSING 3 | threshold, off-train choice |
| P-14 | Are independent units and numbers stated? | C-STATISTICS 1 | Table 1, Fig. 5 |
| P-15 | Are effect sizes given with uncertainties? | C-STATISTICS 2; C-UNCERTAINTY 1–2 | D0, SNR, thresholds |
| P-16 | Are selections and exclusions disclosed? | C-STATISTICS 3 | pulse 30, cells, threshold |
| P-17 | Is the scatter consistent with the noise model? | C-STATISTICS 4 | Table 1, Fig. 2a |
| P-18 | Are detector and intensity calibrations described? | C-UNCERTAINTY 3 | App. B |
| P-19 | Are beam-induced effects checked against fluence and pulse number? | ad hoc: Lehmkühler et al. 2020 (C-006); Reiser et al. 2022 (C-008) | Fig. 5 |
| P-20 | Is the memory-cell baseline correction validated, and its noise cost measured? | ad hoc: Leonau et al. 2026 (C-007) | Eq. 23, App. B |
| P-21 | Is the noise law tested over the count-rate range where it is applied? | ad hoc: Falus et al. 2006 (C-009; full text not reached, unverified judgement) | Eq. 21, Table 1 |
| P-22 | Is the treatment of intensity fluctuations compared with alternative frame weightings? | ad hoc: Cao et al. 2020 (C-001) | Sec. 2.4 |

## Part B: Reference triage

The paper cites by author and year; numbers below are positions in its alphabetical list. Record check: all 30 records were looked up with `verify_citations.py` and match. Notices: Decking et al. 2020 (ref 10) has a published correction (doi:10.1038/s41566-020-0680-3); it is background only.

| Ref | Source | Role | Where cited | Priority |
|---|---|---|---|---|
| 3 | Cao 2020 | sole support: fluctuations reduce SNR | Sec. 2.4 | high |
| 11 | Falus 2006 | theoretical basis (Eq. 5, 13) | Sec. 2.2, 2.4 | high |
| 15 | Jakeman 1971 | theoretical basis (Eq. 5, 13) | Sec. 2.2, 2.4 | medium |
| 13 | Girelli 2025 | comparison: conventional intensities | Sec. 3.1 | high |
| 9 | Dargasz 2026 | comparison: conventional intensities | Sec. 3.1 | high |
| 21 | Leonau 2026 | basis of the correction method | Sec. 2.5, App. B | medium |
| 28 | Reiser 2022 | dose-rate dependence | Sec. 3.2 | medium |
| 17 | Lehmkühler 2020 | heating raises D | Sec. 3.2 | medium |
| 6 | Dallari 2021a | heating raises D | Sec. 3.2 | medium |
| 14 | Hoshino 2026 | related strategy | Sec. 4 | medium |
| 5 | Chèvremont 2026 | related strategy | Sec. 4 | medium |
| 12 | Geloni 2010 | gamma distribution of pulse energy | Sec. 2.4 | medium |
| 27 | Rauer 2026 | XFELO stability | Sec. 4 | low |

Background, low priority, records match: refs 1, 2, 4, 7, 8, 10, 16, 18, 19, 20, 22–26, 29, 30.

Incomplete citations: none found (ref 13 lacks volume and article number).

Uncited work a reader would expect: none named.
