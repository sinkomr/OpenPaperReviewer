# Verification log

Done in a fresh context: no (the run had no sub-agent tool; the whole method, including this phase, was run by one agent in one context, so this check is not independent of the reasoning that produced the review).
Web access: yes

## 1. Sources

Sources whose result is "could not open" (record confirmed, content not read). No source returned an error of type misattributed, unsupported or nonexistent.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Chen et al., Sci. Bull. 68, 674 (2023) (paper's ref 29) | metadata | could not open | none | stays unverified; no verdict rests on it; C-07 held at Low confidence |
| C-010 | Anders, Thin Solid Films 518, 4087 (2010) (ref 23); erratum exists | metadata | could not open | none | stays unverified; A-12 held at Low confidence |
| C-012 | Dobrev, Thin Solid Films 92, 41 (1982) (ref 15) | metadata | could not open | none | unverified; E-03 held at Low confidence |
| C-013 | Hibbs et al., Thin Solid Films 122, 115 (1984) (ref 16) | metadata | could not open | none | unverified |
| C-014 | Hirsch and Varga, Thin Solid Films 69, 99 (1980) (ref 17) | metadata | could not open | none | unverified |
| C-015 | Pilloud et al., Surf. Coat. Technol. 174-175, 338 (2003) (refs 1 and 22) | metadata | could not open | none | unverified; E-05, E-06 rest on the opened sources only |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009, C-011 (9 sources). C-001, C-004, C-005, C-006 and C-011 were read at abstract level (full text not reachable); C-002, C-003, C-008 and C-009 were read in full text. `scripts/verify_citations.py` was run on `citations.json`: all 15 records match their reference text (after the reference text of the three arXiv entries was completed with their year); the only notice found on any record is the erratum on C-010.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06 | xi = 7.2, 5.5, 5.0 nm | 7.17, 5.49, 5.03 nm | sqrt(2.0678e-15 Wb / (2 pi x H)) for H = 6.4, 10.9, 13.0 T | yes |
| B-02, B-04 | Pauli limit 5.6 T | 5.61 T (5.89 T for Tc of 3.2 K) | 1.84 x 3.05 K | yes |
| B-03 | Hc2(2 K) = 4.9 T from the power law | 4.92 T | 6.4 x (1 - (2/3.05)^3.47) | yes |
| A-07 | 1.9 orders of R | 1.94 | log10(1300/15) | yes |
| A-11 | 25-fold R against 1.6-fold width | 24.6 and 1.62 | 1300/52.8 and 34/21 | yes |
| C-03 | slope 0.42, T0 about 0.03 K | 0.424 and 0.032 K | (6.485 - 6.345)/(0.67 - 0.34); slope^4 | yes (values read from Fig. 5, approximate) |
| C-03 | ln R changes 0.14, R by 15 % over the window | 0.14, 15 % | exp(0.14) = 1.15 | yes |
| C-03 | T0/T of 6e-4 to 2e-3 at 50 and 15 K | 6e-4 and 2e-3 | 0.03/50 and 0.03/15 | yes |
| C-03 | hopping length 0.06-0.08 xi (0.4 coefficient) | 0.063 and 0.085 xi | 0.4 x (T0/T)^(1/4) | yes |
| C-03 | about 0.02 xi for the smallest T0 | 0.020 xi | 0.4 x (1e-4/15)^(1/4) | yes |
| C-03 | 0.3 to 26 milliohm cm | 0.30 and 26 | R x 200e-7 cm for 15 and 1300 ohm/sq | yes |
| C-09 | xi of 35, 90, 600 nm for T0 of 0.5, 0.03, 1e-4 K | 34.7, 88.6, 593 nm | (18/(k_B T0 N))^(1/3), N = 1e22 per eV per cm3 (assumption) | yes |
| Fig. 5 axis conversion | window about 5-75 K | 5.0 K at 0.669, 75 K at 0.340 | T = (T^-1/4)^-4 | yes |
| Fig. 7 axis (A-07, C-08) | R from about 15 to 750 ohm/sq | 12 to 920 at the axis edges; points 14.7 to about 750 | tick positions at 539-557 px = 100 ohm/sq, decade = 395 px (200 and 300 ohm/sq ticks at 676 and 745 px) | yes |
| D-01 | WHH-implied slope 5.2 T/K against power-law slope 7.3 T/K at Tc (used only in this log, not in the review) | 5.16 and 7.28 | 10.9/(0.693 x 3.05); 6.4 x 3.47/3.05 | not used in the review |

## 3. Quotations

All 50 claim texts were compared with the extracted text of the PDF by a script that ignores hyphenation, spacing and the symbols replaced by PDF extraction; every fragment (ellipses split fragments) was found. Claim texts C-02, C-09 and D-04 reproduce typographical flaws of the PDF as printed ("150 K 50 K", "l1 ocalization"). Quotations of the paper inside the scrutiny, synthesis and extraction files were checked in the same way; three that were not verbatim (in 00_extraction.md, 01_checklist_and_references.md and 06_synthesis.md) were corrected. Quotations from sources (C-001 to C-011) were checked against the fetched text; the five abstract quotes come from OpenAlex's reconstruction of the abstract and were compared by eye with the records.

## 4. Consistency

A script compared verdict, severity and confidence for every claim between the scrutiny files, `claims.json` and Appendix A of the synthesis: no mismatches. Headline claims: A-04, B-02, B-04, B-06, C-03, C-08, D-01, D-02, D-05, E-01; headline severities satisfy the rubric (Unsupported gives Critical, Partially Supported gives Major).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-03 | Fig. 5 shows T^-1/4 as the most linear form, ES and Arrhenius curve, and T^-1/4 fits are common practice for resistive nitride films. | yes, in C-03 and Topic 4: the validity condition on T0/T and the 15 % change of R are independent of how straight the line looks | none |
| C-03 | T0 is only a fit parameter; small values may reflect a large N(EF). | yes: T0/T is independent of N(EF); the localization length estimate (C-09) is flagged as depending on an assumed N(EF), and a larger N(EF) of 1e24 would give xi of 120 nm for T0 of 1e-4 K, still larger than the columns (recomputed: 593 nm x 100^(-1/3) = 128 nm) | none |
| D-02 | Fig. 8 includes only superconducting films because Tc exists only for them; within them there is no dependence. | yes: D-01 grants this narrower statement and notes that Fig. 1 shows lower Tc at higher N2 flow, that the film set differs from Fig. 7 and that power density groups the points | none |
| D-05 | R□ is a room-temperature property and T0 comes from the 15-50 K slope, so they are not the same quantity. | partly: the claim block now says they are taken from the same R(T) curves at different temperatures, that R□'s temperature is unstated, and that the correlation does not separate disorder from composition | claim block wording adjusted (see corrections) |
| D-01 | The abstract says 'no systematic dependence' for the superconducting films measured; Fig. 1 films were not measured below the cryostat base. | yes: the verdict is Partially Supported (Major), not Unsupported | none |
| B-02 | WHH uses no free parameter and still R-squared is lower (0.983 against 0.999). | yes: R-squared alone, no residuals, no uncertainties, spin terms absent, Pauli limit | none |
| B-04, B-06 | The caption and text give the 6.4, 10.9, 13.0 T range and 5.0-7 nm. | yes: the verdict is Partially Supported (Major) because the abstract omits that range | none |
| E-01 | Earlier IBAS papers (TiN, NbN) already compared with conventional sputtering; the present paper builds on them. | yes: E-01 and E-04 grant this and note the ZrN comparison is missing | none |
| C-04, C-09, C-10, B-08, D-03 | Qualitative discrimination and a physical picture are normal for a letter. | yes in each block; the verdicts rest on missing tests or on the paper's own numbers | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | R□ range in the first draft of A-07 was read as 50-1000 ohm/sq from a low-resolution page image | re-read from the tick positions of Fig. 7: about 15-750 ohm/sq, 15-1300 over all figures | 00_extraction.md, claims A-07, C-03, C-08 | A-07, C-03, C-08 | no |
| 2 | First draft of D-01 said about 10 films of Fig. 7 were absent from Fig. 8 | film sets compared by power-density counts (Fig. 7: 5/5/15; Fig. 8: 3/11/2): they cannot be matched | claim D-01, Topic 6 | D-01 | no |
| 3 | In the first draft of the synthesis and extraction, three paraphrases were in quotation marks | made verbatim or unquoted | 00_extraction.md, 01_checklist_and_references.md, 06_synthesis.md | none | no |
| 4 | D-05 said both quantities came from "the same R(T) data" without noting they are at different temperatures | wording refined as in the defence pass | claim D-05 | D-05 | no |
| 5 | Phase 1 note on the DOI of reference 7 said the script had resolved it | now says I supplied it and the script confirmed the record | 01_checklist_and_references.md | none | no |
| 6 | C-003 description in the Phase 1 text: "in the same system" | changed to "under the same conditions" | 01_checklist_and_references.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as an error).

Process note: during the run one shell command was mistakenly run with the wrong directory and listed the top-level contents of the default working directory (outside the sandbox) before any review file was written; nothing from that listing was read further or used. An earlier listing of the sandbox's work and out folders (both empty) also occurred.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (ref 29, used for C-07 and E-01 context), C-010 (ref 23, A-12), C-012, C-013, C-014 (refs 15-17, E-03), C-015 (ref 1/22, E-05, E-06). No Contradicted verdict and no Critical severity rests on an unverified source.
