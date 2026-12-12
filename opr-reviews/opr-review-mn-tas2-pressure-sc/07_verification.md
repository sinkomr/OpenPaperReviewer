# Verification log

Done in a fresh context: no (this run had no sub-agent tool; Phase 7 was done by the same agent that wrote phases 0-6, re-opening every source and re-reading the paper's passages rather than relying on memory)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Abrikosov & Gor'kov, Sov. Phys. JETP 12, 1243 (1961) | none | could not open (no DOI or arXiv id; not attempted further) | none | kept as unverified; it is only named as the theory the paper cites, and no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Each was re-opened in this phase: C-003, C-004 and C-005 as arXiv full texts (quotations re-found with a text search of the downloaded PDFs); C-001 as the Crossref-deposited abstract; C-002, C-006 and C-007 as OpenAlex abstract records. Records (authors, title, venue, year, identifier) agree with `scripts/verify_citations.py` output and the arXiv API record for C-005 (journal ref Phys. Rev. B 78, 104520 (2008), doi:10.1103/PhysRevB.78.104520). For C-001 and C-002 the review uses only what their abstracts state, and says where a statement needed their full text (E-06, Appendix C).

`scripts/verify_citations.py` was run in Phase 1 on the paper's 45 references with identifiers: 45 matches; correction notices on [21] (background only).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 | expansion 2.16 % | 2.156 % | (12.32 − 12.06)/12.06 | yes |
| A-01 | 2θ(002) = 14.37° for c = 12.32 Å | 14.37° (d = 6.164 Å) | λ/(2 sin θ) = 1.5418/(2 sin 7.185°) | yes (corrected in this phase; see §6) |
| A-08 | slope ≈ −4.2 | −4.23 | (−3.17 − 0)/(−1.37 + 2.12), axis values read from Fig. 1(d) | yes |
| A-09 | Tf(1 Hz) ≈ 13.91 K, Tf(1488 Hz) ≈ 14.39 K, δTf ≈ 0.011 | 13.905, 14.389, 0.0110 | 13.8(1 + 10^x); δTf = ΔTf/(Tf × log10 1488) = 0.484/(13.905 × 3.173) | yes |
| B-06 | 90 % level ≈ 0.265 Ω | 0.2655 Ω | 0.9 × 0.295 Ω (normal state read from Fig. 2(c)) | yes |
| B-08 | ξ(0) = 11.0 nm | 11.04 nm | [2.0678×10⁻¹⁵ Wb/(2π × 2.7 T)]^½ | yes |
| B-08 | Pauli limit ≈ 6.0 T | 6.05 T | 1.86 T/K × 3.25 K | yes |
| C-02 | α ≈ −0.83, −0.73, +0.40 mΩ/T | −0.827, −0.727, +0.400 | Ryx at 5.5 T / 5.5 T: −4.55, −4.0, +2.2 mΩ read from Fig. 2(d) | yes |
| D-06 | a implied by V0 = 3.325 Å | 3.3246 Å | [117.93/((√3/2) × 12.32)]^½ | yes |
| D-06 | V(1.6 GPa) ≈ 113 Å³ | 113.4 Å³ | third-order BM with stated V0, B0, B0′, solved for P = 1.6 GPa | yes |
| E-05 | Tc three to five times lower | 2.95 to 5.05 | 9.6/3.25 and 16.4/3.25 | yes |
| D-04 | c/a change about 1 % | (3.32 − 3.285)/3.285 ≈ 1.1 % | values read from Fig. 3(d) inset | yes |

## 3. Quotations

All 45 claim texts in `claims.json` were compared by script with the paper's extracted text (whitespace normalized; ellipses treated as cuts). 42 matched directly; A-05, C-02 and E-02 span a page break where the page number is interleaved in the extracted text, and match once page numbers are removed. Quotations of the paper inside the scrutiny files and synthesis ("less sensitive to weak additional reflections…", "cannot be quantitatively separated from the present transport data", "microscopic inhomogeneity cannot be completely excluded", "all diffraction peaks can be well indexed…", "nonhydrostatic stress and pressure gradients … particularly in the megabar regime") were checked against the text; all verbatim, with ellipses marking cuts. Locations were checked against page numbers printed on the PDF.

## 4. Consistency

Verdict, severity and confidence for all 45 claims were compared by script across the scrutiny blocks, the synthesis Appendix A and `claims.json`: all agree after the corrections in §6.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-02 | "Expected to" marks a theory-based expectation (Abrikosov-Gor'kov), the sample has frozen local moments, and nonmagnetic Cu intercalation at low x raises Tc, so magnetism is the natural suspect. | yes, in E-02: C-005 shows Cu at 12 % also lowers ambient Tc below 2 K, and the paper itself concedes the contributions cannot be separated | none |
| D-08 | The abstract compares observations, not materials: "no resolvable transition" here differs from the "modification reported" there, which is literally true, and the body states the sensitivity caveat. | partly | confidence lowered from High to Medium; verdict kept, because the next abstract sentence draws a material conclusion from the comparison and the caveat is absent from the abstract |
| F-02 | "A promising route for exploring" claims only a direction for research, which one clear example can justify. | partly | confidence lowered from High to Medium; verdict kept, because "establishing" from one composition outruns the evidence |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-01 check gave d ≈ 6.18 Å, c ≈ 12.36 Å for 2θ = 14.3°; recomputed d = 6.19 Å, c = 12.39 Å | replaced with the range 14.3-14.4° → c ≈ 12.33-12.39 Å and 2θ = 14.37° for c = 12.32 Å | 03_scrutiny/group_A.md | A-01 | no |
| 2 | Extraction listed zero resistance at 147.2 GPa "below ~2.6 K"; the zoomed figure shows zero near 1.6 K | corrected to about 1.6 K with 90 % point about 3.3 K | 00_extraction.md | B-05, B-06 | no |
| 3 | D-08 blocked-by listed D-02, which is Supported | removed blocked-by | 03_scrutiny/group_D.md | D-08 | no |
| 4 | D-08 and F-02 confidence High after defence pass | lowered to Medium | group_D.md, group_F.md, claims.json, 06_synthesis.md | D-08, F-02 | no |

Final sweep: no source was marked as an error, so no removal was needed; a search of the phase files for each citation id found only C-001 to C-008, all in `citations.json`.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Abrikosov-Gor'kov), named in E-01 as the theory the paper cites; no verdict rests on it. In addition, C-001 and C-002 were confirmed at abstract level only; statements about their full content (pristine SC-I values and resistance behaviour in [9]; TEM, lattice and Hall details in [37]) are marked unverified in the synthesis (Appendix C) and E-06 carries Low confidence.
