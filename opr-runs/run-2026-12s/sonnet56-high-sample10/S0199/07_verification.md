# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Mydosh 2015, spin glasses | abstract | error | unsupported | two statements dropped or restated as the reviewer's judgement; status corrected |
| C-005 | Shannon & Prewitt 1970 | metadata | could not open | — | stays unverified; no finding rests on it |
| C-014 | Lenaz et al. 2004 | metadata | could not open | — | stays unverified |
| C-015 | Kochur et al. 2014 | metadata | could not open | — | stays unverified |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-011, C-012, C-013 (11 sources). Records of all entries with a DOI match. C-001, C-007 and the data files (C-003, C-004, C-013) were read from the downloaded copies; the abstracts of C-002, C-006, C-008 to C-012 were re-read through OpenAlex. The C-007 quotation was replaced by one that supports the lattice data it is cited for.

Three of the paper's own references whose Phase 1 lookups had failed (HTTP 429) were looked up again; all were found with the stated first author, year and journal.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, B-03, I-1: Cr/(Cr+Mn) at Mn2 lines | 0.059 and 0.056 | 0.054 and 0.054 | pixel traces of Fig. 2a; 1.63/(1.63+28.5), 1.62/(1.62+28.4). The Mn legend swatch had entered the Mn values (26.4±3.3) | no, corrected |
| same, Kagome lines | 0.069 and 0.061 | 0.069 and 0.064 | 2.24/(2.24+30.2), 2.09/(2.09+30.3) | area 2 corrected |
| B-06: Mn at honeycomb lines | 26.5±3 | 28.4–28.5±0.7–1.0 | eight dashed lines per area | no, corrected |
| C-06, I-4: R² without x = 0; x ≥ 6.67 % | 0.68; 0.09 | 0.90; 0.34 (as tabulated) | squared Pearson r on Table 2; 0.68 and 0.09 hold only with 9.6 % at x = 6.67 % | no, relabelled |
| B-12: bond-valence sums | Sb about 5; Mn1, Mn2 1.8–2.0; Mn3 2.6–3.0 | Sb2 5.1–5.5 (Sb5+); Mn1 1.89–1.97; Mn2 1.81–1.85; Mn3 2.66–2.99 | P63/mmc positions from Table S2 | yes |
| B-12: all-3+ net charge | 1.6–2.4 | 1.57–2.43 | 3 × occupied cations + 1 (K) − 38 | yes |
| E-02: Cp at 100 K; r; Debye θ | 206–381; 0.85; 420–610 K | 207–381; 0.85; 418–609 K | Fig. 5a minus 2 K offsets; n = 32 | yes |
| D-09: x = 0 remanence | 0.55±0.15 μB/f.u. | 0.55 | half loop width 36 px / 65.5 px per μB | yes |
| D-12: shift per decade | 0.005–0.016 | 0.0056–0.016 | ΔT/(12.5 K × 2.0) | yes |
| B-04: Cr-only deficit | 0.2 %, 1.5 % | 0.2 %, 1.5 % | 1.5x × 1/25 | yes |
| C-02: CFSE | −0.36 Δo (tetrahedral) | −0.356 | −0.8 × 4/9 | yes |
| D-08: r with and without x = 6.67 % | 0.62; 0.26 | 0.59; 0.20 | figure readings | within reading error; now given as about |

Added from Fig. 4a (D-01): step between 40 and 60 K is 0.62 emu/Oe/mol at x = 0 (after the *0.333 scale) against 0.07–0.25 in doped samples.

## 3. Quotations

All 43 claim texts were matched against the paper's text: 36 exact, 6 as words only (C-02, C-06, D-03, D-10, E-01, F-01: symbols; checked by eye, verbatim), 1 not found (F-03: found by hand in the abstract, split by a line-break hyphen). The F-03 sentence is in the abstract; p. 13 restates it in other words.

## 4. Consistency

`claims.json` was built from the registry and blocks; the 43 rows of the synthesis table agree with it on tier, verdict, severity and confidence. Blocked-by lines on C-07, D-12, E-03, F-02 and F-03 were removed: each fails on its own grounds too, or (D-12) does not depend on the named claim failing.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | No extra peaks in Fig. 1a | yes: no phase fractions or limit | none | — |
| A-03 | The a parameter falls with loading (Fig. 1b) | yes: shows uptake, not amount | none | — |
| B-01 | p. 7 concedes EDS cannot show sole occupancy | partly | answered: the caveat concerns sole occupancy; abstract and p. 13 keep "pronounced"/"strong" | — |
| B-03 | "zero/minor", with stated data noise (p. 7) | yes: conclusions go on to ignore the noise | none | — |
| B-05 | p. 6 says single-crystal XRD alone is insufficient | yes: abstract states vacancies anyway | none | — |
| B-08 | Parent also reports Sb2 mixing | yes: mixing kept, valence and Cr cause not | none | — |
| B-12 | Parent XPS and μeff 4.95 support Mn3+ | partly | answered with evidence: this paper's μeff exceeds 4.9; bond lengths | — |
| C-03 | p. 9 calls CFSE one leading factor; abstract says "suggests" | yes | none | — |
| C-04 | Worded "slightly below", "plausible" | yes: Mn3+ sits on the same site | none | — |
| C-06 | The trend holds with the paper's values | partly | severity lowered Major → Minor | Table 2 and Fig. 3c (p. 23, p. 19): Δθ still rises with deficiency among doped crystals and R² is 0.93 with the SI value, so the observation stands with a caveat; the causal step is C-07 |
| C-07 | p. 10 says "suggests" | yes: p. 13 assigns strain as crucial | none | — |
| D-01 | "Similar behaviors" is qualitative | partly | answered with evidence: Fig. 4a scale factor | — |
| D-02 | "likely"; no impurity peaks | yes | none | — |
| D-09 | The claim is only that coercivity occurs, as in the parent | partly | severity lowered Major → Minor | Fig. 4d and p. 11: open loops in doped and undoped samples, so the statement stands; size differences bear on A-01, D-01, D-02 |
| D-10 | Parent neutron data show no order in undoped K compound | yes: not measured for doped samples | none | — |
| D-12 | "suggesting"; no shift at 10 and 16.7 % | yes: p. 13 states it unhedged | none | — |
| E-02 | "potentially"; curve only guides the eye | yes: total Cp spread is unexplained | none | — |
| E-03 | Lower entropy fits a frozen state | yes | none | — |
| F-02, F-03 | Offered as a chemical picture and guidance | yes: one substituent, no prediction tested | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 2a digitization included the legend swatch | table, ratios and wording redone | group_B, group_A, 05, 06 | B-01, B-02, B-03, B-06, A-03 | no |
| 2 | R² values with the SI point presented as Table 2 values | both sets given | group_C, 06 | C-06 | no; severity Major → Minor |
| 3 | D-09 rated Major | rated Minor | group_D, 06 | D-09 | severity only |
| 4 | Statements attributed to C-010 beyond its abstract | removed or restated | group_E, 06, citations | E-03, D-12 | no |
| 5 | Fig. 4a scale factor of x = 0 not noticed | added | group_D, 06 | D-01, D-02 | no |
| 6 | μeff evidence and the parent's Mn3+ case not addressed | added | group_B, 06 | B-12 | no |
| 7 | Blocked-by used where claims fail on their own | lines removed | group_C to F | C-07, D-12, E-03, F-02, F-03 | no |
| 8 | Phase 1 said all DOIs matched while three lookups had failed | repeated, noted | 01 | — | no |
| 9 | "one crystal per x" in B-05 is not stated by the paper | "one refinement per x" | group_B | B-05 | no |
| 10 | B-01 located on p. 8 | p. 7 | 02, group_B | B-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the unsupported statements.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (the radii quoted by the paper, checked instead against C-004), C-014 and C-015 (what paper references [66] and [68] report; the review says only that they were not read). No Critical or Major finding and no Contradicted verdict rests on them. Also unverified: the published version of the parent study, the figure digitizations beyond reading precision, and Phase 1's lookups of background references beyond the three repeated.
