# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Shiryaev 2016, Ref. 38 | metadata | could not open | none | kept as unverified; synthesis now says "by its title (not read)" |
| C-012 | Saffarini 2001, Ref. 35 | none | could not open | none | E-01 now attributes the fourfold reading to the paper's own report of it |
| C-013 | Łukaszewicz 1999, Ref. 15 | none | could not open | none | E-09 stays Cannot Evaluate |
| C-014 | Koudelka 1992, Ref. 29 | metadata | could not open | none | no finding rests on it |

Valid: C-001 to C-010 (10 sources). The record lookup matched all 12 entries with a DOI (C-010's title compared by hand); C-012 and C-013 have none. Abstracts of C-001 to C-004 were fetched again and contain the recorded wording. C-005 (arXiv copy) was searched again for the S-S constraint, Ge-Sb bonds in the S-poor glass, the 218 cm⁻¹ S8 band and the Ge-S and Sb-S distances; C-006 for Ge-S 2.23 Å. The recorded quotations of C-007 to C-010 were judged from the citations table and not re-fetched; no Critical, Major or Contradicted finding rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03, neutron weights Ge21Bi6Sb10S63 | GeSb 0.091, SbS 0.095 | 0.091, 0.095 | (2−δ) c_i c_j b_i b_j / ⟨b⟩² | yes |
| A-03, same with Sb5 | within 0.006 of Fig. 1 | .160 .095 .052 .333 .099 .054 .174 | same, sum 95 | yes |
| A-03, stoichiometry | S-poor 3, S-rich 2.5 at.% | −3, +2.5 | S − (4Ge + 3(Bi+Sb))/2 | yes |
| A-03, Fig. 2d follows Sb10 | agrees | at low Q: GeS .188, SbS .142, SS .141 | Z-weights against curves read from Fig. 2d | yes |
| A-04 | 0.03548 Å⁻³, 4.2 %, 3.17 g/cm³ | 0.03548, +4.2 %, 3.169 | ρN_A/M, M = 51.60 | yes |
| B-03, dT_g and error on m | 10, 9, 17 K; 8–16 % | 10.1, 8.8, 17.3 K; 14, 16, 8 % | T²R ln(30/8)/E_a; 1.41/dT | yes |
| B-03, 6→12 step | "about one and a half" standard errors | 0.8 | 5.87 / √(4.3² + 5.9²) | **no**, corrected |
| B-05 | "one to two" standard errors | 1.0 | 5.26 / √(4.3² + 2.9²) | **no**, corrected |
| B-04 | log η 5.1 and 2.0 at T_g/T = 0.6 | 5.1, 2.0 | Eq. 3 | yes |
| B-06 | excess S +19, +10, +9.5, −2.5, −3 | same | as above | yes |
| D-03 | 131, 132 against 126 | same | 4Ge + 3(Bi+Sb), 2S | yes |
| C-05 | Ge-S 76, Bi-S 53 per 100 atoms | 76, 52.7 | 20×3.8; 17×3.1 | yes |
| E-10 | Ge within 15 % | 15, 7, 3, 5 % | Table 4 against 4, 3, 3, 2 | yes |

Figures 1, 2, 4, 5, 6, 8 and 9 were looked at again; the values and labels the review reads from them hold.

## 3. Quotations

All 40 claim texts were matched against the paper's text: 31 exact, 4 as words only (A-05, B-06, B-07, C-03), 5 not found (A-02, B-03, B-04, C-04, E-01). All nine were compared by hand with the layout text; they differ only through line-break hyphens, page breaks, a footnote and subscripts. No claim text was changed. Quotations inside the blocks were not matched separately.

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis table and `claims.json` as delivered to this phase. `claims.json` was rebuilt from the registry and blocks after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | The figure labels are typos; tables, Fig. 2 and densities use Sb10 | yes, except Fig. 1, whose caption says it gives the weights used | answered with evidence (Fig. 1 caption) | — |
| B-03 | A standard Moynihan analysis over several rates; T_g is more precise than ±1 K | yes: the error estimate is labelled an assumption | none; arithmetic corrected (the step is weaker than stated) | — |
| B-07 | The sentence is a hedged hypothesis ("appears", "seems") to be examined later | yes: the later results do not test or confirm it | none | — |
| B-08 | T_g and m are thermal-stability indicators and no crystallization claim is made | partly | none: a headline claim that stands only in narrower form is Major by the rubric's rule | — |
| B-09 | Fragility changes and Bi-S bonds grow in number | yes | none | — |
| C-05 | The text says the Ge-S framework is preserved, and Table 4 has Ge-S as the majority bond | yes (narrower form given) | none: headline, narrower form stands, so Major by the rubric's rule, although the conclusion itself is backed by Table 4 | — |
| D-03 | The sentence only says such models fit; extra pairs gave no gain and stayed below uncertainty | yes, D-01 and D-02 | none | — |
| D-04 | p. 19 already admits S-S in S-deficient glasses | yes; the abstract and Sec. 4.3 ignore it | none | — |
| D-05 | Constrained runs fit almost as well | yes | wording corrected: S was not constrained in the S-poor runs | — |
| E-01 | "Mostly" covers the departures, all within 15 % | yes (compatible within about ±0.5) | answered with evidence: p. 20 says Bi can exceed 3 | — |
| E-08 | "Most probably" is hedged; pp. 19–20 give few Ge-Ge or Ge-Bi pairs, no Bi-Bi, and gBiS still above zero | no: this reply was missing | answered in E-08 and I-3; severity kept (the quaternary assignment and the missing numbers remain); confidence High → Medium | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 6→12 at.% fragility step called about 1.5 standard errors ("marginal") | about 0.8, within error | group_B, synthesis I-4 | B-03 | no |
| 2 | Sb-substitution difference called 1–2 standard errors | about 1 | group_B | B-05 | no |
| 3 | E-08 and I-3 omitted the paper's counter-evidence on pp. 19–20 | added; confidence High → Medium | group_E, synthesis | E-08 | no |
| 4 | Bi EXAFS window 1.1–2.5 Å read as a real-space limit; it is in uncorrected Fourier-transform coordinates | reworded | group_E, 05_methods, synthesis I-3 | E-08 | no |
| 5 | F-03 marked Partially Supported on the absence of the model from an abstract, while `ref_44.md` said Could not access | Supported (Ref. 45 gives the model), no severity | group_F, ref_44, synthesis, claims.json | F-03 | yes: Partially Supported (Cosmetic) → Supported |
| 6 | D-05 did not say that S was unconstrained in the S-poor runs | reworded | group_D | D-05 | no |
| 7 | Statements about Refs. 28 and 58 went further than their abstracts and the paper allow | reworded | synthesis Sec. 6 | B-02, F-02 | no |
| 8 | I-1 did not weigh the Fig. 1 caption | added | synthesis I-1 | A-03 | no |
| 9 | E-01 cited an unopened source directly | attributed to the paper's report; p. 20 point added | group_E | E-01 | no |

Final sweep: after corrections, no source is marked as an error, so none is still in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (remark that Ref. 38 concerns arsenic-rich fibre, from its title), C-012 (the paper's fourfold-Bi report, E-01), C-013 (E-09, Cannot Evaluate), C-014 (none). No Critical finding exists and no Contradicted verdict or Major finding rests on an unverified source.
