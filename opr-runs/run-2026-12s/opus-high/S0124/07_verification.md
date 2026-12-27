# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the paper and the method, but not the reasoning of Phases 0–6)
Web access: yes (api.crossref.org, api.openalex.org, arxiv.org; APS and Elsevier pages HTTP 403; link.springer.com and www.bipm.org not allowed in this session)

## 1. Sources

All 13 entries of the citations table were looked up by identifier with `scripts/verify_citations.py`: 13 match their Crossref record on first author, year and title (C-013 has no authors in the record). A search of every phase file found no outside source cited without an entry: the other paper references named in `01_checklist_and_references.md` are record checks of the paper's bibliography, not sources the review relies on. Abstracts were re-read through OpenAlex for all 13 in this phase, and each recorded quotation was compared with the abstract text: all are verbatim (C-002 with marked ellipses).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Nogués & Schuller, JMMM 192, 203 (1999) [59] | metadata | could not open | — | stays unverified; it supports only standard-practice statements (P-26, P-27, M-4) and E-08 (Minor) |
| C-010 | Demirci et al., J. Supercond. Nov. Magn. 25, 2591 (2012) [76] | metadata | could not open | — | stays unverified; used only in E-08 (Minor) and F-03's Literature line, on which no verdict rests |
| C-011 | Roy, Singh, Kumar, J. Mater. Sci.: Mater. Electron. 34, 762 (2023) [20] | metadata | could not open | — | stays unverified; B-06 (Major) rests on the paper's own Introduction (p. 1), not on [20] |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-012, C-013 (10 sources). C-012 and C-013 were record-only or unreached at the end of Phase 6; their abstracts were reached through OpenAlex in this phase and support the statements they are cited for, so they are now confirmed at abstract level. C-007, the only source under a Major finding (E-04, size estimate), could be read only as its abstract (APS 403); its quotation ("∼2 dyne-cm/cm² of interface") supports the comparison exactly. For C-004, D-01 attributed to it a statement (coupling strongest at sub-nanometre spacers) that the abstract does not make; the block was reworded so the source carries only the ≈ 1 nm period (correction 3). This is a wording repair, not a citation error, and the status stays confirmed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, C-06, C-11, I-2: missing magnetic Co per stack | 2.4, 3.1, 3.9, 2.4 nm | 2.43, 3.14, 3.89, 2.38 nm | 2tCo(1 − MS/M0), MS(175 K) = 558, 863, 961, 1253 (Table 1), M0 = 1422 | yes |
| C-06, M-3: fit of MS·tCo vs tCo at 175 K | M0 1434 ± 104, 2δ 1.51 ± 0.36 nm, 4δ ≈ 3.0 nm | 1433.8 ± 104.4; 2δ = 1.513; 4δ = 3.03 nm | least squares on (2, 1116), (4, 3452), (6, 5766), (10, 12530); SE of x-intercept = (sr/s)·√(1/n + (x0 − x̄)²/Sxx) = 0.431 × 0.839 = 0.36 nm | yes |
| C-04: refit at 300 K | M0 = 1427 ± 100 | 1431 ± 98 (own Fig. 7a reading 505/805/955/1235) | same fit | yes, within reading |
| C-06, I-2: Fig. 7a vs Table 1, 4 nm at 175 K | ≈ 814 vs 863 | ≈ 810 | Fig. 7a re-read: axis 400 → 1200 over 306 px; point 157 px above 400 | yes |
| E-09, I-5: thickness ratios and predicted shifts | 1.9, 3.7; ≈ 25 and ≈ 13 Oe; paper's 3.5, 7 fit a 1.15 nm top layer | 4.2/2.2 = 1.91, 8.2/2.2 = 3.73; 48/1.91 = 25.1, 48/3.73 = 12.9 Oe; 4.2/1.15 = 3.65, 8.2/1.15 = 7.13 | Table 1 ttop | yes |
| B-06, I-1: asymmetry with a Si/Co dead layer | ≈ 0.35 nm | 0.35 nm | tox − δ = 1.1 − 0.75 | yes |
| E-04, I-4: interfacial energy | ≈ 0.015 erg cm⁻² | 0.0150 erg cm⁻² | 48 Oe × 1422 emu cm⁻³ × 2.2 × 10⁻⁷ cm | yes |
| E-05, I-4: top-layer share, 4 nm stack | ≈ 40% | 40% | 2.2/(2.2 + 3.3) | yes |
| D-10, E-05, I-3, I-4, M-4: 4 nm loop at 175 K (Fig. 6a) | ≈ 85% reverses in one step between −0.8 and −1.4 kOe; M ≈ −830 at −1.4 kOe | M ≈ +560 at −0.8, ≈ −650 at −1.4, ≈ −730 at −1.5 kOe: ≈ 70% reverses between −0.8 and −1.4 kOe, ≈ 80% in one continuous step between −0.5 and −1.5 kOe, ≈ 82% at fields beyond −0.8 kOe | page 6 rendered at 600 dpi, panel cropped to `verify/fig6a_600.png`; blue pixels per row; x scale from the 0 and ±6 kOe positions, y scale 84.5 px per 250 emu cm⁻³; paper's crossings (−1.08, +1.18 kOe) reproduced | partly: the window and percentage were overstated; the conclusion (most of the moment, far more than the top layer's 40%, reverses at the enhanced field) stands. Corrected (correction 1) |
| D-10, I-3: 6 nm loop at 175 K | ≈ 85% at ≈ 0.4 kOe | ≈ 83% between −0.24 and −0.52 kOe | same method, red pixels | yes |
| B-03 (random) | 1.96 nm oxide, 1.11 nm Co | 1.957 nm; 1.112 nm | 1.2 nm × ln(1.76 × 70/30 + 1); ÷ 1.76 | yes |
| D-09 (random) | ln-interpolation 242/234/214/187 K; linear 245/245/226/193 K | 242.1, 234.4, 214.0, 186.8 K; 244.9, 244.6, 226.3, 193.2 K | HC(175 K), HC(250 K) from Table 1, 200 Oe crossing | yes |
| A-08 (random) | L0 = 5.8 nm | 5.77 nm | √(1.5 × 10⁻¹¹ / 4.5 × 10⁵) m | yes |
| C-10 (random) | 0.45 to −0.05 nm | 0.45, −0.05 nm | 2 − 0.75 − tox, tox = 0.8, 1.3 | yes |
| C-05 (random) | ≈ 1/20 of SE | 0.010/0.18 = 1/18 | — | yes |

## 3. Quotations

All 57 claim texts were matched mechanically against `paper_raw.txt` by `build_claims.py`: 55 exact, 2 as words only. Both were checked by hand. C-01 (Supported) differs only in the superscript layout of "emu cm−3". E-09 (Contradicted, Major) is verbatim; the page number "9" falls inside the sentence in the extracted text. Quotations from the paper inside the Major blocks were also checked by hand: the Introduction sentence in B-06 and I-1 ("the bottom layer grows on HF-etched Si, where Co–Si intermixing is expected [20]", p. 1), "which we take as sharp" (p. 4), the Fig. 7b caption "with tox = 1.1 nm" (p. 7), the Fig. 12 label "as for 3nm" (p. 10) and "can create" (Conclusion, p. 10). All verbatim and correctly located. None was mislocated.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. Every claim's verdict, severity, confidence and tier in its block, in Appendix A of the synthesis and in `claims.json` agree (57 rows compared by script), and the 15 headline claims in Section 9 match the registry. No discrepancy.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | The assumption is stated as an assumption and tested on two stacks; the 4 and 6 nm excesses may come from normalisation, not oxide. | yes: magnetometry cannot separate oxide from other inactive Co, so the stated test fails for the two stacks the conclusions use; the Conclusion asserts the asymmetry "in every stack" without the caveat | none | — |
| B-06 | "Which we take as sharp" is a stated assumption. | yes: the Introduction (p. 1) expects intermixing there, and the Conclusion and Table 1 use the assumption without caveat, so the rubric's cap for stated limitations does not apply | none | — |
| C-06 | "About 2.6 nm" is approximate, and the 2 and 10 nm stacks match it. | yes: they lack 2.4 nm; the fit itself gives 4δ ≈ 3.0 nm, and the 4 and 6 nm stacks lack 3.1 and 3.9 nm; the normalisation assumption is stated in Appendix C | none | — |
| C-08 | Follows from the layer model. | yes: blocked by B-04 and B-06 | none | — |
| C-09 | The oxide's 1.1 nm consumption is measured. | yes: on one stack; equating it with the layer difference needs B-04 and B-06 | none | — |
| C-11 | "Nearly constant" relative to 4–20 nm of Co. | yes: a 1.5 nm, non-monotonic spread exceeds the ±0.4–0.6 nm a 5% MS error would give | none | — |
| D-10 | At 175 K both layers are below their switching temperatures; a single broad step can contain two close coercivities. | partly: true for the 4 nm stack, whose step spans ≈ −0.5 to −1.5 kOe; not for the 6 nm stack, whose sharp step at ≈ 0.4 kOe excludes a layer with HC ≈ 200 Oe six kelvin below its 181 K step. The reply was added to the block and to I-3 | answered with evidence | — |
| E-04 | The paper itself says field-cooled loops would establish the sign and the pinning (Conclusion, p. 10). | yes: the abstract and Conclusion still state the pinning as established, and the 2 nm shift, the largest, is left open (p. 9) | none | — |
| E-05 | Néel coupling or an exchange spring makes the layers reverse together. | yes: listed as an alternative; then the layers do not switch separately (D-10), and the oxide alone does not explain the stack's HC. The re-read loop (≈ 80% beyond 0.8 kOe against a 40% top layer) keeps the argument | none | — |
| E-09 | A slip of "3 nm" for "4 nm"; with the 4 nm shift itself uncertain by up to 20 Oe, the corrected 25 Oe prediction is ≈ 15–35 Oe, not clearly incompatible with +7 Oe. | partly: the review called the corrected test a failure. The claim's own ratios and "within the field offset" are still inconsistent with Table 1, so Contradicted stands; the wording of E-09, F-02, F-03 and I-5 now says the corrected test is inconclusive and no longer supports the 6 nm case | answered with evidence (wording narrowed) | — |
| F-01 | The paper shows the oxide and lists other template differences. | yes: the Introduction's template differences (p. 1) are exactly the uncontrolled alternatives; no capped stack | none | — |
| F-02 | The picture predicts the number of steps per stack. | yes: acknowledged; the loops and E-05 do not fit | none | — |
| F-03 | 6 and 10 nm show no shift, as dilution predicts. | yes: observed; the mechanism's corrected test does not support it at 6 nm, and the 2 nm stack has the largest shift | none | — |
| F-05 | The Conclusion says "can create". | yes: the abstract's "produces" is what is judged; "can create" is named as the defensible form | none | — |

Re-rated on the rubric's tests alone, each of the 14 Major findings still requires a headline claim or substantial conclusion to be narrowed or given evidence it lacks, and none is answered by a caveat the paper states and keeps to. No severity or verdict was changed. No finding is Critical, and the one Contradicted verdict (E-09) rests on paper locations (Table 1, Sec. 2, pp. 9–10), not on an outside source.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 6a reading for the 4 nm loop at 175 K: "≈ 85% between −0.8 and −1.4 kOe", "≈ −830 at −1.4 kOe" overstated; re-read gives ≈ 80% in one step between −0.5 and −1.5 kOe, ≈ 82% beyond −0.8 kOe, ≈ −650 at −1.4 kOe | numbers corrected; argument unchanged | 00_extraction.md, 03_scrutiny/group_D.md, 03_scrutiny/group_E.md, 05_methods.md, 06_synthesis.md (I-3, I-4) | D-10, E-05 | no |
| 2 | D-10 did not consider that a broad single step can hide two close coercivities (4 nm) | defence added; the 6 nm loop named as the sharper test | 03_scrutiny/group_D.md, 06_synthesis.md (I-3) | D-10 | no |
| 3 | D-01 attributed "strongest at sub-nanometre thickness" to C-004, whose abstract gives only the ≈ 1 nm period | attribution narrowed; the rest attributed to the paper's own statement (p. 1) | 03_scrutiny/group_D.md, citations.json (note) | D-01 | no |
| 4 | E-08 attributed the 1/t_FM scaling to Meiklejohn–Bean ("textbook") without an opened source saying it | restated as the interfacial-energy relation ΔHEB = J/(MS·t_FM), with no attribution | 03_scrutiny/group_E.md | E-08 | no |
| 5 | The corrected dilution test was called a failure, though the 4 nm reference shift carries the same ≤ 20 Oe offset uncertainty (prediction ≈ 15–35 Oe) | reworded to "inconclusive; no longer supports the 6 nm case" | 03_scrutiny/group_E.md (E-08, E-09), 03_scrutiny/group_F.md (F-02, F-03 incl. Summary), 06_synthesis.md (Section 1, I-3, I-5) | E-09, F-02, F-03 | no |
| 6 | C-012 and C-013 listed as metadata/none, unverified; their abstracts are on OpenAlex | access set to abstract, status confirmed, quotation and URL added; A-03's "record only" removed; synthesis Section 6, Appendix B and Appendix C updated | citations.json, 03_scrutiny/group_A.md, 06_synthesis.md | A-03 | no |
| 7 | Appendix B still carried "statuses as left at the end of Phase 6" | replaced by the final statuses and a note on what rests on the unverified sources | 06_synthesis.md | — | no |
| 8 | run.json incomplete | finished, citation_verification, verification_context, phase 7 for the model entry | run.json | — | no |

Final sweep: no source was marked as an error in this phase, so no file uses one. A search of every phase file for C-009, C-010 and C-011 found them only where the text already says they were reached as records.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-009 (Nogués & Schuller [59]): the standard-practice items P-26 and P-27, M-4's list of what exchange-bias practice requires, the literature lines of E-04 and E-05 (which say it was not reachable), and E-08's basis (Minor).
- C-010 (Demirci et al. [76]): E-08's basis (Minor) and F-03's literature line.
- C-011 (Roy, Singh, Kumar [20]): B-06's literature line. The finding rests on the paper's own Introduction, not on this source.
