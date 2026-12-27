# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

verify_citations.py: 13 of 13 records match. No cited source was found to be in error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Guo et al. 2013, [13] | metadata | could not open | none | stays unverified; D-09 stays Cannot Evaluate |
| C-010 | Kumagai et al. 2007, [15] | metadata | could not open | none | stays unverified |
| C-011 | Su et al. 2017, [16] | metadata | could not open | none | stays unverified |
| C-012 | Kumagai et al. 2005, [9] | metadata | could not open | none | stays unverified |

Valid: C-001, C-002, C-003, C-004, C-007, C-008, C-013 (OpenAlex abstracts reopened), C-005, C-006 (downloaded full text, KOH passages searched) (9 sources). OpenAlex returned no abstract for C-009 to C-011 and flagged none of the DOI records it returned as retracted.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05 | 46.5 for AJ5682 | 46.5 | 3 x 1550 / 100 | yes |
| D-05 | Table 1 ratios 30, 70.6 | 30.0, 70.6 | 3 x 1000 / 100; 3 x 2000 / 85 | yes |
| C-06 | 10, 7, 1 min | 10.0, 7.0, 1.0 | 9.72/58.3, 3.5/30.0, 0.36/21.6, each x 60 | yes |
| C-05, Fig. 3 | minima about 475 and 1045 | same | plot points read against gridlines on a 300 dpi page | yes |
| D-02 | film about 8 um | about 8.3 um | AlN height over 2 um scale bar | yes |
| D-07 | field about 10 x 9 um | about 10 x 8.5 um | panel size over 2 um bar | yes |

## 3. Quotations

build_claims.py matched 30 of 33 claim texts exactly and C-05 as words only; B-02 and E-03 were not found. All three were checked by eye against the paper: B-02 is split by the Fig. 1 caption, E-03 breaks "N-polar" across a line, C-05 loses the minus sign in "(1 0 -1 2)". All are verbatim. Table 1, Fig. 3 and the Fig. 4 and 6 captions were compared with the rendered pages.

## 4. Consistency

No differences between scrutiny blocks, synthesis table and claims.json before the changes below. claims.json was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 | Table 1 has 220 arcsec, under 400 | yes: that film is 0.36 um with {102} 1303 | none | none |
| C-07 | Sec. 3 states about 5 um films and over 20 um/h at 80:1 | added | none; no film is identified with both | none |
| C-08 | towers vanish and XRD narrows | yes: matrix smoothness unmeasured, thickness confounded | none | none |
| D-02 | Fig. 4 and Fig. 6 may be different films | yes; Sec. 4 treats N-polar grains as the minority | none | none |
| D-06 | KOH-resistant matrix is Al-polar | yes: SEM only, conflicts with EBSD; identity of the matrix decides how the etch trend reads | none | none |
| D-07 | large features vanish at higher ratio | yes; possible raised relief in Fig. 6e added | answered with evidence | none |
| D-08 | Sec. 3 mentions samples with and without towers | added: no map tied to a higher ratio | narrower form restated | none |
| D-05 | Table 1 is a clerical slip; figure captions agree | no | severity lowered to Minor | Figs. 2 and 6 captions give 70.6, 46.2, 15; either 15 or 30 is the lowest ratio, so the trend stands after correcting the table |
| E-01 | c-oriented films with narrow peaks | yes: no in-plane or polarity data | none | none |
| E-02 | towers and large features vanish | yes: rate and thickness confounded | none | none |
| E-04 | stated only as "likely" | no | severity lowered to Minor | Sec. 4: "likely has a similar effect"; no headline claim rests on the mechanism, so the hypothesis stands as worded |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 severity Major although no conclusion depends on the table's ratios | Minor; issue moved to minor points | group_D, 06 | D-05 | no |
| 2 | E-04 severity Major for a hedged hypothesis | Minor; issue moved to minor points | group_E, 06 | E-04 | no |
| 3 | D-08 did not answer the Sec. 3 wording on samples without towers; narrower form unclear | added reply and narrower form | group_D, 06 | D-08 | no |
| 4 | D-07 did not consider that Fig. 6e features may be raised | added as an uncertain visual reading | group_D, 06 | D-07 | no |
| 5 | C-07 reply not addressed | added | group_C | C-07 | no |
| 6 | "fall steadily", though {102} rises between ratios 70.6 and 80; [9] missing from the unread list | "fall overall"; [9] added | 06 | C-03 | no |

Issues were renumbered I-1 to I-5. No source was marked as an error, so no sweep for removed sources was needed.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-009 ([13], the 900 times selectivity, D-09); C-010 and C-011 ([15], [16], the mechanism analogies, E-04 to E-06); C-012 ([9], part of the citation for A-03). No Contradicted verdict or Critical severity rests on any of them.
