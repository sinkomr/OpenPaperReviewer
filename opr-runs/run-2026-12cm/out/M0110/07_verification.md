# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Sources cited in phases 1 to 6 all have an entry in `citations.json`. Numbers in square brackets that appear only as the paper's own references (for example [16], [17], [19]) were not relied on. The record lookup (`verify_citations.py`) matched all 15 entries; for C-011 the script found no title in the reference text to compare, and the title given agrees with the record on reading.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Ertl et al. 1992 [23] | metadata | could not open | — | stays unverified; E-06 stays Cannot Evaluate (Phase 4 logged the search for an open copy) |
| C-009 | Kiphart et al. 2025 [27] | full_text (preprint) | error | other: regime omitted | statement narrowed to oxidation after ion bombardment; D-01, I-4, methods |
| C-012 | Frąckowiak et al. 2021 [9] | full_text | error | unsupported | the review said [9] shows a shift through interface modification; it attributes it to Tb oxidation; F-01 rewritten |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-010, C-011, C-014, C-015, C-017 (12 sources). C-004 is valid for what its quotation says; it does not show the temperature independence mentioned in B-06, which was reworded.

How checked: recorded quotations were matched against the text of the local copy (C-001, C-002, C-008, C-009, C-010, C-011), the OpenAlex abstract (C-004, C-006, C-007, C-012, C-014, C-015, C-017) or a fetched page (C-003). C-003 and C-012 were also retrieved as Europe PMC full text and the relevant passages read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, C-03 | d = 3 nm is 168 K below d = 0 at t = 0.9 | 168 K | 315 − 147 (Figs. 5, S2) | yes |
| I-1 | factor of two in roughness | 1.9 | 0.60 / 0.31 (Fig. 1b) | yes, "nearly" added |
| I-1, C-07 | t = 0.7 minimum 90 K at 3 nm, 141 K at 1.5 nm | same | Fig. S2 | yes |
| C-07 | t = 0.8, d = 0 (not quoted before) | 270 ± 10 K | Fig. S2 | added |
| I-3 | 10 nm, t = 0.7: about 290 K after heating, 354 K quoted | same | Figs. S3d, 4 | yes |
| I-5, C-06 | replicates differ by up to 59 K | 59 K | 149 − 90; other pairs 21, 3, 32, 28, 51, 19, 12, 5 K (Fig. 4) | yes |
| Summary, C-01 | TComp rises by 200 K or more from 3 to 10 nm | 224 to 310 K | 354−90, 400−90, 400−147, 335−111, 388−149, 395−150 | yes |
| D-02 | about 60 K on heating | 60, 55 K | 123−63, 215−160 (Fig. S3a, c) | yes |
| E-03 | samples have 26-31 at.% Tb | 25.6-30.6% | 3.1×t / (3.1×t + 9.1×0.7), t = 0.7 to 0.9 | yes |
| B-03 | fit misses 150 K level by about 14% | 14% | (2.9 − 2.5) / 2.9 | yes |
| B-02 | hard sub-loop coercivity about 48 kOe at 175 K | about 45 kOe (48 kOe is the saturation field of Fig. 2) | Fig. 3c | no, corrected |

## 3. Quotations

All 38 claim texts were found verbatim in the paper text (`build_claims.py --paper`). Quoted strings in the synthesis, methods, extraction, registry and scrutiny files were matched mechanically; the only unmatched strings are the review's own phrase "balance temperature" and the arrow label "steady increase" read from Fig. 5. Page locations were not checked one by one.

## 4. Consistency

`build_claims.py` found no difference between blocks, registry and `claims.json`; `claims.json` was rebuilt after the edits. The synthesis table agrees on verdicts and severities.

The synthesis summary stated the roughness comparison backwards ("a smoother sample has a much lower TComp than a rougher one", which is the expected trend, not an exception). The data show the rougher d = 3 nm sample below the smoother d = 0 sample. Corrected.

## 5. Defence pass

No Critical findings. No severity or verdict was lowered.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 (I-2) | The uncapped Au/Pt films are offered as a proxy, and conformal growth carries the roughness upward (Sec. 3, p. 9) | yes (A-05, I-2) | none; Major: a headline claim holds only for the proxy surface | — |
| C-02 (I-3) | "Roughly 400" is within 20 K of the last loop; repeats give 388 and 395 K; the text warns about values above room temperature (p. 11, 13) | partly | answered with evidence. Major kept: the Introduction's range carries no caveat, and no as-grown value above 300 K was recorded | — |
| C-03 (I-1) | RMS describes the island regime incompletely; the correlation above 3 nm is the robust one (p. 11) | yes | none; the abstract, highlights and SI state the non-monotonic tracking without that caveat | — |
| C-07 (I-1) | The t = 0.7 series still falls then rises, and no sample sits at the smoothest surface | no | answered with evidence (t = 0.8: 270 K at d = 0, 90 K at d = 3 nm). Contradicted and Major kept | — |
| C-08 (I-4) | Deposition parameters are identical, so deposited composition is fixed; dead layers and local mixing are themselves morphology effects (p. 11-12) | no | answered; first point accepted and stated in the block. Major kept: the link to morphology, not to another consequence of d, is not shown | — |
| D-01 (I-4) | The Au cap prevents oxidation and nothing is added, so the change is at the interfaces (Sec. 2.1, p. 13) | no | answered: cap continuity untested; oxidation is an open alternative, documented only after ion bombardment. Major kept under the headline rule | — |
| F-03 (I-5) | Above 3 nm RMS and TComp rise together (p. 11) | no | answered: d rises with them. Major kept | — |
| F-04 (I-5) | The text limits itself to reproducible, monotonic buffers of 3 nm and more in as-grown films (p. 14) | partly | answered: replicates differ by up to 59 K, and roughness is not separated from d. Major kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Roughness comparison reversed in the synthesis summary | Rewritten | 06 | C-03 | no |
| 2 | [9] said to support interface modification | It attributes the shift to Tb oxidation | 03 F, 06, citations | F-01 | no |
| 3 | Oxidation result of [27] given without its bombardment regime | Regime added | 03 D, 04 ref_27, 05, 06, citations | D-01, C-08 | no |
| 4 | "Method for these values is not given" | The SI gives the divergence criterion; wording narrowed | 03 C, 06 | C-02 | no |
| 5 | Deposited and magnetically active composition not separated | Separated | 03 C, 06 | C-08 | no |
| 6 | t = 0.8, d = 0 point not used | Added | 03 C, 06 | C-07 | no |
| 7 | 48 kOe given as hard sub-loop coercivity | About 45 kOe; 48 kOe is the saturation field | 03 B | B-02 | no |
| 8 | Statement on [11] read as checked | Marked as the paper's attribution, not in the abstract | 03 B, citations | B-06 | no |
| 9 | [19] described from recall | Reworded as the paper's citation | 03 B | B-03 | no |
| 10 | "Standard practice" for chemistry checks attributed to [27] | Marked as unverified judgement | 05 | C-08, A-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source in the sense marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (Ertl et al. 1992 [23]): the statement that sputtered Tb/Co multilayers with sublayers of 1 nm and below are structurally homogeneous alloys, and the 1.5 nm interfacial ordering depth; E-06 is Cannot Evaluate.
