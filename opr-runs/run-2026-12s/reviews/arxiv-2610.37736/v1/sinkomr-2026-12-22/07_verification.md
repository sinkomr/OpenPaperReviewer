# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Wang et al. 2024, NiCo2O4 | abstract | error | misattributed | The review took it to be the work cited as ref. [37]. It supplies only the printed title and DOI. F-08 redone, F-03 and I-2 revised, C-017 added; kept as corrected for the record mix-up. |
| C-014 | Ahn et al. (ref. [30]) | metadata | could not open | none | kept unverified; no verdict rests on it |
| C-015 | Zhou et al. (ref. [26]) | metadata | could not open | none | kept unverified; F-04 stays Cannot Evaluate |
| C-018 | Chromik et al. (ref. [13]) | metadata | could not open | none | record only; added here |
| C-019 | Hu et al. (ref. [24]) | metadata | could not open | none | record only; added here |

Valid: C-001, C-003 to C-013, C-016, C-017 (14 sources). `verify_citations.py` matched 13 of the first 16 records; C-007, C-008 and C-011 returned HTTP 429, and their titles and abstracts were then read through OpenAlex. Quotations of abstract-level sources were matched against the OpenAlex abstract; those of C-008, C-009 and C-013 against the fetched full text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-5 | n = 15 centre +16 Oe; n = 9 -14 Oe | +16; -14 | (65 - 33)/2; (55 - 82)/2, Fig. 6c crop | yes |
| C-02 | 4.4; about 16 and 38 | 4.45; 15.9; 38 | 49/11; 175/11; 175/4.6 | yes |
| C-03, C-04 | 14, 26; 1.3, 1.8; 3.7 | 13.6, 26; 1.29, 1.79; 3.65 | 68/5, 130/5; 49/38, 68/38; 38/10.4 | yes |
| C-04 strongest reading | factor about 4 to 26 | about 4 to 38 | C-02 gives 38 with the [001] denominator | no, corrected |
| E-03 at HK | 0.54; 0.20-0.28 % | 0.54; about 0.27 (mean of branches) | Fig. 8a,b | yes |
| E-03 at 600 Oe | 0.40-0.45 against about 0.6 % | 0.43-0.52 (mean 0.48) against 0.63 % | Fig. 8a minus 8b, both field signs | no, corrected |
| E-04 | 0.38-0.43 against 0.54 % | about 0.40 against 0.54 | Fig. 9a minus 9b | yes |
| E-08 | 60-70 % | about 62 % | 0.255/0.41, Fig. 10 against Fig. 9 | yes |
| D-07, I-4 | Hc about 140-200 Oe | about 140-240 Oe | Fig. 7e; 00_extraction.md gives 140-240 | no, corrected |

## 3. Quotations

All 55 claim texts were matched mechanically: 52 exact, D-02 as words only (bracketed direction), E-08 and F-05 not found. By hand, both are verbatim: E-08 runs across p. 15 lines broken by a formula, and F-05 is hyphenated "super-/exchange" on p. 1.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` before the changes below. I-2 listed F-08 under a Critical heading although F-08 was rated Major.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-10 (Critical) | The same sentence also names more AMR than CMR at low temperature, which is shown | no | answered with evidence: that half is E-06 and is not tailoring by field cooling; no FC transport exists | — |
| F-03 (Critical) | p. 14 argues from the onset temperature and words it as "suggests" | partly | answered with evidence: p. 8 says the 77 K behaviour cannot be attributed to one mechanism, and the Abstract asserts one anyway | — |
| F-05 (Critical) | Spin glass is established for this material pair (refs. [27], [28]) | yes, in I-2 | none | — |
| C-04 | "up to 20-fold" is within the quoted factors | yes, in I-3 | none | — |
| C-07 | The paper states the modulation is only about 15 % (p. 8) | partly: the Abstract and Conclusions state a reorientation without that limit | none | — |
| D-07 | Sign reversal in Fig. S1; cooling to 25 K is stated | yes | wording on temperature softened | — |
| D-04, D-05 | p. 23: ZFC sign depends on history, protocol ends positive | yes: positive history predicts a negative shift, the n = 15 77 K loop is positive | answered with evidence (Fig. S1 coercivity indicates a lower temperature) | — |
| F-01, F-02 | Reference and trilayers agree at 300 K and differ at 77 K | yes | none | — |
| E-03 (was Major) | No conclusion uses the reference film's 77 K amplitude; 77 K is not saturated at HK | no | severity lowered to Minor, confidence to Medium | pp. 12 and 15, Figs. 9 and 10: the trilayer's 77 K statements compare the trilayer with itself, so they stand once the p. 11 sentence is corrected |
| F-08 (was Major) | The entry's authors, journal, year and number point to a manganite study that reports this | no | verdict changed to Supported (source error, see below) | p. 14 and ref. [37] entry (authors, APL Mater. 8, 021113) |
| F-09 | "Candidates" is modest and low-field AMR is shown | no | verdict lowered to Partially Supported; severity stays Major | Figs. 9 and 10, p. 15: low-field AMR at 300 and 77 K supports "possible candidates"; "prove" and "valuable" do not survive |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. [37] identified by its DOI only; the review said the cited work was about NiCo2O4 and did not support the statement | The entry's authors and article number are those of doi:10.1063/1.5141005, which reports it; title and DOI are wrong | group_F, ref_37, 01, 06, citations.json | F-08, F-03 | F-08 Unsupported/Major to Supported |
| 2 | E-03 severity above what its effect on conclusions warrants; 600 Oe figure wrong | Minor, Medium; figure corrected; I-7 moved to section 4 and I-8 renumbered I-7 | group_E, 06 | E-03 | severity only |
| 3 | F-09 had a narrower form that stands | Partially Supported | group_F, 06 | F-09 | yes |
| 4 | Coercivity range after field cooling | 140-240 Oe | group_D, 06 | D-07 | no |
| 5 | Factor range in C-04 | 4 to 38 | group_C | C-04 | no |
| 6 | Ref. [24] reported as first-author and year mismatch; the entry has no authors | reworded | 01, 06 | none | no |
| 7 | Refs. [13], [24] used without citations entries | C-018, C-019 added | citations.json, 06 | none | no |
| 8 | E-10 and F-03 did not answer the replies in section 5; D-04 and D-07 temperature wording | added | group_D, group_E, group_F, 06 | E-10, F-03, D-04, D-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error other than to report the mixed record in ref. [37].

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (ref. [30] could not be judged), C-015 (ref. [26] could not be judged; F-04 Cannot Evaluate), C-018 and C-019 (record notes on refs. [13] and [24]). No Contradicted verdict or Critical severity rests on an unverified source.
