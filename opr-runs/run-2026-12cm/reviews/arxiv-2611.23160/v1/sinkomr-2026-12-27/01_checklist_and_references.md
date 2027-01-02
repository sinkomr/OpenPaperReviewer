# Phase 1: Checklist and reference triage

## Checklist

Core cards (all apply).

- P-1 (C-AVAILABILITY): are the data behind Figs. 13–15 and Table 3 available? (p.38)
- P-2 (C-AVAILABILITY): is the analysis (K areas, imin, Tafel fits) described well enough to repeat? (p.9–10)
- P-3 (C-UNCERTAINTY): does each quantity carry a consistent uncertainty? (Tables 2, 3; Fig. 15)
- P-4 (C-UNCERTAINTY): are calibrations described (magnetometer, reference electrode)? (p.6–7)
- P-5 (C-CONTROLS): is there a CG reference for each electrochemical test? (Sec. 3.2)
- P-6 (C-CONTROLS): are alternatives to TiC, martensite and grain-boundary explanations tested? (Sec. 4.2)
- P-7 (C-CONTROLS): blinding or randomized specimen selection (p.10)
- P-8 (C-PROCESSING): are curve normalization and area integration described? (Figs. 13–15)
- P-9 (C-EVIDENCE): do conclusions match results? (abstract, p.37–38)
- P-10 (C-EVIDENCE): independent lines of evidence for the headline mechanisms (Sec. 4.2)
- P-11 (C-CONSISTENCY): same values in text, tables, figures (throughout)
- P-12 (C-CONSISTENCY): can derived numbers be recomputed (Vcorr, ΔEp, percentages, R²)?
- P-13 (C-CONSISTENCY): do figures show what the text says (Figs. 6, 13, 14, 15, 17)?
- P-14 (C-STATISTICS): number of independent specimens per point (Figs. 13–15, Table 3)
- P-15 (C-STATISTICS): are differences compared with their uncertainty?

No card was dropped; no user concerns.

Techniques that matter to the headline: DLEPR, potentiodynamic polarization, potentiostatic i(t), precipitate identification. Ad hoc items:

- P-16 (ad hoc, DLEPR): are the curves for compared states recorded with the same vertex potential and protocol? Benchmark: the paper's stated protocol, −0.55 to 1.2 V (p.10); same-protocol practice in the authors' ECAP study [C-001].
- P-17 (ad hoc, DLEPR): is the sensitization index cross-checked by post-test metallography showing grain-boundary attack? Benchmark: verification tests of the kind in [C-001] (GOST 6232-2003 boiling test).
- P-18 (ad hoc, pitting): is pitting resistance measured by a pitting or repassivation potential, or pit counts, not only a normalized current decay? Unverified judgement.
- P-19 (ad hoc, precipitates): are new precipitates identified by TEM/diffraction against the as-processed state? Unverified judgement.

## Reference triage

Records of 52 of the 55 references carry a DOI and were looked up (`verify_citations.py`): 50 match; [36] year differs (2023 cited, record 2022 online) and [39] first author differs ("Hung" cited, record "Hug"). [23] has an erratum on record (doi:10.1016/j.jallcom.2025.181313); it is background only. [37]'s journal is printed as "J. Mater. Sci. Technol." while the record is Journal of Materials Research and Technology. [1], [3], [52] have no DOI and were not checked.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [36] Kopylov et al., ECAP 321 | sole support for the ECAP comparison and the martensite argument; number source | p.29–30, 32, 34, 36–37 | year mismatch | none found | high |
| [16] Rybalchenko et al., RS | supports TiC precipitation and strengthening | p.15, 19 | matches | none | high |
| [55] Min and Nam | TiC vs Cr23C6 interface energy (theory) | p.36 | matches | none | high |
| [52] Segal et al. (book) | theoretical basis of grain-boundary argument | p.35–37 | not checked (no DOI) | not checked | high |
| [49] Aydogdu and Aydinol | basis of DLEPR method | p.9 | matches | none | medium |
| GOST 9.914-91 (not in the list) | DLEPR criterion K = 0.11 | p.10 | not checked | not checked | medium |
| [18] Panov et al. | reversion range 520–920 °C | p.4 | matches | none | medium |
| [26] Bai et al. | "martensite reduces corrosion resistance" | p.4, 36 | matches | none | medium |
| [37] Feng et al. | RS 304 and IGC; bears on novelty | p.4 | journal name differs | none | medium |
| [27] He et al. | martensite lowers corrosion resistance; gradient steel | p.4, 36 | matches | none | medium |

Background, low priority (records checked): [1]–[15], [17], [19]–[25], [28]–[35], [38]–[48], [50], [51], [53], [54]; only the mismatches noted above.

Incomplete or mismatched citations: [39] is in the list but never cited; the statement about grain-boundary Cr concentration cites [40] (a fatigue paper by title) where [39] appears to be meant. [26]'s title concerns δ-ferrite, not martensite. The K criterion rests on GOST 9.914-91, which is not in the reference list.

Uncited relevant work: none named.
