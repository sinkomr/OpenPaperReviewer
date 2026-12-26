# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Ward and Tordai (1946) | abstract | error | unsupported | The abstract states no √t law. Patched D-01 and I-5: the law is marked as the reviewer's unchecked background knowledge; the source is cited only for diffusion to the surface and barrier control. Verdict stands on the paper's own data |
| C-014 | Renaud et al. (2009) | metadata | could not open | — | stays unverified; checklist only, no finding rests on it |
| C-015 | Graham and Phillips (1979) | none | could not open | — | stays unverified; no finding rests on it |
| C-016 | Wierenga and Gruppen (2010) | none | could not open | — | stays unverified; no finding rests on it |

Valid: C-001 to C-012 (12 sources). Record lookup on the citations table: 16 of 16 match. Quotations were compared with OpenAlex abstracts (C-002, C-006 to C-013), with the saved preprint text (C-003, C-005) and through a web fetch of the PubMed Central pages (C-001, C-004). The fetch returns excerpts chosen by a small model, not the whole page, and the two PMC XML files saved earlier held no article text, so the earlier word-occurrence statement about ref. 29 could not be repeated and was reworded.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-4 | D ≈ 0.019 | 0.0189 | 5.12 / 271.13 | yes |
| D-04, I-4 | τ_α 8.8×10³ s (5 °C), 5.3×10³ s (20 °C), 4.6×10³ s (60 °C) | 8773, 5340, 4596 s | 4232 × exp(5.12/(T − 271.13)) at 278.15, 293.15, 333.15 K | yes |
| D-04, I-4 | β activation energy 6 kJ/mol, several times below 21–50 kJ/mol | true for KBG only | 8.314 × Δln τ_β / Δ(1/T), Fig. 4d end points: PPG ≈0, MBG ≈2, KBG 6, BBG ≈10, PBG ≈11, LG ≈24 | no; corrected |
| D-04, I-4 (added) | τ_α changes at most 1.25-fold, 20–60 °C | 1.25 | LG: exp(8.85 − 8.63); others smaller | — |
| I-4 | 5–12 kcal/mol = 21–50 kJ/mol | 20.9–50.2 | × 4.184 | yes |
| E-08, I-9 (now I-8), Topic 1 | 1.6-fold soluble protein | 1.64 | (0.886×0.920)/(0.726×0.686) | yes, but only if 0.1 % means extract powder; condition added |
| I-6, C-01 | 209 nm | 209.4 nm | 2π / 0.003 Å⁻¹ | yes |
| I-6 | about 0.6 decade per exponent | 0.60, 0.62 | log10(0.012/0.003), log10(0.050/0.012) | yes |
| D-02 | 42 curves | 42 | 6 proteins × 7 temperatures | yes |
| D-03 | τ_α ≈ 3.7×10³–1.1×10⁴ s | 3.8×10³–1.1×10⁴ s | exp(8.24), exp(9.29) | yes, within reading error |
| I-7, B-05 | BBG 23→66 %, KBG 35→70 % | same | read again from Fig. 1g | yes |

## 3. Quotations

All 34 claim texts were matched against the paper's text: 32 exactly; E-02 and E-03 differ only by line-break hyphenation and were checked by hand. Page locations were checked against per-page text of the PDF. Several were one page off (the relaxation results are on pp. 13–14, not 12–13; the Discussion statements are on pp. 17–18, not 18–19; "Table 1" is cited on p. 15; the GISAXS resolution limit is on p. 53; the holding protocol is on p. 23) and were corrected.

## 4. Consistency

Before the changes below, `claims.json` agreed with the blocks. It was rebuilt after them. `00_extraction.md` listed two Results statements among the headline claims that the registry treats as non-headline; a sentence there now says so.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-07 (Critical) | Only "consistent with" is claimed; ref. 12 ties stretched relaxation to heterogeneity | partly | answered with evidence: the Discussion uses it to support glass over gel | — |
| E-01 (Critical) | "Glass-like" is weaker than "a glass"; heterogeneity and slow change are glass-like | partly | answered with evidence: the same features fit gels, and the Abstract states vitrification | — |
| E-02 (Critical) | The Discussion words it conditionally ("may result in") | yes, in the block | none; the Abstract asserts it | — |
| E-03 (Critical) | Ref. 15 found mostly intact globulins; compact particles persist | yes; ref. 15 detail added | none: retained structure does not exclude a gel | — |
| E-04 (Critical) | New data types on new proteins | yes, in the block | none | — |
| B-05 (Major) | The claim allows densification; KBG coarsens then refines | partly | answered with evidence | — |
| C-01 (Major) | The 80–125 nm thresholds lie within resolution; six proteins and AFM agree | no | answered with evidence; summary now leads with the missing blank and repeats. Severity kept: the rise is not separated from an instrumental cause | — |
| C-04 (Major) | AFM of common beans shows strand-like assemblies; wording "may reflect" earlier | yes, in the block | none: the summary sentence says "identify" | — |
| C-06 (Major) | Worded "suggest"; particle sizes also unchanged | yes | none: the arrest reading feeds E-01 | — |
| D-01 (Major) | Eq. 12 has an intercept; inset near-linear; cold curves start near zero | partly | answered with evidence; severity kept because t_c, taken as onset of arrest, depends on this regime | — |
| D-02 (Major) | One representative fit with RMSE is shown | yes | none | — |
| D-04 (Major) | The sentence describes model construction and the constraints are disclosed | no | verdict lowered to Partially Supported, confidence Medium; severity kept because the Results present the trends as findings | pp. 31–32 and Supp. Table 2: the narrower statement that such a model was built holds |
| D-08 (Major) | Constraint is disclosed (Supp. Table 2); raw curves rise faster when hot | yes, in the block | none: the Results state the trend as a finding | — |
| E-07 (Major) | It is put forward as a proposal | partly | severity lowered to Minor | p. 17, "We therefore propose a three-stage model"; the conclusion stands as a proposal once unobserved steps are noted, and the vitrification question is counted under E-01 |
| E-08 (Major) | Wording is "highlights", with future work | yes | none: headline claim holding only in narrower form is Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | √t law attributed to the Ward–Tordai abstract | Marked unchecked; C-013 set to corrected | group_D, 06, citations | D-01 | no |
| 2 | KBG activation energy generalised to all proteins | Range by protein given, LG inside the literature range | group_D, 06 | D-04 | see 3 |
| 3 | D-04 judged without crediting the disclosed model construction | Partially Supported, Medium | group_D, 06, claims | D-04 | yes |
| 4 | E-07 severity | Major to Minor; main problem I-8 removed, I-9 renumbered I-8, minor bullet added | group_E, 06, claims | E-07 | severity only |
| 5 | Blocked-by on E-01, E-02, E-03, which also fail on their own grounds | Removed (dependencies remain in the registry) | group_E, claims | E-01, E-02, E-03 | no |
| 6 | Protein-concentration gap stated without the "0.1 wt% protein" wording of the Methods | Made conditional | 00, 05, 06, group_E | E-08 | no |
| 7 | Page locations off | Corrected | 01, 02, 04, 06, groups B–E | several | no |
| 8 | "Nothing measured would differ for a gel"; "fits every observation" overstated | Reworded to what was checked | 06 | E-01, E-03 | no |
| 9 | Word-absence statement about ref. 29 not repeatable | Reworded | 04/ref_29, citations | D-07 | no |
| 10 | Truncated names in Appendix B; missing "synthesis" labels in used_for | Fixed | 06, citations | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (checklist item P-18, marked unverified judgement), C-015 (the paper's ref. 5, not assessed), C-016 (the paper's ref. 37, not assessed). No verdict or severity rests on any of them. Film-thickness time courses in refs. 15–17 were not checked (E-06).
