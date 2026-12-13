# Verification log

Done in a fresh context: no. This run had no tool for spawning sub-agents, so the whole method, Phase 7 included, was run in a single agent, as SKILL.md allows. The checks below were done by re-reading the paper and the downloaded sources, and by script where noted, not from memory of the earlier reasoning. The run was not resumed; it started from an empty output folder.
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | [32] Schwarze et al., Nat. Mater. 14, 478 (2015) | abstract | could not open (full text paywalled; no arXiv version found by title search) | — | kept as unverified; used only as a secondary benchmark for ad hoc items AH-1, AH-2, which now also cite C-003; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Each was opened in this run (arXiv full text or open-access publisher page), its record matched by `verify_citations.py`, and its supporting quotation compared by script with the downloaded text (C-001, C-003, C-004, C-006, C-007 match exactly after removing punctuation; C-002 and C-005 differ only by two-column interleaving and superscripts in the extracted text and were compared by eye with the page).

The 54 references of the paper were checked with `scripts/verify_citations.py` (DOIs found through Crossref bibliographic queries, 11 filled in by hand and then confirmed by the script): 54 matches, no corrections or retractions.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | [001]–[111] angle 54.7° | 54.74° | arccos(1/√3) | yes |
| E-12 | H_s1^d shift < 1 mT at 20° | 0.90 mT | 14/cos 20° − 14 = 14.90 − 14 | yes |
| E-12 | H_s2^u shift ≈ 3 mT at 15° | 2.93 mT | 83/cos 15° − 83 = 85.93 − 83 | yes |
| E-13 | "several hundred cycles" per field value | 720 | 120 Hz × 2 s × 3 points | yes |
| E-13, synthesis §4 | cycling amplitudes in [14], [29] 20–40 times the AC amplitude | 20×, 40× | (80−60)/2 = 10 mT; (80−40)/2 = 20 mT; 10/0.5, 20/0.5 | yes (corrected, see §6) |
| D-10 | longitudinal share of out-of-plane excitation at 20° | 0.34 | sin 20° | yes |
| C-08 | H_t2^d ≈ 77 mT (0°), 111 mT (40°) read from Fig. 1 | as read | pixel positions at 250 dpi, 2.23 px/mT, zero at x = 435 | agrees with paper's 76, 109 mT within ±2 mT |
| C-10 | H_c1 44 → 36 mT | as read | same method | yes |
| D-04 | −Q depth 25% → 14% at 0° | as read | Fig. 5(a) minima 0.75 and 0.86 | yes |
| D-09 | CCW dip 4%, 3.5%, 1% | as read | Fig. 5 minima ≈ 0.958, 0.965, 0.99 | yes |
| D-07 | dip ≈ 3 × scatter at 20° | ≈ 3 | dip 0.01 vs scatter ±0.003 on flat parts | yes, approximate |

## 3. Quotations

All 58 claim texts were compared by script with the pdftotext output after normalizing punctuation and field labels: 46 matched exactly; the other 12 (B-03, B-05, B-06, B-08, C-03, D-06 and parts of others) differ only where pdftotext splits subscript and superscript labels across lines ("bed low", "und der", "vanishd ing"); these were compared by eye with the rendered PDF pages and are verbatim. Locations were checked against the PDF. Ellipses mark the only omissions.

## 4. Consistency

Verdict, severity and confidence for every claim were generated into `claims.json` and Appendix A of the synthesis directly from the Phase 3 blocks by script, and checked again by eye for the eight non-Supported claims. No differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-08 (Major) | The conclusion is restricted to formation "under field sweeps at low temperature" (Sec. V), and in magnetometry the AC excitation supplies thousands of small cycles through the tilted-conical range at 25°–40° without producing the LTS; the paper also states openly that a kinetic scenario cannot be excluded. | yes, in the E-08 block: the AC cycles are 0.5 mT, 20–40 times smaller than the cycling amplitudes known to nucleate the LTS ([14], [29]), and their effect is itself untested (E-13); the microwave test used 100 cycles against saturation near 4000 in [29]. The paper's own statement that the two scenarios cannot be distinguished is what makes the general "not sufficient" claim narrower than written. | none; verdict kept |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-13 and the synthesis gave the cycling in [14], [29] as "20 mT" and "40 mT" amplitude, "40–80 times" the AC amplitude; those are cycling ranges | Restated as ranges 60–80 mT and 40–80 mT, amplitudes 10 and 20 mT, 20–40 times the 0.5 mT AC amplitude | 03_scrutiny/group_E.md, 06_synthesis.md, 04_references/ref_29.md | E-13 | no |
| 2 | C-002 quotation omitted the superscripts "u" on H_t1, H_t2 | Superscripts restored | 04_references/ref_16.md, citations.json | B-03 | no |
| 3 | Synthesis §2 referred to a non-existent citation id "C-009" | Replaced by C-002 | 06_synthesis.md | C-09 | no |
| 4 | Phase 5 Topic 3 gave a typical remanent-field value from recollection | Removed; the argument does not need it | 05_methods.md | none | no |
| 5 | Ad hoc item AH-2 named only an unverified benchmark | Added C-003, which was read in full and states the excitation-geometry selectivity | 01_checklist_and_references.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was found in error; C-008 remains unverified and is labelled as such where it appears.

No tier, verdict or severity was changed to satisfy the validator.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 ([32] Schwarze et al.), named as one of two benchmarks for ad hoc checklist items AH-1 and AH-2; the other benchmark (C-003) is confirmed, and no claim verdict rests on C-008.
