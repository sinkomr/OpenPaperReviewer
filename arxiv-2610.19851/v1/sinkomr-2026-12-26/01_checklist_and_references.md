# Checklist and reference triage

## Part A: Checklist

Techniques: soft point-contact Andreev-reflection spectroscopy (PCAR); BTK fitting; critical-current modelling; magnetometry (supporting only). Ad hoc items cover the first three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and processing parameters available? | C-AVAILABILITY | all |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY | fits |
| P-3 | Do Δ0, ratio and Tc carry propagated uncertainties? | C-UNCERTAINTY | Fig. 5 |
| P-4 | Are voltage, current and temperature calibrations stated? | C-UNCERTAINTY | Sec. II |
| P-5 | Are there control measurements and are they shown? | C-CONTROLS | Au-tip contacts |
| P-6 | Is each ordinary alternative (dips, heating, other symmetries) tested? | C-CONTROLS | p.4–9 |
| P-7 | Is the selection of contacts free of the expected answer? | C-CONTROLS | p.5, p.7 |
| P-8 | Is every step from I–V to Δ described (differentiation, normalization, fit window)? | C-PROCESSING | Figs. 3–7 |
| P-9 | Do results survive changes of fit window and model? | C-PROCESSING | Figs. 3, 5, 7 |
| P-10 | Does evidence match each conclusion's strength? | C-EVIDENCE | conclusions |
| P-11 | Are samples and values the same everywhere? | C-CONSISTENCY | whole paper |
| P-12 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2–8 |
| P-13 | Do derived numbers recompute? | C-CONSISTENCY | ratios, voltages |
| P-14 | How many independent crystals and contacts carry each number? | C-STATISTICS | Δ0 |
| P-15 | Is the scatter consistent with the error bars? | C-STATISTICS | Fig. 5 |
| P-16 | Is the contact shown to be spectroscopic (size against mean free path, RN, spreading resistance)? | ad hoc; Daghero and Gonnelli, Supercond. Sci. Technol. 23, 043001 (2010) | p.4 |
| P-17 | Are Γ, Z, Δ correlations and fit uniqueness examined? | ad hoc; unverified judgement | Figs. 3–5 |
| P-18 | Is a symmetry claim tested for all injection directions that the unknown orientation allows? | ad hoc; Kashiwaya and Tanaka, Rep. Prog. Phys. 63, 1641 (2000) (published text not opened: unverified judgement) | Fig. 8 |
| P-19 | Are dips treated with a model for the series resistance, and is the fit window below its onset? | ad hoc; Sheet et al., Phys. Rev. B 69, 134507 (2004) (not opened: unverified judgement) | p.5–8 |

Dropped from the core cards: randomization and blinding (not used in this kind of measurement).

The benchmark for P-16 was not opened either; all four ad hoc items are recorded as judgement.

## Part B: Reference triage

The record lookup (scripts/verify_citations.py) matched 41 of 43 references with a DOI. Ref. [41]: year cited 1991, the DOI record gives 1992 (translation journal). Ref. [45]: flagged for first author only because of the umlaut encoding. No notices reported.

| Ref. | Role | Where | Record | Priority |
|---|---|---|---|---|
| [13] Cho et al. 2022 | source of the nodal symmetry and of the open question | p.2, p.8 | matches | high |
| [21] Daghero et al. 2023 | basis of the critical-current fit | p.5, p.8 | matches | high |
| [1] Takayama et al. 2012 | comparison values | p.1–2 | matches | high |
| [5] Khasanov et al. 2014 | comparison values | p.1 | matches | high |
| [11] Hu et al. 2016 | gap increase claim | p.1–2 | matches | medium |
| [9] Subedi et al. 2013 | theory 2Δ/kBTc = 4.06 | p.1 | matches | medium |
| [8] Chen et al. 2012 | CDW, SOC statements | p.1 | matches | medium |
| [34] Horie et al. 2022 | mean free path | p.4 | matches | medium |
| [6] Shiroka et al. 2015 | NMR statement | p.1 | matches | medium |
| [12] Zhigadlo 2016 | crystal growth | p.2 | matches | medium |
| [39] Sheet et al. 2004 | dip mechanism | p.5 | matches | medium |

Background, low priority: [2]–[4], [7], [10], [14]–[20], [22]–[33], [35]–[38], [40]–[46]. [29], [32], [46] have no DOI in the PDF and were not checked.

**Incomplete citations:** the "Cite this article as" line on p.1 lacks its number before "101103"; the text reads "APL Materials 14, 101103 (2026)" in two pieces. No placeholder references found.

**Citation form noted:** Fig. 8 caption cites Ref. [11] where the text and symmetry belong to Ref. [13].
