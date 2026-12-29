# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (11 sources).

- Records: the lookup matched all 11 (first author and year; the citations table gives no titles, so titles were compared by eye with the returned records).
- Quotations: those of C-001 to C-008, C-010 and C-011 were matched mechanically against the arXiv text. C-009 was not reopened: no Critical or Major finding or Contradicted verdict rests on it, and Phase 4 recorded its quotation and URL.
- Statements behind Major findings reread in the source: C-001 (5 %, "slightly larger", "primarily"), C-002 (additional modulation below 40 K, transition or crossover open), C-003 (Fig. 3a), C-004 (Fig. 3), C-005 (500 G decoupling).
- All preprint versions; the published versions were not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, D-05 | Cs field shift 13–17 % | 14, 17, 13 % from 78 K | (4.63−4.05)/4.05; (6.69−5.70)/5.70; (10.66−9.43)/9.43 | yes |
| I-1, D-05 | ≈50–70 kHz on ≈0.4 MHz | 52–68 kHz | 0.13×400; 0.17×400 | yes |
| I-1, D-05 | NMR change about 1 % (C-003) | 1.1 % | (0.368−0.364)/0.364 | yes |
| D-05 | Wang split "a few percent" | 2–4 % | 25/1150; 40/1150 | yes |
| D-02 | ≥10 mT, ≈110 kHz | 7–15 mT, 81–163 kHz for shifts of 0.6–1.2 mT | 135.5/11.2 = 12.1; ×0.6 and ×1.2; ×11.2 | no for the smallest shift, corrected |
| A-05 | 0.12 mT (K), 0.13 mT (Cs) | 0.124, 0.127 mT | √(0.220²−0.193²)/0.8516; √(0.21²−0.18²)/0.8516 | yes |
| D-10, I-4 | onset 13–28 K below TCDW | 13–28 K | 78−65; 78−50 | yes |
| C-05 | ω_d ≈ 0.014 µs⁻¹; shift ≈0.6 Å | 0.0143 µs⁻¹; 0.59 Å | (µ0/4π)ħγµγV/d³ at 3.54 Å; 3.54×(1−3^(−1/6)) | yes |
| Summary | dips "three times deeper" | areas about 3×; depths about 2–2.6× at the deepest dip | Fig. 3a,d; Fig. 4 readings in 00_extraction.md | no, corrected |

Figures rechecked: Fig. 1 (λ insets, Cs dashed line) and Fig. 3 of the paper.

## 3. Quotations

The claim texts were matched mechanically against the paper's text: 24 exact, 11 as words only (symbols and numbers), 4 not found (A-06, B-07, C-05, D-04). The four were found by reading the text: they are split by a figure, a column or a hyphenated line break. D-05, the Major claim among the words-only matches, was checked by hand and is verbatim. The other words-only matches were not compared character by character.

## 4. Consistency

No difference was found between blocks, synthesis table and `claims.json` before the change in section 6. `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | "Vicinity" is loose; λ is lowest near TCDW and rises below it; the paper gives T* ≈ 60 K for K itself | no | verdict lowered (Contradicted to Partially Supported); severity lowered (Major to Minor) | §II.B, p. 3 gives T* ≈ 60 K and ties the λ increase to it; the K statement in the abstract rests on the ALC areas (Fig. 3d), rated under D-10, so correcting this ZF wording leaves that rating and the other conclusions as they are |
| D-01 | LF recovery saturates at one field at all temperatures; the earlier dynamic result used a field on a resonance | yes | none | — |
| D-05 | Muon perturbation of V gradients is small; asymmetry may change; Rb behaves alike | partly | answered with evidence (Rb fit added to the block) | — |
| D-06 | Hedged as "most likely"; full explanation said to be out of scope (p. 5; SM S7) | no | answered: the abstract does not carry the caveat; synthesis I-2 now names the tensor-orientation route of SM S6 B | — |
| D-07 | Lack of thermodynamic signature is acknowledged (p. 6) | partly | answered: abstract still says "transition" | — |
| D-08 | Conclusion restricts the stronger statement to Cs (p. 7) | yes | none | — |
| D-09 | Worded "point towards"; NMR reports an additional modulation | yes | none; kept as a judgement, confidence Medium | — |
| D-10 | Conclusion says the K shift is barely visible (p. 7); "vicinity" is loose | partly | answered: the abstract carries no caveat | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-02 rated Contradicted and Major although the data do not exclude a weak rise from TCDW and the paper gives ≈60 K elsewhere | Partially Supported, Minor; moved from I-4 to the minor points | group_A.md, 06_synthesis.md, claims.json | A-02 | yes |
| 2 | "Dips about three times deeper": the factor is for fitted areas, not depths | "areas" | 06_synthesis.md, group_C.md | C-06 (wording) | no |
| 3 | I-2 omitted the route by which the Supplement says charge could change the area | added | 06_synthesis.md | D-06 | no |
| 4 | Rb comparison quoted only the 5 % figure | added the Rb fit's change of asymmetry and coupling factor | group_D.md, 06_synthesis.md | D-05 | no |
| 5 | Replies from the paper's caveats not addressed | sentences added | group_D.md, 06_synthesis.md | D-06, D-07, D-10 | no |
| 6 | Ref. [55] lookup failure missing from the synthesis | added | 06_synthesis.md | none | no |
| 7 | Verification line said partial although every source in the table is confirmed | all; refs. [51], [52] carry no statement of the review | 06_synthesis.md, run.json | none | no |
| 8 | D-02 gave ≥10 mT as the V field needed, true only for shifts of about 1 mT | range 7–15 mT | group_D.md | D-02 | no |

Final sweep: no source is marked as an error, so none is still in use as one.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. C-009 was read as an abstract only (E-01, D-10 context). Preprint versions stand in for the published papers for C-001 to C-008 and C-011. Refs. [51] and [52] and Supplement ref. [20] were not opened; no finding rests on them.
