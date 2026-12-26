# Verification log

Done in a fresh context: no (no sub-agent tool was available in this run, so the whole method, including this phase, ran in one agent; checks were made against the source files and the paper with scripts rather than from memory)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Ogata et al., NQR, submitted (paper ref. 19) | none | could not open | | kept as unverified; no verdict below Supported rests on it alone (B-02 and E-01 judged on the paper's own data) |
| C-012 | Matsubayashi et al. 2025 (ref. 27) | metadata | could not open (content not read) | | kept as unverified; D-09 judged on the paper's data |
| C-013 | Li et al. 2022 (ref. 28) | metadata | could not open (content not read) | | as C-012 |
| C-014 | Khim et al. 2025, muSR (ref. 12) | metadata | could not open (content not read) | | kept as unverified; C-02/C-03 judged on the paper's data |
| C-015 | Khanenko et al. 2025 (ref. 23) | metadata | could not open (content not read) | | kept as unverified; C-05 judged on the paper's data |
| C-016 | Ogata et al. 2024 (ref. 18) | metadata | could not open (content not read) | | kept as unverified |
| C-017 | Watanabe, Yanase 2018 (ref. 20) | metadata | could not open (content not read) | | kept as unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-011 (10 sources). Each was opened as full text (arXiv versions), its record re-checked with `scripts/verify_citations.py` on `citations.json` (16 records match; C-010 has no identifier), and its quotation located in the downloaded text. Quotations from two-column papers (C-001, C-002, C-004, C-005, C-006, C-007) were reassembled from interleaved column text and read in column order. Two caveats are recorded in the citations: C-002 was read as arXiv v1, not the published version; C-003 (arXiv v1) supports the parity assignment and H_c2 but does not contain H_c = 31 mT, which the paper attributes to it. Neither caveat is used as the basis of a negative verdict.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | H_int = 27 mT | 27.4 mT | (0.3 - (-0.1))/2 MHz / 7.2919 MHz/T | yes |
| D-05 | K_dia = -0.0043% | -0.0043% | xi = (2.068e-15/(2 pi 14))^0.5 = 4.85 nm; kappa = 14/(1.414 x 0.031) = 319; H_c1 = 0.031 ln 319/(1.414 x 319) = 0.396 mT; lambda_d = (2 x 2.068e-15/(1.732 x 1.2))^0.5 = 44.6 nm; -(0.396e-3/1.2) x ln(0.38 x 44.6/(1.6487 x 4.85))/ln 319 = -3.30e-4 x 0.751/5.766 | yes |
| D-10 | H_P = 3.80 T (1.2 T), 4.06 T (4.5 T) | 3.799, 4.061 T | delta chi = 6.022e23 x 9.274e-21 x 8e-4/15500 = 2.88e-4 emu/mol Oe; V_m = 180.66e-24/2 x 6.022e23 = 54.4 cm3/mol; chi_SI = 4 pi x 2.88e-4/54.4 = 6.66e-5; 0.031/(6.66e-5)^0.5 = 3.80 T; x (8/7)^0.5 = 4.06 T | yes |
| D-10 | range 3.3-4.8 T | 3.32-4.76 T | Delta K = 0.105% and 0.051% | yes |
| ref_17 / D-10 | Delta K = -0.2% gives 2.4 T | 2.40 T | 3.80 x (0.08/0.2)^0.5 | yes |
| D-03 | Delta K(1.2 T) ~ -0.09% | -0.091% | 1.71 - 1.855 + 0.10 x 0.54 | yes (paper -0.078 +- 0.027) |
| D-03 | reduction ~4% of spin shift | 3.8% | 0.08/(1.85 + 0.24) | yes |
| D-04 | 8 T Delta K between -0.003 and +0.007% | -0.003, +0.007% | raw 2.020 - 2.035 = -0.015; slopes 0.022 and 0.040 %/K x 0.54 = +0.012, +0.022 | yes |
| D-09 | Volovik residual at 8 T 0.025% (sqrt), 0.034% (linear) | 0.0248, 0.0339% | 0.08/(1 - (1.2/13)^0.5) = 0.115; x (1 - (8/13)^0.5); 0.08/(1 - 1.2/13) = 0.088; x (1 - 8/13) | yes |
| E-01 | second-order shifts +0.0004%, +0.022% | 0.00042%, 0.0217% | (0.013/4.5)^2/2; (0.025/1.2)^2/2 | yes |
| Topic 3 | cos 7.3 deg = 0.992 | 0.9919 | | yes |
| Topic 3 | 75As frequency ~58-73 MHz at 8-10 T | 58.3, 72.9 MHz | 7.2919 x 8, x 10 | yes |
| B-04 | 3 mT gives 0.044 MHz split | 0.0437 MHz | 2 x 7.292 x 0.003 | yes |
| C-06 | As(2) rise x11 at 4.5 T, x10 at 8 T; As(1) x6, x4.5 | read from Fig. 4 | 40/3.5, 12/1.2; 55/9, 14/3.1 | yes, within reading precision |

## 3. Quotations

All 41 claim texts were compared with the paper text by script (NFKC-normalized, punctuation and spaces removed): 39 match in one piece; B-01 and D-02 cross a page break where pdftotext inserts a figure caption, and match on either side of it. Mathematical symbols are transcribed (e.g. "TSC", "μ0H0"), as the registry states. Locations were checked against the page numbers printed in the PDF. Source quotations in `citations.json` were located in the downloaded source texts (Section 1).

## 4. Consistency

Verdict, severity, confidence and blocked-by for every claim were compared by script between the five scrutiny files and the table from which `claims.json` and synthesis Appendix A are generated: no differences. The headline table in synthesis section 9 was checked by hand against those verdicts.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-05 (change not at H*) | "Low-field and high-field" in the abstract means below and above ~7 T, not SC1 and SC2. | yes, in E-05: the paper itself uses "low-field SC (SC1)" and "high-field SC (SC2)" (p. 9), and the abstract says the change establishes "their even- and odd-parity characters", which in the literature it cites (refs 4, 5) are SC1 and SC2 | none |
| D-14, E-06 (setup change) | Delta K is a difference at fixed field within one setup, so set-up offsets cancel; heating was checked at 8 T; the 7.3 deg tilt is irrelevant. | yes, in D-14 and Topic 3: the review agrees offsets and tilt cancel and that 8 T was heat-tested; the remaining concern is field-dependent, setup-dependent heating and mounting, which only an overlap field would exclude. Verdict kept at Partially Supported (not Unsupported) because the reply answers most of the concern | none |
| D-14 (small contrast) | Fig. 3B gives Delta K(8 T) = +0.012 +- 0.003%, more than 10 sigma from a 0.025-0.034% Volovik residual. | yes, in D-04 and D-09: the plotted error does not include the slope uncertainty, and recomputing Eq. 1 with two reasonable slope ranges spans -0.003 to +0.007%; the review still credits the 8 T point as disfavouring a Volovik residual | none |
| A-07 (heating) | 1/T2 at 8 T drops below T_SC (Fig. 4), showing the sample is superconducting during measurement. | yes, in A-07: credited; it bounds heating for T2 sequences, which used weaker pulses | none |
| E-03 (coexistence) | The paper only says coexistence is "reasonable" and the abstract says "likely associated". | partly: the body hedges, but the abstract says the field evolution "reveals a region in which even- and odd-parity components coexist" without a hedge; the hedge ("likely") applies only to the AFM association, which E-04 judges | none |
| E-04 | The co-location of AFM order and Delta K < 0 is shown at every measured field. | yes: E-04 credits the co-location and is Partially Supported, not Unsupported | none |
| B-06 | Two independent coincidences (field, sample) plus onset at T0 make the link compelling. | yes, in B-06: credited as a reasonable inference; "demonstrating ... originates" asks for more | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-07 block exceeded the word budget for a non-headline claim | Shortened; content and verdict unchanged | 03_scrutiny/group_A.md | A-07 | no |
| 2 | D-09 listed D-07 as blocked-by, although its verdict rests on its own evidence | Removed blocked-by | 03_scrutiny/group_D.md | D-09 | no |
| 3 | D-09 had been drafted as Supported; on recomputing the 8 T value with two slope ranges the 0.02-0.04% margin was found comparable to the slope spread | Set to Partially Supported (Minor) on the merits before the tables were generated | 03_scrutiny/group_D.md | D-09 | yes (during Phase 3, before finalization) |

No tier, verdict or severity was changed to satisfy the validator.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (ref. 19: AFM structure and NQR results; B-02 consistency note, C-03, E-01 argument (1), E-04); C-012, C-013 (refs 27, 28: Volovik benchmark in D-09); C-014 (ref. 12: muSR comparison in C-02, C-03); C-015 (ref. 23: QCP in C-05); C-016, C-017 (refs 18, 20: inversion breaking by A-type order in E-04). None is the basis of a Contradicted verdict or a Critical severity.
