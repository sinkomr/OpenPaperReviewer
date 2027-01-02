# Verification log

Done in a fresh context: yes
Web access: yes (mdpi, Europe PMC and NCBI are refused by the network settings; OpenAlex and the record lookups were reachable)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources). `verify_citations.py` matched all 10 records (four titles are abbreviated in the reference text and were compared by eye). The eight full-text quotations were matched mechanically against the downloaded preprint texts; the two abstract quotations (C-007, C-010) were matched against the OpenAlex abstracts fetched in this phase. Full-text passages were reread for C-001, C-002, C-003, C-004 and C-005. Published versions were not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-1: 0.3_HIP ZFC at 46, 50, 52.7 K | -0.099, -0.051, -0.036 | -0.099, -0.053, -0.037 | pixel read of the lower symbol edge, Fig. 5(b) | yes |
| D-02, I-1: 0.5_HIP ZFC at 46, 50, 52.7 K | -0.099, -0.092, -0.082 | -0.095, -0.089, -0.077 | same, Fig. 5(c) | yes, within reading |
| I-1: 3% reading at x = 0.5 | about 15 K apart | 15 to 18 K | ambient 40 to 43 K, HP about 58 K | yes |
| D-07, I-2: separation at 5 K, x = 0.5 | 0.82 and 0.22 | 0.82 and 0.21 | 1 - 0.18; 1 - 0.79 | yes, but only at 5 K |
| D-07: same at 30 K | "HP curves close together at all temperatures" | 0.01 and 0.17 | ZFC minus FC, symbol centres | no: corrected |
| D-04: separation at 30 K, x = 0.3 | not stated | 0.04 and 0.09 | same | reverses the 5 K ordering: corrected |
| F-02, I-5: changes in x_act and Tc | +0.08, +0.05, +0.13; +1, +6.7, -2.5 K | same; -2.5 to -2.6 K | Fig. 6(a,b) | yes |
| C-01: onset, zero | 48.5 and 47 K; 39.5 and 44 K | same | Figs. 4, 6(b) | yes |
| E-01: Jc ratio | about 1.5 | 1.53 and 1.50 | 2.3e3/1.5e3; 360/240 | yes |
| D-01, section 7: no uncertainty on Tc | none | error bars of about ±0.25 K | Fig. 6(b) | no: corrected |

A-02 was rechecked on a crop of Fig. 1(a): no reflection at 29.6 deg before treatment, a clear one after. The Fig. 1(d) legend (PrAs) and caption (FeAs) do disagree.

## 3. Quotations

All 37 claim texts were compared mechanically with the paper's text: 34 are exact. A-06, D-02 and D-03 were not matched because of a hyphenated line break (A-06, D-02) or a page break (D-03); each was checked by hand on pp. 8, 11 and 11-12 and is verbatim. Other quotations from the paper in the synthesis were not separately matched, except "cannot be shared at this time" (verbatim).

## 4. Consistency

No claim differed between its scrutiny block, the synthesis table and `claims.json` before the corrections. `claims.json` was rebuilt from the registry and blocks afterwards, and the synthesis table was updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Critical) | The HP curve leaves zero near 58 K and lies about 4 K higher even at 10% of the 5 K signal | partly | answered with evidence: 10% reading added to the block; severity kept, since both curves knee at 45 to 46 K and the same tail is ignored at x = 0.5 | — |
| D-06 (Critical) | Impurities grew, a larger field was needed because the signal was weaker (p. 11), and the separation is wider above 15 K | partly | answered with evidence; severity kept, since no moments are shown and the HP transition is not lower; confidence lowered to Medium | — |
| A-01 | PrOF falls and FeAs vanishes | yes | none | — |
| A-02 | Pattern labels swapped | yes | none | — |
| A-06 | "Processing" means the whole treatment, and the changes persist | yes, partly | none: the claim contrasts residual changes with reversible pressure compression, and no zero-pressure run separates them | — |
| A-07 | PrOF and PrAs both grow with higher x_act | yes | none | — |
| B-01 | Smaller a and less PrOF | yes | none | — |
| B-02 | The paper admits larger EDX error at x = 0.5 and rough surfaces | yes: the admission is for x = 0.5 and gives no procedure | none | — |
| B-04 | SEM and Jc agree at x = 0.2 | yes | none | — |
| C-01 | The sentence is about the onset, and the broadening is stated | no | none: lowering to Minor was tried and rejected, because a headline claim that is only partly supported is Major, and the sentence reads the onset as a higher Tc while the midpoint is lower | — |
| D-01 | Error bars in Fig. 6(b) exclude no change | no (the review said no uncertainty) | wording corrected; severity kept, since the bars have no stated origin and there is one specimen | — |
| D-03 | "Stronger" is meant in relative terms | no | verdict lowered to Partially Supported, severity to Minor | Sec. II, p. 6: shielding fractions not determined; data discussed as relative changes. The sharper transition stands; connectivity is judged under B-04 |
| D-05 | The HP tail is background, so the knee gives a fall | yes | none | — |
| D-07 | The curves are further apart after HP-HTS over most of the range | no | verdict Contradicted to Unsupported (Fig. 5(c)); severity kept | — |
| F-01 | The impurity response differs with composition | yes | none | — |
| F-02 | The text says the relation is non-monotonic | partly | verdict Contradicted to Unsupported; severity kept | Sec. IV, p. 15: "clearly non-monotonic"; a dome is allowed, so the data fail to show the claim rather than refute it |
| F-03 | The wording is an interpretation of broadening | yes | none: strain was never measured | — |
| F-04 | Susceptibility, EDX and XRD suffice | yes | none | — |

F-05 (Minor, Contradicted) was also re-rated: the cited preprint reports a slight gain at its optimum, so the claim holds in a narrower form.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | ZFC-FC separation at x = 0.5 judged at 5 K only | temperature dependence stated | group_D, 06 | D-07, D-06 | D-07: Contradicted to Unsupported |
| 2 | Same for x = 0.3 | narrowed to below about 25 K | group_D, 06 | D-04 | no |
| 3 | Relative-units reading of D-03 not credited | narrowed statement given; I-3 moved to minor points and issues renumbered | group_D, 06 | D-03 | Unsupported Major to Partially Supported Minor |
| 4 | C-01 wording did not say the paper reports the broadening | added; severity stays Major | group_C, 06 | C-01 | no |
| 5 | Contradiction overstated for Tc against fluorine | reworded | group_F, 06 | F-02 | Contradicted to Unsupported |
| 6 | Slight gain reported by [15] omitted | added | group_F, ref_15, 06 | F-05 | Contradicted to Partially Supported |
| 7 | "No uncertainty on Tc" | error bars exist but are unexplained | group_D, 05, 06 | D-01 | no |
| 8 | Preprint's order-of-magnitude statement for a second specimen type omitted | added | group_F | F-06 | no |
| 9 | "No break at 52.7 K" stated too flatly; 10% reading not reported | reworded and added | group_D | D-02 | no |
| 10 | D-06 confidence | High to Medium | group_D, 06 | D-06 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none unverified. C-007 and C-010 were read as abstracts only, and the others as arXiv preprints. The X-ray line energies in I-5 are recalled, not a cited source.
