# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review folder, not the reasoning that produced them)
Web access: yes (some publisher hosts, mdpi.com among them, are blocked by the network policy)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | [4], J. Alloys Compd. 984, 173962 | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-007 | [15], Acta Mater. 90, 213 | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-008 | ISO 14577-1 | none | could not open | — | stays unverified; named only as usual practice |
| C-009 | [20], Oliver and Pharr 1992 | metadata | could not open | — | stays unverified; named only as usual practice |
| C-010 | JCGM 100:2008 | metadata | could not open | — | stays unverified; named only as a benchmark |

Valid: C-001, C-003, C-004, C-005, C-011 (5 sources). C-002 ([18]) was opened as an abstract only, which does not address what the paper cites it for; it is not an error and stays unverified.

Record lookup (`verify_citations.py`): 9 records match; C-008 has no DOI; C-011 is not in Crossref or arXiv (a Zenodo DOI) and was confirmed through the Zenodo API. C-003 (abstract) and C-011 (record) were reopened in this phase; the others were checked against their recorded quotations. The record for C-005 carries an erratum, already noted in the review. The "all 32 records match" statement on the paper's reference list was not rerun.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, sample 2 at 50 and 100 mN | 52 %, 63 % | 51.7 %, 62.7 % | 1 − 0.43/0.89; 1 − 0.28/0.75 (values reread on Fig. 9) | yes |
| C-04, expected residual | 0.26, 0.44 µm | 263, 444 nm | 657 × 0.40; 1168 × 0.38 | yes |
| C-04, deepest curve at 50 mN | about 730 nm | about 730 nm | Fig. 5b reread | yes |
| C-06, sample 3 at 50 and 100 mN | −40, −30 % | about −47, −29 % | 90/171 − 1; 330/462 − 1 | restated as about −45, −30 % |
| C-06, factor for sample 2 | 3.4 | 3.38 | 890/263 | yes |
| C-09, I-4, residual at 25 mN | 55, 152, 84, 175 nm | same | h_max × (1 − η_elastic) | yes |
| C-09, Rz | about 0.11–0.24 µm | same | Fig. 10c reread | yes |
| A-06 | 44–52 at.% Ni | 44.1 (S3), 51.9 (S2) | moles from Table 3 wt%, NiTi taken 50/50 | yes |
| D-06 | 1.34 µm | 1.34 µm | 10 × (1 − sin 60°) | yes |
| D-01 | 0.43 and 0.12 of h_max | 0.426, 0.116 | 0.71 × 0.60; 0.33 × 0.35 | yes |
| D-04, total recovery of sample 4 | 89, 84, 69, 60 % | 88.6, 84.4, 68.8, 59.7 % | η_el + (1 − η_el) η_th; lowest of the four at each load | yes |
| B-02 | 28 to 4 % (S1) | 28.4, 18.4, 13.7, 9.8, 3.8 % | Table 4 SD/mean | yes |
| B-01 | 117 % | 116.8 % | 427/197 − 1 | yes |

## 3. Quotations

All 43 claim texts were matched by `build_claims.py`. A-05 was not verbatim ("stand-off distance" for the paper's "standoff distance") and was corrected. B-10's quotation joined two passages with an ellipsis and included the B-07 statement; it was cut to the penetration sentence. C-06, D-05 (matched as words only), B-12 and F-02 (not found) differ only by line-end hyphens and page breaks; C-06 and D-05, the two with Major findings, were compared by hand and are verbatim.

## 4. Consistency

`claims.json` is built from the registry and the blocks. The synthesis appendix was updated by hand for the three claims touched in section 5. The group A summary counts were updated for A-03.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | Only the "transforming" matrix is called martensitic; retained B2 is the non-transforming, Ni-rich part | no | verdict lowered (Contradicted to Partially Supported, confidence High to Medium); severity stays Major | §3.2, p. 10 ("transforming") and §3.8, p. 27 (B2 retention from Ni enrichment): the data are not strictly inconsistent with the worded claim. They still rule out a common room-temperature state |
| A-06 | The column is labelled semi-quantitative | yes (block) | none | — |
| B-03 | p. 23 calls grain-size heterogeneity only "a plausible contributor" | no | answered with evidence (the abstract and conclusions drop the hedge) | — |
| B-04 | The material origin also follows from the sample-to-sample difference and the large absolute scatter in Table 4 | partly | severity lowered (Major to Minor) | Table 4, p. 15 (±14 nm in sample 4 at 25 mN; up to ±217 nm at 500 mN) and Fig. 10, pp. 22–23: the conclusion that the scatter is material stands; only the load-dependence argument fails |
| B-05 | p. 15 says elastic recovery falls in two of four samples | yes (block) | none: the abstract and conclusions ignore it | — |
| C-01 | pp. 19–20 say ~100 % means complete or below the detection limit | partly | answered with evidence (the abstract and conclusions drop the limit) | — |
| C-04 | Table 6 is the data; Fig. 9 is only an illustration | yes (block: exceeds the depth under load; validation on sample 4 only) | none | — |
| C-06 | p. 19 limits the validation to sample 4 | yes (block) | none: conclusion 4 drops the limit | — |
| C-09 | p. 19 states the detection limit | yes (C-01 block, same passage) | none: conclusion 4 reads the disappearance as recovery | — |
| D-01 | p. 20 makes the comparison at 500 mN | partly | answered with evidence | — |
| D-02 | p. 15 says sample 1 means at 25–50 mN cannot be compared, so 25 mN is no counterexample | no | answered with evidence; the 25 mN counterexample was removed; severity stays Major | — |
| D-04 | Both 500 mN exceptions are within the ± values, and sample 4 is lowest elsewhere | no | answered in the block; severity stays Major, since the rubric makes a headline claim that stands only in a narrower form Major | — |
| D-05 | Composition and porosity are the measured differences | yes (block: one deposit per condition) | none | — |
| D-06 | Dislocations are shown by TEM (Fig. 15a, p. 26) | no; the review had wrongly said they were not observed | answered with evidence and text corrected; verdict and severity unchanged (one lamella, no comparison; pore collapse not imaged) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-03 judged Contradicted without weighing the word "transforming" | Partially Supported, Medium confidence | group_A, synthesis, claims.json | A-03 | yes |
| 2 | B-04 rated Major although the conclusion stands on Table 4 | Minor; moved to minor points | group_B, synthesis, claims.json | B-04 | severity only |
| 3 | D-06 and synthesis said dislocations were not observed; the paper shows them in one lamella | text corrected | group_D, synthesis | D-06 | no |
| 4 | D-02 used a 25 mN mean the paper says cannot be compared | 100 and 250 mN used instead | group_D, synthesis, claims.json | D-02 | no |
| 5 | B-03, C-01, D-01, D-04 did not answer the obvious reply | reply and answer added | group_B, group_C, group_D | those four | no |
| 6 | C-02 "strongest reading" was narrower than its Supported verdict | reworded: overall fall from 50 to 500 mN in both Table 6 and Fig. 9 | group_C | C-02 | no |
| 7 | C-06 percentages for sample 3 | about −45, −30 % | group_C, synthesis | C-06 | no |
| 8 | A-05 and B-10 quotations | made verbatim and single-passage | registry, group_A, group_B | A-05, B-10 | no |

Final sweep: no source was marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (the dense-NiTi repeatability comparison mentioned in B-03); C-006 (whether Tables 2–3 repeat earlier values); C-007 (the Ni-content figure behind E-07's cited statement); C-008, C-009 (usual indentation calibration practice); C-010 (uncertainty benchmark). No Critical finding, Contradicted verdict or Major severity rests on any of them alone.
