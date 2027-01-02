# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No citation ended as error or could not open.

Valid: C-001 to C-010 (10 sources). All ten records match (scripts/verify_citations.py; C-008's title compared by hand). Supporting quotations were checked against the copies saved in Phase 4; the C-001 abstract was fetched again from OpenAlex. C-001 and C-010 were reached as abstracts only; no Critical or Contradicted finding rests on either alone. C-002, C-004, C-005 and C-007 are preprint versions.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-11, I-2: ZFC start in Fig. 3a (n = 1-5) | 0.78, 0.85, 0.80, 0.73, 0.59 | 0.79, 0.85, 0.80, 0.72, 0.60 | (start - lower)/(upper - lower), 0 mT pixel positions | yes |
| B-11, I-2: M/Ms from loops | +0.2 to +0.7 | +0.20 to +0.70 | 2f - 1 | yes |
| B-03, B-11: ZFC area fraction, Fig. 3e | 0.13-0.34 | 0.136-0.341 | red/(red + blue) pixels, 900 dpi | yes |
| I-2: M/Ms from areas | +0.3 to +0.7 | +0.32 to +0.73 | 1 - 2f | yes |
| C-05: remanence at 0 mT after ±200 mT | saturated | saturated within the loop noise (n = 1 noisiest) | 0 mT against ±200 mT levels | yes |
| I-6: compression of Bi2Te3 | about 7 % | 7.0 % | (4.30 - 4.00)/4.30 | yes |
| D-04: critical DMI | 0.33 mJ/m², about 2 D | 0.33; ratio 2.2 | 4·sqrt(0.9e-12 × 75e3)/π | yes; caveat on Ku added |
| B-10: diameters | 160-214 nm | 160-214 nm | 2·sqrt(A/π), A = 0.020-0.036 µm² | yes |
| B-08: smallest areas in pixels | 4-12 | 4.4-12.5 | A/0.0016 µm² | yes |
| D-07: Fig. 4e at 0 mT | Mz -0.87, -0.85, -0.5 | -0.86, -0.84, -0.5 | inset reading | yes, within ±0.05 |
| D-08: σ tracks mean Mz | peak near Mz = 0 | peaks at Mz ≈ 0.12, 0.12, 0.0 | σ = sqrt(1 - m²), times mask geometry | yes |
| D-06: stripe regions in Fig. 4d(i) | only at low exchange | no | smooth stripe reaches Aex 1.5 at Ku = 50 and 1.1 at Ku = 75 | **no**, corrected |

## 3. Quotations

All 35 claim texts were matched mechanically against the paper text: 32 exact. A-01, B-01 and B-07 were not found only because of hyphenation or a page break; checked by hand, verbatim. Source quotations in the citations table were compared with the saved copies.

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis and claims.json before correction. claims.json was rebuilt from the registry and blocks. Phase 0 lists the priority claim (C-03) among headline claims while the registry does not mark it headline; left as is, since a Cannot Evaluate, Minor finding does not turn on it.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | 6.4 nm exfoliated flakes show no domains, this film does; similarity across n | partly | answered with evidence (oxidation, probe, growth differ); stays Critical | — |
| D-10 | Fig. S13 shows a broader DMI range | no | noted as unavailable; S13 is cited for persistence of a trend, not a shift; stays Critical | — |
| B-01, B-11 | procedure was zero-field | yes | none | — |
| B-02, B-03 | n = 4, 5 images in Fig. 2; distributions overlap | yes | none | — |
| A-04 | the paper says the regions are folds | partly | answered in I-4 | — |
| B-05 | amplitude is linear in n | yes | none | — |
| B-08 | parameters and validation are in S.I.VII-IX | no | verdict changed to Cannot Evaluate; severity stays Major | p. 10 "(Fig. 3c, S.I.VII)", p. 25 "(S.I.IX)": the evidence is placed in unsupplied material |
| C-01 | ref. 24 has stripes in thicker flakes, as the sentence says (>20 nm) | partly | answered: holds above about 35 nm, not near 20 nm; stays Major | — |
| C-05 | domains, when present, are never stripes (p. 9) | no | answered: the remanent state and the ±50 mT patches still depend on history | — |
| C-06, D-11 | forward-looking or qualitative statements | yes | none (D-11 confidence Medium, S.I.X unavailable) | — |
| D-03 | a = 4.00 Å matches FGT and the measured anisotropy | partly | answered: strain falls on Bi2Te3 | — |
| D-04 | comparison may be in S.I.X | no | noted in the block; stays Major | — |
| D-05 | values in S.I. | yes | none | — |
| D-06 | large Ku at low exchange does give stripes | no | internal evidence rewritten; still contradicted at strong exchange | — |
| D-07 | sweep direction or protocol in S.I.X | yes | none: the plotted start is uniform | — |
| D-08 | the 20 mT snapshot is a dense set of domains | no | described correctly; the 100 mT snapshot is still one domain; confidence Medium | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said Fig. 4d has stripes only at low exchange | Rewritten from the figure; confidence High to Medium | group_D, synthesis | D-06 | no |
| 2 | 40 and 20 mT snapshots called a few connected domains | About five and nine separated domains; confidence High to Medium | group_D, synthesis | D-08 | no |
| 3 | Unsupported although the evidence is in unsupplied S.I. | Cannot Evaluate | group_B, synthesis, methods | B-08 | Unsupported to Cannot Evaluate |
| 4 | Omitted that ref. 24 has stripes in thick flakes; "some flakes" too weak | Added thickness ranges | group_C, ref_24, synthesis | C-01 | no |
| 5 | Did not answer the 6.4 nm exfoliated comparison | Added answer | group_C, synthesis | C-04 | no |
| 6 | "Strongest reading" said domains of similar size | Removed; added the authors' reading | group_C | C-05 | no |
| 7 | Supplement not mentioned where it could matter | Added; D-11 confidence High to Medium | group_D, synthesis | D-04, D-10, D-11 | no |
| 8 | D = 0.12 not marked as lower bound; no-Ku caveat on critical DMI; FGT strain not stated | Added | group_D, synthesis | D-03, D-04 | no |
| 9 | Ref. 38's own conclusion (no degradation) omitted; its film described as the paper's | Added and reworded | group_A | A-03, A-04 | no |
| 10 | Statement on refs 35-37 rested on unopened sources | Removed | group_D | D-05 | no |
| 11 | "Known way" in the summary had no citation | Added C-003; critical-DMI formula marked as judgement | synthesis, group_D | B-11, D-04 | no |
| 12 | Citation line said partial though every source relied on was opened | Set to all | synthesis, run.json | — | no |
| 13 | A-01 location; short C-008 quotation; incomplete used_for lists | Fixed | registry, citations.json | A-01 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Refs 31-34 of the paper were not read, and no statement of the review rests on them.
