# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked; Crossref rate-limited at times)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Chen et al. 2025 (ref. 40) | full_text | error | unsupported | two statements reworded (Rb order is only "possible"; no broad Cmag maximum is reported for the parent); verdicts unchanged |
| C-005 | Zhang et al. 2020 | full_text | error | unsupported | "Cr(III), in air" removed; kept as background to A-03 |
| C-007 | Kemei et al. 2013 | abstract | could not open (Cr-O lengths) | n/a | left unverified; C-03 takes the paper's range at face value |
| C-008 | Lenaz et al. 2004 | metadata | could not open | n/a | left unverified |
| C-009 | Kochur et al. 2014 | metadata | could not open | n/a | left unverified |
| C-010 | Chen, Bae, Granick 2011 | metadata | could not open | n/a | entry added (it was cited in Phase 1 without one); unverified |

Valid: C-002, C-003, C-004, C-006 (4 sources; recorded quotations checked against the fetched copies, C-002 against the pymatgen-core radii table).

Record lookup: C-001 to C-006, C-008, C-009 and C-010 agree with the public records. C-006 was flagged for a missing year in the reference text, which was added. C-007 failed once (HTTP 429) and matched on a separate retry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-09, cation charge | 36.4 to 35.6 | 36.43 to 35.57 | 1 + 3 × (2 + Sb2 occ + 1 + (1 − Sb2 occ) + 2 Mn2 + 6 Mn3), Tables S2, S4 | yes |
| B-09, Sb-O means | 1.97 to 1.99 Å | (1.932 + 2.052)/2 = 1.99; 1.974 | phase script output against Table 1 and Shannon sums (Sb5+ 0.60 + 1.40 = 2.00; Sb3+ 0.76 + 1.40 = 2.16) | yes |
| B-09, oxygen vacancies | "cannot fix" | they can: δ = 0.8 to 1.2 | (38 − 36.43)/2 = 0.79; (38 − 35.57)/2 = 1.22 | no, corrected |
| methods, Sb valence that closes the charge | "+3.7 or higher" | +3.5 to +3.9 | 3 + 1.57/2.898 = 3.54; 3 + 2.43/2.733 = 3.89 | no, corrected |
| B-09, Sb5+/Mn2+ model at 10 % | about +39 | 38.98 | 1 + 5 × 2.863 + 2 × 2.764 + 3 × (5.91 + 0.137) | yes |
| B-03, expected Mn3 occupancy | 0.994, 0.985; 0.996, 0.990 | same | 1 − 0.04 × 1.5x; 1 − 0.04x | yes |
| B-07, Al share of Mn2 | about 30 % | 0.30 | 0.143 / (1 − 13/25) | yes |
| B-07, "6.67 to 16.7 % flat" | flat | 0.904(6) against 0.877(7) is about 3 standard uncertainties | 0.027 / √(0.006² + 0.007²) = 2.9 | no, now "10 to 16.7 %" |
| B-04, Mn3-O1 "steadily from 2.163" | 2.163 to 2.123 Å | 2.163 (x = 0), 2.169, then falling to 2.123 | Table 1 | no, now from 2.169 (doped series) |
| C-05, R² | 0.977; 0.904 | 0.977; 0.904 | squared correlation, Table 2 | yes |
| D-02, spin-only µeff | 4.90, 4.66 | same | √(0.75 × 24 + 0.25 × 15) = 4.66 | yes |
| E-04, entropies | 4.05; 3.6; 3.4 | same within reading error | Fig. 5c | yes |
| D-06, AC maxima (figure) | 12.2 to 12.6 K | about 12.3 to 12.6 K | Fig. 4e; a shift of 0.3 to 0.4 K over two decades at 12 K is 0.012 to 0.017 per decade | yes; possible shift now stated |
| B-03, Cr modulation (figure) | 0.5 to 1 atomic % | same | Fig. 2a | yes |

## 3. Quotations

All 30 claim texts were matched against the paper's text: 27 exact, 2 (D-02, E-02) matching when numbers and symbols are ignored and checked by hand, 1 (F-02) not matched because of a line-break hyphen and checked by hand. A-02 was not verbatim ("suggests" for the paper's "suggest") and was corrected. The quoted phrases in the Critical and Major findings were found in the paper.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was updated for B-05 and C-04. No other difference was found. "Blocked by" was removed from C-05 and E-04, which fail for reasons of their own.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-06 | The arrow in Fig. 4e marks an upward shift, and the text only says "suggesting" (p. 12) | partly | answered with evidence: a shift of up to 0.3 to 0.4 K stated; Critical kept, since it is not tabulated, is absent in Fig. S4c, and the abstract is unhedged | — |
| E-04 | Entropy at 25 % is well below that at 16.7 % (Fig. 5c) | yes | none; Critical kept | — |
| A-03 | SEM-EDS is in the methods, STEM-EDS sees Cr, and a shrinks steadily | partly | none; Major kept, because vacancies and mixing need measured compositions | — |
| B-03, B-04 | Both areas show Cr double peaks, CFSE favours Mn3, and p. 7 says the data are not definitive on "solely" | yes | none; Major kept, the conclusion still says "strong" preference unquantified | — |
| B-05 | The wording is "no/minor", and tetrahedral Cr3+ is disfavoured | no | verdict lowered to Partially Supported, severity to Minor | p. 9, Fig. 3a (−0.36 against −1.2 ΔO): a large tetrahedral fraction is unlikely; the lack of a bound is already carried by B-04 |
| B-07 | Cr cannot give the deficit and EDS puts no Cr on Mn2 | yes, Al not excluded | none; Major kept | — |
| B-08 | Mn/Sb mixing on Sb2 is refined and seen by STEM-EDS | yes | none; Major kept for the valence assignment | — |
| B-09 | Oxygen vacancies could balance 3+ cations | no, the review wrongly ruled this out | text corrected; Contradicted kept on the Sb-O distances | — |
| C-03 | It is only called "plausible", and no Cr is seen on Sb2 by EDS | yes | none; Major kept, C-06 has to be narrowed | — |
| C-04 | Ref. 40 did report no Mn vacancy, and the doped series alone shows the growth | partly | verdict lowered to Partially Supported, severity to Minor | Table S4 and p. 5 (7.1 to 14.3 % within the doped series): the evolution does not depend on the x = 0 point |
| C-05 | R² stays about 0.90 without the parent | yes | none; Major kept, causation not shown | — |
| C-06 | Crystal-field values are correct | yes | none; Major kept | — |
| F-02 | Octahedral preference gives a usable rule | yes | none; Major kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Oxygen vacancies said to be unable to fix the charge deficit | they can, with δ about 0.8 to 1.2; the case against Sb3+ rests on bond lengths; "full oxygen" added | group_B, synthesis, 05_methods | B-09 | no |
| 2 | Sb valence "+3.7 or higher" | +3.5 to +3.9 | 05_methods | B-09 | no |
| 3 | Synthesis atmosphere given as air; C-005 overstated | atmosphere not stated; source described as it reads | group_A, synthesis, citations | A-03 | no |
| 4 | Two statements beyond what ref. 40 says | reworded | group_E, synthesis, citations | E-02, E-04 | no |
| 5 | Refs. 69-71 described without being opened | now "not opened" | group_D | D-06 | no |
| 6 | Possible small AC shift not stated | stated | group_D, synthesis | D-06 | no |
| 7 | B-05 too severe | see defence pass | group_B, synthesis, claims | B-05 | yes |
| 8 | C-04 too severe; "only Sb2 was relaxed" too strong; ref. 40 SEM-EDS omitted | see defence pass; reworded; added | group_B, group_C, ref_40, synthesis, claims | C-04, B-07 | yes |
| 9 | "Flat from 6.67 %" and "steadily from 2.163" | corrected ranges | group_B, synthesis | B-04, B-07 | no |
| 10 | A-02 quotation not verbatim | corrected | registry, claims | A-02 | no |
| 11 | Ref. 13 cited without a table entry | C-010 added | citations, 01, synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement that was wrong.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007, C-008, C-009 (the Cr-O bond-length range quoted by the paper, used in C-03 at face value); C-010 (the description of the paper's ref. 13 in Phase 1). No Critical finding or Contradicted verdict rests on any of them.
