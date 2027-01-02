# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked by the session network)

## 1. Sources

No source was found in error. No Major finding or Contradicted verdict rests on an outside source. Sources not opened beyond their record are listed here.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Pfeiffer 2013 | metadata | could not open | — | F-05 stays Cannot Evaluate |
| C-005 | Kononenko 2005 | metadata | could not open | — | F-03 stays Cannot Evaluate |
| C-006 | Mizuno 2006 | metadata | could not open | — | F-04 stays Cannot Evaluate; search-summary content removed |
| C-007 | Li 2024 | metadata | could not open | — | E-02 does not rest on it |
| C-008 | Ferreira 2018 | metadata | could not open | — | A-07 stays Cannot Evaluate |
| C-009, C-010 | Lu 2020; Rathmann 2022 | metadata | record only | — | only year and venue are stated |
| C-011 | Rosenkranz 2021 | metadata | record only | — | nothing rests on it |
| C-013 | ASTM G133 | none | not opened | — | stays unverified judgement |

Valid: C-001, C-002, C-003, C-012 (4 sources). Record lookup (Crossref) matched C-001 to C-008 and C-012; C-009 to C-011 records were compared by hand. C-001 and C-002 quotations were found in the full texts held from this run; C-003 and C-012 abstracts were re-read from OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 | 15 360 cycles | 15 360 (30 720 strokes) | 8 × 32 × 60; × 2 | yes |
| C-07 | 18.75 s | 18.75 s | 150 / 8 | yes |
| C-07 | about 880 and 1640 cycles | 880; 1640 | 110 × 8; 205 × 8 | yes |
| E-01, Topic 3 | 4 µm (3.1-5.1 µm) | 4.0; 3.1; 5.1 µm | w²/(8 × 5 mm), w = 0.4; 0.35; 0.45 mm | yes |
| Topic 3 | equivalent radius about 30 mm | 31 mm | 0.4² / (8 × 0.00065) mm | yes |
| E-01 (Fig. 2) | floors at about film thickness | 1.35 µm vs 1.2 µm | +0.3 − (−1.05) | yes |
| E-04, I-2 | up to 0.045 | about 0.05 (0.052 near 808 s) | perpendicular − parallel, redigitized Fig. 3 | no, corrected |
| E-04 | early gap up to 0.035 | 0.037 | parallel − perpendicular near 104 s | yes, "about" added |
| C-05 | gap at least about 0.03 after 30 s | 0.036 | minimum of textured − pristine | yes |
| Summary, C-05 | means 0.19, 0.18, 0.13 | 0.194, 0.176, 0.125 | mean over 0-900 s | yes |
| B-01 | 1.0 GPa | 1.0 GPa | E* = 114 GPa, a = 69 µm, p0 = 3F/(2πa²) | yes |
| A-06 | 95 %, 3.2 J/cm² | 95 %, 3.18 J/cm² | 1 − 5/100; 2 × 125 µJ / (π × (50 µm)²) | yes |

Fig. 3 readings behind C-07 (0.211 at 19 s, below 0.16 from 205 s) were reproduced.

## 3. Quotations

All 34 claim texts match the paper's text exactly (build_claims.py). The quoted abstract in 00_extraction.md matches. Claim locations that add Sec. 3.2, Sec. 4 or the Conclusions to an abstract quotation point to paraphrases there, not to the same words.

## 4. Consistency

No claim differed in verdict, severity or confidence between blocks, synthesis table and claims.json before the repairs. claims.json was rebuilt from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Major) | The paper says "probably"; Fig. 2 shows the film removed at track centres; Sec. 4 proposes reducing damage as future work | yes: the block accepts damage as a candidate; the Conclusions state the cause more firmly and nothing separates it from other causes | none; Major on re-rating (headline claim must be narrowed, survives) | — |
| E-04 (Major) | The curves differ by far more than their noise; the sentence only describes what was measured | partly | answered with evidence in the block; wording changed from "one run" to "one curve shown, no repeats reported", since the number of runs is not stated; Major on re-rating | — |
| C-07 (Contradicted, Minor) | "Cycles" may mean strokes, or "after" may mean any later time | yes for time; strokes give 9 s, still no drop; Sec. 3.2 places the onset at about 150 cycles | none | — |
| B-03 (Contradicted, Minor) | 30k counts strokes: 8 Hz × 32 min × 2 = 30 720 | no | answered with evidence: Sec. 2.3 speed formula makes a cycle back and forth; verdict kept, confidence High to Medium | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-04 used a search-engine summary (AFM, nanonewton loads) as information about the source | removed | group_F | F-04 | no |
| 2 | "One run per direction" stated as fact; the paper does not give the number of runs | "one curve per direction, no repeats reported" | group_E, 06 | E-04 | no |
| 3 | Largest curve difference 0.045 | about 0.05 | group_E, 06 | E-04 | no |
| 4 | B-03 did not consider that 30k could count strokes | added; confidence Medium | group_B, 06 | B-03 | no (confidence) |
| 5 | F-02 did not say that contamination is covered only indirectly; ref. 15 not checked | ref. 15 abstract read (C-012); confidence Medium | group_F, 06, citations | F-02 | no (confidence) |
| 6 | Ripple orientation statement cited [14] without saying it concerns metals | "For metals" added | group_A | A-02 | no |
| 7 | Niu's dimpling laser described as "nanosecond-or-other" | 355 nm, 20 ns | ref_26 | none | no |
| 8 | Sources named in the review were missing from the citations table | C-009 to C-013 added | citations, 06, group_E | — | no |
| 9 | Ref. [26] article number (415 for 4115) not noted | added | 01, 06 | — | no |
| 10 | Summary wording implied the ripples had the 50 µm period; doubled "Check." labels | reworded; removed | 06, groups A, C, F | A-01 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (F-05), C-005 (F-03), C-006 (F-04), C-008 (A-07), all Cannot Evaluate; C-007 (part of E-02, which rests on the paper's Fig. 3 and C-002); C-009 and C-010 (reference-list year and venue); C-011 (nothing); C-013 (checklist item P-10). No Major finding or Contradicted verdict rests on any of them.
