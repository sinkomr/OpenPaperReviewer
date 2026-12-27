# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Tamura et al. 1986 | metadata | could not open | — | kept as unverified; only A-04 (Cannot Evaluate, Minor) rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-012 (9 sources).

Records: `verify_citations.py` matched all 10 records. Quotations: C-002, C-003, C-004 matched mechanically in the opened texts; C-001 matched by hand (the sentence is split by figure captions); C-005, C-006, C-007, C-008, C-012 matched against the OpenAlex abstract fetched in this phase. C-001's statements used by the review (two orders more carriers, more than 250× for h5, CBED on a 5×10^15 lamella, Keldysh parameter about 1.3, annealing sentence citing the paper under review) were read in arXiv:2511.14678v3. C-002 was checked for undoped Si and for Raman and electron diffraction on irradiated silicon. Full texts for C-005, C-006, C-012 and C-013 were not searched for again; Phase 4 logged the search.

## 2. Numbers

Figure values were re-read from renders of the paper at 400–600 dpi made in this phase.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, c-Si h5 slope, 230–565 GW/cm^2 | 6.8 | 6.8 | pixel digitisation of Fig. 4a, log-log least squares, 7 points | yes |
| C-01, above 340; black guide line | 7.0; 6.8 | 7.0; 7.0 | same, 5 points; line end points (164, 42) and (556, 2.1×10^5) | yes |
| C-01, I^5 prediction at 200 | about 1×10^3 | 1.3×10^3 | 2×10^5 × (204/560)^5 | yes |
| C-01, I-1, c-Si h5 at 205 | about 50 | about 60 (58) | pixel position | no: corrected |
| B-01, Fig. 3a vs Fig. 4a/5a at 1.8×10^13 | about 900 vs 3.8×10^3; return 900 | same | Figs. 3a, 4a, 5a | yes |
| B-03 | 1.7×10^3 | 1.7×10^3 | 3.7×10^5 / 220 | yes |
| B-04 | about 3×10^3 | 3.5×10^3 | 3.7×10^5 / 105 | yes |
| E-01 | 100–350 × c-Si | 90–350 | 9.5×10^3/105; 3.7×10^4/105 | no: corrected |
| D-09 | Ga fraction 1–3×10^-4 | 0.8–3.2×10^-4 | dose/(5×10^-6 cm × 5×10^22) | yes |
| D-09 | percent-level Ga at plateau doses | 0.12 % at 3×10^14 | same | no: corrected |
| D-08 | γ 1.6 and 1.1 | 1.60, 1.11 | ω sqrt(m* Eg)/(eE), E = 2E0/(1+3.45) | yes |
| E-03 | 1.4–2.0 % | 1.4, 2.0 % | 1/70; 1.2/60 | yes |
| D-04 | h9–h15 rise 2–4× | about 2–5× | Fig. 6a | no: corrected |

## 3. Quotations

All 48 claim texts were compared with the paper text: 45 exact. D-07, D-11 and E-02 are split in the text layer by figures and column breaks and were checked by hand; all three are verbatim.

## 4. Consistency

`claims.json` was built from the registry and blocks. The synthesis table was updated for C-01, D-05 and D-08; no other difference found by the validator.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | Claim says "small"; consistent with ref. 27; if c-Si is at the floor the ratio is a lower bound | partly | answered with evidence: low-dose values of 220–290 lie within the floor scatter | — |
| B-02 | §III says only "could" | partly | none: §VII states the mechanism as fact | — |
| C-01 | The sentence is incidental; nothing depends on I^5 | no | verdict kept; severity lowered Major to Minor | Abstract and §VII rest on no I^5 statement; §III shallower/steeper comparison (C-06) holds with a steeper c-Si reference, so correcting the sentence leaves every conclusion standing |
| D-03 | HHG polarization senses crystal symmetry; abstract order, §V and §VII limit annealing to below the critical dose | partly | answered: "too broad" ground dropped; verdict and severity kept for lack of a structural probe (h11 had c-Si peaks beforehand) | — |
| D-05 | Fig. 4 shows, at equal intensity with c-Si, enhanced h5 and c-Si-like h11–h15 at three doses | no: review said one spectrum, no reference | verdict raised to Supported; severity removed | Figs. 4a–e and 6c: both signatures with a c-Si reference; the missing Fig. 6 dose does not affect this |
| D-08 | Tunnel ionization depends exponentially on the gap; ref. 36 models it | partly (review called it well founded) | verdict raised to Supported; severity removed | §III band-gap sentence and §IV; C-001 gives two orders more carriers. Thermal accumulation concerns the annealing (D-03), not where energy is deposited |
| D-09 | Worded "suggests"; §VII ties it to regime 2; §V reports no annealing above critical dose | partly | none: abstract and §IV state it generally; wording on Ga content corrected | — |
| E-01 | Both rise and saturate together; body speaks of coinciding saturation; linear correlation would be high | partly | answered in the block; kept, since the abstract ties the whole enhancement to swelling while h5 rises about 90–350× before the step exceeds 0.25 nm (experts may weigh this differently) | — |
| E-09 | Body says "suggests"; intro says "hint at" | yes | none: abstract and §VII drop the hedge | — |
| F-01 | §I says the categories are a working classification from implantation literature | yes | none: regime 1 is listed as an HHG result in §VII and rests on B-01 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 overlooked Fig. 4 | rejudged | group_D, synthesis, claims.json | D-05 | yes, to Supported |
| 2 | D-08 narrower statement equalled the claim | rejudged | group_D, synthesis, claims.json, 05_methods | D-08 | yes, to Supported |
| 3 | C-01 severity above the rubric test | Major to Minor | group_C, synthesis, claims.json | C-01 | no |
| 4 | D-03 did not credit the paper's scope or the 1.6×10^14 annealing onset | block and I-2 rewritten | group_D, synthesis | D-03 | no |
| 5 | Plateau doses said to have percent-level Ga | corrected | group_D, synthesis | D-09 | no |
| 6 | c-Si h5 value, E-01 ratio, D-04 factor | 60; 90–350; 2–5 | group_B, C, D, E, synthesis, 00_extraction, 05_methods | B-01, C-01, D-04, E-01 | no |
| 7 | C-013 reference carried an implausible author name from the record | shortened to "et al." | citations.json | A-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (ref. 45), on which only the paper's critical-dose citation (A-04) rests.
