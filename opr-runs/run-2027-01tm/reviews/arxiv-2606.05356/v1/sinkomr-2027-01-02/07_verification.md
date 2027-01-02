# Verification log

Done in a fresh context: yes
Web access: yes, limited. api.datacite.org and purl.stanford.edu are blocked by network policy (not retried); mdr.nims.go.jp could not be resolved from this session.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | [1], preprint arXiv:2408.15233v2 | full text | error in one statement: "about 2 T" for tetralayer critical fields is not in the source (about 0.6-1 T) | unsupported | statement corrected in A-06, ref_1 and synthesis; verdict kept, confidence lowered |
| C-008 | [49], arXiv:2504.05129 | abstract | error: the review called the paper's title and year a difference; the title is that of v4 | other | corrected |
| C-010 | [55] data repository | none | could not open | — | marked unverified |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-009 (7 sources); the other statements attached to C-001 are also supported.

Records: `verify_citations.py` on the first eight entries gave 8 matches once the reference text of C-001 named the preprint year (the first run reported a year mismatch against the journal year). C-009 was read from the arXiv API record. C-010 has a DataCite DOI, for which the script reports no record (it asks Crossref); doi.org redirects it to purl.stanford.edu.

Open copy of [1]: `open_copies.py find` (OpenAlex) lists an accepted manuscript at the NIMS Materials Data Repository, which Phase 4 had not found. The host could not be reached, so the preprint remains the version read.

## 2. Numbers

Densities in 10^12 cm^-2. Figure values were checked on renders at 300 dpi or more and on the embedded rasters.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-1: Fig. S3 intercepts | 0.70, 0.66, 0.60, 0.57, 0.50 | same | dashed lines read at B = 0 | yes |
| C-04, I-1: Fig. 4c shading upper edges | 0.68, 0.68, 0.65, 0.62, 0.55 | same | pixel positions against the n axis | yes |
| C-04, I-1: zero-resistance edge (new row) | — | 0.69, 0.66, 0.62, 0.59; none at 0.95 | colour-scale position of the Fig. 2a raster at each D | added |
| I-1: "conflict at D = 0.95-1.00" | 0.95-1.00 | 0.95-1.02 against the shading; 0.98-1.00 against zero resistance | 0.68-0.66, 0.65-0.60, 0.62-0.57, 0.55-0.50; 0.62-0.60, 0.59-0.57 | no: corrected |
| A-06, A-07 | xi = 29 nm for 0.4 T | 28.7 nm | sqrt(2.07e-15/(2 pi 0.4)) | yes |
| A-05 | 0.069 µm², 263 nm | same | (h/2e)/0.030 T; square root | yes |
| B-01 | about 33 T at n = 0.80 | 33.1 T | 0.80e12/2.42e10 | yes |
| B-02 | m* shift 1-3% | 0.5-3% for 0.39 m_e; 1-9% for 0.7 m_e (1-3 T) | refit of simulated amplitudes with an 80-100 mK floor | in part: corrected |
| D-06 | 0.3 | 0.30 | 1.19 - 0.89 (Table S1) | yes |
| D-09 | mobility 1.26 and 0.12-0.14 /T | same | pi/2.5, pi/26, pi/23 | yes |
| B-04 | temperature data at one or two densities | five densities (Fig. S18) plus Fig. S17 | read from S18 | no: corrected |

## 3. Quotations

`build_claims.py --paper paper_raw.txt`: 34 of 37 claim texts matched exactly. B-01, D-02 and E-05 were checked by hand: each is verbatim and is interrupted in the extraction by a line break, page break or column change. Source quotations were compared with the downloaded texts; in A-07 and ref_31 "bandstructure" (v1 spelling) was changed to "band structure" (v3). The location of C-04 listed the abstract, which does not contain the sentence; it is now "Sec. I; Sec. VI".

## 4. Consistency

No differences between blocks, synthesis table and `claims.json` after the corrections; `claims.json` is built from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (was Major) | The sentence is about the transition in the linecut spectra, and it lies at or above the dome at every D | no | verdict raised to Supported, severity removed | Sec. IV, paragraph beginning "To map the phase boundary", and Fig. 4c: high tones end at 0.73, 0.69, 0.69, 0.62, 0.56 against shading edges 0.68, 0.68, 0.65, 0.62, 0.55. The zero-field question does not belong to this sentence and is kept in C-04 |
| C-03 (was Major) | The claim is limited to B > Bc; Fig. 4c covers each D, and temperature series cover the densities of the dome | partly; S18 was missed | verdict raised to Supported, severity removed | Fig. 4c; Figs. S17 and S18 (n = 0.45-0.65, D = 1 V/nm). A series at a second D would be an optional control |
| C-04 | The paper says "likely" and that it cannot exclude a field-induced state below 0.5 T; the zero-field intercept is at or near the edge of zero resistance | partly | kept Partially Supported, Major; argument narrowed to what the zero-resistance edges support | Not lowered: Sec. I and the topology paragraph of Sec. VI drop the hedge |
| E-01 | The multitone state is new whether or not it is the parent | yes | none (blocked by C-04) | — |
| E-03 | Most of the dome lies below the extrapolated boundary | yes | none (blocked by C-04) | — |
| D-04 | The Landau-level calculation includes all breakdown effects, and the sentence says only "suggests" | yes, Topic 3 | none | Not answered by the paper: its calculation is of the density of states (Sec. S15 C) |
| D-05 | The abstract already says "difficult to rule out entirely" | yes | none | Sec. VI says the states "all fail to explain the multitone pattern", without the hedge |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-02 judged on the zero-field extrapolation, which the sentence does not concern | rejudged | group_C, synthesis, methods | C-02 | yes: Partially Supported, Major → Supported |
| 2 | "Temperature dependence at one or two densities" (Fig. S18 has five) | corrected; C-03 rejudged | group_B, group_C, synthesis | B-04, C-03 | C-03 yes: Partially Supported, Major → Supported; B-04 no |
| 3 | Dome edge taken from the Fig. 4c shading alone; range of D misstated | zero-resistance edges added, argument and figure caption narrowed | group_C, synthesis, methods | C-04, E-01, E-03 | no |
| 4 | "About 2 T" attributed to [1] | about 1 T | group_A, ref_1, synthesis | A-06 | no; confidence High → Medium |
| 5 | Effective-mass sensitivity understated at 1 T | reworded | group_B, methods | B-02 | no |
| 6 | [49] reported as a record difference; journal-versus-preprint years of [65], [71] reported as differences | removed or restated | triage, synthesis | — | no |
| 7 | D-09 read the damping difference as disorder only | breakdown factor noted | group_D | D-09 | no |
| 8 | Fig. 2e stated to be the Fig. S7 map | "closely resembles" | group_A | A-02 | no |
| 9 | Figure licence "not checked" | CC BY 4.0 (arXiv abstract page) | synthesis | — | no |
| 10 | [48] unopened though cited with D-10 | abstract read | group_D, synthesis | D-10 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its erroneous form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010, the data repository (the review states only that it could not be opened, and that no data were re-analysed). Read only as preprints or abstract: [1] (A-06, E-05, part of C-04), [23], [24], [48]. The calculation in C-003 was not reproduced.
