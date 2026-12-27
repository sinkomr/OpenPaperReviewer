# Verification log

Done in a fresh context: yes (a separate agent with the skill files, the review folder and the paper; not the reasoning that produced the review)
Web access: yes (record lookups at Crossref and OpenAlex; publisher pages at APS not requested)

## 1. Sources

Every outside source cited in phases 1 to 6 has an entry in `citations.json`. Record lookup with `verify_citations.py`: 9 matched and 1 (C-006) did not, only because the reference text had no authors; after adding them, 10 of 10 match. Sources with a full text saved by Phase 4 (C-003, C-004, C-005, C-007): the recorded quotation was found in that text. Abstracts re-read for C-001, C-002, C-006, C-009 and C-011.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Published version of this paper | metadata | could not open | none | kept as unverified; nothing but the record and the absence of notices rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009, C-011 (9 sources).

## 2. Numbers

Independent check of the phase lags: the traces were separated by colour from the embedded rasters of Figs. 2 and 3, and a sinusoid of free period was least-squares fitted to each in windows of 5.4 s (2.8 s at the two ends); the lag is the difference of the fitted phases. This does not use peak times, unlike the review's reading. Time axis calibrated on the tick marks of Fig. 2. Values are lags of the second rotor behind the first, in degrees.

| Pair | Near start (9.5 s), sin / cos | Middle (40 s), sin / cos | Near end (68.8 s), sin / cos |
|---|---|---|---|
| (1,4) | +27 / +29 | −13 / −14 | −32 / −30 |
| (1,2) | 213 / 215 | 92 / 93 | 60 / 60 |
| (2,3) | 183 / 5 | 261 / 81 | 280 / 100 |
| (3,4) | −13 / 169 | −6 / 175 | −14 / 170 |

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, I-1: change of lag (1,2) | 155–160° | 153–161° | 213 → 60; end windows 221 → 61 | yes |
| B-04, I-1: change after 49 s (1,2) | at most 16° | 14–16° | 74–75 at 50 s → 60 | yes |
| B-04: share of the change before 35 s | about 80% | about 70% | (213 − 106) / 153 | no; corrected |
| B-05, I-1: change of lag (2,3) | 91–101°; ≤ 15° after 49 s | 95–101°; 12° | sin 183 → 280; cos 5 → 100; 91 → 103 | yes |
| B-01, B-07, I-3: change of lag (1,4) | 63–70° | 59–61° | +27 → −32; +29 → −30 (end windows +25 → −34) | close; now "about 60–70°" |
| B-01, I-3: end values (1,4) | +32° to −35° | +27° to −34° | as above | close; now "about +30° to −35°" |
| B-03: lag (3,4) | sin −16 to +4°; cos 166–183° | sin −22 to +4°; cos 161–182° | extremes at the first, short window; −15 to +4 and 169–182 elsewhere | yes |
| B-04, C-01: mean frequency differences | about 1% (window), ≤ 0.3% (after 49 s); (1,4) about 0.4% | 0.9%; 0.3%; 0.35% | 153° / 61 s = 2.5°/s; 16° / 20 s = 0.8°/s; 60° / 61 s = 1.0°/s; each over 275°/s | yes |
| B-07: drift ratio against (1,4) | 1.5 to 2.5 | 1.6 to 2.6 | 97 / 60; 155 / 60 | yes |
| A-06: cycles in 2–5 min | 92–229 | 92–229 | 120 s / 1.31 s; 300 s / 1.31 s | yes |
| A-02: smallest gap | about 0.3 cm | 0.3 cm | 5.5 − 2 × 2.6 | yes |

The fitted periods rise from about 1.29 to 1.33 s along the Fig. 2 record in all four rotors alike, so the lags are unaffected.

## 3. Quotations

All 27 claim texts were matched against the paper text with `build_claims.py`: 25 exact, 2 not found. A-04 is verbatim; the extraction drops the hyphen of "camphor-mediated" at a line break (checked by hand). C-04 had "anti-synchronization" where the paper prints "antisynchronization"; corrected in the registry.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after the change to D-04 (made in all three). `claims.json` was built from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | The 2–4 min transient was removed, so the plotted state is stable, and a lag that keeps changing is asynchrony. | yes, in B-04 and A-05 | none: captions give 20 cycles, and even a settled record showing under half a cycle of drift that levels off does not show a persistent incoherent member | — |
| C-01 | "Chimera-like" means three kinds of pairwise relation coexisting, as in the earlier three-rotor work [67], observed for minutes over repeated trials. | yes, in C-01, A-06 and C-03 | none: no data beyond one record are shown, and the incoherent relation is not established | — |
| C-02 | Camphor coupling through the water is established. | yes, in A-04 and C-02 | none: coupling existing does not show that it produces three states | — |
| D-03 | The claim is hedged "to the best of our knowledge". | yes, in D-03 | none: the hedge covers priority, not whether the state was observed | — |
| D-04 | p. 4 claims only "an experimental validation of the possibility of existence", and disclaims direct validation. | partly | verdict lowered from Contradicted to Unsupported; severity stays Critical | p. 4, last paragraph before the acknowledgements: the disclaimer covers only "direct" validation, so the text does not contradict the abstract. No conclusion survives, because C-01 is not established. |
| B-07 | The contrast between locked and desynchronized pairs is one of degree. | yes, now stated in B-07 | none: pair 1,4 slides through about 60° or more, which is not nearly constant | — |
| B-01 | Lissajous plots for (1,4) stay along the diagonal. | yes, in B-01 | none | — |
| A-04 | Coupling through the interface is known from earlier camphor work. | yes | none: its strength and distance dependence are not measured here | — |
| A-05, A-06, C-03 | The data and videos are in the linked folder. | yes, in the limits | none: the folder was not reached and the paper gives no counts or long records | — |
| B-05, B-06 | The Lissajous curves of rotor 2 cover much of the square. | yes, in B-06 | B-06 wording corrected | — |

Severities re-rated on the rubric's tests: none changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 was judged Contradicted on a disclaimer that covers only direct validation | Unsupported, blocked by C-01; defence stated | group_D.md, ref_46.md, 06_synthesis.md | D-04 | yes: Contradicted → Unsupported |
| 2 | Share of the (1,2) drift before 35 s given as about 80% | about 70% | group_B.md | B-04 | no |
| 3 | (1,4) lag range stated more precisely than two readings support | "about 60–70°", "+30° to −35°", sine difference 0.5–0.6 | group_B.md, 06_synthesis.md | B-01, B-02, B-07, B-08 | no |
| 4 | B-06 said no panel closes onto the in-phase diagonal; the lags of Fig. 4h pass through zero | reworded: the lags cover less than half of the possible relations | group_B.md | B-06 | no |
| 5 | Synthesis called rotors 1, 3, 4 "one locked group" although the (1,4) lag slides | "stay together in average frequency to within about 0.4%" | 06_synthesis.md | — | no |
| 6 | Synthesis said the first two measurements resolve all Critical findings | they settle I-1; the fifth addresses I-2 | 06_synthesis.md | — | no |
| 7 | C-006 reference had no authors | added from the Crossref record | citations.json | D-03 | no |
| 8 | C-04 claim text not verbatim | hyphen removed | 02_claims_registry.md | C-04 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010, the published version (doi:10.1103/ntf2-p2jl). Only its record and the absence of notices rest on it; no verdict does.
