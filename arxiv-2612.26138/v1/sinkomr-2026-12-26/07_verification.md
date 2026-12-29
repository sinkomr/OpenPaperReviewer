# Verification log

Done in a fresh context: yes
Web access: yes (the publisher site for JCGM 100:2008 was not reachable)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Wang et al., ref. [32] | full text of preprint main text | error: the review said it gives no spot size; it states "approximately 35 µm" | other (misdescribed) | patched; A-08 re-judged |
| C-013 | JCGM 100:2008 | metadata | could not open | — | mention removed; nothing rested on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-010, C-011, C-012 (9 sources). C-011 and C-012 were cited without table entries and have been added, as has C-013. Records: verify_citations.py, 10 entries with status other than removed match (C-003 and C-007 titles compared by hand; C-012 carries an addendum, noted). The paper's own references that the triage only record-checked (e.g. [22]–[24]) have no entry because no statement of the review rests on their content.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-1: model peaks | IP0 with interband 68, 96 meV (47, 50 meV high); without 99 | 68, 97 (47.8, 51.3); 99 | own implementation of Eqs. A9–A19, 2.5 meV broadening | yes |
| D-04: channel positions | 99/96, 69/66, 96/99 | OP←IP0 99 and 69; OP intraband 96 and 67; IP0←OP(70) 96; IP0 intraband 99 | same | yes |
| D-04: OP 70-meV component | about 20 meV | 20.9 | 16.1 for λ = 0.10, scaled by 0.13/0.10 | yes |
| D-04: IP0 scatter, 45–92 meV | about 2 meV rms | 1.9 rms (13 points) | straight-line fit to points read from the Fig. 2c vector graphics | yes |
| D-04: IP0←OP(40) departure | up to 7 meV | 7.2 max, 3.9 rms; all IP0 terms 6.3 max, 3.2 rms; without interband 0.9 max | chord residual on the same energies. Projecting the data residual on the 40-meV template gives about 0.2 of the λ = 0.25 amplitude, so "disfavoured" holds | yes |
| A-02 | p_IP0 = 0.048 | 0.0482 | π × 0.21 × 0.073 = 0.0482 (π/a)²; p = 4A / 4 | yes |
| A-04 | IP0 data end near 0.43; amplitude over twice beyond | 2.3 | 1 / 0.43 | yes |
| A-06 | measured maxima differ by about 7 meV; amplitudes agree to about 5% | 7; 5% | 42 − 35; 4 / 76 | yes |
| B-06 | ReΣ′ = rReΣ + (1 − r)ω; intersection unchanged | same | ω − rε = ω − r(ω − ReΣ); both fitted lines transform alike | yes |
| C-01 | 105, 70, 62 meV | same | 70 + 35; 40 + 30; 40 + 22 | yes |

## 3. Quotations

All 22 claim texts matched the paper's text exactly (build_claims.py). Source quotations in citations.json were compared with the opened texts; several were replaced by passages that support the specific statement (C-002, C-003, C-007).

## 4. Consistency

claims.json was rebuilt from the registry and blocks. No difference in verdict, severity or confidence from the synthesis table before the changes below, which were applied to both.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 (I-1, Major) | The paper calls the constraint qualitative, for assumed parameters and distinguishable channels only, notes overlap with existing anomalies, omits IP1 and derives no bound; the Abstract says "within the model and experimental resolution". | in part (the block noted "qualitative"; the synthesis did not) | answered with evidence; verdict and severity kept. The paper does not say that only one channel is distinct; it offers an OP feature near 105 meV (Sec. IV) that its own parameters place on the intraband structure; Abstract and Sec. V state the constraint without restriction. So the stated limitations do not cap the finding at Minor: the headline claim has to be narrowed and survives narrowed (Major). | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. [32] described as giving no spot size | Quoted its statement of about 35 µm; A-08 judged Supported on that and on Fig. 1 | group_A.md, ref_32.md, 05_methods.md, 06_synthesis.md, claims.json, citations.json | A-08 | yes: Cannot Evaluate (Minor) to Supported |
| 2 | Summary said the data "do not show" the intraband OP feature; Fig. 2b has a short plateau near 100 meV | "do not clearly resolve", with the plateau stated | 06_synthesis.md, group_D.md | D-04 | no |
| 3 | I-1 did not give the paper's own caveats, listed non-adjacency of the planes (which limits no statement) and did not say ref. [21] left the shoulder's origin open | Caveats and answer added; non-adjacency sentence removed from I-1 (kept in the D-04 block); origin stated | 06_synthesis.md, group_D.md | D-04 | no |
| 4 | Cited sources missing from the table; JCGM 100:2008 not reachable | C-011, C-012, C-013 added; JCGM mention removed | 05_methods.md, 06_synthesis.md, citations.json | none | no |
| 5 | Header verification line pending; "Sec. 4" pointer ambiguous with the paper's Sec. IV | Set to all; pointer now B-06 | 06_synthesis.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-013 was removed. Journal versions of C-001, C-002 and C-006 and the supplement of C-006 were not read.
