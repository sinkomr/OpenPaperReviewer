# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Major et al. 2020 | abstract | error | unsupported | patched: the consistency requirement is now stated as the reviewer's own judgement (B-01, Topic 4, checklist P-9); source kept for good fitting practice |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-012, C-013, C-014 (13 sources). `verify_citations.py` matched 13 records and reported one mismatch, C-008: the record lists the laboratory as first author; the three personal authors were confirmed on OpenAlex, and the report abstract there contains the recorded quotation. The quotations for C-001, C-002 and C-004 to C-007 were matched mechanically against the downloaded preprint texts. C-013's title was expanded to the full title. Abstract-only sources are C-003 and C-008 to C-014.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-1 | 9.60, 8.97 Ω/sq at 300 K | 9.60, 8.97 | 21.6/2.25; 16.6/1.85 (µΩ·cm over nm, ×10) | yes |
| D-04 | 1.73, 1.84 Ω/sq at 20 K | 1.73, 1.84 | 3.89/2.25; 3.40/1.85 | yes |
| D-04, I-1 | ρ300 − ρ20 17.7, 13.2 | 17.71, 13.20 | 21.6 − 3.89; 16.6 − 3.40 | yes |
| D-04 (new) | at most about 14.1 µΩ·cm | 14.1 | 13.2 × 19.77/18.5 | yes |
| D-04, I-1 | ρ20 about 4.4, ρ300 about 22 | 4.4, 22.3 | 17.82/(5.02 − 1), with the 10 K values RRR uses | yes |
| D-03 | RRR from 10 K values 5.71, 5.02 | 5.71, 5.02 | 21.6/3.78; 16.6/3.31 (10 K read from Fig. 5b) | yes |
| D-05 | 17.8%, 2.49% | 17.8, 2.49 | 4/22.5; 0.23/9.24 | yes |
| D-09 | ΔTc +33%, RRR −12% | +33.4, −12.1 | 38.3/28.7; 5.02/5.71 | yes |
| A-04 | synergy 90% | 90.5 | (210 − 2 − 18)/210 | yes |
| A-08 | slopes 0.13, 0.04, 0.07, 0.08 | same | Fig. 2d points, re-read from a 350 dpi render | yes |

Fig. 4 and Fig. 5 were looked at again: the as-grown AFM image is speckle-dominated, the PSD curves overlap at the lowest frequencies, and the 10 K plateaus agree with the values used. The statements taken from C-002 (same transport values as sample A; 22.47 nm = 19.77 nm Nb + 2.70 nm Nb2O5; thickness includes oxide; 15.2 µΩ·cm at 273 K; RRR with 10 K; sample B 9.05 K, later 8.78 K) were found in its text. That sample A is the film used here is an inference from identical values, and is worded as such in D-02.

## 3. Quotations

All 35 claim texts were matched against the plain text: 23 exact, 9 matching as words only, 3 not found (A-03, B-02, D-01). The three were checked by hand and are verbatim; a line-break hyphen or a column and page break splits them. Three locations were wrong: B-04, E-04 and E-05 are in Sec. IV (Discussion), not "Sec. III.C (end)". The sentence "does not significantly degrade" is at the end of the Fig. 5 caption.

## 4. Consistency

`build_claims.py` reported no difference of verdict, severity or confidence before or after the changes; `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The soft saturation is stated openly, so it is a disclosed limitation | no | kept Major, since Sec. IV and V go on to ignore it; confidence High to Medium | — |
| A-02 | 5–7 Å is approximate and the chamber variation of about 2 Å/cycle is stated | partly | verdict Partially Supported to Supported; severity Major to none | Sec. III.A (variation statement) and Fig. 2a, c, d: cumulative averages 5.4, 7.45, 7.0 and standard-recipe points 5.5 lie within that spread of the range, so the headline number stands as an approximate value |
| A-08 | The claim says "soft" and that the rate keeps rising | no | verdict Unsupported to Partially Supported (the slowing is shown, a saturation is not); severity Major kept; confidence High to Medium | Fig. 2 caption and Sec. III.A; Sec. IV still relies on self-limitation |
| C-01 | Two images and a PSD agree on a halving, and ALE smoothing is known | yes | none | — |
| C-02 | The numbers are what was measured | yes, in I-3 | none | — |
| D-01 | 22.5 nm is from ref. 17's XRR; 4 nm is stated in Fig. 4 | partly | answered in the block; verdict and severity kept | — |
| D-04 | The paper itself calls the decrease surprising; vdP then four-point is the stated procedure | no | argument rewritten: with ref. 17's scaling the measured sheet resistance fell whatever the true thickness, and four-point geometry drops out; verdict and severity kept | — |
| D-06 | 0.23 K is inside the expected range, pieces come from one film, sapphire films of ref. 8 give a similar slope | partly | answered in the block; kept Major | — |
| D-09 | "Without degrading" means without significant degradation | partly | answered in the block; kept Major | — |
| D-10 | The statement is limited to DC data on ~20 nm films | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-02 rated Major for a range the paper qualifies; its "strongest reading" was wider, not narrower, than the claim | Supported; spread kept as a minor point | group_A, synthesis | A-02 | yes: Partially Supported to Supported, Major to none |
| 2 | A-08 judged Unsupported although a narrower form is shown | Partially Supported | group_A, synthesis | A-08 | yes |
| 3 | D-04 and I-1 offered thickness and contact geometry as explanations without regard to how R(T) is likely scaled, and said all alternatives leave RRR unchanged | Argument rewritten with C-002's procedure, stated as conditional | group_D, 05, synthesis | D-04 | no |
| 4 | C-011 cited for a requirement its abstract does not state | Reattributed to the reviewer | group_B, 01, 05, citations.json | B-01 | no |
| 5 | C-010 and C-013 wording went slightly beyond the abstracts | Narrowed | 05 | A-01, D-04 | no |
| 6 | D-08 called both changes comparable to run-to-run differences; the RRR change is 2.6 times that difference | Corrected | group_D, synthesis | D-08 | no |
| 7 | C-01 summary said the as-grown values conflict, though scan sizes differ | Reworded | group_C | C-01 | no |
| 8 | Wrong section for B-04, E-04, E-05 | Sec. IV | registry, group_B, group_E, ref_35, ref_36 | B-04, E-04, E-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-011 remains only for what its abstract states.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Eight sources were read as abstracts only, and no Critical finding or Contradicted verdict rests on them.
