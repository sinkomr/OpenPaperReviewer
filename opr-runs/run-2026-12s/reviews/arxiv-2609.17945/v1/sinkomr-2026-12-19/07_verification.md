# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the rubric and the review folder as a draft, but not the reasoning that produced them)
Web access: yes

## 1. Sources

Mechanical record lookup (`verify_citations.py`) on the draft citations table: all 14 entries matched (first author, year, title; titles of C-001, C-008, C-010 and C-014 contain markup, compared by hand and agreeing). Sources that Phases 1-6 name but that had no entry (the paper's references [3], [4], [17], [25], [39], [40], [41], [42], [44], [62]) were added as C-015 to C-024. After that the lookup reports 18 matches and 6 entries without an identifier.

Sources opened in Phase 7 and what was reached:

- Full text: C-001 (Zhang et al., arXiv:2307.13843 PDF, re-fetched and searched; the quotation, T_N ≈ 60 K, the c-axis easy axis "approximately 15 times larger", the in-plane easy axis of the Ti crystal, the 17.4 Å TEM constant, "no obvious peak shifting", the ~42 K in-plane transition and the "very differently with the magnetic-polaron-induced CMR" sentence are all in it) and C-002 (Burn et al., nature.com PDF, re-fetched: a = 6.814 Å, c = 12.073 Å for Cr2Te3; the string "Cr2Se3" does not occur).
- Abstract: C-003 (Crossref abstract of Wu et al.: "stoichiometric layered Cr2Se3 single crystals … indicating strong c-axis easy uniaxial magnetic anisotropy"), C-004 to C-014 (OpenAlex or Crossref abstracts; every recorded quotation is verbatim in the abstract and supports the statement attached to it, with the two limits noted below). The publisher pages for C-011 returned 403.
- Metadata only or not found: C-015, C-017, C-018, C-023 (records seen), C-019 to C-022 (Phase 1 record check only), C-016 and C-024 (not found as printed, confirmed by a second search).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Lu et al., 3ω method (2001) | abstract | valid for the principle only | none | The abstract says only that a conductor with temperature-dependent resistance acts as heater and sensor. The review's wording in C-10, D-04 and the synthesis (I-3) presented the dρ/dT dependence and the location of the minimum as resting on [C-011]; reworded to say they are the review's own reasoning from that principle. Verdicts unchanged (they rest on the paper's own admission on p. 6). |
| C-012 | Binder and Young (1986) | abstract | valid for a narrower statement | none | B-05 attributed "the frequency dependence of the freezing transition" to the abstract, which says only that "the dynamic approach … is emphasized"; reworded. Verdict unchanged. |
| C-015 to C-024 | references [3], [4], [17], [25], [39] to [42], [44], [62] | metadata or none | unverified | none | Added to the table as unverified (these had no entry); [4] and [62] are not found as printed. They carry no Critical, Major or Contradicted finding. |

Valid, opened and confirmed at the access shown in `citations.json`: C-001 to C-014 (14 sources). C-001 was read in its arXiv version (same authors and title as the ACS paper whose record was matched).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-06 d(015) | 0.297 nm | 0.2969 nm | 1/d² = 4(h²+hk+k²)/(3a²) + l²/c², a = 6.33, c = 17.66 Å, (0,1,5) | yes |
| A-06 d(104) | 0.344 nm | 0.3439 nm | (1,0,4) | yes |
| A-06 d(021) | 0.271 nm | 0.2709 nm | (0,2,1) | yes |
| A-06 d(110) | 0.3165 nm | 0.3165 nm | (1,1,0) | yes |
| A-06 deviations | +1%, +4.7% (1.6 σ), +14% (3.9 σ) | +1.0%, +4.7% (1.61 σ), +14.5% (3.91 σ) | (0.30−0.2969)/0.2969; (0.36−0.3439)/0.3439 = 0.0161/0.01; (0.31−0.2709)/0.01 | yes |
| A-06 R-3 condition | all three allowed | −h+k+l = 6, 3, 3 | multiples of 3 | yes |
| C-08 n at 200 K | 2.4 × 10^22 cm^-3 | 2.42 × 10^22 | Fig. 4b re-read at 300 dpi: ρxy(120 kOe) = 0.31 µΩ cm (axis 0.2-0.4), linear. n = B/(eρxy) = 12 T/(1.602e-19 × 3.1e-9 Ω m) = 2.42e28 m^-3 | yes |
| C-08 value implied by 1.43e22 | ρxy = 0.52 µΩ cm, 70% above plot | 0.524 µΩ cm; 0.524/0.31 = 1.69 | 12/(1.602e-19 × 1.43e28) = 5.24e-9 Ω m | yes |
| C-08 at 150 K | 1.7 × 10^22 | 1.66 × 10^22 | ρxy(120 kOe) = 0.45 read from Fig. 4b | yes |
| C-08 Cr density | 1.96 × 10^22 cm^-3 | 1.958 × 10^22 | V = (√3/2) a²c = 612.8 Å^3; 12 Cr per hexagonal cell | yes |
| C-01 MR | −78 ± 2% at 25 K, 120 kOe; −53% at 5 K | −78%, −53% | Fig. 4a re-read: 25 K curve ends at about −78; 5 K at about −53; 100 K −9, 75 K −16, 50 K −23 | yes |
| C-01 / G-03 other-convention factor | 355% | 354.5% | 0.78/0.22 | yes |
| C-01 Zhang CMR in paper's convention | −99.4% for >16000% | −99.4% | 1/(1+160) = 0.0062 | yes |
| D-01 plateau and upturn | 0.54 flat 125-215 K; +85% to 3 K; ρ(275 K) = 0.59 | 0.54; 1.00/0.54 = 1.85; 0.59 | Fig. 5a re-read (the plateau is clearly flat from ≈ 125 to ≈ 215 K) | yes |
| D-01 spread of T* | 135-162 K, 18% | 27/150 = 18% | | yes |
| C-03 | ρ(5 K)/ρ(25 K) ≈ 1.03-1.06 | ≈ 1.04 | Fig. 5a: ρ(5 K) ≈ 1.00, ρ(25 K) ≈ 0.96 (± 0.02) | yes |
| B-04 (random) | 1/χ(300 K) ≈ 31e3; C = 4.5; μeff ≈ 4.2 μB per Cr | 1/χ = 31e3 read from Fig. 2d (H//c); C = 3.23e-5 × 352.9 × 392 = 4.46; μeff = √(8 × 4.46/2) = 4.22 μB; 4.22/3.87 = 1.09 | 352.9 g/mol = 2 × 52.0 + 2.75 × 78.97 + 0.25 × 126.9 | yes |
| D-03 (random) | μ = 260 cm²/Vs; τ = 1.5e-13 s; v_F = 1.0e6 m/s; l ≈ 150 nm | 260.1; 1.48e-13; 1.03e6; 153 nm | n = 2.4e28 m^-3, ρ = 1e-8 Ω m; k_F = (3π²n)^(1/3) | yes |
| A-05 (random) | 40:55:5 = 2:2.75:0.25; 8.33%; Cr2.04Se3 is 0.5 at% in Cr | 5/60 = 8.33%; 40.48 − 40 = 0.48 | | yes |
| C-05 (random) | 10^4 S sheet conductance; e²/h = 3.9e-5 S | 1e4 S; 3.87e-5 S | t/ρ = 0.01 cm/1e-6 Ω cm | yes |
| B-05 (random) | S = 0.0018 and 0.0071 reproduce for t0 ≈ 0.7-0.9 min | 0.009/ln(1+100/0.69) = 0.0018; 0.034/ln(1+100/0.9) = 0.0072 | | yes (0.0072 against 0.0071, rounding) |
| A-04 (random) | I 3d splitting 11.5 eV | 630.9 − 619.4 = 11.5 | | yes |
| G-03 | −50% at 2 T, six times the field | "almost a factor of 2" gives about −50%; 12/2 = 6 | | yes |

Every figure value a Critical or Major finding or a Contradicted verdict rests on was re-read from the rendered figures at 300 dpi (Fig. 4a, 4b, 5a, and Fig. 2d for B-04). No number was found wrong.

## 3. Quotations

`build_claims.py --paper` matched 45 of the 47 claim texts exactly and the other two as words only (C-08: a space before the final full stop, "cm−3 ." in the extraction; E-05: a page number "7" inside the quoted span at the page break). Both were compared by hand against `paper_raw.txt` and are verbatim apart from that. All claim texts of the Critical and Major findings (G-01, A-08, E-06, C-10, D-01, D-04, F-01) are exact matches. The quotations from the paper in the scrutiny blocks and the synthesis that were spot-checked ("in close agreement with those reported for pristine Cr2Se3", "pure Cr2Se3 maintains complete metallic behavior", "cannot be excluded", "will be required", "the broad nature of both features") are verbatim and correctly located. The quoted sentences of the outside sources are verbatim in the sources (C-001 to C-014, see section 1). None mislocated.

## 4. Consistency

After the corrections below, verdict, severity and confidence agree for all 47 claims between the scrutiny blocks, `claims.json` (rebuilt by `build_claims.py --write`) and the Appendix A table of `06_synthesis.md` (checked mechanically: 0 mismatches). Section 9 and section 3 of the synthesis agree with the table. The one inconsistency found was caused by the change to D-01 (section 6): the F-01 block listed D-01 under Blocked by, which is wrong once D-01 is Supported (F-01 fails on its own evidence); removed. The counts are now 16 Supported, 13 Partially Supported, 12 Unsupported, 3 Contradicted, 3 Cannot Evaluate; 1 Critical, 5 Major, 25 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| G-01 (Critical) | "We compare with pristine Cr2Se3 from the literature: pure Cr2Se3 stays metallic (p. 5) while ours has an upturn; and the abstract says 'effective route', not 'demonstrated series'." | yes (I-1, A-08: other laboratories' crystals, a host sensitive to 1.5 at% Ti [C-001], EDS cannot exclude Cr excess; no variable is varied). Rule: an Unsupported headline is Critical. | none | — |
| A-08 (Major) | Same reply: the iodine crystals differ from the literature pristine in ρ(T) and carry a 150 K kink. | yes (strongest reading in the block grants the difference, denies attribution; stoichiometry and growth route are uncontrolled, C-001) | none | — |
| E-06 (Major) | "We build on [15], which finds an in-plane to out-of-plane trend with lattice constant; and the magnetism of Cr2Se3 'remains debated' (p. 2)." | yes: [15]'s abstract gives in-plane anisotropy for Se in a calculation, whereas experiments on stoichiometric Cr2Se3 show the c-axis easy axis [C-003], repeated in the full text of C-001; the paper shows no pristine crystal of its own. Verdict Contradicted needs an opened source: C-001 (full text) and C-003 (abstract) | none | — |
| C-10 (Major, headline) | "The abstract says 'suggests', and p. 6 states that Joule heating and contact effects cannot be excluded." | yes (block and I-3: the abstract omits the caveat; the 3ω minimum is where heating predicts one). A headline judged Partially Supported must be Major by the rubric's headline rule. | none | The p. 6 caveat is the authors' answer, but the abstract and Sec. IV (p. 7, "Collectively, these results suggest …") carry the inference without it, so the exception in the rubric (conclusions that ignore the stated limitation) applies |
| D-04 (Major) | "'Consistent with', with the limitation stated in the next sentences (p. 6)." | yes, as for C-10 | none; severity kept: if D-04 is right, the headline C-10 must be weakened, and the paper's own caveat does not reach the abstract or F-01 | as for C-10 |
| D-01 (Major, headline) | "We never claimed a sharp coincidence: the anomaly is 'broader', the minimum 'shallow', and p. 6 says the difference between characteristic temperatures 'may partly arise from the broad nature of both features and the associated uncertainty'." | no: the review's narrower statement (a broad minimum within the broad window of the kink) is exactly what the claim says; the sharper claim it denies was not made | verdict raised to Supported, severity none, confidence Medium; the loose-coincidence caveat kept in the block, in I-2 and in section 9 | Sec. III D, p. 6 ("the broad nature of both features and the associated uncertainty in determining their characteristic temperatures"); Sec. IV, p. 7 ("the response near T* is broad"); Fig. 5a (plateau 125-215 K contains 150-162 K). The inference drawn from the coincidence is F-01's issue |
| F-01 (Major, headline) | "The text uses 'suggest', 'possible', 'compatible' throughout, and lists the contributors as possibilities (p. 7)." | yes (the block records this and that the abstract says "identify … Taken together"). Partially Supported headline: Major by rule. | none | — |

Severity re-rated from the rubric's tests alone: G-01 stays Critical (no narrower form of "tuning" survives without a controlled variable); A-08, E-06, D-04, C-10 and F-01 stay Major; D-01 withdrawn as above. No severity was lowered below the rule for a headline claim.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-01 was rated against a sharper claim than the paper makes; the paper itself states the breadth of both features | Verdict Supported, severity none, confidence Medium; defence-pass note added; I-2 retitled and reworded (now about F-01), section 9 row, Appendix A row; Group D summary counts | 03_scrutiny/group_D.md, 06_synthesis.md, claims.json | D-01 (F-01 loses its Blocked-by) | yes (Partially Supported/Major to Supported/none) |
| 2 | F-01 listed D-01 as Blocked by, which no longer applies | line removed | 03_scrutiny/group_F.md, claims.json | F-01 | no |
| 3 | The dρ/dT dependence of the 3ω signal was presented as resting on [C-011], whose abstract states only the heater-and-sensor principle | reworded as the review's own reasoning from the principle | 03_scrutiny/group_C.md (C-10), 03_scrutiny/group_D.md (D-04), 06_synthesis.md (I-3), citations.json (C-011 note) | C-10, D-04 | no |
| 4 | B-05 attributed the frequency-dependence test to the abstract of [C-012] | reworded; the abstract supports only that the dynamic approach is emphasised | 03_scrutiny/group_B.md, citations.json | B-05 | no |
| 5 | Ten references named in phases 1-6 had no entry in the citations table | added as C-015 to C-024 (unverified; [4] and [62] not found) | citations.json, 06_synthesis.md (Appendix B, Appendix C) | none | no |
| 6 | Draft statuses were all "unverified" although the sources had been opened | statuses set to confirmed after the checks in section 1; C-003 url given as the Crossref record actually read; notes updated | citations.json, 06_synthesis.md (Appendix B) | none | no |
| 7 | Appendix B printed "et al. et al." | table regenerated from `citations.json` | 06_synthesis.md | none | no |
| 8 | `run.json` `review.finished` | set to the date of the check (2026-12-19) | run.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error; the two over-attributions, C-011 and C-012, are reworded).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015 to C-024 (background references [3], [4], [17], [25], [39], [40], [41], [42], [44], [62]), resting statements are only the record-level remarks in the synthesis (sections 6 and Appendix C: [4] and [62] not found as printed, the notice on [25] not read; [41]/[42] and [40] not opened in F-02 and B-07). C-003, C-004 to C-014 are confirmed from abstracts only, and the synthesis keeps those statements at Medium confidence at most; the full text of Wu et al. (C-003) could not be opened, but the statement the Contradicted verdict of E-06 uses is also in the full text of C-001. Not checkable here: the Supporting Information (Figs. S1-S3), the paper's Elettra ARPES, and whether pristine crystals show a feature near 150 K.
