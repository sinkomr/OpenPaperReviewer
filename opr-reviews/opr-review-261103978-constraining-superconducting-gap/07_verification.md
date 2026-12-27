# Verification log

Done in a fresh context: no. No sub-agent tool was available in this run, so the whole method, Phase 7 included, was run by one agent, as SKILL.md allows. The checks below were done by re-opening every source file and recomputing from the paper rather than from memory, but a checker that wrote the review may still see what it expects; an expert check is advised.
Web access: yes

Run status: fresh run (the output folder did not exist at the start); not resumed.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Tanaka et al., PRB 98, 121410(R) (2018) | metadata | could not open | none | kept as unverified; A-03 (Supported) also rests on C-006 and C-007, which were read |
| C-012 | Tersoff and Hamann, PRL 50, 1998 (1983) | metadata | could not open (not attempted beyond the record) | none | kept as unverified; C-01 (Supported) rests mainly on Fig. 2(a) |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-011 (10 sources). Each was opened in this run. Each record was confirmed by `scripts/verify_citations.py` on `citations.json` (12 matches, no notices). Each quotation was checked by string search against the downloaded text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Group C header; synthesis | G0 = 77.48 µS | 77.48 µS | 2e²/h = 2 × (1.6022e-19)² / 6.6261e-34 = 7.748e-5 S | yes |
| Group C header | 0.25, 0.28, 0.35 G0 | 0.245, 0.284, 0.348 | 19/77.48, 22/77.48, 27/77.48 (µS read from Fig. 2a) | yes |
| Group D header | 0.2 µS | 0.2 µS | 5 nA / 25 mV | yes |
| A-01 | 7.5; 8.1 | 7.5; 8.125 | 60 K / 8 K; 65 K / 8 K | yes |
| B-02 | 3.5 kBT ≈ 0.09 meV | 0.0905 meV | 3.5 × 0.08617 meV/K × 0.3 K | yes |
| C-05 | 15–25% at ±5 mV | 12–27% | 0.10–0.15 µS / 0.55–0.85 µS read from Fig. 1(b) | yes (rounded) |
| C-05 | ≈45% at +6 mV | 44% | 0.35 / 0.8 µS | yes |
| C-08 | excess ≤15% | ≤15% | max κ/κN in Region II ≈1.15 from Fig. 2(b) | yes |

The plot readings (Fig. 1b, 2a, 2b, 3d) were re-made from 250 dpi renderings of PDF pages 5, 8 and 10 during this phase and agree with the values in the group files to within the reading uncertainty stated in the synthesis, Appendix C.

## 3. Quotations

All 35 claim texts in `02_claims_registry.md` were compared with the paper's text by whitespace-normalized string search. All matched except E-06, where the PDF text has a line-break artefact ("tip-heightdependent"). The rendered page shows "tip-height-dependent", so the claim text is correct. The paper quotations used in the scrutiny files and the synthesis were checked by eye against the paper. The source quotations in `citations.json` were checked by string search against the downloaded source texts. C-008's quotation was shortened to avoid a hyphenation artefact.

## 4. Consistency

Verdict, severity and confidence were compared for all 35 claims across the scrutiny blocks, the synthesis Appendix A and `claims.json` (generated from the scrutiny blocks by script). No differences were found. Counts: 17 Supported, 11 Partially Supported, 2 Unsupported, 0 Contradicted, 5 Cannot Evaluate.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-05, C-07 (lower bound) | "Of order 6 meV" is approximate. The ±5 mV peaks may be bound states rather than a gap edge, and the measurement is weighted by matrix elements, as the paper says. | yes, in C-07 (Alternatives): Fig. 1(b) is stated to be defect-free, and the paper offers no bound-state reading | none; verdict kept at Partially Supported rather than lower |
| C-06 | "At small tip–sample separations" refers to a fit interval (Fig. S7) over which κ/κN is constant. | yes, in C-06: S7 not supplied, and near-contact literature [C-002, C-003] predicts non-constancy | none; Partially Supported rather than Contradicted, because S7 could show a constant window |
| C-08 | The Region III spread comes from the choice of −25 mV for normalization. Region II's excess recurs at all locations (Fig. S8). | partly: the normalization point does not explain a 15% difference between ±25 mV, and S8 cannot be seen | none; confidence kept at Medium; S8 noted as what could change the verdict |
| E-03, C-09 (upper bound) | 13 meV matches the ARPES maximum [26]. | yes, in C-09 and E-03: agreement with ARPES is outside support, and κ/κN ≈ 1 does not bound the largest gap | none |
| D-05 | Defect in-gap states are known to redistribute weight [22], and the 25 mV setpoint lies outside the 0–13 meV window. | yes, in D-05: the set-point integral runs from 0 to 25 mV and so includes the window; the intrinsic reading is called plausible but untested | none |
| C-10 | The robustness checks are in the Supporting Information. | yes: verdict is Cannot Evaluate, not negative | none |
| E-01, E-05 | The abstract's regimes are what Fig. 2(b) shows to the eye. | yes, in E-01: the strongest reading is stated region by region | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-008 quotation spanned a hyphenation artefact ("PbOtype") | shortened to the exact text before the artefact | citations.json | A-01 | no |
| 2 | Phase 4 quotation locations were given as page numbers not checked against the sources | replaced with section or figure locators | 04_references/ref_26.md, ref_29.md, ref_30.md, ref_37.md, ref_uncited_macdonald2016.md | none | no |
| 3 | Checklist item P-43 marked "complies" although the paper does not reconcile its bound with the ARPES minimum | changed to "departs" | 05_methods.md | C-07 | no |
| 4 | Short-form Supported claims had no citation ids in `claims.json` basis | added the citation ids used in their checks | claims.json | A-02, A-03, B-01, C-01, C-03, C-04, D-01, E-02, E-06 | no |

Final sweep: no source was marked as an error, so none needs removing. A search of every phase file for C-0nn ids found only C-001 to C-012, all of them in `citations.json`.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (ref. [28]) is one of three sources for A-03's 9–17 meV STM range; A-03 is Supported from C-006 and C-007. C-012 (ref. [34]) is the textbook source for C-01's exponential tunnelling; C-01 is Supported mainly from Fig. 2(a). No Contradicted verdict or Critical severity exists in the review.
