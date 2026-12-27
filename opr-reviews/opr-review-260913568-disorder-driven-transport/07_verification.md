# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, including this phase, ran in one agent (SKILL.md allows this). The checks below were made by re-opening each source file and the paper, not from memory, but the checker is the agent that wrote the review.
Web access: yes

The run was not resumed: the output folder did not exist when the run started.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Werthamer, Helfand, Hohenberg 1966 (ref. 26) | metadata | could not open | — | keep as unverified; used only for its title (spin terms), no verdict rests on it |
| C-005 | Helfand, Werthamer 1966 (ref. 27) | metadata | could not open | — | keep as unverified; no verdict rests on it |
| C-007 | Chen et al. 2023 (ref. 29) | metadata | could not open | — | keep as unverified; B-11 rests on Fig. 6 and C-006 |
| C-011 | Anders 2010 (ref. 23) | metadata | could not open | — | keep as unverified; B-09 rests on the images |
| C-012 | Pilloud et al. 2003 (ref. 1/22) | metadata | could not open | — | keep as unverified; B-02 is Cannot Evaluate |
| C-013 | Patsalas and Logothetidis 2001 (ref. 21) | metadata | could not open | — | keep as unverified; B-02 is Cannot Evaluate |

Valid: C-001, C-002, C-003, C-006, C-008, C-009, C-010 (7 sources). Records of all 13 were confirmed by scripts/verify_citations.py (paper references) or on arXiv (C-009, C-010). Each quotation in citations.json was re-found in the downloaded text (C-001, C-002, C-009, C-010) or in the Crossref/OpenAlex abstract (C-003, C-006, C-008). C-010's quotation is transcribed from mathematical glyphs in the PDF text layer ("Hp = 1.84 T/K × Tc").

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04 Fig. 5 slope and T0 | 0.48 K^1/4; ≈ 0.05 K | 0.482; 0.054 K | (6.485 − 6.35)/(0.66 − 0.38); 0.482⁴ | yes |
| D-04 exponent, T0 = 0.05 K | 0.18–0.24 | 0.178–0.240 | (0.05/50)^0.25, (0.05/15)^0.25 | yes |
| D-04 exponent, T0 = 5e-5 K | 0.03–0.04 | 0.032–0.043 | (5e-5/50)^0.25, (5e-5/15)^0.25 | yes |
| D-04 exponent, T0 = 0.6 K | 0.33–0.45 | 0.331–0.447 | (0.6/50)^0.25, (0.6/15)^0.25 | yes |
| D-04 change of hopping factor | ≈ 1–12 % | 1.1 % to 12.3 % | exp(0.043 − 0.032); exp(0.447 − 0.331) | yes |
| D-03 resistance change | ≈ 14 % | 14.5 % | exp(6.485 − 6.35) | yes |
| C-07 ξ for 6.4, 10.9, 13.0 T | 7.2, 5.5, 5.0 nm | 7.17, 5.49, 5.03 nm | [Φ0/(2π µ0Hc2)]^1/2, Φ0 = 2.0678e-15 Wb | yes |
| C-04 Pauli limit | ≈ 5.7 T | 5.70 T | 1.84 T/K × 3.1 K | yes |
| C-03 WHH slope | ≈ 5.1 T/K | 5.10 T/K | 10.9/(0.69 × 3.1) | yes |
| C-03 Eq. 3 at 2.0 K | ≈ 5.0 T | 5.00 T | 6.4 × [1 − (2.0/3.1)^3.47] | yes |
| B-06 R□ span | factor ≈ 25, 1.4 decades | 24.6; 1.39 | 1300/52.8 | yes |
| B-08 width ratio | ≈ 1.6 | 1.62 | 34/21 (read from Fig. 3d) | yes |
| D-07 T0 span | ≈ 4 decades | 4.1 | log10(0.6/5e-5) | yes |
| E-01 T0 span in Fig. 8 | ≈ 1.8 decades | 1.81 | log10(0.13/0.002) | yes |

Values read from figures (Tc midpoints, T0 range, column widths, R□ axis range of Fig. 7) are estimates from 100–250 dpi renderings and are stated as approximate in the review.

## 3. Quotations

All 46 claim texts in claims.json were compared with the PDF text layer by a normalised string match. 40 matched directly. The other 6 (A-02, B-02, B-04, D-03, D-07, D-08) differ only because a superscript reference number sits inside the sentence, or because a figure caption or page break interrupts it in the text layer, or (D-08) because of the printed typo "l1 ocalization". Each was checked by eye against the page and is verbatim apart from these; the registry header records the convention. Locations were checked against the page images.

## 4. Consistency

Verdict, severity and confidence for every claim were generated into claims.json from the scrutiny blocks by script, and the synthesis Appendix A was compared with claims.json row by row: no differences. Headline assessments in synthesis §9 match the verdicts (Supported → established; Partially Supported → established in part; Unsupported → not established; Contradicted → contradicted).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-04 (Contradicted, Critical) | "Fig. 5 shows T−1/4 is the most linear form; we only claim the data are best described by Mott VRH." | yes, in D-04 and D-03: the empirical statement is accepted (D-03 Supported); the claim judged is "indicating phonon-assisted hopping between localized states", which the T0 values rule out | none |
| D-04 | "T0 values could be small because the density of states is large; VRH can still apply." | yes: whatever the density of states, the Mott law requires (T0/T)^1/4 ≫ 1 (hop longer than localization length) [C-009]; here it is < 0.5 | none |
| D-08 (Critical) | "We say only 'consistent with', within the Mott framework." | partly: the Conclusion says "confirms ... as the governing mechanism", and that is the text judged | none |
| E-02 (Critical) | "Fig. 8 shows no dependence of Tc on T0 over two decades; that is the decoupling." | yes: E-01 is Supported; E-02 is the inference about localization physics, which needs T0 to be a localization measure (D-04) and is confounded by power density | none |
| E-03 (Critical) | "It is offered as an explanation, not a demonstration ('can be explained')." | yes: the abstract and Conclusion present it as the explanation; no measurement tests it; a headline interpretation offered without evidence is Unsupported | none |
| F-02 (Critical) | "We did not substitute any element; ZrN stays ZrN." | yes: varying the nitrogen supply to a reactive nitride changes N/Zr, a chemical change; composition is not measured, and ref. 19 reports mixed phases [C-008]. The verdict is Unsupported (not Contradicted) because no composition data show a change | none |
| C-04 (Major) | "The abstract says 'standard ... WHH model', i.e. the orbital form we fit." | yes: the narrower form (orbital-only WHH fails) is what is credited; spin terms were not tested, and the data approach Hp | none |
| C-05, C-07 (Major) | "We state the model dependence in the text." | yes: credited in §2 of the synthesis; the abstract states 6.4 T and 7 nm without it | none |
| B-12 (Major) | "R□ is a standard proxy for disorder." | yes: the proxy is accepted as a proxy, but it does not make disorder the control parameter as against composition | none |
| B-01, B-03, F-01, F-03, D-07 (Major) | Each holds in narrower form. | yes, narrower forms stated in each block | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Severity Major had been given to five headline claims judged Contradicted or Unsupported, on the reasoning that a narrower observation stood. That narrower observation is a separate registered claim (D-03, D-06, E-01), and each of these claims is an interpretation that does not stand as written. The rubric makes a headline claim that does not stand Critical. Re-judged on the merits: D-04 is the paper's central mechanism (title and abstract), D-08 and E-02 are its stated physical conclusions, E-03 is its stated explanation, F-02 is a significance claim. Each fails as written, each with a checkable basis in the paper (Figs. 5, 7, 8; p. 5; absence of composition data) and confirmed sources (C-009, C-008). The validator flagged these, but the change is justified by the claims' merits. | Severity set to Critical | 03_scrutiny/group_D.md, group_E.md, group_F.md, 06_synthesis.md (§3.1, §8, Appendix A), claims.json | D-04, D-08, E-02, E-03, F-02 | no (verdicts unchanged; severity changed) |
| 2 | Phase 1 mentioned Clogston (1962) as the original Pauli-limit source without opening it | Mention removed; C-010 is the only Pauli-limit source used | 01_checklist_and_references.md | C-04, C-05 | no |
| 3 | Registry header said 41 claims | Corrected to 46 | 02_claims_registry.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was found in error; "Clogston" now appears only as the name of the limit in P-45 and Phase 1 Part B).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-004 (ref. 26): the remark in C-04 and ref_26.md that the cited WHH paper is, by its title, the one with spin and spin–orbit terms. It is supporting only; C-04 rests on the paper's Eq. 2, Fig. 4b and C-010.
- C-005 (ref. 27): none beyond the record.
- C-007 (ref. 29): part of the literature check of B-11 (Partially Supported, Minor).
- C-011 (ref. 23): B-09 classification context (Supported on the images).
- C-012, C-013 (refs. 1, 21): B-02 (Cannot Evaluate).
