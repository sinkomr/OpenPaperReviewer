# Phase 1: checklist and reference triage

Techniques: acid carbonisation synthesis with rinsing, UV-Vis with Tauc analysis, photoluminescence mapping, HR-TEM. Ad hoc items were written for all four.

## A. Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties, and are instruments calibrated? | C-UNCERTAINTY | Figs 2, 4, 5 |
| P-3 | Are there blanks and controls (solvent, acid, unreacted precursor)? | C-CONTROLS | Figs 2, 3 |
| P-4 | Are alternatives to carbon-dot emission tested by measurement? | C-CONTROLS | Sec. 3 |
| P-5 | Is every processing step stated (baseline, fits, normalisation)? | C-PROCESSING | Figs 2-5 |
| P-6 | Does each headline claim rest on independent evidence matched to its strength? | C-EVIDENCE | abstract, conclusions |
| P-7 | Are samples, values and units consistent, and do figures show what the text says? | C-CONSISTENCY | whole paper |
| P-8 | How many independent syntheses and particles stand behind each result? | C-STATISTICS | all figures |
| P-9 | Were the dots purified from small molecules (dialysis or ultrafiltration) before assigning optical features to them? (benchmark: Essner et al., C-001) | ad hoc: synthesis | Sec. 2.3, 3 |
| P-10 | Is the Tauc exponent justified and the linear window stated, with tails handled? (benchmark: Makula et al., C-002; not opened, so unverified judgement) | ad hoc: UV-Vis | Fig. 2b |
| P-11 | Are PL intensities compared at matched absorbance or as quantum yield, with inner-filter effects considered? (benchmark: Wurth et al., C-003; record only, so unverified judgement) | ad hoc: PL | Fig. 3 |
| P-12 | Is a lattice spacing obtained from an FFT or diffraction and compared with the candidate phases? (benchmark: graphene geometry, C-004) | ad hoc: HR-TEM | Fig. 5 |

No core card was dropped.

## B. Reference triage

Record check by identifier lookup (scripts/verify_citations.py): all 21 references resolve to works with matching first author, title and year. Ref. [15] differs in volume, pages and month: cited as vol. 7, pp. 5172-5184, June 2022; record is Bioresource Technology Reports 19, 101193, September 2022. No correction or retraction notices were reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [15] Souza et al. | basis of synthesis; comparison for redshift | 2.3, 3.2 | mismatch (volume, pages, month) | high |
| [20] Zhu et al. | sole support for protonation quenching | 3.2 | matches | high |
| [3] Ozyurt et al. | definitions; size; lattice spacing; GQD by shape | 1, 3.3 | matches | high |
| [10] Shabbir et al. | functional groups and band assignment | 1, 3.1 | matches | high |
| [16], [17] | sp2 core band assignment | 3.1 | matches | medium |
| [9] Bai et al. | sensor precedent | 1, 3.2 | matches | medium |
| [21] Liu et al. | electrochemical properties of GQDs | 3.3 | matches | medium |
| [12] Liu et al. | rinsing releases dots | 2.3 | matches | medium |
| [18], [19] | Tauc extrapolation | 3.1 | matches | medium |

Background, low priority: [1], [2], [4], [5], [6], [7], [8], [11], [13], [14].

Incomplete or placeholder citations: none.

Relevant work not cited: Essner et al., Chem. Mater. 2018 (C-001), on fluorescent small-molecule by-products and the need for purification.
