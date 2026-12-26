# Verification log

Done in a fresh context: yes
Web access: yes (OpenAlex and Crossref records and abstracts, arXiv; publisher and several repository hosts refused or blocked, not probed again)

## 1. Sources

Record lookup (`verify_citations.py`): 13 of 13 match. No entry has the result error. Abstracts of C-001, C-003, C-004 and C-011 were reopened and contain the recorded quotations; the C-007 quotation was found in the stored full text.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Jansen et al. | abstract (preprint) | could not open | none | stays unverified; A-12 Cannot Evaluate |
| C-006 | Putz et al. 2018 | abstract | could not open | none | stays unverified; C-05 Cannot Evaluate |
| C-008 | Cordill et al. 2010 | metadata | could not open | none | stays unverified; no verdict rests on it |
| C-009 | Agrawal and Raj | metadata | could not open | none | stays unverified; no verdict rests on it |
| C-012 | Zhang et al. | abstract | could not open | none | stays unverified; C-08 order of magnitude only |
| C-013 | Villani | metadata | could not open | none | stays unverified; editorial year note only |

Valid: C-001, C-002, C-003, C-004, C-007, C-010, C-011 (7 sources).

One omission, not a citation error: the C-004 abstract, used against E-03, also speaks of considerable plasticity of ALD Al2O3. The review now says so.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06, I-1 | τ from Eq. 3, h = 140 nm: 42.0, 51.2, 48.2, 55.1, 55.9, 42.5 MPa | same | (3π/4)(0.14/λ)σmax | yes |
| C-06 | gain at Table S1 Al thickness +33/+38 % (5, 10 nm) | +33.0, +37.7 % | h = 142, 145 nm; reference 42.0 | yes |
| C-06 | not stated before | +37.6, +47.2 % | h = 147, 155 nm (Al + interlayer) | added |
| C-06 | "61 MPa needs h = 153 nm, the 25 nm sample's thickness" | 152.8 nm | 61×3.08/((3π/4)×522) | arithmetic yes; remark removed, as 10 nm Al + interlayer is 155 nm |
| C-06 | τ spreads 42±14, 57±21 | 14, 21 | τ × Δλ/λ and Δσ/σ in quadrature | yes; the ± follow from the λ spread |
| C-02, I-2 | 2.7 (2.9 with Fig. S2 boxes; extremes 2.0–3.9) | 2.74, 2.89, 2.02–3.88 | 36.7/13.4; 36.7/12.7; (36.7∓3.3)/(13.4±3.1) | yes |
| C-01 | Eq. 2 with legend α: about 12, 20, 32, 32 J/m² | 11.9, 20.0, 32.2, 32.3 | Γ = αhE′(π/2)⁴/4; h = 140, 138, 150, 165 nm; E′ = 79.5, 79.5, 83.0, 88.6 GPa | yes |
| C-01, I-2 | SI-text α: about 11, 15, 17, 20; ratio about 1.6 | 11.0, 15.0, 17.0, 20.0; 1.55 | same, α = 6.5e-4, 9.0e-4 | yes |
| D-02 | p cannot be below 0.1 | 0.1 | C(6,3)/2 = 10; statistic symmetric in the two groups | yes |
| A-10, A-11 | island O/Al near 0.15; Al:O near 6:1 | 0.13 (8/62) at 3 nm, up to 0.34 (11/32) near 1 nm | Fig. 4F reading | yes at the core; range now given |
| A-10 | RBS/ERDA O/Al 2.65 | 2.65 | 48.2/18.2 | yes |
| A-09 | more than fivefold O | about 5 against below 1 at.% | Fig. 4E reading | yes |
| D-05, D-06 | ellipse extents (b/h; δ/h): Al/PI 2.4–3.9, 0.47–0.9; 10 nm 2.7–4.5, 0.5–1.15; 5 nm 2.9–4.3, 0.3–0.7; 0.14 nm 4–6.2, 0.5–0.95 | 2.3–3.9, 0.46–0.90; 2.7–4.35, 0.48–1.19; 2.9–4.25, 0.27–0.83; 4.1–5.9, 0.45–0.93 | log-axis pixel reading, 300 dpi | yes, within reading error |
| B-03 (Fig. 8B) | red (25 nm) 27 near 8 %; teal (1 nm) about 24 | same | legend and curves | yes |
| A-02 | 0.07–0.08 nm/s | 0.072, 0.079 | 140/1948, 153/1948 | yes |

## 3. Quotations

All 46 claim texts were matched with the paper text: 43 exactly; D-06, E-01 and B-05 only loosely or not at all, because of page breaks, a line-end hyphen and a dash. All three were checked by hand and are verbatim. A paraphrase that stood in quotation marks in the synthesis (on C-04) was unquoted.

## 4. Consistency

No differences found between blocks, synthesis table and `claims.json` after the changes below; `claims.json` was rebuilt from the registry and blocks. Group A and C verdict counts were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | A continuous ≥5 nm oxide keeps sputtered Al off the polymer; widths equal nominal thickness, unlike at 0.14 and 1 nm | no | verdict raised to Supported; severity Major → none | Results p. 7 and Table 1; Fig. 2; Discussion p. 25; Conclusion item 1 defines native intermixing as Al–polyimide reaction. Infiltration (p. 26) is a separate process |
| A-05 | Fig. 1 B shows a narrower O peak, an Al plateau and a narrower oxidized band | partly | Unsupported → Partially Supported; Major kept | Fig. 1 A iii, B iii; Discussion pp. 22–23 |
| A-08 | No 15 eV peak where the Al map shows Al; O concentrated there | partly | Unsupported → Partially Supported; Major kept | Fig. 3 B, D |
| A-10 | EELS argues against metallic Al; APT loses O everywhere, so low O does not refute an oxide | partly | answered with evidence | Fig. 3; Fig. 4E |
| A-11 | Co-enrichment and C depletion are as stated | partly | Unsupported → Partially Supported; Major kept | Fig. 4F |
| C-01 | Legend α roughly reproduce the values | yes | none | — |
| C-02 | Table values give 2.7; the paper calls it a lower bound | yes | none | — |
| C-03 | Plastic work is not in the elastic model | yes | none | — |
| C-06 | Table 2 itself gives +36 and +45 %; with Al + interlayer as h, Eq. 3 gives +38 and +47 % | no | answered with evidence; confidence High → Medium | Table 2; Eq. 3. Stays Major: spreads and mixed feature types remain |
| C-07 | λ_def is named openly and dark-blue cracks meet the depth criterion | yes | none | — |
| C-09 | Every ALD thickness beats the reference in onset, R/R0 and, where measured, Γ | partly | answered; confidence High → Medium | Table 2; Fig. 8. Stays Major: reference non-ideal, 1 and 25 nm brittle |
| D-02 | A buckle-level shuffle was run | yes | answered further | Methods p. 42 describes condition-level reassignment |
| D-03 | δ/h differences are visible in Fig. 10 | yes | none | — |
| D-05, D-06 | 5 nm has the lowest δ/h; most other systems are larger | yes | none | — |
| D-07 | Descriptor separates cracking classes | yes | none | — |
| E-01, E-02 | Discussion marks these as hypotheses | yes | none; the Conclusion drops the hedge | — |
| E-03 | Ref. 85 reports considerable plasticity of ALD Al2O3 | no | answered with evidence | verdict kept: other geometry, no measurement on these films |
| E-05 | Ref. 40 also finds the 5–10 nm optimum | yes | confidence High → Medium | — |
| E-06 | ∼3 nm comes from ref. 61 (about 20 cycles), Discussion p. 23 | no | answered; confidence High → Medium | verdict kept: no sample at 2–4 nm and one cycle performs well |
| E-07, E-08 | Thickness guideline and distinct mechanics hold | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Objection to A-04 did not meet the barrier argument | A-04 Supported, Medium; removed from I-6 | group_A, synthesis | A-04 | yes |
| 2 | A-05, A-11 judged Unsupported although a narrower statement stands | Partially Supported | group_A, synthesis | A-05, A-11 | yes |
| 3 | A-08 and island findings ignored the EELS evidence against metallic Al | Partially Supported; EELS weighed in A-10, A-11, I-5 | group_A, synthesis | A-08, A-10, A-11 | A-08 yes |
| 4 | C-04 Contradicted on a last step within errors that the paper itself discusses | Partially Supported | group_C, synthesis | C-04 | yes |
| 5 | C-06 arithmetic omitted the reading of h that exceeds 35 % | three readings given; "do not follow from the paper's own inputs" replaced | group_C, synthesis | C-06 | no |
| 6 | C-09 did not credit Γ and electrical gains at 1 and 25 nm | added | group_C, synthesis | C-09 | no |
| 7 | C-004 quoted only in one direction | plasticity statement added | group_E, synthesis, ref_85, citations | E-03 | no |
| 8 | E-06 did not say where ∼3 nm comes from | ref. 61 basis added | group_E, citations | E-06 | no |
| 9 | Confidence High on judgements open to dispute | Medium | group_C, group_E, synthesis | C-06, C-09, E-05, E-06 | no |
| 10 | Summary overstated the Fig. 11 comparison; paraphrase in quotation marks | reworded | synthesis | D-05, C-04 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (A-12), C-006 (C-05), C-008 (assumptions of the buckle model, checklist), C-009 (shear-lag benchmark, checklist), C-012 (the 40 MPa polyimide estimate in C-08), C-013 (book year). No Contradicted verdict or Critical severity rests on any of them. The polyimide plasmon point in A-08 is recollection, marked as such.
