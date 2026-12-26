# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Mangelsen et al., Phys. Rev. B 103, 184408 | record only | could not open | | kept as unverified; the Co0.30NbS2 statement rests on C-006 |

Valid: C-001 to C-010 and C-012 (11 sources). Records of all 12 entries were looked up and match. Re-read in Phase 7 against the copies on file: C-001 (composition range, neutron samples), C-004 (switching field), C-006 (bias value, sweep and training tests, Co0.30NbS2), C-009 (shift along M), and C-008 through the page-reading tool. The others rest on the quotation recorded in Phase 4.

C-004 as applied: the value of almost 9 T at 2 K is for stoichiometric Co1/3TaS2 (TN2 26.5 K), not for x = 0.27. The review uses it only to say a minor loop is possible, and now says "stoichiometric".

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-11, Fig. 5a Hc at 2 K | 0.72 T (FC), 0.67 T (ZFC) | 0.72 T, 0.63–0.66 T | linear fits to the colour-separated branches of the embedded image, axes from tick positions | yes |
| C-11, FC +12 T HEB | −67 mT (−63 to −85) | −58 to −68 mT | same fits, ±0.5 to ±2.5 T; one pixel in M = 0 moves it about 27 mT | range corrected to −60 to −70 mT (±30) |
| C-06, field-cooled centres | −0.07 and +0.09 T | −0.06 and +0.10 T; half-difference 0.08 T | (x_up + x_lo)/2; (FC+ − FC−)/2 | yes |
| C-11, Fig. 4a half-width at 2 K | 0.30 T | 0.25 T | half vertical gap 0.0098 μB/Co over slope 0.039 μB/Co/T | corrected |
| C-11, inference on raw data | Fig. 5c from unsubtracted loops | 0.33 T expected | 0.013 μB/Co (Fig. 5a half gap) / 0.039 = 0.33 T, near 0.31 T | yes |
| C-09, C-10, Fig. 5c at 2 K | −47, −10 mT; Hc 0.31, 0.047 T | −47, −9.5 mT; 0.31, 0.047 T | marker positions against ticks | yes |
| B-11, Fig. 3e at 32 K | about 21 % of R ln 4 | 21 % | 2.45 / 11.53 J mol⁻¹ K⁻¹ | yes |
| C-12 | 47 against 440 mT | ratio 0.11 | 4.4 kOe = 440 mT (C-006) | yes |
| B-07 | about 7, about 2 | 7.3, 2.1 | 65.8/9, 65.8/32 | yes |
| C-05 | gap 0.008 μB/Co | 0.009 | 0.148 − 0.139 at +12 T | yes |

## 3. Quotations

All 45 claim texts were matched against `plain.txt` by `build_claims.py`: 43 exact, 2 as words only (B-07, C-07: symbols and line breaks), none missing. Other quoted phrases in the blocks were not all matched.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after the rebuild.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | Anomalies and bifurcation resemble the parent; ref. 60 finds triple-Q in Co-poor crystals | yes | wording on ref. 60 corrected | — |
| C-07 | Subtracted loops level off and close above about 8 T; sign follows cooling field | partly | answered; confidence High to Medium | — |
| C-14 | Bias is zero above TN2 (Fig. 5c) | yes | none | — |
| E-02 | Conclusions say "propose" | yes | none | — |
| C-11 | Coercivity from unsubtracted data is the usual definition; sign, anisotropy and T dependence do not depend on it | no | severity Major to Minor | Figs. 4a, 5a caption and 5c (pp. 13–14): the values are close to those of the unsubtracted loop, and no conclusion depends on their size beyond "strong", judged under C-12 |
| C-12 | "Strong" is relative to a small moment | yes | none (headline claim, narrowed) | — |
| B-08 | The paper says glassy magnetic terms likely enter the linear term; γ is in neither abstract nor conclusions | partly | severity Major to Minor | p. 12, "originates from the high degree of intercalant disorder introducing glassy magnetic contributions to the linear term"; pp. 15–16 conclusions do not use γ |
| A-03, C-08 | The evidence is in Table S3 and Fig. S17 | yes (Cannot Evaluate) | none | — |
| A-05 | The text says "may" | yes | none: p. 7 still excludes phase separation | — |
| A-06 | STEM supports disorder seen by diffraction | yes | none | — |
| A-07 | Under-stoichiometry alone is known to disorder | yes | none | — |
| D-05, E-01 | Irreversibility and slow decay are shown | yes | none | — |
| E-04 | The introduction says "underexplored" and cites CoxNbS2 | yes | none: the abstract still says "unexplored" | — |
| E-05 | It is offered as a pathway | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Only neutron study cited covers x ≥ 0.299, ordering at 26.5 K": the parent's neutron studies are also cited, ref. 60's under-doped neutron data are at x = 0.319, and TN2 is lower below x = 0.31 | reworded | synthesis I-1, B-02, A-02 | B-02 | no |
| 2 | Minor-loop argument omitted that the subtracted loops level off and close at high field; "branches move along M" not separable from a field shift near zero | counter-argument added and answered | C-06, C-07, synthesis I-2 | C-07 | no (confidence Medium) |
| 3 | Fig. 4a half-width 0.30 T | 0.25 T | 00, C-02, C-11, 05 | C-11 | no |
| 4 | HEB fit-window range not reproduced; "values do not match" overstated for HEB | range and uncertainty corrected; only Hc differs | C-11, synthesis I-3 | C-11 | no |
| 5 | "Undisclosed background subtraction": the Fig. 5a caption states it | reworded to what is missing | synthesis §7, 05 | C-11 | no |
| 6 | C-11 and B-08 rated Major | rated Minor; synthesis issue I-7 (γ) removed, I-8 renumbered I-7, points moved to §4 | blocks, synthesis, claims.json | B-08, C-11 | no (severity) |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (Mangelsen et al.), for the note in E-04 and issue I-7 that the Co0.30NbS2 study was not opened; the shift value itself is taken from C-006.
