# Verification log

Done in a fresh context: yes (a separate agent that had the skill files, the paper text and the review folder, and had not seen how the review was produced).
Web access: yes (Crossref and arXiv reachable; publisher sites, including pubs.rsc.org and iopscience.iop.org, returned 403).

Note on paths: the task named /home/user/opr-work/S0060/, which does not exist; the same-named folder /root/opr-work/S0060/ held paper.pdf, paper.txt, paper_raw.txt and hi/. Only those files were read from it.

## 1. Sources

`verify_citations.py` on `citations.json`: 15 records match, 2 "mismatch" that are expected (C-007 is the retraction notice, whose first author is not the paper's [11] author string; C-010 the paper writes "P. P. Moya", the record's first author is Procel-Moya). C-006 carries the retraction notice C-007. The paper's own reference [11] reads "Retracted Article: ...".

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Olusola 2015 ([4]) | metadata (no abstract in Crossref) | could not open | n/a | stays unverified; no finding rests on its content (E-03 uses the paper's own description of it) |
| C-003, C-004, C-005 | ad hoc checklist benchmarks | metadata (no abstract in Crossref) | could not open | n/a | stay unverified; only checklist/methods |
| C-006 | Ahmed 2024 ([11]) | abstract (one sentence) | valid for what is stated: subject is 2D TMD photodetectors; full text not read | n/a | "is not a source of the envelope method" softened everywhere to "subject, by the abstract sentence read, is unrelated; full text not read" |
| C-007 | retraction notice of [11] | notice record | valid; reason not reached | n/a | none |
| C-008 | Hassanien 2016 ([12]) | metadata | could not open | n/a | stays unverified |
| C-009 | Swanepoel 1983 | metadata | could not open | n/a | stays unverified; the Eq. 3 check is a limiting case on the paper's own equation and does not need it |
| C-010, C-014, C-015, C-016, C-017 | background references [1], [6], [8], [9], [10] | metadata | could not open | n/a | stay unverified; no finding rests on them |

Valid (opened beyond the record, quote of at most 40 words, identifier and URL): C-002, C-006, C-007, C-011, C-012, C-013 (6 sources). C-011, C-012 and C-013 were upgraded from metadata to abstract in this phase from the Crossref abstract fields; their notes say what they support (general statements only: c-Si cells reach 26.7 %; CdSe is a direct-gap II-VI semiconductor of interest for solar cells; Sb2S3 is an attractive absorber) and that they do not give the gap ranges the paper quotes. C-002's quotation was matched to its abstract (7.66 %, Voc 796 mV; it does not contain 10.75 %). No Critical severity exists; the four Contradicted verdicts (A-03, B-06, B-07, C-12) have basis "paper: ..." (checked on the page images: Fig. 4 legends, Fig. 3 panel labels, Table 1, Table 2 against Sec. 4.1). No finding rests on an unverified source: C-06's Major rests on Eq. 3 (printed form seen on the 300 dpi page 7: N = 2S( (T_M-T_m)/(T_M.T_m) + (S²+1)/2 ), with 2S multiplying both terms, as the review states) and on the absence of n values; C-05's Major on Table 4, Eq. 7 and Sec. 2.

## 2. Numbers

Densities are recalled handbook values (CdTe 5.85, CdSe 5.81, Sb2S3 4.56 g/cm³), not opened in this run; flagged as recollection.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, I-1: implied t = ρ ln2/(πR), CdTe D1, D2, D3 (row listed as "D4"), D4 | 1.97, 1.92, 1.36, 1.06 µm | 1.967, 1.918, 1.364, 1.058 µm | e.g. D1: 3.54e7 × 0.6931 / (π × 3.97e10) = 1.967e-4 cm | yes |
| same, CdSe S1–S4 | 1.97, 1.59, 1.36, 1.23 | 1.973, 1.586, 1.364, 1.228 | same formula | yes |
| same, Sb2S3 B1–B4 | 2.32, 2.14, 2.10, 1.38 | 2.324, 2.141, 2.100, 1.375 | same formula | yes |
| C-05: fall 15→24 cm | factor 1.6–1.9 (inverse square 2.56) | D 1.86, S 1.61, B 1.69; (24/15)² = 2.56 | t15/t24 | yes |
| C-05, I-1: cosine-law bound t_max = m/(π ρ d²), m = 0.1 g, CdTe | 0.24 µm (15 cm), 0.094 µm (24 cm) | 0.2418, 0.0945 µm | 0.1/(π × 5.85 × 225) = 2.418e-5 cm; ×576 for 24 cm = 9.45e-6 cm | yes |
| same, CdSe | 0.24, 0.095 | 0.2435, 0.0951 | 0.1/(π × 5.81 × 225) | yes |
| same, Sb2S3 | 0.31, 0.12 | 0.3102, 0.1212 | 0.1/(π × 4.56 × 225) | yes |
| C-05, I-1: implied/bound | "6–11 times" | 7.5–12.9 times at the same SSD (CdTe 8.1 and 11.2 at 15 and 24 cm; CdSe 8.1 and 12.9; Sb2S3 7.5 and 11.4) | 1.967/0.2418 = 8.1; 1.058/0.0945 = 11.2; 1.228/0.0951 = 12.9; 2.324/0.3102 = 7.5 | NO: corrected to "7–13 times" in 06_synthesis.md (2 places), group_C.md (2), group_D.md (1), claims.json (rebuilt) |
| C-05: 2 µm CdTe on 5 × 2.5 cm | 15 mg held, at most 1.8 mg intercepted at 15 cm | 14.6 mg; 1.77 mg | 2e-4 cm × 12.5 cm² × 5.85 = 14.6 mg; 0.1 g × 12.5/(π × 225) = 1.77 mg | yes |
| C-06: Eq. 3 limit T_M = T_m, S = 1.51 | printed form n = 3.11, N = 4.95; other form n = 1.51, N = 1.64 | 4.953, 3.110; 1.640, 1.510 | N = 2S(S²+1)/2 = S(S²+1) = 4.953; n² = N + √(N²-S²) | yes |
| C-06: T_M = 0.90, T_m = 0.70 | printed n = 3.41, other n = 2.17 | 3.410; 2.171 | (T_M-T_m)/(T_M T_m) = 0.3175 | yes |
| C-02: Eg ranges | 0.061, 0.011, 0.029 eV | 0.061, 0.011, 0.029 (4.0 %, 0.6 %, 1.4 % of the 15 cm value) | max-min of Fig. 7 values (re-read on the 300 dpi crop: all twelve printed Eg match the review's list) | yes |
| D-06: σ max/min | 1.30, 1.18, 1.47 | 1.303, 1.181, 1.470 | max/min of Table 4 | yes |
| D-06: sample SD, "11–17 % of the mean" | SD 0.31, 0.24, 0.32 ; 11–17 % | SD 0.314, 0.237, 0.321; 10.9 %, 7.2 %, 16.6 % | SD/mean | NO for CdSe (7 %): corrected to "7–17 % (CdTe 11, CdSe 7, Sb2S3 17)" in group_D.md |
| I-3 (synthesis): σ differences "15–47 %" | 15–47 % | 18–47 % (30, 18, 47 %) | max/min - 1 | NO: corrected to 18–47 % (matches the D-06 block) |
| D-06: B4 vs B3 | thickness 34 % lower, R 6 % higher | 0.655 (34.5 % lower), 1.060 | t_B4/t_B3 from Table 4; 7.46/7.04 | yes |
| D-06: R ratios 15→24 cm | 1.8, 1.75, 1.7 | 1.79, 1.75, 1.72 | 7.09/3.97 etc. | yes |
| D-03: σ = 1/ρ in every row | exact | deviations ≤ 0.22 % (rounding) in all 12 rows | 1/ρ vs printed σ | yes |
| D-03: σ spread across materials | factor 2.4 | 3.59/1.49 = 2.41 | | yes |
| A-04: Cd:Te, Cd:Se, Sb:S | 0.80, 1.49, 0.99 (0.667 expected) | 0.804, 1.486, 0.986 | 32.0/39.8; 53.8/36.2; 42.6/43.2 | yes |
| B-06: Table 2 columns sum | 100.0 each | 100.0, 100.0, 100.0 | | yes |
| B-06: renormalised | Cd 44.6 : Te 55.4; Cd 59.8 : Se 40.2; Sb 49.7 : S 50.3 | 44.57 : 55.43; 59.78 : 40.22; 49.65 : 50.35 | 32.0/71.8 etc. | yes |
| B-04: back-calculated β | 0.40°, 0.43° | 0.40° (111), 0.42° (220 at 39.50°), 0.43° (CdSe 25.37°) | β = 0.94 λ/(D cos θ) | yes |
| C-05: α cross-check | A ≈ 3.5 at 500 nm, t ≈ 2 µm gives α ≈ 4×10⁴ cm⁻¹ | 4.1×10⁴ cm⁻¹ | 2.303 × 3.5 / 1.97e-4 cm; A read on Fig. 4 (b) (D1/D2 ≈ 3.5 at 500 nm), α read on Fig. 6 (a) (D1 curve ≈ 4×10⁴ at about 2.45 eV) | yes (±20 %) |

Figure readings checked on the 300 dpi crops where a Major finding rests on them: Fig. 7 Eg values (I-3; all twelve agree with the block), Fig. 9 and Table 4 σ values (I-3: D, S, B series non-monotonic, as stated), Fig. 3 (A-02, A-04: one pattern per material; amorphous hump near 24° in 3c), Fig. 4 (A in the C-05 cross-check). One more observation: for D3 vs D1 the α curves in Fig. 6a coincide while A in Fig. 4b is about 0.7 times as large (2.5 vs 3.5 at 500 nm), the ratio of the implied thicknesses (1.36/1.97 = 0.69), so the thicknesses implied by Table 4 are consistent with the plotted α; this supports I-1's reading that the authors' t is the one in Table 4 and makes the size question, not the trend, the finding.

Errors found in readings of minor findings: C-07 said no α curve reaches 10⁵ cm⁻¹ and gave maxima of 4×10⁴ for Fig. 6a and 6c; those panels are clipped at 4×10⁴, so the curves' maxima are not shown (only 6b has a visible maximum, ≈ 6×10⁴). Corrected in group_C.md, claims.json summary and the synthesis Minor list. C-01: the D3 transmittance edge lies between D1/D2 and D4 (Fig. 4d), as expected for a thinner film, while the α edges of D1–D3 coincide; the block now says so; verdict (Partially Supported, Minor) unchanged.

Caveats on the mass bound, for the log (no change to the review needed): the bound is the cosine-law maximum; an isotropic source would give a quarter of it. Porosity (film density below bulk) could raise the thickness for a given mass, but a factor of 7.5–13 would need a density below about 13 % of bulk, so the finding is not removed by it. A charge refilled or the substrate nearer the source are the other ways out, and Appendix C already says a different charge or geometry would change the factor.

## 3. Quotations

`build_claims.py --paper paper_raw.txt`: 34 claims; 21 exact, 13 matched only when numbers and symbols are ignored, 0 not found. The 13 (A-01, A-03, A-04, B-02, B-04, B-06, B-07, C-01, C-07, C-09, C-12, D-05, E-01) were re-compared by hand after normalising spacing, hyphens and subscripts, against both text extractions: 10 match as written (the differences are subscript spacing "Sb2 S3" and the symbols ⁴, ⁻, ·). B-04, B-06 and D-05 cross a page break (the page number sits inside the sentence in the extraction) and were confirmed on paper.txt: "...nanocrystalline nature [6] of the CdTe and CdSe thin films", "...constituent [5] elements, after excluding...", "...shows the highest [10] conductivity among the CdSe thin films". Locations were checked for the Major findings: A-02 (Abstract, p. 1; Sec. 4.1 p. 5 and 4.2 p. 6 state SSD = 18 cm), A-04 (Conclusion p. 11), C-02 (p. 8), C-05 (p. 8, "listed in Table 1"), C-06 (p. 7, Eq. 3 and ref. [11] on p. 12), D-06 (pp. 10–11), E-01, E-02, E-03 (Abstract).

A mechanical match of all 117 quoted strings in the scrutiny blocks, registry, methods and synthesis against the paper text found 21 non-matches; none is a Major finding's verbatim claim. They are: the three page-break claim texts above (registry and group B); two figure annotations ("CdSe JCPDS card no. 02-0330", "CdTe JCPDS card No. 01-070-8041", seen in Fig. 3 on the page image); the paper's title (the extraction writes Sb$_2$S$_3$); paraphrases or the review's own words inside quotation marks (the synthesis wrote the quoted "thickness decreases with SSD" and group B "nanometre-scale"; both were changed to unquoted wording); fragments that arise from pairing quotation marks (group A, C, D, synthesis) and the word "recollection". No claim text or quotation was found to be non-verbatim or mislocated.

## 4. Consistency

Appendix A of 06_synthesis.md (tier, verdict, severity, confidence) compared row by row with the rebuilt `claims.json`: 34 rows, 0 differences. The headline table in the synthesis lists exactly the 14 headline claims in `claims.json`; the nine Major findings (A-02, A-04, C-02, C-05, C-06, D-06, E-01, E-02, E-03) are the same in the blocks, the synthesis counts (9 Major, 13 Minor, 3 Cosmetic, 0 Critical; 9 Supported, 16 Partially Supported, 5 Unsupported, 4 Contradicted) and `claims.json`. No claim differed. `claims.json` was rebuilt with `build_claims.py --write` after the block edits (0 problems).

## 5. Defence pass

Severity re-rated on the rubric's tests alone. No severity or verdict changed.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (Major) | "Sec. 4.1 and 4.2 say plainly that XRD and EDX are for SSD = 18 cm; structure is a representative film." | yes (A-02 block: the paper states it, but the Abstract and Conclusion go on to say structure was "systematically investigated" and that SSD controls "the structural, optical and electrical properties") | none; the rubric's limitation rule (a limitation the paper states is at most Minor unless its conclusions ignore it) does not apply because the Conclusion (p. 11) ignores it | not a lowering; the paper's limitation is stated at pp. 5–6 but contradicted by Conclusion p. 11 |
| A-04 (Major) | "The source powder is Sb2S3, the film is amorphous as is usual for evaporated Sb2S3, and EDX shows Sb and S." | yes (A-04 block, alternatives (i)–(iii)) | none; Sb:S = 0.99 against 0.667 (Table 2, p. 5), uncommented, is the paper's own number, so the identity of the Sb–S film is not established; headline claim stands only in a narrower form, which is Major | — |
| C-02 (Major) | "Eg is given to three decimals; the abstract itself says the variation is marginal; Sb2S3 rises monotonically." | yes (C-02 and C-03 blocks; Topic I-3) | none | The abstract's "marginal" (p. 1) does not answer the objection: the text (p. 8) and Conclusion (p. 11) say "increase gradually" and "systematic shift", while only Sb2S3 is monotonic (Fig. 7). Doubt about headline status: C-02 is repeated in the Conclusion, so the registry flag stays |
| C-05 (Major) | "The thickness is from the envelope method (Sec. 4.3); 'Table 1' was a slip; thickness must fall with SSD." | yes (C-05 block: trend recovered from Table 4 and checked against α; absolute size 7–13 times the mass bound) | none | — (the cross-check of α against t in Sec. 2 supports the trend, not the absolute size) |
| C-06 (Major) | "Eq. 3 is a typesetting slip; the code used the standard form; n is not a headline result." | yes (C-06 block: alternatives, and the finding does not depend on [11]'s content) | none, but borderline: on its own the Eq. 3 slip and the wrong source would be Minor; it is rated Major because no n or fringe data are shown anywhere, so the envelope-method thicknesses behind the headline C-05 and α, ρ lack their basis | Sec. 4.3 p. 7 (Eq. 3 printed with 2S multiplying both terms) does not answer it; the verdict "Unsupported" says no n is shown and the formula as printed fails the S limit |
| D-06 (Major) | "σ differs by up to 47 % between SSDs, R rises 1.7–1.8 times; the Conclusion says the dependence is clear." | yes (D-06 block: R rises as thickness falls, σ is non-monotonic, no replicate) | none | — |
| E-01 (Major) | "Thickness, R, Eg and σ all change with SSD; the abstract concedes the gap change is marginal." | yes (E-01 block) | none | Abstract p. 1 and Fig. 7/Table 4: changes are shown, but Eg and σ changes are not shown to exceed scatter |
| E-02 (Major) | "'Promising candidate' is hedged; Eg < 2 eV and α > 10⁴ cm⁻¹ are the standard screen; the Introduction (p. 2) says electrical properties matter too." | yes (E-02 block, alternatives) | none; examined for a lowering to Minor and kept: the Introduction passage (p. 2) states what suitability depends on but the Abstract draws the conclusion from the optical properties alone, and the paper's own Table 4 (σ ≈ 10⁻⁸ S/cm) is not discussed as an absorber property. The absorber claim is not repeated in the Conclusion; if the abstract's significance sentences are not counted as headline, this finding would be Minor, but the registry rule (abstract results are headline) is stated and was kept | — |
| E-03 (Major) | "The prior ~5 % CdSe cell (p. 2) shows CdSe works in a device." | yes (E-03/E-04 blocks: uncited, no structure, role unstated; [4] concerns buffer/window use per the paper's own wording) | none | Introduction p. 2 describes the earlier cell without a citation or device role, so it does not answer the objection |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Implied/bound ratio given as "6–11 times"; the like-for-like ratios are 7.5–12.9 | "7–13 times" (with the per-material values in the C-05 block) | 06_synthesis.md (2), 03_scrutiny/group_C.md (2), group_D.md (1), claims.json (rebuilt) | C-05, D-03 | no |
| 2 | σ spread "11–17 % of the mean" omitted that CdSe is 7 % | "7–17 %" with the three values | group_D.md | D-06 | no |
| 3 | Synthesis I-3 gave "15–47 %", the block gives 18–47 % | 18–47 % | 06_synthesis.md | D-06 | no |
| 4 | C-07 said "no curve reaches 10⁵" and read 4×10⁴ maxima off panels clipped at 4×10⁴ | states that two panels are clipped, only 6b shows a maximum (≈ 6×10⁴), and that whether 10⁵ is reached cannot be told | group_C.md (block, summary), synthesis Minor list, claims.json (rebuilt) | C-07 | no (Partially Supported, Minor) |
| 5 | "[11] is not a source of the envelope method" went beyond an abstract sentence | wording changed to "by the abstract sentence read, unrelated; full text not read"; summary "[11] is a retracted review on 2D photodetectors" | group_C.md (C-05, C-06 blocks, summary), 06_synthesis.md §6, 04_references/ref_11.md, citations.json (C-006 note) | C-05, C-06 | no |
| 6 | C-01 said the D1–D3 edges coincide, but the D3 transmittance edge lies between D1/D2 and D4 | block states that the α edges coincide and the D3 transmittance edge is intermediate | group_C.md | C-01 | no |
| 7 | Citation status: three background references (C-011, C-012, C-013) had an abstract available | upgraded to abstract/confirmed with quote and scoped note; synthesis count "6 opened, 11 record only", §6 and Appendix B and C updated | citations.json, 06_synthesis.md | none | no |
| 8 | Two quoted strings in the synthesis and group B were paraphrases | quotation marks removed | 06_synthesis.md, group_B.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error), none of the superseded wordings ("6–11", "11–17 %", "15–47 %", "not a source of the envelope method", "no curve reaches 10⁵", "unrelated review") remains, and the 04_references and citations notes agree with the synthesis.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-001 ([4], E-02/E-03 context only; the review uses the paper's own description of it), C-003, C-004, C-005 (ad hoc checklist benchmarks, methods), C-008 ([12], Eq. 4 source; its content is not used), C-009 (Swanepoel, where the original formulae are; the Eq. 3 finding does not need it), C-010, C-014, C-015, C-016, C-017 (background references, no statement rests on them). Statements resting on opened sources: C-002 (the 7.66 % figure does not contain 10.75 %; E-05), C-006 and C-007 ([11]'s subject by one abstract sentence and its retraction notice record; the notice's stated reason was not reached), C-011 to C-013 (general background statements only). No Critical severity and no Contradicted verdict rests on an unverified source. The arXiv record (checked in Phase 7 through the arXiv API) shows v1 published 2026-10-05, comment "12 Pages, 9 Figures", no journal reference and no withdrawal.
