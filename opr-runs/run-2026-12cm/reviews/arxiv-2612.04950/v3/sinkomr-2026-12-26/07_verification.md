# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error or had to be dropped. C-004, C-005, C-006 and C-007 were not opened beyond a record or at all; they stay unverified. They were not reopened, because no Critical or Major finding and no Contradicted verdict rests on them.

C-001 and C-002 were reopened in this phase (PubMed Central author manuscripts, through a fetch helper); both recorded quotations were returned. C-003 was checked for its record; its recorded quotation and URL were not reopened.

Record lookup (`verify_citations.py`): C-001 to C-005 and C-007 match; C-006 has no identifier. Where the script could not compare a title (markup, or none in the reference), first author, year and journal agree.

Paper references [1], [3] to [6], [10] and [11] appear only as background in Phase 1 (record check) and support no statement of the review, so they have no entry.

Three further PubMed Central pages were consulted to look for a room-temperature-stable end-on Co(III)-superoxide (PMC6375684 returned a browser check and was not read; PMC6933091 and PMC5363059 report none of their own). Nothing in the review rests on them, so they have no entry.

Valid: C-001, C-002 (reopened); C-003 (record and recorded quotation). 3 sources.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | 0.088 mmol H2O2, 0.044 mmol O2, about 3 % of Co | 0.088; 0.044; 2.9 % | 0.1 g × 0.03 / 34.0 g/mol; half; /1.5 mmol | yes |
| A-04 | at most 1.0 mmol Co(acac)3 | 1.0 | 1.5 × 2 acac / 3 | yes |
| A-04 | at most 0.18 mmol Co(II) oxidised, 12 % | 0.176; 11.7 % | 2 × 0.088; /1.5 | yes |
| E-03 | Zn twice what Eq. (2) needs | 2.04 | (0.10/65.38) / (0.5 × 0.53/356.3) | yes |
| B-04 | sharp line 12 to 30 times the broad features | 12 to 27 | 1/0.081, 1/0.037 | yes |
| B-04 | dot spacings 15 to 23 G | 15 to 23 | differences of the eight dot fields | yes |
| C-04, I-6 | 2.5 % (plotted), 7.6 % (experiment) | 2.53 %, 7.59 % | rerun of the review's first-order model | yes |
| C-05, I-6 | Axx = Azz = 10 MHz gives 5.7 % | 5.71 % | same | yes |
| C-05 | gzz ± 0.01 gives 8.4 to 8.9 % | 8.43, 8.90 %; 8.1 to 8.5 % with a field shift allowed | same | yes |
| C-06 | 7.6, 7.6, 7.4 % | 7.59, 7.60, 7.43 % | same | yes |
| C-05 | gzz strain about 88 G | 88 G | 0.05 / 2.0001 × 3516 G | yes |
| C-05 | centre about 48 G above g = 2.03 | 49 G | 714.48 × 9.85 × (1/2.0015 − 1/2.03) | yes (rounding; sentence since replaced) |

The model reruns repeat the review's own method. Its strain conventions remain unchecked against EasySpin. The amplitude ratios of B-03 were not re-measured; that finding is Minor.

## 3. Quotations

All 31 claim texts were matched against the paper's text: 26 exact, 3 as words only (A-01, B-05, D-01), 2 not found (C-02, E-03). C-02 and E-03 were compared by hand and are verbatim (line breaks and hyphenation). The numbers in A-01 (77 K) and D-01 (295 K, 30 K) agree with the paper; B-05 has none beyond the formula. Other quoted phrases in the synthesis match the paper.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` was found apart from the D-06 change below, applied to all three.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | g near 2.00 and a small 59Co coupling are what Co(III)-superoxo species show (the source C-002 says so) | no; the review called the values unlike reported ones | answered with evidence; text corrected; verdict kept, as compatibility is not identification | — |
| A-03 | the solution reaction gives EPR-silent Co(acac)3, yet the dried solid gives a signal | no | answered (no starting-material or unheated spectrum) | — |
| E-03 | silent Co(acac)3 gives a cobalt-coupled signal after grinding with Zn; excess Zn is expected for an interfacial reaction | partly | answered (no spectrum of reagent alone or ground without Zn) | — |
| C-03 | the dry trace is visibly strong | yes (no gain, mass or intensity axis) | none | — |
| F-01 | a solvent-free preparation does give an EPR-active solid | yes | none | — |
| F-02 | the 2024 compound is side-on, not the end-on adduct | partly | answered; side-on stated; verdict rests on E-01 and D-04 | — |
| D-06 | the dry route uses no H2O2 and its product lacks the narrow line | partly (its own "strongest reading") | verdict lowered to Partially Supported; severity lowered to Major, since a narrower form stands | Sec. III.B and Fig. 3 against Fig. 1: the narrow line is absent. The g-strain and relaxation parts remain unshown |
| A-01 | the sentence is history, and concerns the end-on Co–O–O• form | partly | answered; Contradicted kept (the sentence states no binding mode), Major, Medium | — |
| A-04 | air supplies the remaining oxidant | yes | none | — |
| B-04, C-01, C-02 | seven maxima and a shoulder form an octet envelope; the narrow line is gone | yes for C-02; partly for C-01 | answered in C-01 | — |
| B-06 | the dry product shows 59Co coupling | yes (that is C-01, not the saturation argument) | none | — |
| C-04, C-05 | parameters reproduce the plot; values are typical | partly | answered; C-05 wording corrected | — |
| D-01, D-02, D-04 | storage and temperature measurements are described in Sec. II | yes (no data shown) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The fitted g values were called unlike reported Co(III)-superoxo values, leaving out that C-002 calls near-2.0 g and small A distinctive and C-001 gives below 45 MHz for end-on species | Restated as broadly compatible but not diagnostic | 06, 05, 03 C and E, claims.json | E-01, C-05, C-01 | no |
| 2 | D-06 judged wholly unsupported although a narrower form stands | Partially Supported, Major; moved to its own issue I-8 | 03 D, 06, claims.json | D-06 | yes |
| 3 | The side-on geometry of the 2024 counterexample and the authors' possible reply were not addressed everywhere | Stated in A-01, F-02, E-06 and I-7 | 03 A, E, F, 06 | A-01, E-06, F-02 | no |
| 4 | Replies for A-03 and E-03 not answered | Added | 03 A, E | A-03, E-03 | no |
| 5 | Shoulder near 3535 G not mentioned in I-5 | Added | 06 | C-01 | no |
| 6 | Limits line said C-001 was read verbatim only in part | Reworded | 06, citations.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-004, C-005 (refs. [7], [8]): only the statement that they were not read, and that the paper relies on them (A-01, A-03, E-01, E-06).
- C-006 (ref. [9]): only the statement that it was not read (D-05).
- C-007 (ref. [12]): identifies the simulation software the paper names (Topic 4).
