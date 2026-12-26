# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources).

- Records: the first run of `verify_citations.py` gave 9 matches and 1 mismatch (C-005: the reference carried the book's year, 2016, against the arXiv record's 2015). The reference now names the arXiv version; the note says the book was not opened. The second run gave 10 matches.
- Quotations: those of C-001, C-002, C-003, C-005, C-007, C-008, C-009 and C-010 were matched mechanically in the text of the version read. Those of C-004 and C-006 were matched in the abstracts served by OpenAlex.
- C-003: the published text had been read through a web-fetch agent. It was opened here as the Europe PMC full text of PMC12864779, where the quoted sentence and g = 23.5 meV at a 3.3 µm gap appear. The recorded URL now points there. The preprint arXiv:2408.13677v1 has a slightly different title and gives its threshold in other units, so the record rests on the published text.
- C-004 and C-006 were read as abstracts. No Critical or Major finding or Contradicted verdict rests on either alone.
- Reference [24] of the paper was not opened, and no verdict rests on it. arXiv:2312.09089 (C-002) is now described as a related preprint, not as the same work.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, B-02 | first harmonic 255, 147, 85 nm at Δ = 0, Λ/3, Λ/2 | 255, 147, 85 | sqrt(170² + 85² + 2·170·85·cos(2πΔ/Λ)) | yes |
| B-03 | 33% remains | 33% | (170 − 85)/(170 + 85) | yes |
| 05 Topic 3 | 0.18 for 120/170 nm | 0.17 | 50/290 = 0.172 | no, corrected |
| B-06 | phase of coupling within ±30° | 30° | arcsin(85/170) | yes |
| I-1, B-02 | simulated break about 23 meV (Fig. 2G), 9 meV (Fig. 2J) | about 25 and 7 to 9 meV | re-read from enlarged crops of the 600 dpi page | yes, within ±3 meV |
| I-2, B-04 | zone boundary 0.32 | 0.320 | λ = 1239.84/1.935 = 640.7 nm; λ/(2·1 µm) | yes |
| I-2, B-04 | scaled position 0.35 | 0.36 | 0.32 · 0.18/0.16 | no, corrected |
| I-5, D-04 | upper branches differ by 17 to 38 meV | 14, 23, 40 meV at 0.2, 0.25, 0.3 | intensity-weighted branch positions in Fig. 4A,B | yes, within ±10 meV |
| I-7, C-08 | m45/m0 = 1.10, m90/m0 = 1.18; E_r ≈ 60 meV | 1.101, 1.184; 59.5 meV | plane-wave model rerun; ħ²G²/(2·6.32e-6 m0) | yes |
| C-08 | mass ratio 1.79 | 1.79 | 11.30/6.32 | yes |
| A-04 | free spectral range 0.141 eV | 0.141 | 1.2398/(2·4.4) | yes |
| D-05 | moiré period 3.9 µm at 30° | 3.86 | 2/(2 sin 15°) | yes |
| D-06 | widths 12.7 and 6.9 µm | about 13 and 7 | half-maximum crossings read from Fig. 4D,E | yes |
| minor point | green overlay about 40° | 40° | orientation histogram of green pixels in Fig. 4E | yes |
| C-05 | offsets 50 to 60 meV | 55, 60, 55 | 1.925/1.87, 1.95/1.89, 1.94/1.885 eV | yes |

The I-7 model is the review's own simplification. It assumes the mass is taken along x at all three angles, which the paper states only for 0°, and the synthesis presents it as a question.

## 3. Quotations

All 34 claim texts were compared with the PDF text page by page, ignoring spaces, punctuation and hyphenation: all are verbatim. The seven that `build_claims.py` could not match exactly differ only by line breaks and symbols. Quoted phrases in the synthesis, methods and scrutiny files were searched the same way. One was not verbatim ("odd Fourier components cancel") and was corrected. One claim was mislocated: C-06 is on p.7, not p.8.

## 4. Consistency

No claim differed in tier, verdict, severity or confidence between its scrutiny block, the synthesis table and `claims.json` (34 rows), before the change to D-07 or after it.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | p.4 states nanometer-scale precision; several settings are shown; sweeps may be in the supplement | partly | answered with evidence: I-4 now quotes the p.4 statement; no measured figure is given | — |
| B-01 | "closure" means no gap is resolved in the measured spectra | yes: the paper's own simulation (Fig. 2J) keeps a break | none | — |
| B-02 | Fig. 2F shows only a faint dip, below the linewidth | yes | none | — |
| B-03 | the fabricated surfaces could have equal harmonic amplitudes despite nominal depths | yes: the simulation uses AFM surface shapes (p.6-7) and keeps the break | none; confidence stays High | — |
| B-04 | the break at 0.4 is visible and may be a crossing of another mode family | yes: that is the listed alternative; the position does not fit the halved period | none | — |
| B-06 | "inversion" is meant loosely, by analogy with SSH | yes: the sentence states a gap inversion, and the coupling never passes zero | none | — |
| C-01 | "localized" means concentrated within each moiré cell, as near flat bands | no | answered with evidence in the C-01 block: the potential is periodic and the abstract contrasts it with "delocalized" | — |
| C-08, C-09 | fits, directions and lengths are in Fig. S7 and Text 2.3 | yes: Cannot Evaluate; the ordering is put as a question | none; Major, since the in-situ mass tuning needs evidence the main text lacks | — |
| D-02, D-03 | Fig. S8C shows strong coupling; the material couples strongly in open cavities ([33], [34]) | yes: plausibility is not in question, the moiré device is | none | — |
| D-04 | a red shift of the upper branch is expected for polaritons; the paper speaks of analogous features | yes, listed as an alternative | none; Major, since this is the only comparison for bands in the loaded device | — |
| D-05 | streaks fall between the marked stripes | yes: no periodicity at the moiré period is shown | none | — |
| D-07 | the text claims only consistency, and a mass ratio of 1.8 matches a width ratio of about 1.8 | no | verdict changed from Unsupported to Cannot Evaluate; severity stays Major | p.7-8 gives the masses and p.10 cites Fig. S7 for the flattening; judging consistency needs that figure and the loaded-device bands, which the main text does not give |
| D-08 | the two images differ strongly in one device | yes: the narrowed statement says so | none | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-07 rated Unsupported though its evidence is in the unavailable supplement; the matching ratios were not mentioned | Cannot Evaluate; block, table, I-6 and counts updated | group_D, 06, claims.json | D-07 | yes |
| 2 | Scaled zone boundary given as 0.35 | 0.36 | group_B, 00, 06 | B-04 | no |
| 3 | 0.18 for 120/170 nm | 0.17 | 05 | B-03 | no |
| 4 | C-06 and the drift and simulation statements located on p.8 | p.7 (p.6-7) | 00, 02, 05, group_A, group_C, claims.json | A-01, C-05, C-06 | no |
| 5 | Paraphrase given as a quotation | verbatim wording | 06 | B-03 | no |
| 6 | "No tuning precision is quantified" overlooked p.4 | reworded | 06 | A-01 | no |
| 7 | Gap said to narrow to "a few meV" where the simulation gives about 9 meV | "below about 10 meV" | group_B, 06 | B-01 | no |
| 8 | Tomography energies lie above the lowest bands; noted in Phase 0 only | added to the C-01 block and the minor points | group_C, 06 | C-01 | no |
| 9 | D-05 listed as blocked by D-02 though it fails on its own evidence | blocked-by removed | group_D, claims.json | D-05 | no |
| 10 | C-01 registry entry said [12] is cited for the claim | corrected | 02 | C-01 | no |
| 11 | C-002 called the earlier version of [24] without confirmation | described as related, not confirmed | 01, 06, citations.json | E-01 | no |
| 12 | C-003 URL not reachable by script; C-005 year; version notes missing; authorship remark in D-02 | updated | citations.json, ref_33, 06, group_D | D-02, E-02 | no |
| 13 | Figure caption implied a break in the measured panel | break in J, weak dip in F | 06 | B-02 | no |
| 14 | Verification line said partial although every source relied on was opened | all | 06, run.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Two sources (C-004, C-006) were read as abstracts only.
