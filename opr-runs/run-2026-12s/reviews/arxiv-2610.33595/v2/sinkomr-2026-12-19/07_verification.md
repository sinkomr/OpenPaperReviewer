# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the review folder and the paper, but not the reasoning that produced them; model Claude Sonnet 5.5, reasoning effort not shown to this agent).
Web access: yes

## 1. Sources

`citations.json` holds all 16 outside sources cited in phases 1 to 6 (C-001 to C-012 as numbered in the synthesis; C-013 to C-016 were added in this phase for sources the scrutiny blocks name as "record only": [14], [52], [53], [76]). Other references of the paper that the blocks mention only as the paper's own citations ([55], [56], [58], [61]–[64], [66]–[74], [77]) are not entries: no statement of the review attaches to them. The `verify_citations.py` record lookup matched all 16 records (first author, year, title). No source was found misattributed, unsupported in a way the review had stated, or nonexistent. One identifier I first tried for C-004 belonged to a different paper (a superconducting-films paper, 15, 57); the record lookup by title gave the right DOI, 10.1002/sia.740150109, which is the one in `citations.json`.

Sources whose result is "could not open" or "opened, does not confirm what the review attaches" (all stay unverified):

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Tanuma et al. 2011 [47] | abstract (OpenAlex) | opened; abstract gives no λ value | none (not an error: the review used 1.0–1.3 nm as its own range) | stays unverified; A-07 is Supported on the paper's own arithmetic |
| C-006 | Biesinger et al. 2011 [48] | metadata | could not open (no abstract returned) | — | stays unverified; A-05 to A-07 do not rest on it |
| C-007 | El Khiraoui et al. 2008 [54] | metadata | could not open | — | benchmark label only (P-26); stays unverified |
| C-008 | Roy et al. 2023 [20] | metadata | could not open | — | A-09 rests on the paper's own two statements (Sec. 1, Sec. 3.1.3) |
| C-009 | Mamiya et al. 2005 [65] | abstract | opened; concerns superparamagnetic blocking distributions (valid if surface effects and interactions are negligible), not the field test of P-27 | none | stays unverified; D-05 is Minor |
| C-010 | Nogués and Schuller 1999 [59] | metadata | could not open | — | E-10 is Supported with Low confidence and says so |
| C-012 | Meiklejohn and Bean 1957 [60] | abstract | opened; "The effect occurs only below the Néel temperature" but no statement on simultaneous loss of coercivity enhancement and shift | none | stays unverified; E-10 stays Low |
| C-013 | Singh and Kumar 2022 [14] | metadata | could not open | — | B-07 rests on the paper's own Eq. (2) and values |
| C-015 | Sharma et al. 2007 [53] | abstract | opened; no statement on active volume against moment per atom | none | stays unverified; B-03 is Minor |
| C-016 | Demirci et al. 2011 [76] | metadata | could not open | — | E-05 is Minor |

Valid (opened and confirmed what the review attaches): C-001 (abstract; oscillatory coupling, period about 10 Å, weakest for 5d metals), C-002 (abstract), C-003 (full text, passages re-read), C-004 (abstract; uniform-overlayer method), C-011 (abstract; D⁶ law, maximum, 1/D fall), C-014 (abstract) (6 sources).

C-001 supports only part of B-11: the 1 nm cut-off that the claim states is not in the abstract. B-11 was therefore lowered from Supported to Partially Supported (Minor); see section 6.

## 2. Numbers

All recomputed by me from the paper's Table 1, Fig. 7a values and text; M0 = 1422 emu/cc throughout.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-07, I-1: overlayer thickness | 1.96 nm | 1.957 nm | 1.2 × ln(1 + 1.76 × 70/30) = 1.2 × ln 5.107 | yes |
| A-07: consumed Co | 1.11 nm | 1.112 nm | 1.957 / 1.76 | yes |
| A-07: sensitivity | d 1.3–2.7 nm, Co 0.7–1.5 nm | d 1.29–2.71, Co 0.73–1.54 | λ = 1.0–1.3 nm, oxide fraction 60–80% | yes (about −34%/+38% on d) |
| B-06: T_in = 2tCo(1 − MS/M0), Table 1 (175 K) | 2.43, 3.14, 3.89, 2.38 nm | 2.43, 3.14, 3.89, 2.38 | e.g. 4 nm: 8 × (1 − 863/1422) = 3.14 | yes |
| B-06: Fig. 7a at 300 K (503, 805, 952, 1233) | 2.59, 3.47, 3.97, 2.63 | 2.59, 3.47, 3.97, **2.66** | 10 nm: 20 × (1 − 1233/1422) = 2.658 | 10 nm slip of 0.03 nm; corrected, range now 2.4–2.7 |
| B-06: Fig. 7a at 175 K (558, 810, 960, 1255) | not tabulated | 2.43, 3.44, 3.90, 2.35 | same formula | consistent with the stated 3.1–3.5 nm for 4 nm |
| B-06: error margin | 3% of MS = 0.15 (4 nm), 0.25 nm (6 nm) | 0.15, 0.24 | 8 × 0.03 × 0.61 = 0.15; 12 × 0.03 × 0.68 = 0.24 | yes; excess over 2.6 nm is 0.5–0.9 and 1.3–1.4 nm |
| B-07: Eq. (2) fit to Fig. 7a, 300 K | M0 ≈ 1431, δ ≈ 0.80 nm; residuals +44, −6, −10, +3% | M0 = 1428, δ = 0.801; +44, −6, −9, +3% (residual = (data − fit)/data) | least squares of MS·tCo on tCo | yes |
| B-07: same, Table 1 values | +38, −3, −12, +3% | M0 = 1434, δ = 0.757; +37.5, −3.2, −11.6, +2.9% | same | yes |
| B-07: Eq. (2) with δ = 0.775 | 320 (2 nm), 1055 (6 nm) | 320, 871, 1055, 1202 | 1422 × (1 − 1.55/tCo) | yes |
| B-07: stack deficit under Eq. (2) | about 3.1 nm | 3.08–3.1 nm | 4δ = 4 × 0.77 (δ per interface, two layers) against 2 × 0.75 + 1.1 = 2.6 | yes |
| E-06: ratios of ttop | 1.9 and 3.7 | 1.909 and 3.727 | 4.2/2.2 and 8.2/2.2 (Table 1) | yes |
| E-06: predicted shifts | 25 and 13 Oe | 25.1 and 12.9 Oe | 48/1.909 and 48/3.727 | yes |
| E-06: paper's 3.5 and 7 follow from a 3 nm stack | ttop about 1.2 nm | 4.2/1.15 = 3.7, 8.2/1.15 = 7.1 | ttop(3 nm) = 3 − 0.75 − 1.1 = 1.15 | yes |
| C-02, I-5: 1.32 in D | 1.32⁶ = 5.3, 1.32² = 1.7, 1.32^1.5 = 1.5 | 5.27, 1.74, 1.52 | 6.57/4.98 = 1.319 | yes |
| C-02: HC ratio | 4.7 | 4.725 | 1134/240 | yes |
| C-02: L0 | 5.8 nm | 5.77 nm | √(1.5×10⁻¹¹ / 4.5×10⁵) m | yes |
| C-02 reply added here: pairwise D | — | 1.048⁶ = 1.32; lateral grains (4.7/3.3)² = 2.03, ⁶ = 8.3 | D 5.22/4.98; TEM 4.7/3.3 | new, checked |
| C-03: top-layer share (4 nm) | 40% | 40% | 2.2/(2.2 + 3.3) | yes |
| D-06: HC = 200 Oe temperatures | 242, 234, 214, 187 K (log), 245, 245, 226, 193 K (linear) | 242.1, 234.4, 214.0, 186.8; 244.9, 244.6, 226.3, 193.2 | interpolation of HC between 175 and 250 K (Table 1) | yes |
| D-06: distances to steps | 7; 1 and 29; 35 and 30; 16 K | same | against 248; 236 and 206; 246 and 181; 171 K | yes |
| A-03: XRR deviations | +2.1 (23%), +3.1 (24%), +0.9 (5%), −0.4 nm (−2%) | 2.1 (23.3%), 3.1 (23.8%), 0.9 (5.3%), −0.4 (−1.6%) | measured − nominal, Fig. 3 table | yes |
| B-09: ttop(2 nm) | 0.15 nm | 0.15 nm | 2 − 0.75 − 1.1 | yes (uncertainty ±0.4 nm or more, as stated) |

Values read off figures that findings rest on, checked on re-rendered images (300 dpi, Fig. 6 crop, and the page images):
- Fig. 7a, 4 nm stack at 175 K: marker at about 810 emu/cc (gridlines 800 and 1000); Table 1 says 863. Agrees with the review. The 175 K loop in Fig. 6a reaches about 857 at 6 kOe and the 300 K loop of Fig. 6c about 860 (against 805 in Fig. 7a), so Table 1 matches the loops and Fig. 7a is the odd one: the 6% disagreement is real. With either value T_in of the 4 nm stack is above 2.6 nm (3.14 or 3.44), so B-06 does not depend on which is right.
- Fig. 6a, 4 nm loop at 175 K: one continuous rise from about −800 to +700 emu/cc between about −1.7 and −1.0 kOe (left branch) and +0.9 and +1.4 kOe (right branch), with no plateau between: one broad step. From pixel positions, branch crossings at M = 0 give HC ≈ 1.13 kOe and a displacement of the loop centre of about +44 Oe, matching Table 1 (1134 Oe, +48 Oe).
- Fig. 9b: the 4 nm ZFC curve rises in two steps of about 48% and 52% of the total rise (plateau between the steps at about 70 of 147 plot units), against 40/60 for the layer moments of Table 1; Fig. 9c: the 6 nm rise spans about 100–300 K with two broad humps; Fig. 9a, d: one step. As stated in D-02, D-03, D-08.
- Fig. 11 values at 380 K: about +18 Oe (2 nm) and +9 Oe (4 nm), consistent with "9–18 Oe" in E-02.

## 3. Quotations

- The 49 claim texts in the registry were matched against `paper_stream.txt` by `build_claims.py`: 49 exact, 0 as words only, 0 not found. (This count includes the C-02 text I replaced, below.)
- Every other quotation in the scrutiny blocks, methods and synthesis was matched mechanically (22 candidates flagged by a pairing-sensitive pass). Most were artefacts of the quote parser (text between two quotations). By hand: "3.5 and 7 times thicker than that of the 3 nm stack" is verbatim apart from a page number at the page break; "interfacial disordered spins" is the title of an outside source, not a quotation from the paper. Three were not verbatim and were reworded: A-09 ("do not show the Si/Co interface" → the paper's "but not the Si/Co interface"), D-05 summary ("reversal of a remanent state") and F-03 summary ("interface chemistry controls"); none belonged to a verdict's basis.
- Quotations in the Major findings (e.g. "which we take as sharp", "we assume that they carry a similar oxide", "Which step belongs to which layer cannot be decided from these data", "should be checked against capped references", "a native oxide can create") all matched.
- Claim text of C-02 was not what the block judged: the registry quoted the premise ("whereas HC at 175 K varies almost fivefold and non-monotonically", which is true: 4.7×) while the verdict Unsupported was about the inference "The grain size does not account for this behaviour." I replaced the registry text with that sentence (verbatim, Sec. 3.2.2, p. 7) and kept the premise in the location line. Logged in section 6.

## 4. Consistency

All 49 claims have the same tier, verdict, severity and confidence in their scrutiny block, in the synthesis Appendix A table (compared row by row by program) and in `claims.json` (built from registry and blocks with `build_claims.py --write`). The headline rule holds (no headline claim is Unsupported or Contradicted; the seven headline claims with partial support are Major); no Supported claim carries a severity; no blocked claim is Supported. The 13 Critical/Major claims (A-06, A-08, A-09, B-06, B-07, B-08, C-02, D-08, E-03, E-08, F-01, F-02, F-03) are all named in the headings of synthesis issues I-1 to I-5. The nine headline claims in registry and synthesis section 9 are the same nine. No Critical verdict exists. Both Contradicted verdicts (B-06, E-06) have a basis in the paper's own values (Table 1, Fig. 7a, Fig. 6c, Sec. 3.2.1; Table 1, Sec. 3.2.3), and no verdict stronger than Unsupported rests on an unverified source. The Major findings that cite an outside source (C-02, F-03, E-08: C-003) rest on a source opened in full, and the finding does not need it for its main point (the paper gives no model).

Differences found: none between block, table and claims.json before my changes. The only verdict change is B-11 (section 6), applied to the block, the Group B counts, the table and claims.json. Not enforced by the scripts, and not changed: five non-headline blocks are longer than the rubric's 350-word limit (B-06 412, B-07 397, C-02 540, C-03 407, E-03 448 words; A-08 is at 341 after I trimmed my own addition); no headline block exceeds 600 words.

## 5. Defence pass

Severity was re-rated on the rubric's tests alone, and it stays as given for all 13. The review is attached as I-1 to I-5.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-06 (headline, Partially Supported, Major) | Fig. 5a shows the oxide below detection after 45 s and through Ir and bottom Co; "all stacks were stored and handled in the same way" | yes, I-1: Co 2p species only, no O/Si/C trace, one stack | none | — |
| A-08 (Unsupported, Major) | It is stated as an assumption ("we assume"), justified by identical storage, and tested against the magnetization, where the 2 and 10 nm stacks both lack about 2.6 nm | partly: the review showed the test cannot separate oxide from dead layer, but did not say why the paper's own admission does not cap it at Minor | answered with evidence (added to A-08 block and I-1) | the assumption is carried as a result: "the two magnetic layers thus differ in thickness by tox ≈ 1.1 nm in every stack" (Sec. 3.2.1, p. 7); "In every stack, about 2.6 nm of Co is magnetically inactive" (Sec. 3.2.3, p. 10); abstract "about 1.1 nm smaller" |
| A-09 (Unsupported, Major) | The sharp Si/Co interface is stated openly as an assumption | partly: the review quoted the contradiction with Sec. 1 | answered with evidence (added to A-09 block) | same passage; Sec. 1, p. 1 "Co–Si intermixing is expected [20]" |
| B-06 (Contradicted, Major) | The paper checks only the 2 and 10 nm stacks ("consistently, the 2 and 10 nm stacks both lack..."); the line of Fig. 7c is linear; MS has a reading error | yes: per-stack T_in with the paper's M0, a 3% error is 0.15–0.25 nm against an excess of 0.5–1.4 nm, and the claim is also made for "each stack" and "every stack" (Sec. 3.2.1, 3.2.3, Conclusion "nearly constant ... from each stack") | none | — |
| B-07 (Unsupported, Major) | δ comes from a fit, tox from XPS, and the sharp Si/Co interface is stated | yes (blocked by A-09; Eq. (2) gives 4δ ≈ 3.1 nm; fit residuals) | none | — |
| B-08 (headline, Partially Supported, Major) | The difference is just tox once the equalities are stated; the equalities are ordinary | yes, I-2: the equalities are untested and the introduction says the opposite for Si/Co | none | — |
| C-02 (Unsupported, Major) | D rises only 4.98 → 5.22 nm between the 2 and 4 nm stacks while HC rises 2.5 times, which no D^n law with n ≤ 6 gives; and the model puts the maximum near D = L0 | not fully: the review used the end-point ratio 1.32 only | answered with evidence (reply added to C-02 block and I-5): the reply holds for the paper's D values, but D is an out-of-plane composite-peak width without uncertainty and the lateral grain sizes (3.3 and 4.7 nm, 42% apart) were measured only for the 2 and 6 nm stacks, so the dismissal of grain size is narrowed, not shown; Major kept because F-03 (headline) must be narrowed | Sec. 3.1.2, p. 3 ("GIXRD mainly measures the out-of-plane size of coherently diffracting domains, whereas plan-view HRTEM measures the lateral grain size") and Table 1 |
| D-08 (headline, Partially Supported, Major) | Two steps for comparable moments and one step when one layer carries most of the moment is what the layer picture predicts; the paper admits only which step is which layer is undecided | yes, I-3 (post hoc explanation of the single steps; 48% against 40/60; alternatives); its summary line overstated what the paper says and was corrected | wording corrected, verdict and severity kept | "The two layers switch separately when both carry a comparable moment (4 and 6 nm)" (Conclusion) is stated as a result, not as a limitation |
| E-03 (Unsupported, Major) | The shift vanishes with the HC enhancement between 175 and 250 K, as exchange bias near a blocking temperature does, it exceeds the 20 Oe offset, and the paper concedes that field-cooled loops would settle it | partly: the concession was not named | answered with evidence (added to E-03 block and I-4) | the concession ("Field-cooled loops would also establish the sign of the bias and the oxide pinning in the present stacks", Conclusion) coexists with "The loop shifts arise from exchange coupling..." (Sec. 3.2.3) and "the antiferromagnetic oxide pins the metallic Co" (Conclusion), so it is not a limitation the conclusions respect |
| E-08 (headline, Partially Supported, Major) | The text says "tentatively" for the coercivity | yes (C-03, E-03 blocks; I-4) | none | the abstract and Conclusion say "pins", without "tentatively" |
| F-01 (headline, Partially Supported, Major) | The Conclusion itself says "should be checked against capped references" | yes (F-01, F-02 blocks; I-3) | none | title, abstract ("We show that") and first sentence of the Conclusion ("governs their magnetization reversal") assert the cause |
| F-02 (headline, Partially Supported, Major) | The Conclusion says "can create", a generic statement | yes (F-02 block names the difference between "produces" and "can create") | none | abstract final sentence "A native oxide produces ..." |
| F-03 (headline, Partially Supported, Major) | HC is "tentatively" and "more likely" attributed to interfaces; grain size "may add a minor effect" | yes (F-03 block; I-5) | none | Sec. 3.2.3, p. 10, "Interface chemistry thus controls the thickness dependence; ... plays at most a secondary role" is stated without a hedge |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The registry text of C-02 was the true premise ("HC ... varies almost fivefold"), while the verdict Unsupported was about the inference | Registry text replaced by "The grain size does not account for this behaviour." (verbatim); premise moved into the location line; block claim line and Appendix A row changed | 02_claims_registry.md, 03_scrutiny/group_C.md, 06_synthesis.md | C-02 | no |
| 2 | B-11 was Supported although the 1 nm cut-off it states was not in the abstract opened (C-001) | Partially Supported, Minor, Medium; block, Group B counts (4 Supported, 5 Partially Supported), Appendix A row and a bullet in section 4 changed | 03_scrutiny/group_B.md, 06_synthesis.md | B-11 | yes: Supported → Partially Supported (Minor) |
| 3 | The D-08 summary said the paper "says they cannot be assigned to layers"; the paper says which step belongs to which layer cannot be decided | Summary line corrected | 03_scrutiny/group_D.md | D-08 | no |
| 4 | B-06 table: 10 nm at 300 K given as 2.63, recomputed 2.66 nm; ranges 2.4–2.6 and 3.9 | Corrected to 2.66, 2.4–2.7 and 3.9–4.0 in the block, in A-08 and in I-2 | 03_scrutiny/group_A.md, group_B.md, 06_synthesis.md | B-06, A-08, B-07 | no |
| 5 | Three phrases in quotation marks were not verbatim | Reworded (A-09, D-05 summary, F-03 summary) | 03_scrutiny/group_A.md, group_D.md, group_F.md | A-09, D-05, F-03 | no |
| 6 | Defence pass: replies not yet answered | Added the passages named in section 5 to A-08, A-09, C-02, E-03 and to I-1, I-4, I-5 | 03_scrutiny/group_A.md, group_C.md, group_E.md, 06_synthesis.md | A-08, A-09, C-02, E-03 | no |
| 7 | Access levels and statuses of sources from Phase 1–6 were "record only" although abstracts can be opened; four sources named in blocks had no citation id | citations.json written from what was opened in this run: C-004 and C-011 confirmed (abstract), C-014 added and confirmed, C-005, C-009, C-012, C-015 opened but unconfirmed, C-006, C-007, C-008, C-010, C-013, C-016 record only. Text on these sources updated in A-07, B-03, B-07, B-12, C-02, E-05, F-03 blocks, ref_45, ref_47, ref_59, synthesis sections 6, Appendix B (rows added and changed) and Appendix C | 03_scrutiny/*, 04_references/ref_45.md, ref_47.md, ref_59.md, 06_synthesis.md, citations.json | A-07, B-03, B-07, B-12, C-02, E-05, F-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was found in error). Phase 1 (`01_checklist_and_references.md`) and Phase 5 (`05_methods.md`) still list C-004 and C-011 among benchmarks that "could not be opened" or are "record only"; they describe the state at the time of those phases and were left as written; citations.json and the synthesis carry the current state.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (λ ≈ 1.2 nm behind A-07; the review's own sensitivity range was used and A-07 does not depend on it), C-006 (Co²⁺ assignment, A-05 to A-07, Medium confidence), C-007 (P-26 benchmark label only), C-008 (A-09, which rests on the paper's own statements), C-009 (D-05, Minor), C-010 and C-012 (E-10, Supported with Low confidence; E-03 and E-08 rest on the paper's data), C-013 (B-07, rests on Eq. (2) and the paper's values), C-015 (B-03, Minor), C-016 (E-05, Minor). No Critical severity exists and neither Contradicted verdict (B-06, E-06) rests on an outside source. Limits that remain: publisher pages for [33] and [75] returned HTTP 403 and no publisher page was opened for the other sources, so all of them were read at abstract (OpenAlex) or record level only; 1 nm cut-off of [33] and the L0 formula of [45] were not seen; the figure values are read from images, with reading uncertainty of a few percent.

For the run record (not edited by me): review.citation_verification must be `partial` (citations.json has 6 confirmed sources and 10 unverified); `paper.supplementary_provided` is `true` in run.json while the review states that no supplementary material exists; the model list has no entry for phase 7.
