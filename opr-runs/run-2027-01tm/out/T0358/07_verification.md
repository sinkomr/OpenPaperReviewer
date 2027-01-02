# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, not the reasoning that produced them)
Web access: yes (arXiv copies and registry records; the publisher page of [43] returned HTTP 403, and the open-copy service tried was not reachable)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | May et al., arXiv:1706.01925 | full_text | error | other | the draft quotation was not verbatim; replaced with the source wording; A-03 unaffected |

Valid: C-001, C-002, C-004 to C-013 (12 sources). C-013 was missing from the draft table (the preprint by the authors of [52] had been opened and not listed) and was added. Quotations for C-002, C-007 and C-008 were replaced by passages that support the statements made from them more directly. All quotations were matched mechanically against the downloaded texts; C-012 was matched by hand (a page number splits the sentence and the superscript is omitted). Records were looked up with `verify_citations.py`: 10 match; the three year differences (C-004, C-006, C-012) are preprint year against publication year. All sources were read as arXiv preprints.

## 2. Numbers

Values read from figures were re-read on renders at 300 dpi or more.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-07, I-1: ρ(B)/ρ(0) | 0.75, 0.50, 0.18, 0.07, 0.01 | 0.77, 0.51, 0.18, 0.07, 0.01 | pixel positions in the Fig. 1b inset | yes |
| B-07: M(B ∥ c), µB/Mn | 0.22, 0.35, 0.52, 0.70, 1.0 | 0.25, 0.37, 0.56, 0.74, 1.01 | pixel positions in the Fig. 1a inset | yes, within 15% |
| B-07: (ρ/ρ0)M; (ρ/ρ0)²M | 0.17 to 0.01; 0.12 to 0.0001 | same | products of the two rows above | yes |
| B-10, I-4: maps against line data | 19 and 3 times | 19 and 3 | 1.9/0.10; 1.9/0.61 | yes |
| D-01: maximum ρTHE/ρxy at 5 K | about 50% and 80% | 50% and 79% | 0.10/0.20; 0.61/0.77 (Fig. 2c,d) | yes |
| C-05, Topic 3: MR bound | at most 200-fold, ρ ≥ 2.5 Ω cm | not supported | Fig. 1b inset cannot separate -99.5% from -99.9%; [C-001] reports a 10³ drop | no; corrected to 10²-10³, ρ ≳ 0.5 Ω cm |
| C-05, I-3: ρJ² at 1020 A cm^-2 | 3×10^6 to 5×10^8 W cm^-3 | 5×10^5 to 5×10^8 | (0.5 to 500 Ω cm) × 1020² | no; corrected |
| Topic 3: ρJ² and ρJ at 5.1 A cm^-2 | 6×10^1 to 1×10^4; 13 V/cm to 2.6 kV/cm | 1×10^1 to 1×10^4; 3 V/cm to 2.6 kV/cm | (0.5 to 500) × 5.1² and × 5.1 | no; corrected |
| E-06, I-5: ρxx against ρxy | 2.5 against 0.2 Ω cm | about 400 against 0.2 at the peak | 0.75 × 550 Ω cm (Fig. 1b, 100 nA) | no; corrected |
| C-01 | 0.61/0.10; 66, 50, 41, 18 against 70, 46, 35, 14% | same | Figs. 2c,d, 4a,b | yes |

## 3. Quotations

All 32 claim texts were matched mechanically: 28 exact, 2 as words only (B-10, C-06: symbols), 2 not found (A-03: a hyphenated "c-axis" and an ellipsis; E-02: a broken equation). The last four were checked by eye against the rendered pages and are verbatim. The missing minus sign in ECCI (p.6) was confirmed on the page image.

## 4. Consistency

Verdicts, severities and confidences agree between the scrutiny blocks, the synthesis table and `claims.json` (built by script). The draft used "Blocked by" for 14 claims that fail on their own evidence, not only because another claim fails; all 14 lines were removed. The draft header said "partial" although every listed source was confirmed; it now says "all", with the limit that preprints were read. The figure crop had cut off the y-axis labels of Fig. 2c,d, which its caption points to; it was redone.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-09 | RS·Ms is an effective description and an excess survives a ρxx-dependent fit (p.3) | partly | answered with evidence (B-09 block) | — |
| E-01 | p.5 concedes correlation is not proof and claims only association | yes | none: abstract and conclusion state the origin as observed | — |
| E-05 | abstract says "suggesting"; p.6 calls the mechanism a proposal | yes | none: the conclusion says the findings "demonstrate" it | — |
| C-06 | [39] and [41] establish the destruction of the state; the feature is lost here too | partly | answered with evidence; kept Critical (lowering considered, but the observation is C-05 and no narrower form of the state claim is shown) | — |
| B-10 | a colour-scale error; the line data and Fig. 4 carry the results | no | severity lowered, Critical to Major; no longer marked headline | p.3, Fig. 2c,d and p.5, Fig. 4c,d give the excess and the flake current trend without the maps; p.4 uses the maps for trends |
| E-06 | an outlook, not a result | no | severity lowered, Critical to Major; no longer marked headline | abstract ("suggesting ... providing a new platform") and Conclusion, p.6 ("points toward orbital engineering"): a prospect, on which no measured conclusion depends |
| E-02 | a phenomenological label that is never evaluated | no | severity lowered, Major to Minor | p.6, "their individual magnitudes are not separately determined"; no result or conclusion uses ρc or ρa |
| B-11 | the sentence concerns the 5 K fit | no | severity lowered, Major to Minor | p.3, Fig. 2c,d: the window is narrow there; the argument built on it is judged under B-07 |
| B-03 | linear high-field ρxy argues against carrier effects | yes | none | — |
| B-04 | "unchanged" means one slope within each trace | no | answered in the block; confidence High to Medium | — |
| B-06 | step-function backgrounds are used elsewhere [52] | no | answered with evidence (C-013: justified for soft ferromagnets) | — |
| B-07 | the SM refit leaves an excess; RS·M cannot be sharp | partly | confidence High to Medium (shape estimate) | — |
| B-08, C-03 | evidence is in the SM | yes | none | — |
| C-01 | the absolute excess is larger in the flake | yes | none | — |
| C-04 | "magnetic state" means the type of order | yes | none | — |
| C-05 | suppression is plainly seen and matches [41] | yes | added that [41] places the transition at far lower current density | — |
| C-07 | offered as interpretation | yes | none | — |
| D-01 | co-variation is visible in Fig. 4 | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-01 judged Contradicted because a preprint lacks the figure content; published version not seen | Cannot Evaluate | group_A, synthesis, ref_43 | A-01 | yes: Contradicted to Cannot Evaluate |
| 2 | Map-amplitude finding rated Critical and marked headline | Major, not headline | group_B, registry, synthesis | B-10 | severity Critical to Major |
| 3 | Outlook sentence rated Critical and marked headline | Major, not headline | group_E, registry, synthesis | E-06 | severity Critical to Major |
| 4 | Decomposition misattribution rated Major | Minor | group_E, synthesis | E-02 | severity Major to Minor |
| 5 | High-field patches rated Major | Minor | group_B, synthesis | B-11 | severity Major to Minor |
| 6 | Confidence High on judgement or shape estimate | Medium | group_B, synthesis | B-04, B-07 | confidence only |
| 7 | Resistivity bound under field too high; power and field estimates followed from it | recomputed | group_C, group_E, methods, synthesis | C-05, E-06 | no |
| 8 | Blocked-by lines misused | removed | groups B to E | 14 claims | no |
| 9 | Literature context incomplete: [48] attributes the low-field rise to the anomalous Hall effect and calls two bands insufficient below TC; [41] destroys the state near 5 A cm^-2; [52]'s authors' step function is for soft ferromagnets; negative residual near zero field in Fig. 2d | added | group_B, group_C, synthesis | B-01, B-03, B-06, B-09, C-05 | no |
| 10 | Unclear sentence on current matching between Figs. 2 and 4 | rewritten | group_D | D-01 | no |
| 11 | Checklist still called [53] unopened | updated | checklist | — | no |
| 12 | C-003 quotation not verbatim; C-013 unlisted; verification line | fixed | citations, synthesis, run.json | — | no |
| 13 | Figure crop cut off axis labels | redone | figures | — | no |

The Phase 0 list of headline claims keeps seven entries as extracted; item 7 (dissipationless platform) is treated from here on as an outlook.

Final sweep: after corrections, a search of every phase file found no remaining use of the non-verbatim quotation or of the superseded numbers.

## 7. Outcome

Citation verification: all (every source the review cites was opened, as a preprint).
Sources still unverified and the statements that rest on them: none in the citations table. Not opened: the published version of [43] (A-01 is Cannot Evaluate for that reason), the cited article [52], and the supplementary material [49] (B-06, B-08, C-03).
