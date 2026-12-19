# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the review folder but not the reasoning behind the review)
Web access: yes (arxiv.org, api.crossref.org and www.nature.com reachable; journals.iucr.org, link.springer.com, sciencedirect and ebi.ac.uk refused by the proxy and not worked around)

Sources opened in this phase: [23] arXiv:2511.14905 (full text on disk, re-searched), [18] Sci. Rep. article text (re-read for the quoted sentences), [28] and [22] (text on disk, quotations re-checked), [3] (preview text, re-read), and the Crossref records with publisher abstracts of [27] (C-002), Gelman and Rubin (C-009) and [21] (C-012); the Crossref records of [24], [14], [20] and Humphreys carry no abstract and the lookup for [2] returned no data.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Van der Jagt et al., Comput. Mater. Sci. 256, 113949 (2025) ([24]) | metadata | could not open (ScienceDirect refused; Crossref has no abstract) | none | stays unverified; D-01 keeps its Medium confidence and its note |
| C-007 | Holzwarth and Gibson, Nat. Nanotechnol. 6, 534 (2011) ([3]) | abstract (preview: opening paragraph only, on the naming of the equation) | could not open beyond the preview | none | stays unverified; A-03 stays as a background statement |
| C-008 | Brewer, Field, Merriman, chapter (2009) ([20]) | metadata | could not open (Springer refused; no abstract in Crossref) | none | stays unverified; B-01 rests on the absence of an ablation, not on [20] |
| C-010 | Vehtari et al., Bayesian Anal. 16, 667 (2021) | metadata | not opened | none | stays unverified (benchmark in B-03 only) |
| C-011 | Humphreys, J. Mater. Sci. 36, 3833 (2001) | metadata | could not open | none | stays unverified (benchmark only) |
| C-013 | Farrer, Michael, Carter, chapter (2000) ([2]) | metadata | could not open (Crossref record lookup returned no data in Phase 7; the record matched in `verify_citations.py`) | none | stays unverified (A-04, Supported on standard knowledge) |
| C-014 | McDonald et al., Mater. Charact. 172, 110814 (2021) | metadata | could not open | none | stays unverified (A-05, Low confidence) |
| C-015, C-016, C-017 | FAIR principles; manifesto for reproducible science; JCGM 100:2008 | metadata | not opened | none | stay unverified (checklist benchmarks only) |

Valid: C-001, C-002 (abstract only; the equations of [27] were not read), C-004, C-005, C-006, C-009 (abstract), C-012 (abstract) (7 sources). No source was found to be misattributed, unsupported or nonexistent. The records of all 17 entries match (`verify_citations.py`: 17 matches; for C-008 and C-013 the chapter titles are not in the paper's reference text, which is a property of the paper's reference list).

Changes of record, no error: C-002 raised from metadata/unverified to abstract/confirmed, C-009 and C-012 likewise, because the Crossref records carry the publisher abstracts, which were read in this phase.

Facts about [23] re-checked in `refs/r23.txt` (all as the review states): no "510" (the only hit is a reference page number), no "5.1", no "370"; nominal spot "≈ 250 µm" at a "convergence angle of approximately 3.15 mrad"; nominal flux "∼1 × 10^8 ph s−1" at 1 kW; "exposure times as short as 1 s"; the Cu-Ti study "extended to 30 s"; "evidence for the presence of the Cu4 Ti intermetallic" and peaks "conspicuously broadened for the most Ti-rich specimens"; In Kα1, 24.21 keV, λ = 0.512 Å; 75 µm pixels; 162 patterns in about 90 min. Facts about [18]: "BAMF is somewhat computationally intensive", "~8 hours to analyze 12,000 frames of 128 × 128 pixels", "can take advantage of any prior information", "(2) estimation of the intensity prior". [28]: "calculate a Monte Carlo standard error and use it to terminate the simulation when the width of a confidence interval falls below a specified value". [22]: "to use a mixture of finite mixtures (MFM)". All quotations in `citations.json` are within 40 words and occur in the sources.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, Fig. 2: spot counts against D^-3 | expected 641 (8 µm), 1,519 (6 µm), 5,125 (4 µm); recovered 620, 1,180 (78 %), 2,064 (40 %) | 640.6, 1,518.5, 5,125; 77.7 %, 40.3 % | 328 × (10/D)^3 from the 10 µm count; counts 328, 620, 1,180, 2,064 re-read on the 300 dpi page 3 | yes |
| C-05 nearest-neighbour check | 72 % against 74.7 % reported | 71.98 % | 1 − exp(−2·1/(2·0.786)), 1-D random spacing, mean nearest-neighbour distance 1/(2λ) | yes (a 1-D estimate; the ring is a band several pixels wide) |
| B-04 / I-1 D ∝ V^1/3 | 30 % volume error gives 9 % in D; factor 2 gives 26 % | 1.30^(1/3) = 1.091; 2^(1/3) = 1.260 | direct | yes |
| B-04: factor 7 in D | about 340 in V | 7^3 = 343 | direct | yes |
| C-07: 0.7 at.% components | about 22,000 µm³ each, about 670 grains of 4 µm | 22,449 µm³; 670 | π/6 × 35³ and its ratio to π/6 × 4³ | yes |
| B-06 / I-1 flux | nominal flux about 20 times the simulated | 1.0e8 / 5.108e6 = 19.6 | direct | yes |
| B-05 Kα doublet at {1 1 1} | 2.14 mrad; 0.30 mm = 3.97 px | Δλ/λ = 0.8653 % from the paper's own Kα1 0.5121261 and Kα2 0.5165578 Å; Δ(2θ) = 2.141 mrad; 0.2974 mm = 3.97 px (small-angle); R = L tan 2θ gives 0.316 mm = 4.22 px | d_111 = 3.6130/√3 Å, θ(Kα1) = 7.051°, θ(Kα2) = 7.112°, L = 138.98 mm, pixel 75 µm | yes for the small-angle form; the exact detector separation is 4.2 px. B-05 text now gives "about 4 pixels (4.0-4.2)" and the formula 2 tan θ × Δλ/λ (the shortcut 2θ × Δλ/λ agrees to 0.5 %) |
| C-02 RMSE growth | factor 3.9 | 0.0275/0.0070 = 3.93 | direct from Fig. 4e, h | yes |
| C-02 recovered peak at 65 MRD | "near 14-15 µm against a true 10 µm", a shift of about 45 % | recovered peak bin about 11-12 µm, true 9-10 µm, a shift of about 20 %, tail to 22 µm | 600 dpi crop of Fig. 4h, 25.7 px/µm, bin centres | **no**, corrected (see section 6) |
| C-04 / C-12 at 4 µm | recovered about 6 µm against true 4-5 µm; over-prediction up to 45 % | recovered peak bin centre about 6.7 µm, true about 4.5 µm: 1.49 | 600 dpi crop of Fig. 2i, 19.3 px/µm | yes |
| D-02 / I-2 XRD against EBSD, 0.7 at.% | "a factor of about 7" | XRD mode about 35 µm; EBSD mode in the 2.5-5 µm bin (clipped by the axis): 35/4.9 = 7, 35/3.7 = 9.5 | 600 dpi crop of Fig. 5e, bin width 2.45 µm | yes as a lower bound; wording now "7 to 10" / "at least about 7" |
| Fig. 5 at 3 at.% | XRD about 12-15 µm against EBSD 5-8 µm, factor about 2 | XRD peak bin about 15 µm, EBSD about 7 µm: 2.1 | 300 dpi crop | yes |
| D-03 / I-2 at 4 at.% | XRD peak about 0.30, EBSD about 0.19, "about 60 % higher" | 0.29 and 0.18 from the axis scale (0.4 full height = 258 px): ratio 1.6 | 300 dpi crop | yes |
| D-05 spot counts | 3,643 against 2,177, "67 % more" | 3,643/2,177 = 1.67 | counts printed on Fig. 5f, g; 4,484 and 740 for 0.7 and 5 at.% also read | yes |
| Gauge volume (not in a finding) | spot sizes 250, 370, 510 µm | areas in the ratio 1 : 2.19 : 4.16 at 200 µm thickness | (d/250)^2 | the review makes no claim that depends on it |

## 3. Quotations

All 42 claim texts were matched against `paper_plain.txt` by `build_claims.py`: 41 exact, one not found. The one not found is F-01, as expected: the sentence is in the abstract, where the paper breaks "high-" and "throughput" across a line (`paper.txt` layout text shows "…the context of high-" / "throughput experimentation, where the minimal sample preparation requirements and short exposure"; `paper_plain.txt` joins it to "highthroughput"). By hand the claim text matches the paper word for word with the hyphen restored. Its location was wrong: the sentence occurs only in the abstract (p. 1), not in the Discussion; the registry location was corrected (the related Discussion sentence is on p. 6). A page check of every claim text against the per-page text of the PDF found each claim on the page its location gives.

All other quotations from the paper in the registry, the blocks and the synthesis (about 150) (every quoted string of twelve or more characters) were matched by script against the plain and layout text. Not verbatim, and corrected: B-04 block and `00_extraction.md` quoted "is conditional on the exposure, reflection and calibration convention", but the paper says "It is external to component fitting and conditional on…" (p. 12); the synthesis quoted "less crowding" (paper: "less spot crowding"), "pooling reduced the GSD RMSE" (paper: "Pooling results reduced the GSD RMSE") and "1-10 s per point" (paper: "∼ 1 s to 10 s per point"); all now quote the paper's words. Left as they are because only symbols or line breaks differ: "explicitly supplied bounds (m_min, m_max)" (the paper's subscripts are rendered as "mmin, mmax" in the text layer) and "σ_lnD of 0.25" (the paper's "σ_ln D"). I-4 wrongly called Sec. 6.3 "the supplement"; section 6 is the paper's Methods, and the sentence in the former I-4 (now the B-02 note) says so. Quotations from [23], [18], [28], [22] and [3] were matched against the opened text and all occur.

## 4. Consistency

Before the corrections below, each claim had the same verdict, severity and confidence in its block, in the synthesis table and in `claims.json` (checked after `build_claims.py --write`: 42 table rows, 0 differences). After the Phase 7 changes the table was re-checked against the rebuilt `claims.json`: 0 differences. `build_claims.py` reported 0 problems and one warning (F-01, section 3). Final counts: 19 Supported, 17 Partially Supported, 5 Unsupported, 1 Cannot Evaluate; 19 none, 16 Minor, 7 Major; 7 headline claims.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The claim says "fixed"; no fixed value is imposed; the bounds are stated openly in the Methods and "constrain population centers"; the Discussion's own wording elsewhere is "reducing the need" | partly: the review concedes the literal point but rates it Major | severity lowered (Major to Minor); headline flag removed (a Discussion sentence, not in the abstract) | Sec. 6.3, p. 10 ("Each m_h is uniform over explicitly supplied bounds (m_min, m_max)"; "The mean bounds constrain population centers"); Sec. 3, p. 7. The conclusion survives as written once the bounds and a sensitivity test are reported. |
| B-04 | The conversion is specified from a published partiality model; the synthetic study tests the inference; the physics is tested against EBSD where two foils agree; D ∝ V^1/3 makes D insensitive | yes (same model both directions; EBSD the only independent test; 9 % sensitivity; inputs unstated) | none (Major retained) | — |
| C-01 | Modes of 3-40 µm, two spot sizes, pooling and several detector distances are tested; the paper says recovery fails for the smallest grains | yes (one lognormal width; intensity histograms shown only for 3-10 µm; one realization per case) | none (Major retained); defence note and the D^-3 recomputation added to the block | — |
| C-02 | Four texture strengths to 65 MRD; degradation reported in the Fig. 4 caption | yes (one fibre type, one grain size, GSD not intensity shown) | none (Major retained); the size of the bias at 65 MRD corrected from 45 % to 20 % (the narrowness argument is unaffected) | — |
| C-07 | "We infer" is what Figs. 2-5 show; the limits are stated in the Fig. 4 caption, Sec. 2.2 and the Discussion | partly (the block described the failures but did not answer the "limits are stated" point) | answered with evidence; Major retained | The abstract motivates the method by the failure of spot counting under overlap; the inference fails in that regime (Fig. 2e, i: RMSE 0.0540 at 4 µm; Fig. 5e: XRD mode about 35 µm against an EBSD mode in the 2.5-5 µm bin), so the stated limits narrow the claim rather than leave it as written. |
| C-13 | Figs. 2, 3, 4, 6 sweep size, texture and distance, and the Discussion says where recovery works and fails | yes (isolated single points, no pass criterion, no joint map, fixed σ) | none (Major retained) | — |
| D-07 | The sentence is limited to "the more favorable experimental cases"; all four foils are shown; the text says the 0.7 at.% foil "shows the largest discrepancy" | partly | severity lowered (Major to Minor); headline flag removed (Discussion sentence; the abstract's experimental claim is D-08) | Discussion, p. 6 ("in the more favorable experimental cases"); Sec. 2.2, p. 5; Fig. 5g, h. Modes coincide and shapes are similar; the absence of a metric is a caveat, and the consequence for the validation as a whole is carried by D-08. |
| D-08 | The abstract says only that a comparison is made, which is true; all four foils are shown, the failure included; the data were taken for another purpose | partly (the review cites Sec. 2.2's "We validate") | answered with evidence; Major retained | Sec. 2.2, p. 4 ("We validate our analysis method using experimentally-measured XRD patterns") against Fig. 5e, f (failure by a factor of 7-10 and about 2) and the unreported grain counts, exposure, positions, texture and phases. The note in the block says that the abstract sentence read narrowly would be nearer Supported; the verdict is for the claim together with the "validate" framing. |
| F-01 | An expectation, hedged; the advantages named are properties of transmission XRD and are supported by [23]; the paper states that large grains need several scans | partly (the review notes the hedge and the 1 s capability) | answered with evidence; Major retained | Abstract (last sentence), Sec. 2.1 p. 3, Sec. 6.2 p. 9: the stated limit covers pooling for large grains only; no recovery test at short exposure and no analysis time is shown, and the abstract rests its significance on them. |

Severity levels of B-02 and D-07 were lowered on the rubric's tests alone (a caveat that leaves the conclusion as written; headline claims are, by the registry's own definition, those the title and abstract depend on). A headline claim judged Partially Supported must be Major under the rubric's rule, so C-07 and F-01 could not be lowered to Minor without changing their verdict, which the evidence does not warrant.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Recovered peak at 65 MRD read as "14-15 µm against a true 10 µm", a 45 % shift | Re-read at 600 dpi: about 11-12 µm against 9-10 µm (about 20 %), tail to 22 µm; C-12 and D-02 ranges restated (45 % at 4 µm, 20 % at 65 MRD) | `00_extraction.md`, `03_scrutiny/group_C.md`, `group_D.md`, `06_synthesis.md` (I-3) | C-02, C-12, D-02 | no; the narrowness argument for C-02 stands, Major retained |
| 2 | B-02 and D-07 flagged as headline claims although they are Discussion sentences, and rated Major | Headline flag set to no (registry and blocks); severity lowered to Minor on the defence pass (reasons in section 5) | `02_claims_registry.md`, `group_B.md`, `group_D.md`, `06_synthesis.md` (section 3.2 now lists B-04 and C-07 as I-1, D-08 as I-2, C-01/C-02/C-13 as I-3, F-01 as I-4; B-02 and D-07 moved to section 4; section 9 and Appendix A), `claims.json` | B-02, D-07 | severity Major to Minor; verdicts unchanged (Partially Supported) |
| 3 | Misquotations of the paper: "is conditional on…" (p. 12); "less crowding"; "pooling reduced the GSD RMSE"; "1-10 s per point" | Quote the paper's words | `00_extraction.md`, `group_B.md`, `06_synthesis.md` | B-04 (quotation only), D-05, C-08, F-02 | no |
| 4 | F-01 location named the Discussion, p. 6, for a sentence that is only in the abstract | Location corrected | `02_claims_registry.md` | F-01 | no |
| 5 | [27] recorded as metadata only although the Crossref record carries the publisher abstract; the same for Gelman and Rubin and [21] | C-002, C-009, C-012 set to access abstract, status confirmed, with quotations (C-002's note says the equations were not read and applicability to metal grains stays unverified); `ref_27.md`, `group_B.md`, synthesis summary, section 6, Appendix B and C updated | `citations.json`, `04_references/ref_27.md`, `03_scrutiny/group_B.md`, `01_checklist_and_references.md`, `02_claims_registry.md`, `06_synthesis.md` | B-04, B-01, B-03 (notes only) | no |
| 6 | Doublet-splitting formula written as 2θ × Δλ/λ and a single pixel value | Formula 2 tan θ × Δλ/λ; 3.97 px (small-angle) and 4.2 px (R = L tan 2θ) | `group_B.md` (B-05) | B-05 | no |
| 7 | "A factor of about 7" for the 0.7 at.% foil understated the EBSD mode position (mode bin 2.5-5 µm, clipped) | "A factor of 7 to 10", "at least about 7" | `group_D.md`, `06_synthesis.md` | D-02, D-08 | no |
| 8 | The synthesis called Sec. 6.3 of the paper "the supplement" | Wording corrected (it is the paper's Methods) | `06_synthesis.md` | B-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was found to be in error), and no remaining use of the old reading "14-15 µm" or "45 % too large" except in the notes that record the correction, no "I-5" reference, and no statement that [27] is "metadata only" apart from the Phase 1 history noted in `01_checklist_and_references.md`. The remaining "metadata only" and "not opened" statements concern [24], [20] and the other sources listed in section 7.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 ([24], the sphere-section transform: D-01, taken as standard on recollection, Medium); C-007 ([3]: A-03, background); C-008 ([20] and the "[20, 21]" support for B-01); C-010, C-011, C-015, C-016, C-017 (benchmarks cited in the checklist and methods notes only); C-013 ([2]: A-04); C-014 (A-05, Low confidence). For [27] only the abstract was read, so whether its equations apply to metal grains in a convergent Kα doublet beam stays unverified; no Major severity rests on that point (B-04's severity rests on the paper's own text). Not checked at all: the paper's references [11], [13], [25] (A-06 is Cannot Evaluate), [26] and the analysis software. Figures in [23] are not text-searchable, so statements about [23] rest on its text only.
