# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found to be in error. Sources that could not be opened:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Fetter et al. 1990 | metadata | could not open | — | kept as unverified; D-03 stays Cannot Evaluate |
| C-004 | Dennett et al. 2019 | metadata | could not open | — | kept as unverified; F-04 stays Cannot Evaluate |
| C-005 | ASTM F84-02 listing | metadata | could not open | — | kept as unverified; no verdict rests on it |
| C-006 | 10 CFR 61.55 | none | could not open | — | kept as unverified; D-01 flagged Low |
| C-007 to C-014 | erratum to [32]; [33], [34], [36], [46], [18], [44], [45] | metadata or none | could not open | — | entries added in this phase; no Critical or Major finding or Contradicted verdict rests on them |

Valid: C-001, C-002 (2 sources). Both were checked in the full-text copies for the statements attached to them. `verify_citations.py` before the additions: 4 records match, 2 have no identifier. After the additions: 10 match, 4 have no identifier (C-007 and C-010 titles compared by hand; they agree with the record, C-010 being shortened).

The paper's data repository was not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, I-1 column ranges; resistivity about 14x SAW | 0.46, 0.07, 0.14, 0.99; 14 | same; 14.1 | from Table 2; 0.99/0.07 | yes |
| E-05 without SAW column | 0.23, 0.50, 0.54, 0.64 | 0.234, 0.504, 0.542, 0.640 | cumulative minus SAW column | yes |
| E-01, E-03 alternative scalings | spot 19 first, 11 second | same (0.74/0.88; 0.313/0.327; 1.30/1.83) | diffusivity in 1e-6; relative to best; divided by column maximum | yes |
| E-03 random weights | 19 55%, 20 16%, 11 14%, 29 11% | 54.8, 16.0, 14.1, 10.5% | weights uniform on the simplex, 200,000 draws; uniform independent weights give 19 76%, 11 12% | yes, wording of the draw corrected |
| B-01 step and scatter (Fig. S1, re-read at 350 dpi) | 0.42%; 0.23 MHz, n = 12 | 0.41%; 0.23 MHz | (581.5 − 579.1)/581.5; SD of the 12 pre-beam points | yes |
| B-01 beam power | 44 mW | 44.1 mW | 9.4e15 × 4.44e-6 × 6.6e6 × 1.602e-19 | yes |
| B-02 ratios in [C-001] | not stated before | 0.56/0.67, 0.24/0.26, 0.43/0.39 | SAW drop ratios against void density ratios | added |
| D-03 WDR = 1 near 3 at.% Ta; 60 of 76 removed | 3; 60 | 3.07; 60 | (1 − 0.14)/0.28; 16 green cells in Fig. 3d | yes |
| D-04 ratio | order 10³ | 700 to 3200 | 2400/3.4, 2400/0.74 | yes |
| F-01 | 110x, 36x | 110, 36 | 2200 h/20 h; 30 × 24/20 | yes |
| B-10 intensity | 7e5 W m⁻² | 7.2e5 | 4.6e-3/(π × (45e-6)²) | yes |
| C-02 diffusivity estimate | 1.0e-5 m² s⁻¹ | 1.02e-5 | 2.44e-8 × 295 / 2.05e-7 / 3.45e6 | yes |

Fig. 3b and 3d values used by B-02, B-05 and D-03 were re-read and agree.

## 3. Quotations

All 36 claim texts were matched against a plain `pdftotext` extraction: 33 exact, 1 as words only (D-04, superscript lost), 2 not found (B-10, D-06, unit and degree symbols). B-10 and D-06 were compared by hand with the layout text and are verbatim. D-04 had "103" for the printed 10³. Page locations were checked page by page; several were wrong (section 6). Quotations inside blocks were checked only for Major findings.

## 4. Consistency

`claims.json` as delivered to this phase matched the blocks. It was rebuilt with `build_claims.py --write` after the repairs.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | the step is ten times the scatter | yes | none | — |
| B-02 | [24] reports a strong correlation and matching ratios | no | answered with evidence | — |
| B-05 | coarse trend is clear | yes | none | — |
| B-08 | film caveats are stated in Sec. 4.1 | no | answered with evidence | — |
| B-09 | [23] supports a radiation origin | yes | none | — |
| C-04 | paper says bulk validation must follow | partly | answered with evidence | — |
| D-03 | limit source and basis are named on p16 | no, block said no spectrum given | block corrected; verdict and severity kept | p16 |
| D-06 | equilibrium stability is real support; dissolution is film-specific per [24] | no | verdict lowered to Partially Supported; severity kept | p17 (Sec. 3.5), p21, Fig. S2: the narrower statement of predicted equilibrium stability holds |
| E-01 | Table 2 caption declares equal weights | no | answered with evidence | — |
| E-02 | precipitation is worded as expected; [24] saw Cr2Ta near spot 11's composition | partly | severity lowered Major to Minor | p13 and p20 word it as favoured and expected; with [24] (Sec. 1, p7) the choice of spot 11 stands with a caveat on missing phase data and window width |
| E-03, E-04 | spot 11 has the lowest sum under the stated equal weights | yes | none | — |
| E-05 | the SAW drop is what made radiation screening fast | partly | verdict lowered to Partially Supported; severity kept | p7 (Sec. 1), Fig. 3b: each position gets a radiation-response value in the campaign, though the selection does not turn on it |
| F-01 | weeks to months per alloy (p4) and a relative-ranking proviso (p19) | no | answered with evidence; kept, since the baseline is asserted and the deliverable differs | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | printed page numbers or wrong pages used as PDF pages | pages corrected | 00, 01, 02, 03, 05 | A-02, B-04, C-01, C-02, D-04, F-01, F-02, F-05, F-06 | no |
| 2 | D-03 said no spectrum is given | paper's limit basis added | group_D, 06 | D-03 | no |
| 3 | synthesis called the weighting unstated and omitted the Table 2 caption | equal-weights statement added | group_E, 06 | E-01 | no |
| 4 | [24]'s dissolution result given without its film-only scope | scope added | group_D, ref_24, 06 | D-06 | yes (defence pass) |
| 5 | random-weight draw misdescribed | wording corrected | group_E | E-03 | no |
| 6 | D-04 claim text had 103 for 10³ | corrected | 02 | D-04 | no |
| 7 | eight cited sources missing from the citations table | C-007 to C-014 added | citations.json, 06 | — | no |
| 8 | the paper's second attribution of 1,000,000x ([22], [24]) not noted | added | group_F, ref_24, citations.json | F-04 | no |
| 9 | severity and verdict changes of section 5 | applied | 03, 06, claims.json | D-06, E-02, E-05 | D-06 and E-05 yes; E-02 severity |
| 10 | synthesis said all background references were checked as records, though some have no identifier | reworded | 06 | — | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [40] (D-02, D-03 and the WDR filter); [22] (F-04); ASTM F84 (methods note); 10 CFR 61 (D-01 flag); the erratum to [32] (noted only); [33], [34], [36], [46], [18], [44], [45] (mentioned, with no verdict resting on them).
