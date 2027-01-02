# Verification log

Done in a fresh context: yes
Web access: yes (sources checked against the arXiv copies already downloaded in this run; one record lookup)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Okazaki & Sasagawa 2026 | metadata | could not open | — | left unverified; no finding rests on it |
| C-012 | Sun et al., Nat. Phys. 18 | full text (preprint) | error | misattributed | page 87 corrected to 94; argument unchanged |
| C-016 | Das et al. | full text (preprint) | error | misattributed | title corrected (bulk WTe2, not 2D); argument unchanged |

Valid: C-001 to C-005, C-007 to C-011, C-013 to C-015, C-017 (14 sources).

Recorded quotations were found in the downloaded text by string match for all of these except C-005, whose quotation was confirmed by eye (the text layer doubles the math letters). Passages behind Major findings were reread: C-001, C-002 (all three MR tables), C-003 (device #3), C-004, C-005, C-010, C-016. The record lookup flagged year differences (arXiv year against journal year) for C-011, C-012, C-014 and C-017; these are not errors. C-017's preprint title differs from its published title (noted in the table).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, WP2 at 13 T | about 9e4, nine times smaller | 9.4e4; 8.5 | 2e6 × (13/63)^1.94; 8e5/9.4e4 | yes |
| C-03 gains | 10x and 4-6x against 2015; 4x and 3-4x against previous best | 9.9, 5.4; 3.8, 3.4 | 12400/1250, 91/17; 12400/3250, 91/27 | yes |
| D-09 main text | 1.35 meV at 1.25 V/nm | 1.35 | 5e11/3.7e11 | yes |
| D-09 drawn lines (S4.1, 600 dpi) | 0.75 meV per V/nm; cross near +0.45 | 0.74; about +0.5 | slopes +0.175 and -0.098e12 per V/nm, sum/3.7e11 | yes; crossing and slope inequality updated |
| D-09 node | 1.7 meV per V/nm | 1.68 | (4eB/h)/2 = 4.35e11 at 9 T; /0.7/3.7e11 | yes |
| D-09, D convention | D twice the usual | 0.18 V/nm per 1e12 single-gate | e n/ε0 matches Fig. 2a edge; Refs. [C-003], [C-010] use 1/2 | yes |
| E-02, Fig. 3b (600 dpi) | 30 Ohm at 2.0e12; 1e3 at 1.5e12 | 32 Ohm at 1.94e12; about 1e3 at 1.5e12; about 4e3 at 1.0e12 | log-axis pixel reading | yes; floor statement corrected |
| B-02 | (8.8-9.4)e5 | 8.75-9.4e5 | 3.5 to 3.75e4 / 0.040 | yes |
| C-01 | 3.3e-4 per cell | 3.3e-4 | 1.5e11 cm-2 × 22e-16 cm2 | yes |
| D-03 | 0.4 um; SI 2 pi large | 0.38 um; 2.4 um | ħ√(πn)μ/e, n = 1e17 m-2 | yes |
| D-05 | ε about 2.9 | 2.9 | 6.4e-3 F/m2 × 4 nm / ε0 | yes |
| E-09 | about 145 nm; 45 nm | 146; 45 | SI5 formula at 1e13, 1.39 K | yes |

## 3. Quotations

build_claims.py matched 44 of 45 claim texts exactly. B-07 was checked by hand: it is verbatim on p.2 (the text layer joins "small-angle" across a line break). Short quotations used in Major findings (p.1-2 record sentence, p.3 thresholds and "periodic in ne", p.5 device sentence) were compared with the text.

## 4. Consistency

claims.json was built from the registry and blocks by build_claims.py. The synthesis table was updated for B-03 (confidence) and D-03 (verdict). No other difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | The field is given: "approaching a million-fold at 13 T, the largest ever reported" (Introduction); p.2 likewise | no: the review wrongly said the Introduction gave no field | answered with evidence; confidence High to Medium; severity kept (the Abstract has no field, and WP2's ratio is larger at 63 T) | — |
| D-01 | p.3 claims only oscillations "periodic in ne"; Wang et al. show FFTs at fixed gates | no | answered: Abstract and Introduction are unqualified; severity kept | — |
| C-03 | Against the red box of Fig. 1e (Ref. 2) the best crystals are about 10x in RRR | yes | added the paper's own "up to three times the previous record"; none | — |
| D-09 | It is an estimate ("≈"); every reading is of order 1 meV, and the comparison with 72 meV holds | yes | none; Major kept because the headline quantity differs by about a factor 2 between text, SI and figure and needs an uncertainty and a definition | — |
| E-02 | 1.0e12 is where the half-resistance Tc extrapolates to zero; the 20 mK floor may exceed 1 Ohm | partly | answered: the sentence is about the noise floor, and R is several kOhm at 1.0e12; noise-floor wording corrected; kept | — |
| E-07 | Cleaner crystals, new oscillations and higher Tc come together; Wang et al. also needed a better crystal | partly | reply added; crystal and fabrication still not separated; kept | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 judged Contradicted, though 0.4 um is of the order of 1 um, as the main text says with a geometry caveat | Partially Supported (SI formula and 2 um remain wrong) | group_D, 06 | D-03 | yes: Contradicted to Partially Supported |
| 2 | B-03 said the Introduction attaches no field | Introduction and p.2 passages stated; confidence Medium | group_B, 06 | B-03 | no |
| 3 | E-06 used Fatemi as a counterexample to the ordering, mixing its two devices | Both devices given; they fit the ordering. E-01 range corrected to 3-5e12 | group_E, citations | E-06, E-01 | no |
| 4 | E-02 implied a 1 Ohm floor for the 20 mK trace | Floor not shown below 30 Ohm; value at 1.0e12 added | group_E, 06 | E-02 | no |
| 5 | D-01 said the text gives no narrower priority wording | p.3 "periodic in ne" quoted | group_D, 06 | D-01 | no |
| 6 | Topic 4 sentence on the D factor contradicted itself | Rewritten | 05 | D-09 | no |
| 7 | Wrong page for Sun et al.; wrong title for Das et al.; incomplete record for Crépel and Fu | Corrected | citations, ref_18, group_C, 06 | D-09, E-09, C-03 | no |
| 8 | D-09 slopes and crossing; C-03 and E-07 missing the authors' reply | Added | group_C, D, E | D-09, C-03, E-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the wrong page or title.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (Okazaki & Sasagawa 2026), only the aside in B-01 that a later letter is said to report RRR of about 4000; no verdict depends on it. Also not opened: the paper's Ref. 29 (cited with Ref. 30 for the record statement) and Ref. 38 (C-02 is Cannot Evaluate for that reason). Sources were read as arXiv preprints, in the relevant parts.
