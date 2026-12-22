# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No cited source was found to be in error or unreachable. `citations.json` holds the records.

Valid: C-001 to C-009, C-011 to C-013 (12 sources).

- C-012 ([36]) was `unverified` (record only). Its abstract was opened through Europe PMC and it is now confirmed for what D-02 attaches to it.
- C-013 ([14]) was missing from the table although the review states its volume and page. Added. The volume (565) and first page (35) rest on the bibliographic record; the quotation is from the abstract.
- C-004: the script reported a year mismatch against the arXiv record (2013). The identifier is now the journal DOI, which matches.
- C-011: the quotation did not carry the statement in Topic 3 (loop shift against current and in-plane field). The arXiv copy (1601.05854) was opened and the quotation replaced with one that does.
- C-001: one later lookup returned HTTP 429; the first run had matched.
- [30] was read as an abstract only. The publisher PDF returned HTTP 403. The input count of [30] is the paper's (Fig. 5e), not the abstract's.

## 2. Numbers

Plot values were re-read from the page images rendered at 600 to 900 dpi.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, B-04, B-05 | thresholds +3.1, -1.2 mA; reversed at -600 Oe | same; at -600 Oe: +4 gives 0, -2 and -8 give 1 | Fig. 1c loops | yes |
| B-04 | IMP trace 1,1,0,1 for -2, +4, -8, -2 mA; expected 1,0,1,1 | same | Fig. 4a | yes |
| B-05 | RIMP trace 1,0,1,1 for -2, -8, +4, -2 mA; expected 1,1,0,1 | same | Fig. 4b | yes |
| B-01 | 14 consistent functions | 14 | Fig. 2: 9; Fig. 3: 3; Fig. 4: NIMP, RNIMP | yes |
| A-07 | Δ about 97 (up), 30 (down) | about 105, 31 | up: slope 0.034 mA per ln τ, Ic0 3.6; down: slope 0.086, Ic0 2.65 | yes within the reading range; restated as about 100 |
| C-01 | R about 621 Ω | 621, 625 Ω | 0.85 fJ/((37 µA)² × 1 ns); 0.36 fJ/((24 µA)² × 1 ns) | yes |
| C-02 | 4.0, 1.0, 0.25 fJ | 3.97, 0.99, 0.25 fJ | I²Rτ with 80, 40, 20 µA | yes; "+4 mA" does not exceed 1 fJ, summary reworded |
| C-01 | 1 ns more than four decades below data | 4.7 decades | shortest point about 5e-5 s | yes |
| E-07 | shift 5 to 10 Oe, Hc about 180 Oe, ratio 2.6, tilt 0.5 to 1° | same | Fig. 1f at ±600 Oe; 3.1/1.2 = 2.58; asin(5/600) = 0.48°, asin(10/600) = 0.95° | yes |
| D-03 | two-ones carry rows sum to I0 | I0 | I0 + I0 - I0; I0 + (1+η)I0 - (1+η)I0 | yes |
| A-06 | about 1 Oe | 1.1 Oe | ħξJ/(2eMs t) with the stated assumptions | yes; it exceeds the paper's 0.4 Oe bound, now said in the block |

## 3. Quotations

All 33 claim texts were compared with the paper. The script matched 24 exactly. The other nine (A-02, A-03, A-04, A-05, B-01, B-09, C-02, E-04, E-07) were matched by a second search that allows for the "k" read as "i", line numbers and symbols; all are present.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was updated for the changes below. The script reports 0 problems.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | The two lower traces of Fig. 4 were interchanged; the thresholds guarantee both functions | yes | none | — |
| B-02 | The encodings are stated openly and there are only three physical inputs | partly | answered in the block; confidence High to Medium | — (the conclusion still compares "three inputs" with four-input devices) |
| B-04, B-05 | The traces match the definitions in the text; only the labels are wrong | partly | answered: the text's definitions are exchanged and the thresholds do not allow those outputs for these inputs. Severity kept: 14 functions are shown until raw data are replotted | — |
| C-01 | The body says "suggests" | yes | none; the abstract states it unhedged | — |
| C-02 | Smaller inputs could be chosen at 1 ns | yes | none | — |
| D-02 | It is only a proposal, and cascading is feasible by cross-array [36] | no | severity lowered, Major to Minor | p. 4: the sentence claims a proposed design "following the conventional three-level five-gate architecture"; that stands with a caveat on the interface. Compactness and scalability stay Major at D-05 |
| D-03 | Each device could have its own driver | yes | none; Fig. 5c draws shared lines and counts three devices | — |
| D-05 | These are proposed designs | yes | none; the abstract calls them compact and scalable | — |
| D-07 | The earlier majority-gate adder is a different technology | yes | none; "first ... spin-based" covers it | — |
| E-01 | [30] has four inputs, and the claim says three | no | block corrected; verdict and severity kept, resting on B-02 and C-02 | — |
| E-03 | One element replaces many gate circuits, and Fig. 5e compares with other proposals | no | verdict raised from Unsupported to Partially Supported; Major kept | Conclusion (same sentence, citing Fig. 5e) and Figs. 2-4 |
| E-04 | The sentence only speaks of potential | no | verdict Unsupported to Partially Supported; Major to Minor | Conclusion: "advantageous also for the potential of all-electrical operations ..."; potential compatibility stands, with a caveat on cascading and scaling |
| E-06 | The asymmetry sets the encoding that is used | yes | none | — |
| E-07 | [31] established the mechanism, including in Ta/FeCoB | yes | none; [31] does not quantify this device | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The traces' agreement with the text's exchanged definitions was not noted | Added | group_B, synthesis | B-04, B-05 | no |
| 2 | Authors' reply on encodings not addressed; confidence High for a judgement experts may weigh differently | Reply added, Medium | group_B, synthesis | B-02 | no |
| 3 | D-02 rated Major for a gap that leaves the proposal standing; [36] unverified | Minor; abstract of [36] reported | group_D, synthesis, citations, checklist | D-02 | severity |
| 4 | E-01 block implied [30] alone defeats the Conclusion's sentence | Reworded | group_E, synthesis | E-01 | no |
| 5 | E-03 ignored Fig. 5e and its own narrower reading | Partially Supported | group_E, synthesis | E-03 | yes |
| 6 | E-04 did not give weight to "potential of" | Partially Supported, Minor | group_E, synthesis | E-04 | yes, and severity |
| 7 | "Exceed 1 fJ" for an input at 0.99 fJ | "About 1 to 4 fJ" | group_C | C-02 | no |
| 8 | A-06 did not say its estimate exceeds 0.4 Oe | Said | group_A | A-06 | no |
| 9 | Δ upward given as 97 | About 100 | group_A, synthesis | A-07 | no |
| 10 | Summary of [32] said its law covers slow switching only, without its 1/τ law | Reworded | synthesis | C-01 | no |
| 11 | "Four inputs" attributed to C-001 | Attributed to the paper's table | synthesis | E-01 | no |
| 12 | Panel letters in the Fig. 1 caption are shifted against the figure; not noted | Added as a cosmetic point | synthesis | none | no |
| 13 | Citation table gaps (section 1) | C-011, C-012, C-004 updated; C-013 added; record checks of [32], [35], [36] completed | citations, checklist, synthesis | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Limits that remain: [30] and [36] were read as abstracts only.
