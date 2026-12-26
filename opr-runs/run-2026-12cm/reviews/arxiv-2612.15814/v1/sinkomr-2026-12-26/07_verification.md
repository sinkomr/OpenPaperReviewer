# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

All nine records matched on DOI lookup (`verify_citations.py`). C-001 and C-002 were re-read in the preprint text. The abstracts for C-003, C-004, C-006, C-007 and C-008 were fetched again from OpenAlex and the recorded quotations agree.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Silva et al. 2024 (preprint) | full_text | error | other (incomplete report) | A-06 check redone: the source also quotes 154.11° as its experimental average; synthesis and source note corrected |
| C-004 | Navarro et al. 2001 | abstract | error | unsupported (per-electron use) | C-03 re-judged Cannot Evaluate; synthesis corrected |
| C-005 | Blasco et al. 2009 | metadata | could not open | | kept, marked unverified; a web search did not find the text |
| C-009 | Piamonteze et al. 2009 | metadata | could not open | | kept as unverified judgement; no finding rests on it |

Valid: C-001, C-003, C-006, C-007, C-008 (5 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-1 | Mn3+ 35.8, 36.0, 53.0 % | same | 100 − Mn4+ (Table II) | yes |
| B-03, I-1 | Ru 4.36, 3.86, 3.53 | same | (8 − x) − Mn valence (3.642, 3.640, 3.470); assumes Mn:Ru = 1:1, O6 | yes; assumptions now stated |
| B-06 | spin-only 4.80 to 5.64 µB | same | √(3.9² + 2.8²), √(4.9² + 2.8²) | yes |
| B-06 | 5.37, 5.12, 5.26 µB | same with Ru5+ only at x = 0; 5.12, 5.12, 5.26 with Ru4+ throughout | weighted sum of squares | partly; "no monotonic rise" depended on the Ru assumption and was reworded |
| D-03, I-2 | MR ≈ −9 ± 2 % | −9.3, −8.6, −9 % | pixel reading of the native Fig. 7(c) at 109, 112.5 and 116 K | yes |
| D-02 | 18 %, 35 % | 18.0, 34.7 % | (6.4 − 5.25)/6.4; (1.70 − 1.11)/1.70 | yes (inputs not re-read) |
| D-09 | legends as printed give positive MR in (j) | 8.2/7.0 = 1.17, against ρ(5 T)/ρ(0) ≈ 0.84 in (a) | native Fig. 7(h),(j): red = H = 0 is the non-linear curve in (h) | yes |
| D-10 | 45 mW, 0.16 W | same | 0.45 V × 0.1 A; 1.6 V × 0.1 A | yes |
| A-04 | 236.44 and 235.29 Å3 | 236.44, 235.29 | a·b·c with a = 5.55256 and 5.52556 | yes |
| A-07 | +8.2 % volume | 8.21 % | 235.29/217.43 − 1 | yes |
| C-03 | 170 K/e | 170 | (291 − 206)/0.5 | yes |

## 3. Quotations

All 47 claim texts were matched against `paper_raw.txt`. Those not found by plain match were checked by hand: A-01, D-08, D-11 and E-02 differ only by hyphens lost in extraction; A-07 spans a page break; E-04, A-04 and A-06 are table rows split by layout. All are verbatim. Two corrections: D-03's text was a fragment that read as if it paired three compositions with two values, and is now the full clause; "M R" (extraction spacing) in D-04 and D-05 is now "MR", so these two no longer match the extraction mechanically. Claim text for C-03 was added to its block.

## 4. Consistency

No mismatch between blocks, synthesis table and `claims.json` was found on entry. `claims.json` was rebuilt after the corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-06 | Oxygen caveat is stated; the 4.4° end-to-end rise exceeds the spread between refinements; the earlier preprint also quotes 154.11° | partly | answered with evidence; stays Major, since Secs. IV and V rely on the trend despite the caveat | — |
| B-03 | Table II does rise, from 36.0 to 53.0 % | no | verdict lowered (Contradicted to Partially Supported); severity stays Major | Table II: Mn3+ is higher at x = 1.0, so the sentence holds in that narrower form |
| B-05 | The L-edge shift shows Mn reduction; Ru looks like RuO2 | yes (B-01, I-1) | none; M-edge similarity cannot resolve the needed Ru change | — |
| B-06 | Direction is right and discrepancies are acknowledged | no | severity lowered (Major to Minor) | Sec. III, pp.8-9, states the discrepancies and the Curie-Weiss limitation; the Mn reduction survives on Fig. 3(b) (B-02) |
| D-03 | "2 T" is a legend typo; 42 % is from lower temperature | partly | answered with evidence; no plotted data reach 42 % | — |
| D-04 | The loops are offered as further evidence beside DFT | yes (I-3) | none; the loop shape does not discriminate full from partial polarization | — |
| D-10 | Heating is discussed, and the reading is only "may" | no | severity lowered (Major to Minor); heating reply added to the block | Sec. III, p.10, puts the bandwidth reading tentatively; the crossover rests on ρ(T) of the end compositions, judged separately in F-05 |
| F-01 | The Summary says calculations indicate it, supported by measurements | yes (I-3) | none; the Abstract states it outright and headline rule applies | — |
| F-03 | DFT and MR agree with the earlier study | yes (I-3) | none | — |
| F-04 | Grain size is acknowledged and the DFT gap is called qualitative | no (review said no caveat was applied) | wording corrected; stays Major under the headline rule | — |
| F-05 | The Summary says "tendency"; ρ(T) changes strongly | yes (I-4) | none; Abstract states a crossover | — |
| F-06 | GKA rules and antiparallel DFT ground state | yes (I-4) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Contradicted" although Table II does show a rise to x = 1.0; "nominal change 50 points" unclear | Partially Supported; wording and Ru assumptions fixed | group_B, synthesis | B-03 | yes |
| 2 | µeff severity too high; Ru assumption unstated | Minor; both variants given | group_B, synthesis | B-06 | no |
| 3 | Benchmark treated as confirmed per electron | Cannot Evaluate; claim text and fields added | group_C, ref_59, citations, synthesis | C-03 | yes |
| 4 | Silva's own 154.11° average omitted | added | group_A, ref_15, citations, synthesis | A-06 | no |
| 5 | Review said the paper says Ueff follows the earlier strategy; that statement concerns the supercell | removed | methods, ref_15, synthesis | E-01 to E-04 (methods note) | no |
| 6 | Fig. 7(c) "is at 2 T" stated as fact; "about 10 %" | "labelled 2 T", about 9 %; typo reply added | group_D, synthesis | D-03 | no |
| 7 | Heating discussion of the paper not answered; severity | added; Minor | group_D, synthesis | D-10 | no |
| 8 | Text against panel (j) not mentioned | added | group_D | D-09 | no |
| 9 | Review said no grain-size caution for x = 1.0 | corrected | group_F, synthesis | F-04 | no |
| 10 | D-03 fragment quote; "M R" | fixed | registry, group_D | D-03, D-04, D-05 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the two erroneous statements.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (Blasco et al.): the 140 K/e benchmark for Sr2FeReO6, in C-03 (Cannot Evaluate). C-009 (Piamonteze et al.): checklist item P-13 and Phase 5 Topic 2, marked unverified; no verdict rests on it. The per-electron reading of C-004 and the Shannon radii used in A-07 are also unchecked.
