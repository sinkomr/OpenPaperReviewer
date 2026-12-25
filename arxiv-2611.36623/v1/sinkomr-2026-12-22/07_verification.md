# Verification log

Done in a fresh context: yes
Web access: yes (Zenodo, NOMAD, Epoch AI and several other hosts refused or unreachable)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | NIMBUS v2.0.0, Zenodo | none | could not open | — | kept unverified; dependent claims stay Cannot Evaluate |
| C-012 | NIMBUS data, NOMAD | none | could not open | — | kept unverified |
| C-013 | Epoch AI data insight | none | could not open | — | kept unverified; no verdict rests on it |
| C-014 | Crowther et al. 1970 | none (record only) | could not open | — | kept unverified; E-04 estimate is marked as such |

Valid: C-001 to C-010 and C-015 to C-017 (13 sources). Quotations were matched again this run against the source text for C-001 to C-005, C-007 to C-010 and C-015 to C-017; C-006 was checked by hand against its Crossref abstract. Record lookups: C-009's reference lacked an author name (added; not counted as an error of substance); the other identifiers the registry holds agree.

The paper's references [12], [23], [24] and [36]-[39] are mentioned only as what the paper cites them for; phase-file sentences that stated their content in the review's own voice were reworded.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-07, Topic 4: panel aspect | 1.15 | 1.147 | frame 974 x 849 px in the 4500 px raster | yes |
| D-07: panel c extent | about 635 x 550 nm | 628 x 548 nm | 100 nm bar = 155 px; 974/1.55, 849/1.55 | yes, within stated ±15 nm |
| D-07: mapped-region box | 1.14 (a), 1.13 (e) | 1.13, 1.13 | 140x124 and 122x108 (display-scale reading) | yes |
| D-07: Fig. 3d vectors, angle | 102, 107, 132 px; 78° | 103, 107, 133 px; 78° | spot centroids, opposite pairs averaged | yes |
| D-07: Fig. 3h vectors, angle | 107, 105, 111 px; 63° | 106, 108, 111 px; 65° | same | yes within ±2°; text now says 63-65° |
| D-07: after x/1.145 | 71° (d), 70° (h) | 71° (d), 72° (h) | components divided by 1.145; Si <110> 70.5° | yes; h now 70-72° |
| D-07: independent check | — | spot width/height 1.14 (d), 1.18 (h) | second moments of compact spots | supports stretch |
| D-07: crop rather than stretch? | stretch | full-frame fit preferred | noise correlation of Fig. 3a with square Fig. 5a: 0.46 full frame, 0.43 if cropped by 1.147 (weak) | yes |
| F-01 | 4 written directly; 3 assembled, 1 converted | same | Data availability, p.12 | yes |
| E-01, E-03 | 29 projections, 27 used | 29, 27 | 140/5+1; 130/5+1 | yes |
| E-04 (random) | about 48 nm | 48 nm | π x 550 / 36 | yes (formula unverified) |
| F-04 | location listed as unavailable | confirmed | Fig. 5e raster: instrument_location | yes |
| F-05 | no imaging-mode field: contradicted | not borne out as a contradiction | schema searched: operation_mode (free text, illumination), roiID/img imaging_mode (signal class), no dedicated column-mode field | no; verdict changed |

## 3. Quotations

All 42 claim texts were found exactly in the paper's text by `build_claims.py --paper`. The quotations behind the Major findings (abstract, §3.1, §3.2, Data availability) were also read in place.

## 4. Consistency

No claim differed between scrutiny block, synthesis table and `claims.json` before the changes below; after them `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (I-4) | The paper describes design rules, says they complement vendor interlocks, mentions a test suite and a simulator, and says rules were added after testing | yes: none of these reports a test of the guardrails | none (Major kept) | — |
| D-01 (I-3) | §3 says the same high-level code ran with instrument-specific settings through the NIMBUS API; notebook outputs are deposited | partly: the deposits were not opened and no script is printed; recording differences belong to F-01 | recording difference removed from this finding; Major kept | — |
| E-01 (I-2) | §3.2 openly says the series used v1, which ran the same loop | yes: the abstract's "same code" ignores the caveat, so it is not reduced to Minor | none | — |
| F-01 (I-1) | §3.1 and Data availability disclose how the ThemIS archives were made; they use the NIMBUS record format | yes: the abstract's "each acquisition is written directly" goes on to ignore the disclosure | none | — |
| G-01 (I-1) | The ThemIS records state their provenance, so they are interpretable; agentic use is declared untested (§5) | partly: "every measurement" still rests on operator-supplied values added afterwards, demonstrated at acquisition only on the JEM-F200 | none (Major kept) | — |

Each severity was re-rated on the rubric's tests; all five remain Major (a headline claim survives only in narrower form, or lacks evidence). No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-05 judged Contradicted, though the schema has no field defined for the column's imaging/diffraction mode; operation_mode is described as illumination-related. The imaging_mode field under roiID/img had not been mentioned | verdict Partially Supported; wording narrowed | group_F, ref_32, 05_methods, 06_synthesis, claims.json | F-05 | yes: Contradicted → Partially Supported (Minor unchanged) |
| 2 | D-01 counted the recording difference that F-01 already counts | removed from D-01 and I-3 | group_D, 06_synthesis, claims.json | D-01 | no |
| 3 | Fig. 3h angle quoted more precisely than it can be read | 63-65°, corrected 70-72° | group_D, 05_methods, 06_synthesis | D-07 | no |
| 4 | Content of uncited-in-table paper references stated in the review's voice | attributed to the paper | group_C, group_E, group_F | C-01, E-01, F-01 | no |
| 5 | C-009 reference had no author | added | citations.json | — | no |

Final sweep: no source is marked as an error; a search of the phase files found no remaining statement that F-05 is Contradicted.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (code: B-02, B-03 and other code-behaviour claims, all Cannot Evaluate); C-012 (data: D-01, D-02 archives not inspected); C-013 (A-03, secondary to C-002); C-014 (rough resolution estimate in E-04). No Critical severity or Contradicted verdict rests on an unverified source.
