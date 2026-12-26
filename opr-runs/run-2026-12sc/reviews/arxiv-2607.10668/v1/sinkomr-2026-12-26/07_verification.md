# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source is in error or could not be opened. Valid: C-001 to C-020 (20 sources). Records: `verify_citations.py` matched all 20 (author, year and, where the reference text gives it in one piece, title).

Changes to entries that are not citation errors:

- C-006 (ref. [5]) had been read as an abstract, with "arXiv title search: none". OpenAlex lists an arXiv copy (2509.12601), now read. It supports the gap values. It attributes its own zero-bias peak to a reduced barrier Z, so D-05's account of it was extended and ref_5 changed from "Could not access" to "Does not support" for D-05.
- C-017, C-018, C-020 had open copies on arXiv that had not been read; now read. The quotation recorded for C-017 did not show the statement attached to it (superconductivity near magnetic order) and was replaced; C-018 and C-020 quotations were re-taken from the preprints.
- C-010: the quotation was replaced by the sentence on CsCr3Sb5.
- C-001, C-009, C-010, C-013 to C-016: abstracts re-read; a search for open copies found none (logged in each note).
- Quotations recorded for the preprint sources (C-002 to C-005, C-007, C-008, C-011, C-012, C-019) match their text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06, I-3 | ratio 3.3; 3.8 | 3.32; 3.77 | 2.6 meV / (0.086173 meV/K × 9.1 K); / (… × 8.0 K) | yes |
| B-07 | 15% | 14.8% | (1.525 − 1.3)/1.525 | yes |
| B-07 | ratio 3.85 | 3.85 | 3.05 / (0.086173 × 9.2) | yes |
| A-05 | 1.4–1.8 Ω; 6–10% | 1.37–1.82 Ω; 5.5–10% | 1/0.728, 1/0.55; 0.1/1.8, 0.1/1.0 | yes |
| C-04, I-5 | 6.4 K; 6.6 K | 6.40; 6.60 | 0.002/(2·√2.44e-8); √(1.6² + 6.4²) | yes |
| C-07, I-6 | 8.2; about 12 | 8.21; 11.86 | 4.6/(0.086173×6.5); /(…×4.5) | yes |
| C-07 | Γ/Δ 0.4, 0.7, 1.7; Γ about 7 kBT | 0.43, 0.73, 1.7; 7.3 | 1.0/2.3, 1.6/2.2, 3.4/2.0; 1.0/(0.086173×1.6) | yes |
| D-08 | 2.1 | 2.14 | 12/(0.086173×65) | yes |
| C-03 | 1.23 | 1.23 | 0.728/0.592 | yes |
| A-05 (Fig. 4b) | 0.3–0.4 mΩ | 0.29–0.43 mΩ | 1/3.4, 1/2.3 per mΩ | yes |

Figure readings checked on renders of pages 13–16: Fig. 1c (junction lead shared by current and voltage) agrees; Fig. 4d at 70 K does **not** agree with "flat, no hump": a faint broad hump is present, about half the 60 K one.

## 3. Quotations

All 48 claim texts were matched by `build_claims.py --paper`: 45 exact, 3 as words only (B-01, C-04, D-07), 0 not found. C-04 (Major) was checked by hand: verbatim, broken across pp. 5–6 by the page number. The short quotations in the synthesis were compared with the text and agree.

## 4. Consistency

Before corrections `build_claims.py` found no difference between blocks, registry and `claims.json`. One statement in the synthesis and the B-09 summary did not match the paper: Fig. 2b has a fit curve, although no ambient Δ value is given.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | A spectrum series at 13.5 GPa shows the contacts survive high pressure | yes | none | — |
| A-02 | The rate is the group's working experience | yes | none | — |
| A-04 | Branches are separate bench terminals; Fig. 1c carries two junctions | no | answered in the block and I-2; severity kept, since splitting still adds no channel | — |
| A-05 | The paper names lead resistance and voltage division as limitations; 6–10% changes no conclusion | no | severity lowered Major → Minor | p. 7, last paragraph of Results ("contact resistance can generate spurious signals through voltage division effects"; "lead resistances inevitably introduced"). No headline claim moves: the Nb deficit would only grow, and the CsCr3Sb5 gap is already judged Unsupported on other grounds |
| B-03, B-05 | The dips are acknowledged and explained | yes: conclusions go on to claim reliability and agreement | none | — |
| B-04, B-06 | Ambient and 2 GPa spectra agree; ratio near BCS | yes | none | — |
| B-07 | Point contacts often give reduced gaps | yes | confidence High → Medium (source read as abstract) | — |
| C-04 | "Widely regarded" reports a common view | partly | severity kept; confidence High → Medium | — |
| C-07, C-09 | "Likely"; p. 7 admits d and s± are hard to tell apart | yes: the conclusion still prefers d-wave | none | — |
| C-08, E-03 | Only "consistent with" is claimed | yes (I-5): the peaks do not discriminate | none | — |
| C-10 | Theory in [27] does allow d-wave and finds sign-changing pairing | no | verdict lowered Contradicted → Partially Supported; severity kept | p. 6 ("can stabilize nodal pairing states, including the dxy and dx2-y2-wave pairing symmetries [27]"): the agreement holds for unconventional pairing, not for d-wave as favoured |
| D-05 | [7] reads an in-plane zero-bias peak as d-wave evidence | yes | basis text corrected for [5] | — |
| D-06 | A faint feature remains at 70 K, near the onset, and the fits end near Tc | no | verdict lowered Contradicted → Unsupported; severity lowered Major → Minor | Fig. 4a (onset about 65–68 K), Fig. 4d (70 K hump), Fig. 4e (BCS line to 65 K): "to about 70 K" leaves the conclusion that features track the transition standing |
| D-08 | The gap is stated as approximate and filamentary | yes | none | — |
| E-04 | Spectra were obtained for three materials | yes | none | — |
| E-05, E-08 | Data may be planned for a later version | yes: none are in this one | none | — |
| E-06 | p. 7 calls for further measurements | yes: the prevalence sentence ignores that | none | — |
| E-07 | p. 7 states the method's limitations | yes: conclusions still claim symmetry inference | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 70 K trace described as flat | faint hump recorded; I-7 narrowed to D-08; D-06 moved to Minor | group_D, 00_extraction, 06 | D-06 | yes: Contradicted → Unsupported; Major → Minor |
| 2 | Agreement claim judged Contradicted although a narrower form holds | rejudged | group_C, ref_27, 06 | C-10 | yes: Contradicted → Partially Supported; High → Medium |
| 3 | Series resistance rated Major against a stated limitation, no conclusion moving | rerated; moved to Minor | group_A, 06 | A-05 | severity Major → Minor |
| 4 | Ref. [5] read only as abstract although a preprint exists | preprint read | citations.json, ref_5, group_D, 06 | D-05, D-09, D-10 | no |
| 5 | Confidence High on an abstract-only source or a debatable judgement | Medium | group_B, group_C, 06 | B-07, C-04 | no |
| 6 | "No ambient fit" (Fig. 2b shows one) | "no ambient Δ value" | group_B, 06 | B-09 | no |
| 7 | Absence of a pairing result in [28], [30] stated from abstracts as if from the works | wording limited to the abstracts | group_C, 06 | C-10 | no |
| 8 | A-04 did not address Fig. 1c's two junctions | authors' reply added | group_A, 06 | A-04 | no |
| 9 | Weak or unsupporting recorded quotations | replaced; open copies read | citations.json, 06 appendices | E-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none is so marked).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Read as abstracts only: C-001 (B-06, B-07), C-009 and C-010 (C-10), C-013 (C-04), C-014 (A-01, A-08), C-015 (B-07), C-016 (D-09). Preprints were read in place of published versions for several sources; `citations.json` says which.
