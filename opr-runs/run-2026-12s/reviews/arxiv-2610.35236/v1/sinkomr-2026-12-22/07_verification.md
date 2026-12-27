# Verification log

Done in a fresh context: yes
Web access: yes (publisher and repository full texts partly blocked)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Misra et al. 2021 | abstract | could not open (full text) | — | stays unverified; no verdict rests on it |
| C-013 | Feenstra et al. 1987 | metadata | could not open | — | benchmark stays marked as unverified judgement |
| C-014 | Seah, Dench 1979 | metadata | could not open | — | same |
| C-015 to C-020 | [21], [25], [26], [28], [39], [35] | metadata | not opened | — | added to the table (were cited without an entry); no verdict rests on them |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010, C-011, C-012 (11 sources). Records of C-001 to C-014 matched with `verify_citations.py`; the added DOIs were looked up in Crossref. Quotations of C-001 to C-003, C-005 to C-007 and C-010 to C-012 were matched mechanically against the downloaded texts; C-004 and C-008 against the abstracts fetched in this phase. The absence of InTe, rock salt and 6.15 in [16] and its Te-terminated assignment were rechecked. No citation error found.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 | 4.101, 4.150; 3.35, 3.39 Å | same | a0/√2 and a0/√3 with 5.7996, 5.8687 Å | yes |
| A-07 | about 1200 layers | 1194 | 200 / (0.67/4) | yes |
| D-03 | one Te-In-Te unit about 3.4 Å | 3.35 to 3.55 Å | c/2; 6.15/√3 | yes |
| D-04 | 2.4 ± 0.5 % | 2.38 ± 0.47 | 1.5×1.9/120; relative errors 0.105, 0.167 in quadrature | yes |
| C-05 | rms 3.6 and 1.9 | 3.56, 1.88 | √(76.16/6), √(21.16/6) | yes |
| C-06 | rms 7.2 and 3.1; Te excess 8-10 | 7.18, 3.13; 9.7 and 10.5 | √(309/6), √(58.6/6) | Te excess corrected |
| B-02 | 3.4 % | 3.45 % | 4.14 Å / 120 Å | yes |
| D-02 | 2.39-2.51, 1.69 Å | same | a/√6 | yes |
| E-04 | 0.88 Å⁻¹ | 0.876 | 4π/(√3×8.28) | yes |

Fig. 6c was looked at again for F-04: the empty column near 7 nm, the arrow ending at the window edge and the onsets near 15.8 nm read as described.

## 3. Quotations

All 43 claim texts were matched with `build_claims.py`: 41 exact, C-01 and E-05 as words only. C-01 checked by hand (subscripts in SrF2). E-05 had dropped the exponent of Å⁻¹; restored in the registry and block. The A-01 formula (a0/√3) was checked on the rendered page. Quoted phrases in Major findings are verbatim.

## 4. Consistency

Before the changes below, `build_claims.py` reported no difference between blocks and registry. After them, synthesis Appendix A was updated by hand and `claims.json` built from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | Thickness up to micrometres is stated to keep (1×1) | yes (no data shown; one recipe in Methods) | kept Major: headline "always" stands only in narrower form | — |
| F-04 | No signal up to the window edge means the gap is at least 1.6 eV | partly | wording made precise; kept Major (threshold-dependent, one line, size not fixed) | — |
| G-02 | The Conclusions say only "expected to" | partly | answered: transport sentence there is still "will directly affect" (p. 15); kept Major | — |
| C-05 | The sentence claims only that the In amount matches model (1), which is true | no | severity Major → Minor; verdict kept | Sec. 2.4 p. 9 (In only); Conclusions p. 14 use an atomically thin InTe termination, which does not depend on choosing (1) over (2) |
| C-08 | Data are in the SI; segregation through 200-400 nm is already in the main text | no | severity Major → Minor | Table 1 sample B, Sec. 2.2 p. 6-7 (C-10): the surfactant conclusion stands without the overgrowth data |
| D-03 | The paper says "roughly" and calls it an estimate; no conclusion uses it | partly | severity Major → Minor; confidence High → Medium | Sec. 2.3 p. 8 ("This should be regarded as an estimate"); Conclusions p. 14 ("atomically thin"): all conclusions stand without the number |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Three severities too high (above) | Major → Minor; synthesis sections 1, 3, 4, 8, Appendix A | group_C, group_D, 06 | C-05, C-08, D-03 | no |
| 2 | [36] value taken from a search summary; [29] record only | abstracts read; both confirmed | citations, group_D, group_F, ref_29, ref_37, 06 | D-05, F-01 | no |
| 3 | [38] access understated | abstract; still unverified | citations, ref_38, 06 | F-03 | no |
| 4 | Sources named without a table entry | C-015 to C-020 added | citations, 06 | A-04, D-01, D-02, D-04, F-03 | no |
| 5 | "8-10 points more Te" | "about 10" | group_C, 06 | C-06 | no |
| 6 | E-05 quotation lost an exponent | restored | 02, group_E | E-05 | no |
| 7 | "Lower limit set by the window" wording; G-02 hedge only partly reported | reworded; completed | group_F, group_G, 06 | F-04, G-02 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [38] (C-009) and [39] (C-019), the paper's basis for a small InTe gap, on which no verdict rests (F-03 rests on C-003 and C-004); [21], [25], [26], [28], [35] (C-015 to C-018, C-020), background to A-04, D-01, D-02, D-04 and the record list; C-013 and C-014, checklist benchmarks in the methods section, marked as unverified judgement.
