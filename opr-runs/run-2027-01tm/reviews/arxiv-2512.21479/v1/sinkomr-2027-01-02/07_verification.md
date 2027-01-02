# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by verify_citations.py; sources read from the copies opened earlier in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Benoit et al., PRL 58, 2343 | metadata | could not open | — | kept as unverified; no verdict rests on it |
| C-006 | Skocpol et al., PRL 58, 2347 | metadata | could not open | — | kept as unverified; no verdict rests on it |
| C-007 | Lee, Stone, Fukuyama, PRB 35, 1039 | metadata | could not open | — | kept as unverified; no verdict rests on it |
| C-013 | Publisher correction to ref. 31 | metadata | could not open (record only) | — | entry added; it was cited without one |

Valid: C-002, C-003, C-004, C-008, C-009, C-010, C-011, C-012 (8 sources). Each recorded quotation was matched mechanically in the opened text. verify_citations.py: all 11 original records match; the C-013 identifier resolves to the publisher correction.

One statement in the G-02 block ("an (In,Mn)As study showed an essentially flat 4 K trace") named no source, and no opened file holds such a study. It was replaced by the flat 4.2 K trace in Fig. 3 of C-002, which is (Ga,Mn)As and was looked at.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, I-1 | δGrms ≈ 10 (B), 1.5 (A); "no plotted data give 20" | positive field 8.7 and 1.4; negative field (Fig. 3c) 19 raw, 14–18 detrended | column-wise digitization of the black traces in the embedded figure images; std about mean, and after polynomial fits of degree 1–3 | first part yes; "no plotted data" no |
| C-01 | (Lφ/L)² ≈ 3–6 | 2.8 and 6.25 | (500/300)², (500/200)² | yes, but ordering opposite to the data |
| I-1 | 0.5 Ω equivalent; R ≈ 92 Ω | 92 Ω; 0.49 Ω | 25813/280; 1.5 × 92²/25813 | yes |
| B-05 | 2 to 125 times below e²/h | 2, 20, 110–125 | 1/0.5, 1/0.05, 1/0.009, 1/0.008 | yes |
| A-02 | 2.2 K, 0.32 K | 2.25 K, 0.32 K | 60 nA × 3.2 kΩ = 0.19 mV; /7 = 28 µV; ÷ k_B/e | yes; effect on β = ln 1.07 / ln 100 ≈ 0.015 |
| C-03 | α from two points | 2.6 (A), 3.5 (B; paper 3.3) | ln(δG ratio)/ln(L ratio) | yes |
| C-07 | 0.23, 0.14, 0.8, 0.08, 0.26, 0.13 µm | same | L δG^(2/3); δG L^1.5/W^0.5; Φ0/(W Bc); sqrt(Φ0/Bc) | yes |
| C-06 | further factor 126 | 126 | 1000^2.3/1000^1.6 | yes |
| C-09 | LT ≈ 480 nm for Ltr = 100 nm | 458 nm (vF Ltr/2); 479 nm with D = 3×10⁻² | sqrt(ħD/k_B T) | no, corrected |
| C-05 | 1 K points 10–20% above lines | about 10–25% | log-axis reading | corrected |
| C-05 | factor 3–4 from 50 mK to 5 K | about 2.6 (B), 3.6 (A) | ratio of plotted points | corrected to 2.5–4 |
| E-02 | areas differ ninefold | 9.1 | 500/55 | yes |
| D-02 | high-field autocorrelations lack side lobes | device B high field dips to about −0.35 | Fig. S3f | no, corrected |

## 3. Quotations

build_claims.py: 36 of 38 claim texts exact. B-05 matches apart from symbols; C-08 is split by the line break in "state-of-the-art". Both were compared by hand and are verbatim. The "Claim (verbatim)" lines in the scrutiny blocks were matched on letters against the text extraction.

## 4. Consistency

claims.json rebuilt from the blocks after the changes; synthesis appendix edited to match. No other difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | the tested segment is the worst case, and 60 nA costs only 7% | no | severity lowered (Major to Minor) | Fig. S4b and p. 24: a 7% drop in the highest-resistance conductor moves β by about 0.02, so weak decoherence stands |
| B-03 | retraces agree in most segments; the shortest is the noisy exception | partly | severity lowered (Major to Minor) | Fig. S1b,d,e (p. 20): AFM traces and retraces follow each other, so the statement stands with a caveat naming the exceptions |
| B-05 | 1.1 µm gives 0.5 e²/h, of order e²/h; the paper's own crossover is stated elsewhere | partly | severity lowered (Major to Minor); verdict kept | p. 7 and Fig. 2d inset: Lφ ≈ 500 nm and the crossover; correcting "micron-long" leaves every conclusion as written |
| C-01 | 20 is what the negative-field data of device B give | no | answered with evidence; claim still narrowed; confidence High to Medium | — |
| C-02 | non-local signals are shown directly | yes, C-02 | none | — |
| C-03 | two devices agree on a steep fall | yes, I-2 | none | — |
| C-04 | offered only as "may result from" | yes; no model or data support it | none | — |
| C-05 | both devices give a small β | yes | heating removed as a main reason | — |
| C-07 | 500 nm agrees with the crossover | yes | none | — |
| D-02 | medium-length segments retrace, so the short Bc is not noise | no | noise argument narrowed; verdict kept, since no measurement tests the mechanism | — |
| D-05 | in-plane data on a self-averaging segment (Fig. 3a,b,d) support planar loops | yes, narrower form | none | — |
| D-06 | field-sweep hysteresis identifies a magnetic effect | yes for canted state | rationale updated | — |
| E-02 | anisotropy plus long loops point to surfaces | yes, I-5 | none | — |
| G-01 | the permalloy value is at 30 mK, so 500 nm at 1 K exceeds it | partly | text added; verdict kept (no survey; blocked by C-07) | — |
| G-04 | worded as a potential and an outlook | partly | none; a headline claim with only a narrower form standing is Major by the rubric | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "No plotted data give ≈ 20" missed Fig. 3c | negative-field rms 14–19 reported; I-1 and summary rewritten | group_C, synthesis | C-01 | no; confidence lowered |
| 2 | probe configuration and conversion stated as fact | marked as inferred; estimate noted not to reproduce the device difference | group_C, synthesis, 05 | C-01, C-02 | no |
| 3 | severities | A-02, B-03, B-05 to Minor; issues renumbered I-1 to I-6 | groups A, B, synthesis, 05 | A-02, B-03, B-05 | severity only |
| 4 | D-02 side-lobe contrast false; noise alternative overstated | removed and narrowed | group_D, synthesis | D-02, D-06 | no |
| 5 | LT arithmetic | 460–480 nm | group_C | C-09 | no |
| 6 | C-05 readings and heating weight | corrected | group_C, synthesis | C-05 | no |
| 7 | unsourced (In,Mn)As statement | replaced by C-002 | group_G, citations | G-02 | no |
| 8 | ref. 31 correction had no citation entry | C-013 added | citations, synthesis | none | no |
| 9 | paper's "six times smaller" not noted | added (about 3.5–4.5) | group_E, synthesis | E-01 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 and C-006 (classic non-local mechanism; the conversion estimate is this review's own derivation), C-007 (standard scaling theory, used only as context for C-07 and D-05), C-013 (existence of a correction to ref. 31).
