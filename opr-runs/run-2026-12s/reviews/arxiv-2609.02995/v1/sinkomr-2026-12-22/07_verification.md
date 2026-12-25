# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-013 (13 sources).

How they were checked: record lookup on the table (verify_citations.py): 12 match; C-007 returned HTTP 429 this time and rests on the match recorded in Phase 1 and the opened arXiv copy. Each recorded quotation was matched mechanically against the text opened in this run; C-010 and C-011 were matched against the OpenAlex abstract, fetched again; C-003 was read by hand (two-column layout). The passages behind Major and Contradicted findings were re-read in C-001 (offset, 2 nT linearity, third-generation sensors), C-002, C-003, C-004 and C-005. C-003's quotation was replaced by one that speaks of fields comparable to the Earth's (the old one was correct but showed only trapping in general).

References of the paper mentioned without a citations entry: [15] and [17] are stated as retracted on the strength of the paper's own reference list (titles marked RETRACTED, p. 17-18); no outside source is relied on. The background references in the Phase 1 triage are record checks only, and no finding rests on them. The sentence on the year of [3] was dropped from the synthesis: online publication in 2024 and a 2025 volume is not a discrepancy.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, offsets in Fig. 3b | -174, -195 pT | -174, -195 pT | -132 - 42; -142 - 53 | yes |
| B-03, stick change | about 75 pT | 77 pT | -112 - (-35) | yes |
| B-03, excess over stick | 100-120 pT | 99-120 pT | 174 - 75; 195 - 75 | yes |
| B-03, Fig. 4 offsets (read again from the figure) | 30-50 pT at 3.4 mT, 180-285 pT at 530 mT | same within ±10 pT | level after step minus level before insertion | yes |
| F-01, chip sizes (read again) | 280 × 130, 135 × 65 µm | about 290 × 135, 137 × 60 µm | long and short axes against the scale bars | yes, within reading error |
| G-03 | 550 pT | 549 pT | 2e-7 × 1.6e-8 / 0.018³ | yes |
| D-03 | about 70 pT | 69.5 pT | 5560 × 50 / 4000 | yes |
| E-01 | 71 pT; 15 pT | 70.7; 14.7 pT | 630 × (10.25/21.25)³; 630 × (6/21)³ | yes |
| D-02 | 8.8; 19; 33 | 8.8; 19.2; 32.7 | 5560/630; /290; /170 | yes |
| A-02 | 163 pT, 25% low | 163 pT, 25% | on-axis coil formula; 122/163 | yes |
| C-01 | 15.9, 11.9, 10.5 pT/mT | same | 54/3.4; 88/7.4; 157/15 | yes |

## 3. Quotations

All 32 claim texts were matched against the paper's text (build_claims.py): 27 exact, 4 as words only (B-06, C-03, E-01, F-02) and 1 not found (B-01). B-01, F-02 and the other three were read by hand against the text: all are verbatim; the differences come from a hyphenated line break (B-01), page breaks and typeset symbols.

## 4. Consistency

No difference in verdict, severity or confidence was found between scrutiny blocks and the synthesis table before or after the changes. claims.json was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | Known superconductors give clear steps; Hirsch and Marsiglio hold that trapped flux establishes superconductivity | partly | answered with evidence: that argument added to B-01 and I-2; it requires persistence and excluded alternatives. Headline claim in narrower form, so Major | — |
| B-02 | Abrupt steps and a sign reversal are shown | yes | none | — |
| B-03 | "Comparable" means the same order; the 3.4 mT offsets in Fig. 4 are small | no | answered with evidence: excess over the stick in Fig. 3b is 100-120 pT of a 290 pT step | — |
| B-04 | The loss just after liquid nitrogen is not what a contaminant would do | yes, in B-04 | none | — |
| B-05 | Fig. 4f shows 0 pT at zero field | partly | answered with evidence in I-2: the point has no trace or description, and does not test a remanence set during field cooling | — |
| B-07 | A statement of principle; thermometry can be added (p. 15) | yes: none was done, and the abstract speaks of temperature dependence | none | — |
| D-03 | Three concordant traces of the expected size | yes, in D-03 | none | — |
| F-01 | One dimension of the Fig. 4 chip is below 100 µm | yes, in F-01 | none | — |
| F-02 | The small chip's steps and the rod make detection at 2 cm plausible | no | verdict lowered from Contradicted to Unsupported; severity stays Major | p. 14, Fig. 6 with p. 11, Fig. 4: the rod restores the signal and the small chip gives 54-170 pT, so the data do not speak against the claim; they do not show it |
| G-02 | "Offers a scalable approach" is prospective | yes | none; headline claim, evidence lacking | — |
| G-03 | The magnetometer can take a DAC (p. 15) and signal levels suffice | yes | caveat added: the 550 pT is a saturated moment at 30 K | — |
| G-07 | Trapped flux is accepted as proof in its own right [19, 20] | no | verdict lowered to Partially Supported; severity Major to Minor: the sentence is introductory framing and no result or conclusion depends on the ranking; the underlying source question is carried by B-04 | p. 3-4 (the sentence and the two after it): the ranking motivates the method with [19] and [20]; the opened text of [20] supports trapped flux as evidence, so only the ranking is unshown |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-04 was Contradicted, but the data give the field step of the sample in pT (p. 10); only the word "absolute" fails | Partially Supported, Minor | group_A, synthesis, claims.json | A-04 | yes |
| 2 | F-02 was Contradicted; the data do not test a small sample at 2 cm but do not oppose it | Unsupported, Major | group_F, synthesis, claims.json | F-02 | yes |
| 3 | G-07 omitted that [20] argues for trapped flux as proof; rated Major | Partially Supported, Minor; I-7 moved to Section 4 | group_G, ref_19, synthesis, claims.json | G-07 | yes |
| 4 | B-01 and I-2 did not state the same argument of [20] | added | group_B, synthesis, citations.json | B-01 | no |
| 5 | G-03 dipole estimate lacked its conditions | added | group_G, synthesis, citations.json | G-03 | no |
| 6 | B-03 did not answer the authors' reply | added | group_B, synthesis | B-03 | no |
| 7 | [3] online year presented as a discrepancy | removed from synthesis, triage note corrected | synthesis, 01 | none | no |
| 8 | C-003 quotation and D-04 wording less precise than the source | tightened | citations.json, synthesis | D-04 | no |
| 9 | Verification line said partial | all, as the table supports | synthesis, run.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the table. Four were opened at abstract level only (C-006, C-010, C-011, C-012); the review says they do not settle what the paper cites them for, and no Contradicted verdict or Major finding rests on them alone. Two remarks are the reviewer's own judgement without a source: remanence of ferromagnets (B-05) and the flux-guide remanence item P-28.
