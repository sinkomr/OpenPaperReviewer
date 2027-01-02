# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and not the reasoning behind them)
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 8 matches, 1 spelling mismatch (C-006: Crossref has "Benlemqwanssa"; the preprint and the paper have "Benlenqwanssa"). The two correction notices cited in the reference triage were added as C-010 and C-011 and their records looked up. The recorded quotations of C-001, C-003 to C-007 and C-009 were matched mechanically to the downloaded preprint texts. Passages behind the Major findings were reread in C-001, C-004 and C-005, and that behind B-05 in C-007. C-002 and C-008 were not reread (abstract access as logged in Phase 4; the downloaded file for C-002 is a browser-check page, not the article).

No source was found to be in error. None of the sources a finding needs was newly unreachable.

Valid: C-001 to C-007, C-009 (8 sources). Record only or abstract only, unverified: C-008, C-010, C-011.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-1 | λ ≈ 2.9 µm | 2.87 µm | 25.81 kΩ / 9 kΩ/µm | yes |
| D-02 | resistive edge: local 1.05 and 0.81, nonlocal 1.28 and 1.00 | same | ring of segments 3.5, 3, 3.5 µm per side: local ρ·1.5 µm, nonlocal ρ·0.6125 µm, divided by h/2e² and h/6e² | yes |
| D-02 | local 0.96 needs ρ = 8.3 kΩ/µm, predicts nonlocal 1.18 | 8.26; 1.18 | 0.96·12.906/1.5; 8.26·0.6125/4.302 | yes |
| D-04 | 3 µm segment with λ = 2.9 µm reads about twice | 2.03 | 1 + 3/2.9 | yes |
| C-03 | 8.7-9.1 kΩ/µm from raw resistance; 6.9 at +10 V | same | 2·305/70, 2·320/70, 2·240/70 (70 µm read from the Fig. 2a inset) | yes, but 8.0 at +2 V against 9.0 fitted (see correction 3) |
| C-09 | 22 % fall = 28 % longer λ | 22 %, 29 % | 7/9, 9/7 | yes |
| A-04 | 11, 3.8, 20 nF/cm² | 11.2, 3.8, 19.7 | Fig. 2a dotted-line slopes 0.233, 0.079, 0.41 × 48 | yes |
| B-02 | fields differ about fivefold at -10 V | 5.2 (4.2 with slope value) | 150/29; 112/26 | yes |
| D-05 | 25 µS, 13 kΩ per square | 24 µS, 13.9 kΩ | 1/9551 − 1/12390; 1/(3·24 µS) | yes |
| C-10 | 122-139 µS·µm; λ 3.6 to 7.0 µm | same | 1/(8.2, 7.2, 3.7 kΩ/µm); × 25.81 kΩ | yes |

Values read again from Figs. 2a, 3a, 3b and 4 agree with those used.

## 3. Quotations

All 33 claim texts were matched against `paper_raw.txt` with `build_claims.py`: 30 exact, 1 as words only (C-02), 2 not found (C-07, D-03). The three were checked by hand: they differ only by a page number inside the sentence (C-02) and line-break hyphens (C-07 "n-type", D-03 "electric-field"). All are verbatim and correctly located.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; the synthesis appendix was updated for the five claims changed below. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Major) | Local and nonlocal values match h/2e² and h/6e² with an insulating bulk, and the same structure showed length-independent quantization [21]. | Mostly | reply written into the block; verdict and severity kept. The length series is on other devices. | — |
| D-03 (Major) | The plateau is flat over 17.5 V of back gate, in a device shorter than the literature λ. | yes | none. A flat plateau in a short segment does not measure the sensitivity of λ, and "intrinsic" stays broader than one device. | — |
| F-01 (Major) | Parasitic edge conduction present at high VBG is removed by lowering VBG, and ρbulk rises toward negative VBG. | Partly | answered in the block and in I-2; kept. The state removed is set by the back gate itself. | — |
| F-02 (Major) | Four devices show the same trend. | yes | none | — |
| D-04 (was Major) | The text says "below or close to" the coherence length and cites 4.7-5 µm. | No | verdict Unsupported → Partially Supported; severity Major → Minor | Sec. III, p. 10 ("below or close to the phase coherence length [21,59]"). The abstract needs the caveat the text states; what the missing λ means for helical transport is already the Major finding on D-02. |
| C-09 (was Major) | Resistance below h/2e² in the microscopic bar requires added conduction, which a change of coherence length cannot produce; the text says "primarily". | Partly | verdict Unsupported → Partially Supported; severity Major → Minor | Fig. 4 and Sec. III, p. 10; SM p. 24. The conclusion that parasitic contributions emerge beyond a threshold rests on those data and stands; only the attribution of the large bar's fall from +2 V needs a caveat. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 judged without weight on the paper's own "below or close to" | see section 5 | group_D, synthesis, claims.json | D-04 | Unsupported/Major → Partially Supported/Minor |
| 2 | C-09 rated as failing outright and Major | see section 5; issue I-3 removed, point moved to section 4 | group_C, synthesis, claims.json | C-09 | Unsupported/Major → Partially Supported/Minor |
| 3 | C-03 said the extraction is insensitive to the bulk fit; the raw resistance falls about 10 % before +2 V | caveat added; verdict kept | group_C, methods, synthesis | C-03 | no |
| 4 | C-08 was Contradicted, but Fig. 3b does show a change of slope at +2 V; what fails is the inference from it | reworded | group_C, synthesis, claims.json | C-08 | Contradicted → Unsupported (Minor kept); confidence High → Medium |
| 5 | C-01 missed Fig. S5, which shows aligned local and nonlocal peaks for the second bar at 12 V | evidence added | group_C, synthesis, claims.json | C-01 | Unsupported → Partially Supported; confidence High → Medium |
| 6 | C-05 was High confidence although one of its two sources was read as an abstract | lowered | group_C, synthesis, claims.json | C-05 | confidence High → Medium |
| 7 | "Published version not checked" for references; its Crossref list is available | stated that entries 9 and 37 are the same works | group_C, synthesis | C-05 | no |
| 8 | Methods said no sweep-direction information; SM p. 23 gives it for the second large bar | added | methods | none | no |
| 9 | C-02 said the two bars differ in ρbulk by about ten, but one value is a lower bound | reworded | group_C | C-02 | no |
| 10 | Two cited notices missing from the citations table; some `used_for` entries incomplete | added | citations.json, synthesis | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (ref. [60]; only the note that it could not settle its use in C-08, whose verdict does not depend on it); C-010 and C-011 (the existence of correction notices on refs. [7] and [36]; no finding rests on them). C-002 is confirmed from its abstract only and supports the Minor finding C-05.
