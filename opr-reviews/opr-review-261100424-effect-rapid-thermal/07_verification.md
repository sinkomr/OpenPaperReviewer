# Verification log

Done in a fresh context: no. No sub-agent tool was available in this session (no in-session agent launcher was offered), so the whole method, Phase 7 included, was run by a single agent in one context. The checks below were made against the phase files, the paper text and figure renders, and the opened sources, not from memory, but a checker that wrote the files is less independent than the method intends. No sub-agents were used.
Web access: yes

This run was not resumed: the output folder did not exist at the start.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Yen et al. 1967 | abstract | could not open (relevant content) | — | kept unverified; C-04 rests on C-003 |
| C-005 | Lu and Lo 2002 | metadata | could not open | — | kept unverified; D-07 judged on the paper's data and is not Contradicted |
| C-009 | Annunziata et al. 2010 | abstract | could not open (relevant content) | — | kept unverified; B-09 kinetic-inductance estimate marked as reviewer calculation; B-09 verdict rests on the paper's absence of an estimate |
| C-010 | Werthamer et al. 1966 | abstract | could not open (relevant content) | — | kept unverified; B-08 Bc2(0) extrapolation marked as reviewer calculation; verdict Partially Supported, not Contradicted |

Valid: C-001, C-002, C-003, C-006, C-007, C-008 (6 sources). All ten records were confirmed with `verify_citations.py` (10 matches, no notices). Publisher pages on pubs.aip.org served a bot-check page and linkinghub.elsevier.com was not reachable; abstracts came from OpenAlex. The paper's own references that the review mentions only by record (e.g. [24], [28], [29], [30], [31], [32]) carry no verdict and are covered by the Phase 1 record check (35/35 match).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 | 60.2 nm | 60.18 nm | 0.59 Å × 1020 | yes |
| B-02 | ≈24% | 23.5% | (2.94 − 2.38)/2.38 | yes |
| B-03 | +0.19 K step | 0.19 K | 2.94 − 2.75 | yes |
| B-04 | ΔT/Tc 0.015 → 0.006 | 0.0147, 0.0058 | 0.035/2.38; 0.017/2.94 | yes |
| B-07 | ≈29% drop | 29.0% | 1 − 7.45/10.5 | yes |
| B-07 | R ratio from Fig. 1(a) ≈0.72 | 0.717 | 1.65/2.3 | yes |
| B-07 | text's 32% | 32.4% | 1 − 7.1/10.5 | yes (as the text's arithmetic) |
| B-08 | slopes 0.83 and 0.65 T/K | 0.833, 0.652 | 0.4/(2.38 − 1.90); 0.6/(2.95 − 2.03) | yes |
| B-08 | Bc2(0) ≈1.37 and ≈1.32 T | 1.368, 1.323 | 0.69 × 2.38 × 0.833; 0.69 × 2.94 × 0.652 | yes |
| B-09 | Lk ≈6.1 and ≈3.5 pH/□ | 6.08, 3.49 pH/□ | ħRs/(π·1.764·kB·Tc) with Rs 10.5, Tc 2.38; Rs 7.45, Tc 2.94 | yes |
| C-04 | 0.9% | 0.87% | 4.277/4.240 − 1 | yes |
| C-05 | spread 0.011 → 0.005 Å | 0.011, 0.0048 | 4.277 − 4.266; 4.2433 − 4.2385 | yes |
| C-09 | 111 −25%, 200 −16%, 220 −21% | 24.6%, 16.0%, 21.0% | (1.42 − 1.07)/1.42; (1.62 − 1.36)/1.62; (2.05 − 1.62)/2.05 | yes |
| C-10 | ψ ≈ 17.4° for 111 | 17.35° | 36.7°/2 − 1° | yes |
| D-01 | ≈6 at.% C | 5.8% | 0.13/(1 + 0.82 + 0.31 + 0.13) | yes |
| D-02 | ≈52% | 51.6% | 1 − 0.15/0.31 | yes |
| D-04 | O share of anions 27% → 15% | 27.4%, 15.5% | 0.31/(0.31 + 0.82); 0.15/(0.15 + 0.82) | yes |
| E-04 | ρ ≈ 63 µΩ cm | 63 µΩ cm | 10.5 Ω × 60 nm | yes |
| F-02 | +0.06 K at 400 °C | 0.06 K | 2.44 − 2.38 | yes |

Figure readings (Tc, ΔT, Rs, RRR, lattice parameters, FWHM, ratios) were taken from 300–600 dpi renders of pages 5–7 and cross-checked between panels where possible (Fig. 1(a) vs 1(c); Fig. 1(b) vs 1(d) zero-field points).

## 3. Quotations

All 47 claim texts in `02_claims_registry.md` (and in `claims.json`) were compared by script with the pdftotext output, whitespace and case normalized. 42 matched directly; the five others (A-03, C-02, C-10, D-04, E-06) differ only by extraction artefacts, checked by eye against the PDF: a page number inserted at a page break (A-03 "approached / 3 / comparatively"; E-06 "modifying the / 8 / electronic structure") and hyphens dropped by pdftotext at line ends ("Grazingincidence", "Ti–Ndominated" for the printed "Grazing-incidence", "Ti–N-dominated"). All quotes are within 60 words. Quotations inside the scrutiny blocks ("cannot be isolated…", "Confirming a (111) preferred orientation would require…", "suggests texture evolution", "may reflect an increased fraction…") were re-checked against the paper. Locations were recorded from the page renders during extraction.

## 4. Consistency

Verdict, severity and confidence for every claim were extracted by script from the scrutiny blocks into `claims.json`, and Appendix A of the synthesis was compared with `claims.json`: no differences. Verdict counts: 22 Supported, 11 Partially Supported, 6 Unsupported, 5 Contradicted, 3 Cannot Evaluate (47 claims).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-01 | "Result in" is shorthand; the body and Conclusion are explicit that contributions cannot be isolated. | yes, E-01 judges the abstract sentence as written and credits the Conclusion (E-09 Supported) | none |
| E-02 | The two steps are visibly larger than the others in Fig. 1(b). | yes, E-02: 800–900 °C is credited (E-05 Supported); 400–500 °C exceeds neighbours by ≈0.06 K with no uncertainty | none |
| E-03 | The coincidence with the disappearing (200) broadening is specific. | yes, E-03: O/Ti also changes there and Rs/ΔT barely change; W–H plot missing | none |
| E-07 | The paper says "consistent with" and that the processes overlap. | yes, E-07 credits the oxygen stage; the structural "first stage" claim is the part not shown | none |
| C-10 | The body hedges correctly; only the abstract is firm. | yes, C-10 is about the abstract sentence; the body's wording is credited | none |
| B-08 | Higher Tc at each measured field is improved tolerance. | yes, the strongest reading states exactly that; Partially Supported because Bc2(0) is not shown to improve | none |
| D-04 | Halved oxygen at constant N/Ti does make the environment more Ti–N-dominated. | yes, the strongest reading accepts this; what is not shown is the stated increase in Ti–N and N 1s | none |
| F-02 | RTA is used in front-end fabs; intermediate stages can tolerate 900 °C. | yes, F-02 accepts front-end compatibility; the gap is BEOL and device metrics | none |

No Critical finding was made. The Contradicted verdicts (B-03, B-05, B-07, C-01, C-03) each rest on a location in the paper's own figures; the authors could answer C-01 by showing the 39.5–40° peak is an artefact, but the claim as written ("All diffraction peaks are indexed") is inconsistent with the figure as published, so the verdict stands at Minor with Medium confidence.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Registry header gave 42 claims | Changed to 47 | 02_claims_registry.md | none | no |
| 2 | B-09, E-02, E-03 and E-07 were marked headline in the registry (carried over from the Phase 0 list, items H7 and H8). The validator flagged B-09, E-02 and E-03 (headline + Unsupported requires Critical). On re-reading, none of them is a claim the title, abstract or Conclusion depends on: the kinetic inductance appears only as one item in an abstract list with no estimate anywhere in the paper, and the two-stage mechanism appears only in §3.3, while the Conclusion says contributions "cannot be isolated". | Headline set to no for B-09, E-02, E-03, E-07 on these merits; verdicts and severities unchanged (B-09 Minor; E-02, E-03, E-07 Major, since a substantial §3.3 conclusion changes). The Phase 0 headline list in `00_extraction.md` (H7, H8) is the initial list and was not edited. | 02_claims_registry.md, claims.json, 06_synthesis.md | B-09, E-02, E-03, E-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-004 (Yen 1967): second source for 4.240 Å in C-04; C-04 rests on C-003.
- C-005 (Lu and Lo 2002): the paper's support for D-07; D-07 is Unsupported on the paper's own data.
- C-009 (Annunziata 2010): benchmark for the kinetic-inductance relation in P-39 and the reviewer's estimate in B-09.
- C-010 (Werthamer et al. 1966): benchmark for the Bc2(0) extrapolation in P-40 and B-08.
