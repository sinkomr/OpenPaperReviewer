Done in a fresh context: yes

# Verification log

Context: a separate agent that had the phase files, the paper and the work folder, but not the reasoning that produced them.
Web access: yes (arxiv.org, export.arxiv.org, api.crossref.org, doi.org; zenodo.org blocked; nature.com redirects to a login)

Mechanical checks, run first: `verify_citations.py` on `citations.json` (9 of 9 records match on first author, year and title; no correction or retraction reported); `build_claims.py --paper paper_raw.txt --write` (49 of 53 claim texts found exactly, 4 for a hand check, 0 problems). After the corrections below, `build_claims.py --write` was run again (same result).

## 1. Sources

Every outside source cited in phases 1 to 6 has an entry in `citations.json` (C-001 to C-009); a search of all phase files for citation ids, DOIs, arXiv identifiers and URLs found no outside source missing from the table (the other identifiers found are the paper itself, its code repository, and its own references [9], [15], [16], whose entries are C-006, C-009 and, for [16], the original source C-003). The paper's own references checked only by record in Phase 1 ([5]–[8], [17]–[31]) are the paper's bibliography, not sources the review relies on for a verdict.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Dong et al., npj Comput. Mater. 7, 74 (2021) (paper's ref [15], PQ-Net) | metadata | could not open | — | keep as unverified; no verdict rests on it (used only in the Phase 4 note on ref [15]) |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources).

What was opened in this phase. Sources behind Major findings: C-004 and C-005 (behind F-02) re-downloaded from arXiv as full text; neither contains a QNN, pre-training or fine-tuning ("neural network" occurs once in C-004, in its survey of methods for classical dynamics; `04_references/ref_10.md` corrected to say so). C-008 (behind F-02, Topic 1), C-001 (behind F-06, F-08) and C-002 (behind F-03) re-read at the recorded abstract level (arXiv API; Crossref); each recorded quotation is in the abstract and supports the statement it is attached to. Others: C-007 abstract re-read, quotation confirmed; C-006 arXiv abstract re-read and quotation found in the full text read in Phase 4; the DOI the paper prints for it (10.1038/s42256-021-00367-x) returns 404 at doi.org, the corrected one resolves to Nature Computational Science. C-003: record confirmed by the lookup; a Phase 7 re-read of the Crossref abstract was rate-limited (HTTP 429), and the abstract downloaded in Phase 4 contains the recorded quotation verbatim.

## 2. Numbers

All map values were recomputed by re-running `maps.py` and `null.py` on the native-resolution images (Fig. 7 im-006, Fig. 8 im-008, Fig. 9 im-010) and `fig6.py` on Fig. 6 (im-004); Figs 6 and 9 were also looked at again, since Major findings rest on values read from them.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, I-2: points > 0.2 off the diagonal | ≈ 56, 230, 77, 12 | 56, 232, 77, 12 | `fig6.py`, connected blobs ≥ 6 px with \|pred − target\| > 0.2 | yes |
| B-02, I-2: RMSE lower bounds | ≥ 0.033, 0.068, 0.039, 0.015 | 0.0335, 0.0682, 0.0392, 0.0155 | √(n × 0.2² / 2000): √(56·0.04/2000), √(232·0.04/2000), √(77·0.04/2000), √(12·0.04/2000) | yes |
| B-02, I-2: factor over stated RMSE | 15–70 | 15.5–68 | 0.0155/0.001; 0.068/0.001 | yes |
| B-04, I-2: Al saturation band | ≈ 0.82 | ≈ 0.82 | Fig. 6 Al panel inspected: horizontal band of points at predicted ≈ 0.82 for targets 0.7–1.0 | yes |
| E-07, E-09, I-1: SF median relative error | LCO 0.15, graphite 0.19, Al 0.67, Cu 0.07 | 0.146–0.150, 0.194, 0.673–0.677, 0.070–0.076 | `maps.py` bottom-row inversion and `null.py` \|Q − R\|/R on pixels with R > 10 % of bar maximum | yes |
| E-07, I-1: SF constant predictor | LCO 0.22, graphite 0.23, Al 0.23, Cu 0.27 | 0.221, 0.234, 0.229, 0.274 | `null.py`: \|median(R) − R\|/R | yes |
| E-07: Al underestimated by ≈ 2/3 | ≈ 2/3 | median Q/R = 0.32; Q < R in 91 % of Al pixels | own check on the inverted top and middle rows of Fig. 9, Al panel | yes |
| E-05, E-06, I-1: WF median relative error and constant | Al 0.28 vs 0.28; Cu 0.17 vs 0.41 | Al 0.280–0.282 vs 0.280; Cu 0.166 vs 0.409 | `maps.py`, `null.py` on Fig. 8 | yes |
| E-09: SF errors ≈ 5× WF errors (LCO, graphite) | ≈ 5 | 4.6 and 5.4 (unrounded); 5.0 and 4.75 (rounded) | 0.146/0.032, 0.194/0.036 | yes |
| D-06, F-03, I-1: SOFC bulk HQNN vs constant | YSZ 0.06 vs 0.04; NiO 0.05 vs 0.03; YSZ IQR 42–46 wt.% | 0.062 vs 0.042; 0.047 vs 0.026; IQR 42.1–45.9 | `null.py` on Fig. 7 (bars 100, 100, 60) | yes |
| F-02, I-3: expected injected error events | 0.078; P(no error) ≈ 0.92 | 0.078; 0.925 | 36 × 5×10⁻⁴ + 12 × 5×10⁻³ (6 ring CX per repetition, Fig. 1); e^−0.078 | yes |
| F-02, I-3: amplitude-encoding CNOTs | ≈ 61 | 61.3 | 23/24 × 2⁶ [C-008] | yes |
| F-02, I-3: P(no two-qubit error) | 0.94, 0.84, 0.55; 0.86, 0.64, 0.22 | 0.942, 0.835, 0.549; 0.861, 0.638, 0.223 | e^−(60·10⁻³), e^−0.18, e^−0.6; e^−0.15, e^−0.45, e^−1.5 | yes |
| F-06, F-08, I-4: classical head parameters | 36,675–47,172 | 36,675 (SOFC WF), 47,108 (battery WF), 47,172 (battery SF) | branch 64·64+64 + 64·64+64 + 64·32+32 + 32+1 = 10,433; shared 18·64+64 + 64·64+64 = 5,376 (WF) or 19·64+64 + 4,160 = 5,440 (SF); 5,376 + 3·10,433; 5,376 + 4·10,433; 5,440 + 4·10,433 | yes |
| F-08: heads ≈ 1,000 × the circuit's parameters | ≈ 1,000 | 1,019–1,310 | 36,675/36; 47,172/36 | yes |
| A-11, I-4: classical cost of noiseless features | ≈ 7 × 10⁴ | 73,728 | 18 × 64² | yes |
| C-04, F-06, I-4: end-to-end time per pattern | ≈ 0.66–0.7 s | 0.663 s | (21,600 + 3,840) s / 38,343 | yes |
| C-04: heads' share of per-pattern time | ≈ 0.8 µs; ≈ 10⁻⁶ | 0.76 µs; 1.15 × 10⁻⁶ | 14.0 ms / 18,343; 0.76 µs / 0.663 s | yes |
| Random: B-01 LSM impossibility | R² 0.963 with RMSE 9.9 % impossible on [0, 1] | implied Var = 0.265 > 0.25 | 0.099² / (1 − 0.963) | yes |
| Random: A-01 | 36 | 36 | 6 × 3 × 2 | yes |
| Random: A-03 | 504; 2016 | 504; 2016 | 18 × 28; 504 × 4 | yes |
| Random: C-05 | "ca. 10,000" overstates 7,879 by 27 % | 26.9 % | 10,000 / 7,879 − 1 | yes |
| Random: E-04 | < 0.05 for 57 % and 52 %; p90 0.21 and 0.46 | 0.57, 0.52; 0.208, 0.463 | `maps.py` on Fig. 8 | yes |

One small difference with no effect: the LSM median relative error is 0.10 in `00_extraction.md` (bottom-row inversion, recomputed 0.104) and 0.11 in Group D and F-03 (\|Q − R\|/R from the top and middle rows, recomputed 0.114); both are within the stated ±0.02 reading uncertainty, and no verdict depends on the difference. The NiO Rietveld level in the Group D table (59 wt.%) assumes a colour-bar top of 65; with 60 it is 54 wt.%. Relative errors do not depend on this.

## 3. Quotations

Claim texts: all 53 compared mechanically by `build_claims.py`; 49 matched exactly. The four it could not find were checked by hand and are verbatim and correctly located: A-04 is text in the Fig. 2 Stage 4 box (p. 3, page rendered at 300 dpi: "Same IBM QPU circuit" / "2,048 effective shots"; the Stage 1 and Stage 2 boxes read as the block says); D-01 runs from p. 8 to p. 9 around Table 2; E-05 from p. 9 to p. 10 around the Fig. 7 caption; E-07 from p. 10 to p. 11.

Other quotations from the paper: every double-quoted string in `00_extraction.md`, `01_checklist_and_references.md`, `03_scrutiny/`, `04_references/`, `05_methods.md` and `06_synthesis.md` was compared with the paper text after whitespace and line-break normalisation; source quotations in `04_references/` were compared with the source full texts. Not verbatim, and corrected (see section 6): "Can serve as feature extractors" (D-09; the paper has "can serve as robust feature extractors"); "restricted to the foils" (E-05; the paper has "restricted to the narrow metallic current collector foils"); "Avoids real-time backend error mapping" (F-09; the paper has "avoids the computational burden of real-time backend error mapping"); "well below 5 % across the bulk" (E-04 summary and `00_extraction.md` Q-10; the paper writes "5%"). Checked against the figure images rather than the text: "R2=0.943, RMSE=0.1%" (all four Fig. 6 panel titles) and "2,048 effective shots" (Fig. 2). "cross-backend" is hyphenated at a line end in the PDF; the text extraction drops the hyphen. Sentence-initial capitals on quoted fragments ("Robust", "Maintaining stability …") are the only other differences.

## 4. Consistency

None. Verdict, severity and confidence agree for all 53 claims between the scrutiny blocks, `claims.json` (built from the registry and blocks) and the synthesis Appendix A. The counts line in section 9 (20 Supported, 25 Partially Supported, 4 Unsupported, 3 Contradicted, 1 Cannot Evaluate; 0 Critical, 11 Major, 20 Minor, 2 Cosmetic) matches `claims.json`. Headline claims: C-01 and F-01 Supported; F-02, F-03 and F-06 Partially Supported and Major, as the headline rule requires.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 (Contradicted, Major) | "0.1%" is a typo for an RMSE of 0.1 in normalised units, and one aggregate metric was printed on every panel by mistake; the scale-factor recovery itself is fine. | yes, in the B-02 block (Alternatives): that reading fits the magnitudes but still not a "uniform" value across four visibly different scatters. The Fig. 6 caption says "phase-wise R2 and RMSE values reported above each panel", so the identical labels are an error by the paper's own description. Re-rated: after correcting the metrics the scale-factor conclusion (B-04) does not stand as written for graphite and Al, so Major. | none | — |
| B-04 (Partially Supported, Major) | Fig. 6 is a hard four-phase regression; the scatters do follow the diagonal. | yes, in B-04: holds for LCO and Cu; graphite scatter (≥ 232 points off by > 0.2) and the Al ceiling at ≈ 0.82 are visible in Fig. 6 (re-inspected). Re-rated: a substantial conclusion narrowed; Major. | none | — |
| E-05 (Partially Supported, Major) | The text itself says the errors are on the foils and interfaces; in absolute terms the median Al and Cu errors are ≈ 5 and ≈ 7 wt.%, close to the simulated-test RMSE (B-01). | yes, in part: the block shows Al is no better than a constant predictor that knows only the regional level (0.28 vs 0.28, recomputed), which absolute size does not answer. The limitation is stated by the paper but called "minor", and E-06 and F-03 then claim robust agreement for all four phases, so the rubric's exception (conclusions ignore it) applies. Re-rated: Major. | none | — |
| E-06 (Partially Supported, Major) | All four phases are placed correctly (Fig. 8), which is what "robust performance" means. | yes, in E-06 and E-03: location is granted (E-01–E-03); "robust performance … across all four phases" in a quantitative section fails for Al. Re-rated: Major. | none | — |
| E-07 (Partially Supported, Major) | The claim is about "spatial distributions", i.e. where each phase is, which the review grants. | yes, in E-07: locations agree, but the HQNN Al map is also spatially broken and ≈ 3× too low (median Q/R 0.32, recomputed); a possible normalisation mismatch is named and left for the authors. Re-rated: scale factors are one of the paper's two outputs (F-01), so narrowing them is Major. | none | — |
| E-09 (Contradicted, Major) | The large Al errors lie on the thin current-collector foils, which is what "edge deviations along the thin metallic current collector boundaries" describes. | yes, in E-09: the Fig. 9 bottom row (re-inspected) shows Al errors ≈ 0.67 along the whole length of every foil, not "slight"; LCO and graphite SF errors are ≈ 5× the WF errors, so they do not "mirror" them. Re-rated: Major. | none | — |
| F-02 (headline, Partially Supported, Major) | The SOFC maps were inferred on ibm_kingston while the principal SOFC calibration ran on ibm_boston, and they still agree with Rietveld; that is stability across a backend change. | no, before this phase: the backend facts were in C-01 and C-06 but not answered under F-02. | answered with evidence | Sec. 2.7, p. 7: a "cross-backend calibration subset" was also run on ibm_kingston, and the paper does not say which features the Fig. 7 heads were fitted on, so the maps are not a transfer test; sentence added to the F-02 block and to synthesis I-3. Verdict and severity unchanged (headline rule). |
| F-03 (headline, Partially Supported, Major) | Strong agreement is visible in every map's geometry and majority phases; the minority errors may belong to the Rietveld reference. | yes, in F-03 and I-1: geometry and majority phases are granted; the reference's quality is unreported (Topic 5), and the review lists that as an alternative rather than counting it against the paper. A narrower form stands, so Major by the headline rule. | none | — |
| F-06 (headline, Partially Supported, Major) | The paper disclaims speed and accuracy superiority (p. 2; Sec. 4) and claims only capability, which the hardware run shows. | yes, in F-06 and I-4: the disclaimer bounds comparisons; the narrowing rests on "quantitative" (Al and graphite SF fail, F-03) and "streams" (≈ 0.66 s per pattern end-to-end, recomputed). A narrower form stands, so Major by the headline rule. | none | — |
| F-08 (Partially Supported, Major) | Sec. 4 (p. 12) itself cautions that variational models may be dequantised by classical surrogates [29, 30], so the limitation is stated. | yes, in I-4 ("bounds those comparisons but not these statements"): the stated caution is general; the paper does not state that its own features are classically computable quadratic forms or that no ablation was run, and the conclusion asserts the circuit "effectively encodes" the relationships. Re-rated: a substantial conclusion must be weakened; Major. | none | — |
| F-09 (Partially Supported, Major) | The experimental maps were made from real noisy data and agree for the majority phases, which shows stability against experimental noise. | yes, in F-09 ("worked on one run"): one run on one slice per device shows the model works, not that it is stable under variation of noise; no performance-versus-noise result is given. Re-rated: the conclusion must be weakened to "worked on one run"; Major. | none | — |
| A-04 (Contradicted, Cosmetic) | 2,048 is a rounded or earlier protocol value. | yes, in A-04 (Alternatives). Cosmetic is the lowest level; Contradicted rests on paper locations (Sec. 2.4, Sec. 2.3, Fig. 2). | none | — |

No verdict or severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Quotation not verbatim: "Can serve as feature extractors" | Now: That such circuits "can serve as" feature extractors is shown for this slice | `03_scrutiny/group_D.md` | D-09 | no |
| 2 | Quotation not verbatim: "restricted to the foils" | Now quotes "restricted to the narrow metallic current collector foils" | `03_scrutiny/group_E.md` | E-05 | no |
| 3 | Quotation spacing: "well below 5 % …" | "well below 5% …" in the E-04 Summary line (and so in `claims.json`) and in Q-10 | `03_scrutiny/group_E.md`, `00_extraction.md`, `claims.json` | E-04 | no |
| 4 | Quotation not verbatim: "Avoids real-time backend error mapping" | Now quotes "avoids the computational burden of real-time backend error mapping" | `03_scrutiny/group_F.md` | F-09 | no |
| 5 | Defence not answered: SOFC maps inferred on a different backend from the principal calibration | Sentence added to F-02's Internal evidence and to synthesis I-3, citing Sec. 2.7, p. 7, explaining why it is not a transfer test | `03_scrutiny/group_F.md`, `06_synthesis.md` | F-02 (I-3) | no |
| 6 | "A search … for 'neural network' … found none" in the C-004 deep-dive; the full text has one use, in the survey of classical-dynamics methods | Statement corrected; conclusion (no QNN, pre-training or fine-tuning) unchanged | `04_references/ref_10.md`, `citations.json` (note) | A-12, F-02 | no |
| 7 | Phase 7 fields open | Appendix B statuses filled; header Model line extended for phase 7; `citations.json` notes record the Phase 7 checks; `run.json` finished date, citation verification, verification context and phase-7 model entry set | `06_synthesis.md`, `citations.json`, `run.json` | — | no |

`build_claims.py --write` was re-run after corrections 1–4 (0 problems).

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error; C-009 could not be opened and is used only in the Phase 4 note on ref [15] and in the limits, where it is marked as not read).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Dong et al., PQ-Net, paper's ref [15]); only the Phase 4 note that the paper's method basis could not be read (`04_references/ref_15.md`, synthesis section 6 and Appendix C). No verdict rests on it.
