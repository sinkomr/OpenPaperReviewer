# Verification log

Done in a fresh context: yes (a separate agent that had the skill folder, the paper text and images and the review folder, and had not seen how the review was produced)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Sandve et al., PLoS Comput. Biol. 9, e1003285 (2013) | abstract | error (attachment too strong) | unsupported | The C-03 scrutiny block listed C-005 beside the requirement that a timing comparison state hardware, scope and setup time, and in its Basis. The abstract says only that papers should give a protocol clear enough to repeat an analysis. Removed it from the C-03 Basis and labelled the requirement as the reviewer's judgement. Status `corrected`. The checklist and methods already used it only for the general principle. |

Valid: C-001, C-002, C-003, C-004, C-006 (5 sources). All six records were looked up with `verify_citations.py` (6 matches; C-001's title is flagged only because the record's title carries MathML). All six abstracts were re-opened at `api.openalex.org/works/doi:<doi>` in this run and each recorded quotation is verbatim (C-001 only drops the LaTeX markup around "94 GPa" and "153 GPa"; C-005 drops the trailing "[4]"). Full text could not be reached for any of them (C-001 is closed access; the publisher page returned HTTP 403), so all access levels stay `abstract`.

Two statements in the review went beyond what the C-001 abstract says and were patched (Section 6, corrections 5 and 6).

The paper's other references [1], [3]–[7] were not relied on for any verdict. Their records were re-checked with `verify_citations.py` (6 matches), so the statement "records match" holds, but they were not opened. They have no entry in `citations.json`. The one place the review says anything about them beyond the record, "the components are standard" in A-01, is now labelled as general knowledge.

## 2. Numbers

Recomputed from the paper text, with Python.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, synthesis | 84.0%; 90.0%; 1437 | 83.97%; 90.02%; 1437 | 14 395/17 143; 12 958/14 395; 14 395 − 12 958 | yes |
| D-03, D-04 | 1437 + 1569 = 3006 | 3006 | sum | yes |
| D-02 | 6626 + 6330 = 12 956, not 12 958 | 12 956 | sum | yes |
| B-01 | 22 × 56 = 1232 ≠ 1288; 1288 = 23 × 56 | 1232; 23.0 | 1288/56 = 23 | yes |
| B-01 | 40.4 keV | 40.44 keV | 12.398/0.3066 | yes |
| B-03 | 48/1288 = 3.7% | 3.727% | | yes |
| B-04 | ≈ 4.0 mm / 30 nm ≈ 1.3 × 10⁵ | 1.34 × 10⁵ | 4.01 × 10⁻³ m / 3 × 10⁻⁸ m | yes |
| C-01, I-1 | 2θ = 8.0°, 11.3° → q = 2.86, 4.04 Å⁻¹ | 2.859; 4.035 | q = 4π sin(θ)/λ, λ = 0.3066 Å | yes |
| A-01 (recalled W EOS, BM3, a0 = 3.165 Å, K0 = 295 GPa, K0' = 4.3) | (110)–(420) at 15 GPa: 2.85, 4.03, 4.94, 5.70, 6.37, 6.98, 7.54, 8.06, 8.55, 9.01 | 2.85, 4.03, 4.94, 5.70, 6.37, 6.98, 7.54, 8.06, 8.55, 9.02 | solved P(V) = 15 GPa for a, q = 2π√(h²+k²+l²)/a | yes (last line differs by 0.01, rounding) |
| E-02 / D-05 | At 50.7 GPa expected 2.93, 4.15, 5.08, 5.86, 6.56, 7.18, 7.76, 8.29, 8.79, 9.27; observed 1.0 ± 0.1% lower | 2.93, 4.15, 5.08, 5.86, 6.56, 7.18, 7.76, 8.29, 8.80, 9.27; offsets −0.85 to −1.09% | same model | yes |
| E-02 | Sensitivity: K0 = 310, K0' = 4.0 moves q by under 0.01 Å⁻¹ | max shift 0.009 Å⁻¹ at 50.7 GPa; mean inferred pressure 37.8 vs 36.8 GPa | | yes |
| E-02 | Bulk modulus 470–500 GPa at 40–50 GPa | 459 (40 GPa), 478 (45 GPa), about 497 (50 GPa) | −V ΔP/ΔV on the model | yes, within rounding |
| E-02 | Tungsten pressure about 36 GPa (±3 from reading, ±2 from EOS), a gap of about 14 GPa; about 30% of 50.7 GPa | per-line pressures 35.3–38.6 GPa, mean 36.8 GPa; gap 13.9 GPa; 27% | invert the model for each of the ten observed q | yes. If all ten readings shared one systematic offset of ±0.03 Å⁻¹ the mean would span 30–44 GPa, so the gap would still be at least 7 GPa. The qualitative statement (a large divergence) does not depend on the recalled parameters |
| E-02 | "labelled as recalled and unverified" | | | yes: A-01, E-02, synthesis Section 2 and Appendix C say the parameters were recalled and not verified; the full text of [8] is closed access and could not be opened |
| Fig. 4a (D-03) | Recovered peak at q ≈ 5.00, 0.07 Å⁻¹ above W(211) at 4.93, about one peak width | circle at 5.01; triangle and peak maximum at 4.93; FWHM of the (211) peak about 0.065 Å⁻¹ (14 px) | pixel measurement of `fig4a.png` | yes |
| Fig. 4b/4c calibration | 4c: q = 9…2 at y = 88…701 px; 4b: q = 10…2 at y = 124…655 px | 4c ticks found at 88, 175, 263, 350.5, 438, 525.5, 613, 701; 4b ticks at 124, 257, 389.5, 522, 655 | tick detection by dark pixels left of the axis spine | yes |
| Fig. 4c, five points at 50.7 GPa | q = 5.81, 6.50, 7.69, 8.73, 9.21 | 5.81, 6.50, 7.69, 8.73, 9.21 (x position gives 50.7 GPa from the x ticks) | marker centroid, independent pixel read | yes |
| Fig. 4b, assigned W at 50.7 GPa | 5.80, 6.50, 7.68, 8.70, 9.17 (ten lines 2.90 … 9.17) | 5.80, 6.50, 7.68, 8.70, 9.18; the other five 2.90, 4.11, 5.03, 7.11, 8.21 | marker centroid | yes (9.17 vs 9.18) |
| D-03, D-05 | 38 cluster markers; about 30 within 0.04 Å⁻¹ of an assigned-tungsten marker at the same pressure | 38 coloured markers; 29 within 0.04, 31 within 0.05, 33 within 0.07 | nearest W marker at the same pressure (±0.5 GPa) | in part. The review gave "30 of 38"; the independent count is 29–31 depending on the cut-off. The text now says "about 30 of 38 (29–31 depending on the cut-off)" |
| D-05 | 24 of 26 at ≥ 17 GPa | 24 of 26 within 0.04 (25 within 0.05) | | yes |

## 3. Quotations

All 27 claim texts were compared with the paper text (`build_claims.py --paper`: 22 exact, 5 not matched). The five unmatched ones were checked by hand against `paper.txt` and `paper_raw.txt` and are verbatim and correctly located: A-01 and D-05 and C-01 ("sample-/associated" split across a line), E-01 ("diffraction-/derived" split across a line; the raw text joins it as "diffractionderived"), A-03 (sentence runs across the page 3 to 4 break, with Fig. 2 in between; "intensity." continues on p. 4). A-02 matched with the equation elided by "…".

The other quoted phrases in the synthesis, scrutiny blocks and methods file were also compared with the paper text. Four were not verbatim and were corrected: "not crystallographic identifications" (paper: "not as crystallographic identifications" in Sec. 2.4), "physically meaningful residual features" (paper: "the residual features are physically meaningful"), "a 28-frame subset" (paper: "smaller 28-frame subset" / "28-frame UOTe subset") and "therefore ... rejection of coincidences" in E-03 (a paraphrase placed in quotation marks). A phrase in quotation marks in F-06 ("no tool does series-level phase tracking") was a paraphrase and was reworded without quotation marks. Locations (page, section) of the quoted passages were spot-checked and are right.

## 4. Consistency

Verdict, severity, confidence and tier of all 27 claims were compared between the scrutiny blocks (via `claims.json`, built by the script), the Appendix A table of the synthesis and the headline table of Section 9: no differences. Counts: 7 Supported, 14 Partially Supported, 4 Unsupported, 2 Cannot Evaluate; 6 Major, 14 Minor, 7 none; 8 headline claims. No headline claim breaks the headline rule (no Critical; Major where a narrower form stands). The synthesis header "Citation verification: all" matches `run.json` and the status values in `citations.json` (5 confirmed, 1 corrected).

## 5. Defence pass

Severity re-rated on the rubric's tests alone.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (Major) | Sec. 3.2 and the Fig. 3 caption say the panels "identify the same sample reflections at the same pressures"; Sec. 3.2 presents it as "a direct visual comparison" on "a smaller 28-frame subset" used "only to test whether the automated workflow recovers the same experimentally relevant reflections"; the panels do show the same peak positions. | yes, C-01 block and I-1: no markers or lists, the same patterns processed twice would look alike, nothing above 9.8 GPa, no held-out data; the narrower form is stated. | none (Major stands) | — The scope statement in Sec. 3.2 is a stated limitation of Fig. 3, but the Abstract and Sec. 5 state agreement for the whole series ("recovered the sample-associated reflections identified in the original manual analysis"), so the limitation is not carried into the conclusions. A narrower form (eight patterns below 10 GPa look alike) stands, which is Major, not Critical. |
| C-02 (Major) | Sec. 3.2 and Sec. 5 report the agreement as an outcome of the authors' own comparison with their prior manual selection; a frame selection is binary and "the same" is a plain summary. | yes: no frame list, counts or metric; Fig. 3 is not a frame-selection result; 48 of 1288 not attributed (B-03). | none | — No passage gives a frame-level count. Narrower form stands (Fig. 3 subset), so Major. |
| C-03 (Major) | A first-hand statement of effort is the usual evidence for a workload comparison; Sec. 3.1 says the dataset was chosen as the regime where manual screening is "most costly", so the paper does not claim it as typical; Sec. 3.5 says the SeriesXRD analysis is the "corresponding" one. | yes: no timings, hardware or breakdown; setup and tuning not counted; best-case selection noted. | none, but wording lowered in strength: "compares different scopes" (heading I-3, C-03 summary, Topic 7) was more than the paper allows, since Sec. 3.5 does call the two analyses corresponding. Now "may compare different scopes", and the C-03 summary names only what is missing. Also removed C-005 from the Basis (Section 1). | — The best-case statement in Sec. 3.1 limits how far the figure generalises; it does not supply timings. A headline claim lacking its evidence but standing in a narrowed form is Major by the rubric. |
| D-03 (Major) | Fig. 4a shows an automatically refitted peak next to W(211) on a frame where 94% of intensity is accounted for; "obscured by known phases" means exactly that the new peaks are near known lines; the count is an output count, not a claim that each is a sample reflection. | yes: the example sits one peak width (verified, FWHM about 0.065 Å⁻¹) from the assigned line on the shoulder of a derivative-shaped residual; no injection test or comparison with a known weak reflection; the narrower form (the refit returned 1569 additional detections) is stated. | none | — Fig. 4 caption: "re-fitting the residual recovers weak reflections that overlap stronger contributions", stated without a hedge, and Sec. 5 repeats it. Narrower form stands, so Major. |
| D-05 (Major) | The paper calls the groups "candidate sample or unknown-phase features, not as crystallographic identifications" (Sec. 2.4, Fig. 4 caption) and Sec. 4 asks for a conservative reading; by the paper's own design a recovered peak lies near a known line, so a coincidence in q with tungsten is expected and does not make a cluster spurious. | yes: the hedge concerns what the clusters are (sample or unknown phase), not whether they are leftovers of tungsten; "unexplained" in the Abstract and Sec. 5 is not hedged; coincidence is within 0.01–0.03 Å⁻¹ for the five points at 50.7 GPa; a q ≈ 5.0 Å⁻¹ track stays nearly flat while W(211) moves; no cluster is tied to a UOTe reflection. | none | — The hedges in Sec. 2.4 and Sec. 4 are limitations the paper states, but they do not cover the point raised, and the Abstract and Sec. 5 go on to speak of "coherent unexplained reflections". Narrower form (the software groups co-occurring residual peaks) stands, so Major. The reply that coincidence is expected is partly right: it is why the review says the clusters are not shown to be unexplained, not that they are wrong. |
| D-06 (Major) | "Tractable" is shown by the reduction of 1288 frames to 187 tracks and 22 clusters; the record is a described software feature (Secs. 2.2, 3.5); the clusters are hedged as candidates. | yes: blocked by D-05; no example of the record shown; assignments are only tungsten and neon. | none | — Sec. 3.3 numbers support "tractable". The phrase "coherent unexplained reflections" inherits D-05. Major stands as a headline summary claim that must be narrowed; the review does not count it as a separate problem (I-2 covers D-03, D-05 and D-06 together). |

No verdict or severity was lowered or raised.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "same peak positions and relative heights at all eight pressures" overstated: positions agree, relative heights are broadly similar but not identical at 1.0–3.9 GPa (different scaling and clipping) | Wording softened | 03_scrutiny/group_C.md, 06_synthesis.md | C-01 | no |
| 2 | "30 of 38" cluster markers within 0.04 Å⁻¹ of assigned tungsten: the independent re-measurement gives 29 (≤ 0.04), 31 (≤ 0.05) | "about 30 of 38 (29–31 depending on the 0.04–0.05 Å⁻¹ cut-off)" | 03_scrutiny/group_D.md (two places), 06_synthesis.md | D-03, D-05 | no |
| 3 | Four quotations from the paper not verbatim, one paraphrase in quotation marks (Section 3) | Quotations corrected or quotation marks removed | 06_synthesis.md, 03_scrutiny/group_C.md, group_E.md, group_F.md | C-01, F-02, E-03, F-06 | no |
| 4 | C-005 attached to the requirement that a timing comparison state hardware and scope; the abstract supports only the general repeatability principle | Removed from the C-03 Basis; requirement labelled as reviewer's judgement; citation status `corrected`, error `unsupported`; Appendix B shows `corrected` | 03_scrutiny/group_C.md, citations.json, 06_synthesis.md | C-03 | no |
| 5 | E-01 said the title's "above 94 GPa" "refers to the range for Ta, Au, Pt": an unverified reading of the title | Now states what the abstract says (94 GPa for Ta, Au, Pt; 153 GPa for Al, Cu, W) and that it does not say how these fit the title | 03_scrutiny/group_E.md, 04_references/ref_8.md | E-01 | no |
| 6 | I-3 heading, C-03 summary and Topic 7 said the two efforts "cover different scopes" as a finding; Sec. 3.5 calls the analyses "corresponding", and the review only shows differing wording | "may compare / may differ"; C-03 summary now lists what is missing | 06_synthesis.md, 03_scrutiny/group_C.md, 05_methods.md | C-03 | no |
| 7 | A-01 said the components "are standard" with no marker that [4]–[7] were not opened | Labelled as general knowledge, records only | 03_scrutiny/group_A.md | A-01 | no |
| 8 | `claims.json` rebuilt with `build_claims.py --write` after the block edits | script output | claims.json | C-03 summary | no |

Statements checked and left unchanged: Fig. 3's two panels show the same peak positions at each of the eight pressures, and neither panel, nor the caption, marks peaks, phases or reflections (confirmed on the 300 dpi crops and page 7); the left Fig. 3 axis "2θ" has no unit and the right has "(degrees)"; patterns at 1.0 and 1.5 GPa lie below the stated 3.5 GPa minimum. The statement that the strongest Fig. 3 peaks are "probably" tungsten (110) and (200) is hedged and rests on Fig. 4b positions, not on the recalled EOS.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error: C-005 appears only as support for the general repeatability principle (checklist P-28, Topic 7 of the methods).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none by status. Limits that remain: every outside source was read at abstract level only. The tungsten EOS parameters used for the Fig. 4b estimates (A-01, E-02) are recalled and unverified because the full text of [8] is closed access, so the E-02 estimate of about 14 GPa stays Low confidence. The paper's references [1], [3]–[7] were checked for their records only and no verdict rests on them. The code repository and dataset were not reachable, and the supplementary material was not supplied.
