# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Kim et al., APL 86, 102907 (2005) | abstract | error | unsupported | patched in C-01 and C-02: the abstract gives an upper bound but does not call it leakage-limited; status corrected |
| C-013 | Bai et al. (2019), ref. 25 | metadata | could not open | none | stays unverified |
| C-014 | Ievlev et al. (2013), ref. 24 | metadata | could not open | none | stays unverified |
| C-015 | Yang et al. (2016), ref. 16 | metadata | could not open | none | stays unverified |
| C-016 | Fichtner et al. (2019), ref. 35 | metadata | could not open (record only) | none | used only for the article number in the record |

Valid: C-001, C-002, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012 (11 sources).

Record lookup (`verify_citations.py`): 16 of 16 match. It did not find the titles of C-004 and C-005 as plain text, because the registry titles carry markup; first author and year agree and the titles read the same by eye.

Sources opened or re-checked: the recorded quotations of C-004 to C-009 and C-011 were found in the arXiv copies read during the review. The abstracts of C-001 (Crossref), C-003, C-010 and C-012 (OpenAlex) were fetched again. C-001 also supports the 0.92 MV/cm, 10^9 cycles and 100 s retention stated in B-04 and E-03. Open-copy searches for C-003, C-010 and C-012 found none. C-002 was checked against its recorded quotation only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, Methods topic 1 | 2 nm layer adds about 29 nm | 28.8 nm | (2/3.9) / (8.854e-12 × 2.012e9) = 0.513 / 0.01781 | yes |
| Methods topic 1 | Σd/ε = 0.17 nm | 0.169 nm | 9.5 × 0.01781 | yes |
| C-05, I-4 | CLN +Pr 12 nm 43% above model | 43% | 48.4 / 33.8 = 1.432 | yes |
| C-05, I-4 | MgO:LN −Pr 20 nm 23% below | 23% | 43.7 / 57.1 = 0.765 | yes |
| C-05 | MgO:LN model 69.7 at 50 nm; data 20% below (review-derived, not in Table I) | 69.7; 20% | Pmax = 57.1/√(1−9/20) = 77.0; 77.0×√(1−9/50) = 69.7; 55.6/69.7 = 0.80 | yes |
| D-05, D-06 | 16.7 is 51% of 33.0 | 50.6% | 16.7/33.0 | yes |
| D-03 | changes about 6% or less | 5.6%, 4.5%, 4.3%, 2.5% | (30.4−28.7)/30.4 etc. | yes |
| B-02 | ≈75 µC/cm2 from Landau values; +2%, −6% | 74.7; +2.5%, −6.0% | √(2.012e9/3.608e9) = 0.747 C/m2 | yes |
| B-03 | "at least 9%" below 70 | 8.7% | (70−63.9)/70 | no; reworded to "about 9%" |
| B-04 | 1.2 to 3.5 MV/cm | 1.19, 3.5 | 8.3 V/70 nm; 2.8 V/8 nm | yes |
| Methods topic 2 | 7.5 nC for 2Pr = 150 µC/cm2 | 7.5 nC | π(40 µm)² = 5.03e-5 cm2 | yes |
| D-04, I-5 | +5.0 V switching; Fig. 4b ends near −28.7 | same | read again from Fig. 2a and Fig. 4b | yes |

The C-009 free-energy form (−α1/2 P² + α2/4 P⁴) was checked in the source, so the h_eff expression uses α1 with the right factor.

## 3. Quotations

All 30 claim texts were compared with the reading-order extraction: 15 match exactly and 13 as words only. The numbers in those 13 were checked by eye. Superscripts and reference numbers are flattened in the extraction (for example "109" for 10^9). A-01 and A-03 were not matched mechanically (a page break, a ligature and a line-broken "non-switching") and were checked by hand. The C-07 wording is from p. 1; p. 2 says "agrees reasonably well", which the review had not noted.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before the changes below; `claims.json` was rebuilt from the blocks. Appendix B now shows C-003 as corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Thicknesses are nominal CMP targets and the trend does not depend on exact values | yes, B-01 and Methods topic 1 | none | — |
| A-03 | The PUND sequence and subtraction are described and standard | yes, A-03 and topic 2 | none | — |
| A-04 | The loops only illustrate PUND-derived values, which are given separately | no | severity lowered Major to Minor | p. 2 text and Fig. 2c,d give every Pr and −Pr; no conclusion rests on loop shape, so a statement of how the loops were drawn suffices |
| B-06 | All four 8 nm values are stated on p. 2 | yes | none; a headline claim that stands only in narrower form is Major | — |
| C-01 | p. 2 reports that switching current vanishes under large leakage | yes | none (attribution to ref. 17 fixed) | — |
| C-02 | "Estimated", and the steep fall 12 to 8 nm places the limit nearby | partly | answered; confidence High to Medium | — |
| C-07 | "Reasonably well" (p. 2); 1-1.5 nm is within thickness error | partly | answered; confidence High to Medium; verdict and severity kept | — |
| C-03 | Ez = 0 is by definition the remnant state in such models | yes | none | — |
| C-05 | "Generally consistent", and the MgO:LN −Pr gap is acknowledged (p. 3) | yes, larger gaps elsewhere | none | — |
| D-02 | PFM is offered as consistent with PUND, which carries the trend | no | severity lowered Major to Minor | p. 2 and Fig. 2c,d (B-01): the weakening with thickness rests on PUND, so withdrawing the PFM inference changes no conclusion |
| D-04 | Cycles are described as domain switching cycles and values hold | partly | answered in block; none | — |
| D-05 | The MgO:LN loss is stated on p. 4-5 | yes; the abstract ignores it | none | — |
| E-05 | The abstract says these are theoretical calculations | yes | none; unreported parameters and the 8 nm miss still require weakening | — |
| E-06 | Thomas-Fermi screening lengths are standard and Table I is consistent with Eq. 2 | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. 17 abstract cited for a "leakage-limited" bound | reworded; C-003 marked corrected | group_C.md, citations.json, synthesis Appendix B | C-01, C-02 | no |
| 2 | A-04 rated Major | Minor; moved from I-2 to section 4 | group_A.md, synthesis, claims.json | A-04 | no (severity) |
| 3 | D-02 rated Major | Minor; I-7 removed, moved to section 4; summary softened | group_D.md, synthesis, claims.json | D-02 | no (severity) |
| 4 | Confidence High on judgements open to dispute | Medium | group_C.md, synthesis, claims.json | C-02, C-07 | no |
| 5 | p. 2 "reasonably well" not noted | added | group_C.md, synthesis I-4 | C-07 | no |
| 6 | "at least 9%" | "about 9%" | group_B.md, claims.json | B-03 | no |
| 7 | C-04 summary implied continuum estimates in all cited works | reworded | group_C.md, claims.json | C-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error other than in its corrected wording.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (ref. 25 values quoted by the paper; reference triage only), C-014 (E-04, judged Cannot Evaluate), C-015 (ref. 16; no verdict rests on it), C-016 (the article-number mismatch, taken from the Crossref record). No Critical or Contradicted finding rests on any of them. The bulk range 70-85 µC/cm2 attributed to ref. 13 and the 3.2 nm detail of ref. 17 were not verifiable from abstracts.

Counts after verification: 9 Supported, 12 Partially Supported, 4 Unsupported, 1 Contradicted, 4 Cannot Evaluate; 0 Critical, 12 Major, 9 Minor.
