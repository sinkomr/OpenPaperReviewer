# Verification log

Done in a fresh context: yes (a separate agent with the phase files, without the reasoning behind Phases 0–6)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-020 | Xu et al., PRB 101, 201104 (2020) | metadata | could not open | — | stays unverified; E-04 remains Cannot Evaluate |

Valid: C-001 to C-019 and C-021 (20 sources).

How they were checked: record lookup on all 21 entries (19 matched; C-007 first returned HTTP 429 and matched on retry; C-012 showed a year difference between the arXiv version, 2020, and the journal version, 2021, and the reference text now states both; no error). Recorded quotations were matched mechanically against the source texts downloaded in this run; C-002 was checked by eye in the two-column text, and C-013 against the Crossref abstract fetched in this phase. Figures were re-opened for C-001 (Fig. 2c), C-002 (Fig. 9a) and C-003 (Fig. 1c).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Methods Topic 1; synthesis §4 | 1×1 spots at 3.77 nm^-1, 1.32 × expected | 3.73 nm^-1, 1.31 × | Fig. 1e at 600 dpi: six spots 515–550 px from centre, mean 530 px; 2 nm^-1 bar = 284 px. Expected 2/(√3·0.404 nm) = 2.86 nm^-1; ×2π = 17.96 | yes, within reading error |
| Methods Topic 1 | FFT of Fig. 1d: 3.08 nm^-1, ratio 1.08, 7% distortion | 3.06 nm^-1, 1.07, 7% | FFT of the rendered panel; 5 nm bar = 149 px; peaks 3.18, 3.04, 2.97 | yes |
| C-03; I-2 | second Ge 3d component 0.18–0.28 | 0.18–0.28 for shifts 0.02–0.05 eV; 0.10 at 0; 0.31–0.37 at 0.06–0.08 | re-ran the two-component linear fit on Fig. 2h with a wider range of shifts | arithmetic yes; the range was narrower than the shift dependence (corrected) |
| C-03 | main peaks 29.30, 29.28, 29.15 eV | same | re-digitized | yes |
| B-08; I-1 | ≈17 monolayers (13–20) | 16.7 (13.3–20) | (29.17 − 29.08)/3 = 0.030 Å; 0.5/0.030 | yes |
| E-03 | mean field ≈0.50 at Tc − 10 K | 0.50 | √(3·10/120); uses Tc = 120 K | yes |

## 3. Quotations

All 42 claim texts were matched against the paper's text: 39 exact, A-05 as words only (the √ and superscripts), D-01 and F-06 not found because they cross a page or column break; all three were compared by eye with the rendered pages and are verbatim. One other quotation was wrong: synthesis §4 attributed "Figure 2a presents high resolution core level spectra" to the paper, which says "Figure 2h" (p. 3). The item was removed.

## 4. Consistency

No claim differed in verdict, severity or confidence between blocks, synthesis table and `claims.json`. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (Major) | The premise is only motivation; p. 2 goes on to report that Ly and Luo saw two regions and what they attributed them to | partly | severity lowered to Minor | p. 2, "A similar observation was made by Ly … A recent STM study by Luo": the earlier two-region findings are in the paper, so rewording the premise leaves every conclusion standing (novelty is judged under F-01) |
| B-03 | Photoemission independently finds an Fe4GeTe2-like termination in the same crystal | in the block, not in I-1 | answered with evidence | — (different scale, not registered) |
| B-09 | The paper's next sentence reports Luo's all-up Fe5 reading correctly | no | answered with evidence; block and I-1 amended | — (the "similar conclusions" sentence remains) |
| C-06 | The domain spectra match a bulk Fe4GeTe2 reference | yes (C-03, C-05) | none | — |
| C-07 | Segregated domains are directly seen in STM and photoemission | yes | none | — |
| C-08 | "Rather than homogeneous point disorder" allows point vacancies inside domains; two phases already show the disorder is not homogeneous | partly: Fe content of the domains is unmeasured, so the STM domains could differ in Fe(1) order | none; a judgement experts might weigh differently (confidence Medium) | — |
| D-01 | The caption and MDCs show the peak gone by 143 K, and finer steps are said to be needed | yes (I-3); the paper's caveat concerns mechanism, not abruptness | none | — |
| D-03 | All features remain visible to 200 K | yes | none | — |
| E-01 | The temperature matches a known transition | yes (I-4) | none | — |
| F-01 | p. 2 states the narrower novelty (how Fe deficiency is accommodated) | yes (I-5) | none; the abstract as written still needs narrowing | — |
| F-02 | The abstract says torques "can emerge", a prospect | yes | none: stoichiometry and order as governing parameters is still not tested | — |
| F-03 | "Spatial control" is offered as an outlook | yes | none: the abstract states a pathway without showing control | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A paper sentence was misquoted ("Figure 2a presents") | item removed | 06 | none | no |
| 2 | B-09 block omitted the paper's next sentence reporting Luo's assignment | added; "would settle it" reworded | group_B, ref_37, 06 | B-09, B-03 | no |
| 3 | Fit range did not show its dependence on the assumed shift | stated | group_C, 06 | C-03, C-06 | no |
| 4 | Fe(1) occupancy 0.437 could be read as 44% of the fifth Fe present; it is per split site (≈87%) | clarified | group_B, group_C, 06 | B-03, C-07, C-08 | no |
| 5 | D-06 and D-08 did not state the limits of the contradiction | added: Fig. 2c at 300 K, supplement unread, Mössbauer part broadly consistent; low-temperature flattening in ρ | group_D | D-06, D-08 | no |
| 6 | D-02: Fig. 3d may share the column temperatures of 3c | stated | group_D | D-02 | no |
| 7 | A-02 rated Major | Minor; removed from I-5, listed in §4 | group_A, 06, claims.json | A-02 | no (severity only) |
| 8 | C-012 reference year differed from its arXiv record | both versions stated | citations.json, 06 | none | no |

Contradicted verdicts re-checked against the sources: B-09 (Luo, text and Fig. 1c: both regions are Fe5GeTe2), D-06 (May 2019: magnetic intensity on reflections present at 300 K, no new reflection), D-08 (May, Bridges, McGuire, arXiv version, Fig. 9a: near-linear below the transition, nearly flat above). All three stand.

Final sweep: no source is marked as an error, so no use of one remains. The misquotation was searched for in every phase file and remains only in this log.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-020 (ref. [44]): E-04, which is Cannot Evaluate, and the note in the references section that [44] could not be judged.
