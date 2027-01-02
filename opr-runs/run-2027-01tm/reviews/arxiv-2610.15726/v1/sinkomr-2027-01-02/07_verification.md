# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review's output, not its reasoning)
Web access: yes

## 1. Sources

No source resulted in error or could not open.

Valid: C-001 to C-011 (11 sources). Records: `verify_citations.py` reports 11 matches. For C-007 the script could not match the title because the registry title carries math markup; first author and year agree and the title agrees by hand.

Quotations were matched against text extracted from the saved files for C-001 to C-008, C-010 and C-011; regime boundaries in C-001 and C-002, whose exponents are flattened in extraction, were checked on the page images. C-009 (a Cosmetic finding) was not reopened; its record was confirmed and the recorded abstract quotation supports the statement.

Access levels: `full_text` means that the complete file was obtained. Phase 4 and this phase read the passages relevant to each use, not every page; each entry's note says so.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, D-06: A1 points of Fig. 4e | 187, 189, 183, 177, 165, 144, 118, 74, 39 | nine points; third reads about 184 | image extracted from the PDF | yes; the comparison drawn from them was wrong (correction 1) |
| I-1, D-06: A1 curve of Fig. 3b | 170 to 105, eight points | same | image extracted from the PDF | yes |
| I-1, D-04: ρxx rise 2 to 16 K | 20 %, 8 %, 3 %; A2 22 to about 29 | A1 29.8 to 34.9 (17 %); A3 77.2 to 82.3 (7 %); A4 175.2 to 181.9 (4 %); A2 21.4 to 28.2 (32 %) | pixel trace of Fig. 2c | yes, within ±3 % |
| D-07: fall of SH under pure skew | about 25 % | 24 % | 1 − 21.4/28.2 | yes |
| E-01: electron count | 9.35, 9.46, 9.36, 9.61 | same | 3 + 3·Al + 4·Si | yes; incomplete (correction 2) |
| E-01: carrier change A1 to A3 | about 0.3 per f.u. | 0.30 | (1.5+3.2)×10^21 / 1.54×10^22 | yes |
| E-01: electron-count error | ±0.25 | ±0.25 | √((3·0.05)² + (4·0.05)²) | yes |
| D-08, I-4: σxx of A2 | 4.5×10^4 | 4.5×10^4 | 1/(22 µΩ cm) | yes; below 5×10^5 (C-002) and 10^6 (C-001) |
| B-07: ratio of scattering rates | about 6 | 6.1 | (1.5×10^21/3.4×10^20)·(30/22) | yes |
| C-04: two-band ρ0, ρyx(5 T), MR | 21.9, −7.6, 18 % | 21.8, −7.6, 18.7 % | Eq. 3 and the two-band ρxx | yes |
| C-06: A4 n and µ | 6.8×10^21, 5.3 | 6.8×10^21, 5.2 | 1/(e·0.092 µΩ cm/T); 1/(neρ) | yes |
| D-01: AHC from ρyx, ρxx | 190, 1420, 505, 160 | 189, 1424, 505, 160 | ρA/(ρxx² + ρA²) | yes |
| B-02: moments in emu/g | 87.7, 87.4, 83.0, 75.6 | 87.7, 87.5, 83.0, 75.3 | 5585·µ/M | yes |

## 3. Quotations

All 36 claim texts were matched against the paper's text with `build_claims.py`: 33 exact, 3 as words only (B-02, D-03, D-07; symbols and line breaks, read by hand and correct), none missing. Two claim texts matched but were cut short in a way that changed what was judged (D-08, F-02; corrections 3 and 4).

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was checked against it after the corrections: no difference. Extraction listed the space-group statement as headline claim H8 while the registry marks A-02 as not headline; the registry is kept (neither title nor abstract states it, and the crossover claim does not depend on it) and a note was added to `00_extraction.md`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Critical) | A2 alone fails KL scaling and exceeds the calculated value; the others do neither, which is the crossover | yes, in D-02, D-04 and D-07 | none in verdict or severity: a narrower statement about magnitude (D-01) is not a narrower crossover between mechanisms. Confidence High to Medium, as it rests on D-04 | — |
| D-04 (Critical) | KL collapse is visible; σxx of A1, A3, A4 lies where theory expects a scattering-independent AHC, of about the calculated size | partly | answered with evidence added to D-04; severity kept. Confidence High to Medium, since experts may weigh the theory expectation differently | — |
| D-03 (Major) | Value far above every calculation, and Rong et al. saw σ ∝ σxx² over a range containing A2 | yes, in D-03 | none | — |
| D-05 (Major) | The A1 plot and SH inset do collapse | yes, in D-05; strengthened | answered with evidence (A1 does not prefer ρxx² M) | — |
| D-06 (Major) | Fig. 4e is linear; the difference from Fig. 3b is reading error or an extra temperature | no | answered with evidence: nine points against eight, and still +17 and −31 when matched from 2 K | — |
| D-07 (Major) | Skew scattering should indeed fail a ρxx² plot | yes, in D-07 | answered with evidence also for a σ² skew law (43 % fall against 75 %) | — |
| D-08 (Major) | Skew dominance in super-clean metals is textbook | no | answered: the sentence applies it to these crystals; claim text lengthened to show that | — |
| D-09 (Major) | A1 and A4 are below even the 200 of the other calculation | partly; D-09 contests the word "limit" and its use for all fillings | none | — |
| A-02 (Major) | SHG confirmed I41md for PrAlSi and no extra peaks appear | yes, in A-02 | none | — |
| E-01 (was Critical) | Al/Si falls monotonically and the Hall sign follows it; the Al+Si shortfall may be a normalization artefact | no | verdict lowered to Partially Supported, severity to Major | §3 p. 8 (Al/Si 1.05, 0.96, 0.88, 0.75), p. 10 ("consistent with electron doping"), Fig. 3a. The narrower statement, that carrier sign and density follow the ratio, stands; primary band filling stays untested |
| E-02 (was Critical) | A3 has lower mobility but higher AHC than A1, so disorder dose alone does not set it | only as "strongest reading" | verdict lowered to Partially Supported, severity to Major | §3 p. 15 and Fig. 5. The narrower statement, that mobility loss alone does not order the AHC, stands given equal skew coefficients (E-03); the size of the disorder contribution stays unmeasured |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | I-1 set Fig. 4e's ninth point (39), probably above 16 K, against Fig. 3b's 105 at 16 K | Compare the eight matched values (74 against 105); say the panel has nine points; bottom edge of the figure trimmed of a stray label | 00_extraction, group_D, 06_synthesis, figures | D-05, D-06 | no |
| 2 | E-01 presented the non-monotonic electron count as following from the compositions without the normalization alternative | Added the Si/(Al+Si) count and what it does and does not explain | group_E, 06_synthesis | E-01 | yes: Unsupported/Critical/High to Partially Supported/Major/Medium |
| 3 | F-02's claim text left out "in the moderately conductive regime", and Contradicted at High confidence went further than the opened sources: one reports the σ² form and refs. [11]-[14] were not opened | Full wording; judged as narrower form | 02_claims_registry, group_F, 06_synthesis | F-02 | yes: Contradicted/Minor/High to Partially Supported/Minor/Medium |
| 4 | D-08's claim text dropped the clause that applies it to these samples | Clause restored | 02_claims_registry, group_D | D-08 | no |
| 5 | E-02 judged Critical although the review's own reading and E-03 support a narrower form | See defence pass | group_E, 06_synthesis | E-02 | yes: Unsupported/Critical/High to Partially Supported/Major/Medium |
| 6 | D-02 and D-04 confidence High for a judgement experts may weigh differently | Medium; defence added | group_D, 06_synthesis | D-02, D-04 | confidence only |
| 7 | F-04 was Supported while "Si slightly richer than Al" had not been checked | Checked in Wu et al. Fig. S1(b) (C-006); verdict holds | group_F, ref_29, citations | F-04 | no |
| 8 | Verification line said partial although every source relied on was opened | Set to all; passage-level reading stated in Appendices B and C | 06_synthesis, run.json | — | no |

Final sweep: no source was marked as an error, so none remains in use. A search of the phase files for the superseded values and wording found none outside this log.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none relied on. The paper's refs. [11]-[14], [33] and [44] and the checklist cards' benchmark sources were not opened; no verdict rests on them.
