# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the downloaded sources, not the reasoning behind the review)
Web access: yes

## 1. Sources

No source was found to be nonexistent, misattributed or unsupported for the statement attached to it, and none that had to be opened could not be. One source was not read:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Published version, Phys. Rev. Lett. 137, 196201 (2026) | metadata | could not open | none | Kept as unverified; used only to say that a published version exists |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-013, C-014 (13 sources). C-009 to C-011 rest on abstracts.

Records: `verify_citations.py` matched C-001 to C-012 by DOI (C-004 and C-005 titles compared by hand; record markup defeats the match). C-013 and C-014 are arXiv preprints whose records were looked up. Quotations from the ten sources held as text were matched mechanically; those of C-009 to C-011 were compared with the OpenAlex abstracts.

Added here: C-014 (ref. [10] of the paper), which B-09 cited by content without a citation id. Ref. [26], named in D-03 and never opened, was removed from that block.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05, BCS gap at 1.9 K | 0.29 meV | 0.289 meV | 1.764 × 0.08617 × 1.9 | yes |
| A-05, BCS gap at 3 K | 0.46 meV | 0.456 meV | 1.764 × 0.08617 × 3 | yes |
| A-05, 2Δ/kTc at 3 K | 14 | 13.9 | 3.6 / (0.08617 × 3) | yes |
| Summary, "about five times" | ~5 | 4.7 to 5.8 | 1.8/0.38; 2.2/0.38 | yes |
| B-03, text below figure guides | 0.4 to 0.7 meV | 0.4 meV for both | 2.2 − 1.8; 1.5 − 1.1 | no, corrected |
| B-03, ratios | 0.68 and 0.61 | 0.68 and 0.61 | 1.5/2.2; 1.1/1.8 | yes |
| C-05, midpoint of sub-gap maxima | +0.07 mV | +0.065 mV | (−0.27 + 0.40)/2; native image about 0.065 mV per pixel | value yes; the inference of asymmetry was not supported, corrected |
| Topic 1, 3.5 kT at 0.35 K | 0.11 meV | 0.106 meV | 3.5 × 0.08617 × 0.35 | yes |
| B-04, √13 period | 1.25 nm | 1.24 nm | √13 × 0.345 nm | yes |

Figure readings were checked on enlarged crops. Fig. 1e inset (±2.2 mV), Fig. 2f (±2.2 and ±1.5 mV), Fig. 3f (H ±1.75 mV; T about −1.87/+1.92; sub-gap maxima about −0.29, +0.40 and −0.43 mV) and Fig. 4c,d (peak absent at about 0.8 and 1.7 nm) agree within the stated uncertainty. Fig. 2e: T points about 0.8 and 1.8 nm and nearer H point about 0.5 nm from the boundary (review had 0.6, 1.7 and 0.8). Fig. 3e: T points 0.6 to 2 nm, depending on where the boundary is drawn (review had 0.4 and 1.4).

## 3. Quotations

All 37 claim texts were compared with `pdftotext` output: 31 matched exactly and 3 as words only (A-07, C-07, D-08). A-06, C-01 and D-10 were reported as not found; with page numbers and line-break hyphens removed, all six match. None was mislocated among those checked by hand. Source quotations: see section 1.

## 4. Consistency

`claims.json` was built from the registry and blocks with `build_claims.py`; no problems. Synthesis Appendix A was updated for B-03, B-04, B-07, C-05 and C-06.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | H-NbSe2 is a known superconductor and Fig. 1e shows a flat gap with sharp peaks at 350 mK | yes: the size is five times the literature value and nothing tests its origin | none | — |
| A-05 | "Approximately 1.8" may be a fitted value for this sample, inside the peak positions | yes: no fit is reported, and 1.8 is still far from 0.38 meV | none | — |
| B-02 | Type-1 and type-2 spectra differ, so the couplings differ | yes: different junctions, and the H-side gaps differ too | none | — |
| B-03 | The reduction is plain in the figure; values may come from a fit | no | verdict lowered to Partially Supported; severity lowered to Minor | Fig. 2f shows the reduction from 2.2 to 1.5 mV. Abstract and p. 7 state a reduced gap without numbers, so conclusions stand once the values are corrected |
| B-04 | The reduced gap is seen on two successive stars of David | no | verdict lowered to Partially Supported; severity lowered to Minor | Fig. 2e,f: second T point on the second star. Abstract and p. 7 claim a gap in T-NbSe2 and state no range |
| B-05 | A T-side gap different from the H-side one cannot be tunnelling into H states | no: the review offered that alternative | alternative withdrawn; the tip-gap alternative remains | — |
| B-06 | Fig. S3 shows the suppression | it cannot be: not obtained | none | — |
| B-07 | Fig. S3 and screening theory support it; p. 6 names screening with charge transfer and hybridization | no | verdict changed to Cannot Evaluate (blocked by B-06); severity lowered to Minor | p. 6, "Taken together" paragraph, gives three causes of the metallic state; Abstract and p. 7 conclusion do not rest on screening. C-013 attributes a lower U to screening in the stack |
| B-08 | The channel follows from Fig. S3 | it cannot be | type-1 tunnelling alternative replaced | — |
| B-09 | A reduced gap with no in-gap states is what a conventional effect gives | yes: a superconducting tip over a normal region would also give a reduced gap | none | — |
| C-04 | Equal peaks on both sides; a tip gap alone would not give equality | partly: the review suggested a tip artefact could | answered with evidence; verdict kept because the gap's superconducting origin is untested | — |
| C-05 | The two maxima are symmetric within reading error | no | asymmetry claim withdrawn; confidence lowered to Medium; verdict kept (one clear pair, small features) | — |
| C-06 | Fig. S4 shows the range; no conclusion depends on it | no | severity lowered to Minor | Abstract and p. 7 report the states without a range; p. 5 refers to Fig. S4 |
| C-07 | No adsorbate in Fig. 3e; states absent at type-1 (p. 6) | yes: boundary structure differs between the types | none | — |
| D-04 | Hubbard-band features survive, so the spin does; only its screening is lost | yes: occupation is not shown | none | — |
| D-05 | Metallicity, moments and pairing are each supported somewhere | yes: not at the same junction | none | — |
| D-08 | Fig. 4 shows moments and atomic continuity gives strong coupling | yes | none | — |
| D-09 | The wording is only "consistent with" | yes: consistency depends on the unstated tip condition | none | — |
| D-10 | The conclusion summarises the scenario of p. 6 | yes: it drops the hedge | none | — |
| E-02 | Both junctions are built and give different spectra | yes: one junction of each, without controls | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "0.4 to 0.7" offset; unchanged H spectrum used against "at the interface" | 0.4; location criticism dropped | group_B, synthesis | B-03 | yes, to Partially Supported, Minor |
| 2 | Range rated Unsupported, Major | Narrower form is shown | group_B, synthesis | B-04 | yes, to Partially Supported, Minor |
| 3 | B-07 judged without Fig. S3; screening attribution in C-013 and p. 6 left out | Both added | group_B, synthesis | B-07 | yes, to Cannot Evaluate, Minor |
| 4 | Sub-gap positions called asymmetric | Difference is about one image pixel | group_C, group_D, synthesis | C-05, D-09 | no; confidence Medium |
| 5 | Range severity | Lowered | group_C, synthesis | C-06 | severity Minor |
| 6 | Bare graphene proposed as a reference, although C-011 reports a proximity gap in graphene near such islands | Graphene far from any island | group_B, 05_methods, synthesis | B-05 | no |
| 7 | Tip artefact said to explain equal gaps; blunt-tip and edge-tunnelling alternatives contradicted by differing T and H gaps | Restated | group_B, group_C, synthesis | B-05, B-08, C-03, C-04 | no |
| 8 | Ref. [10] without citation id; ref. [26] cited unopened | C-014 added; [26] removed | group_B, group_D, citations | B-09, D-03 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012, the published version. Only the statement that it exists, confirmed from its Crossref record, rests on it; no verdict does. The review's limits also stand: the Supplemental Material was not obtained, and C-009 to C-011 were read as abstracts.
