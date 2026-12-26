# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and sources, not the reasoning behind them)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Zakosarenko et al. 2024 | abstract (search summary only) | could not open | — | stays unverified; no Critical finding or Contradicted verdict rests on it |
| C-009 | Steinbach et al. 2001 | metadata | could not open | — | stays unverified; D-02 rests also on C-002 and the paper |
| C-011 | Sendelbach et al. 2008 | full_text | error | unsupported | benchmark of P-9 moved to C-008; use for C-02 kept |
| C-012 | Anton et al. 2013 | metadata | could not open | — | stays unverified; C-02 uses only the value the paper plots |
| C-013 | Author correction to ref. 21 | metadata | could not open | — | added in this phase; wording now says the content was not read |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-010 (8 sources). Their records match (record lookup run on C-001 to C-012; C-013 looked up by identifier). Their supporting passages were found again in the downloaded full texts, which are preprints; C-001, C-004, C-007 and C-011 quotations were checked by eye because column layout defeats the text match. The C-001 values (about 0.5 and 60 µΦ0 at 1 Hz) were checked against its Fig. 3a.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 lowest point of Fig. 2f | 26 nΦ0 | 26 | 4.4 nT × π(62.5 nm)² / Φ0 | yes |
| B-04 spread of Fig. 2f | 26–340, factor 13 | 340; 13 | 22 nT × π(101 nm)² / Φ0; 340/26 | yes |
| B-02 | 25 nΦ0 is 2.9 nT at 150 nm | 2.93 | 25e-9 Φ0 / π(75 nm)² | yes |
| B-05 | 42/25 = 1.7 | 1.68 | ratio | yes |
| C-02 ratios | 1.5–7 times; about 1 against 1.0 | 1.5–7.0; 0.9 | 0.9/0.6, 3.5/0.5, 0.9/1.0 (Fig. 3c) | yes |
| D-07 corner from τ = 2–6 µs | 27–80 kHz | 26.5–80 | 1/(2πτ) | yes |
| D-07 τ for 1–5 kHz | 30–160 µs | 32–159 | 1/(2πf) | yes |
| D-06 arrows over 3 dB points | 1.5–2.6 times | 1.7–2.4 | arrows about 2.7, 6, 8 kHz over 1.4, 2.5, 4.7 kHz (re-read) | yes, within reading error |
| B-01 static-calibration factor | up to about 2 | 1.1–1.4 at 1.5 kHz | Fig. 4f plateau over value at 1.5 kHz: 0.65/0.45, 0.35/0.27, 0.25/0.23 | no: the factor at a few kHz had been applied to data taken at 1.5 kHz; corrected |

## 3. Quotations

All 30 claim texts were run through the claim check against the paper's text: 22 matched exactly, 2 as words only (A-03, A-04) and 6 not at all (A-05, B-02, B-03, B-05, B-06, D-01). The eight were checked by hand. They are the paper's wording; the differences come from line breaks, superscripts and symbols, except that B-02, B-03 and B-06 had lost the space in "nT Hz", now restored; on the re-run after that, 23 matched exactly, 3 as words only and 4 not at all (A-05, B-03, B-05, D-01, checked by hand). One quotation in the synthesis (B-06, in section 4) had dropped the words "has been"; restored.

## 4. Consistency

No claim differed in verdict, severity or confidence between its block and the synthesis table before correction. claims.json was built from the registry and the blocks after correction.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 (Major) | The Fig. 2 caption says the transfer function is calibrated, and p. 5 shows the authors know a static value can mislead | partly | answered with evidence; magnitude corrected; rating kept (a close call: no passage says how Fig. 2 was calibrated, and p. 3 describes a static extraction) | — |
| B-04 (Major) | p. 3 says only that larger sensors show comparable flux noise, which Fig. 2f shows | yes | none | — |
| C-01 (Major) | The abstract's values are those plotted in Fig. 3c; the range is stated on p. 3 | yes | none | — |
| C-02 (Major) | p. 3 compares with typical literature reports, which holds | no | answered with evidence; lower literature values found in C-008 added | — |
| D-05 (Major) | The claim is hedged, and p. 4 gives an instability through which heating does cause hysteresis, so the summary stands | partly | severity lowered to Minor | p. 4 ("approaching −1/Rs, beyond which the working point is unstable") and p. 5 ("This may be responsible"): the conclusion that heating induces hysteresis survives, and only the attribution to slowness needs a correction |
| D-07 (Major) | Vacuum cools less well, and p. 5 expects stronger heating there | partly | answered with evidence | — |

There were no Critical findings. For the Contradicted verdicts (B-06, C-03, C-04, C-06, all Minor) the sources were opened and the verdicts stand. C-02 was considered for Contradicted in view of C-008 and kept at Partially Supported, because the narrower statement on p. 3 holds and the lower values are a secondary account.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Appendix C said no confirmed lower planar value was found, although the review's own source C-008 reports 0.5 and 0.2 µΦ0 | counterexample added as a secondary account; Appendix C corrected | 03_scrutiny/group_C.md, 06_synthesis.md, citations.json | C-02 (also supports C-04) | no |
| 2 | Calibration error at a few kHz applied to values taken at 1.5 kHz | factor given as 1.1–1.4 at 1.5 kHz | 03_scrutiny/group_B.md, 05_methods.md, 06_synthesis.md | B-01 | no |
| 3 | D-05 rated Major | severity Minor; moved from main problems to minor points; D-07 issue renumbered I-4 | 03_scrutiny/group_D.md, 06_synthesis.md | D-05 | severity Major to Minor |
| 4 | Sendelbach 2008 cited for a distinction it does not discuss | benchmark now Koch et al. and Faoro and Ioffe | 01_checklist_and_references.md, citations.json | none (item P-9) | no |
| 5 | Correction notice to ref. 21 cited without a table entry, as if its content were known | C-013 added, unverified | 06_synthesis.md, citations.json | none | no |
| 6 | Claim texts and one quotation not exactly verbatim | restored | 02_claims_registry.md, 03_scrutiny/group_B.md, 06_synthesis.md | B-02, B-03, B-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement it does not support.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (ref. 32's 1 Hz behaviour and geometry dependence, in C-02); C-009 (ref. 39 as basis of the current-bias argument, D-02); C-012 (the Anton value in Fig. 3c, taken as the paper plots it); C-013 (content of the correction to ref. 21; nothing rests on it). The 0.5 and 0.2 µΦ0 values rest on the opened source C-008, not on the works it cites.
