# Verification log

Done in a fresh context: yes
Web access: yes (publisher and some repository hosts blocked; no workaround attempted)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Talapatra and Mohanty 2016 [23] | metadata | could not open (no abstract in OpenAlex or Semantic Scholar; repositories not reachable) | — | stays unverified; G-01 stays Cannot Evaluate |
| C-008 | JCGM 100:2008 | metadata | could not open (bipm.org not reachable) | — | stays unverified; marked as such in 05_methods; no verdict rests on it |

Valid: C-001 to C-005, C-007, C-009, C-010, C-011 (9 sources, at abstract level). All 11 records match on identifier lookup (verify_citations.py). C-009 carries an addendum notice, which does not affect its use. The published abstracts of C-001, C-003, C-004, C-005, C-007 and C-009 were re-read from OpenAlex, and C-002's from the saved OSTI page and OpenAlex; each supports the statement attached to it. The full text of [31] was refused by the publisher (403); F-02 rests on its published abstract and a related preprint and stays at Medium confidence. C-010 and C-011 were added in this phase.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-07, synthesis §4 (Fig. 4 inset) | crossings ±19 and ±47 mT | −18.5/+19.5 and −47.1/+46.5 mT | crossing pixels of the embedded inset against its −0.1, 0, 0.1 T ticks | yes |
| D-02, D-06 (Fig. 3a colours) | line maxima 32–38 mT; matrix between upper tracks 28–29 mT; pristine about 19 mT | 32–38 mT (38 = scale ceiling); 28.1–28.7 mT; 19.3 mT | embedded map mapped onto its colour bar, Hc = 18–38 mT | yes |
| D-02 | factor 1.7–2.1; 1.97 | 1.68–2.11; 1.97 | 32/19, 38/18, 36.2/18.4 | yes |
| C-02 | ratio about 2.5 | 2.44 | 2.2/0.9 | yes |
| E-05, E-06 | 103, 243, 230 kJ/m3; 2.2–2.4 | 102.8, 243.5, 230.0; 2.21–2.37 | 0.68·Hk/(2µ0); 0.85/0.385, 0.9/0.38 | yes |
| E-09 | 0.048, 0.040; same piece 0.052–0.055, pristine 0.049 | 0.048, 0.040, 0.052, 0.055, 0.049 | 18.4/380, 36.2/900, 47/900, 47/850, 19/385 | yes |
| F-03 | Ku 2.9 to 4.3×10^5 J/m3, σw +22 % | 2.87, 4.28; 1.22 | Keff + 0.68²/(2µ0); √(4.28/2.87) | yes |
| 05 Topic 1 | about 450 K and 110 K | 457 K and 110 K | 0.4·F/(3×10^6 × 14.6 nm) | yes |
| E-08 | remanence/saturation about 0.92 | 0.92 | 36.5/39.5 | yes |

## 3. Quotations

The claim texts were matched against the paper's raw text by build_claims.py: 43 of 44 exact. E-03 was not matched because the sentence runs across pp. 5 and 9 around Figs. 2 to 4; checked by hand, verbatim. Other quoted phrases in the scrutiny blocks, methods and synthesis were matched mechanically; two shortened quotations of p. 3 (B-06) were restored to the paper's wording. Remaining unmatched strings are a finding's own heading and the title of C-010. B-11 gave "Sec. 9" for the Conclusions on p. 9; corrected. Fig. 1 (frames, caption, histogram) and Fig. 3b (legend) were looked at again for the Contradicted verdicts B-05, B-06 and D-03.

## 4. Consistency

claims.json is built from the registry and blocks. The synthesis appendix was updated for E-07; no other difference found. Totals: 44 claims; 21 Supported, 8 Partially Supported, 6 Unsupported, 6 Contradicted, 3 Cannot Evaluate; 0 Critical, 5 Major, 15 Minor, 3 Cosmetic.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-09 | loops showed no measurable change "within our detection limits" | yes (not shown, no limit given) | none | — |
| B-10 | local loops unchanged; the MFM-inferred rise is "macroscopically unresolvable" | partly | reply added to the block | — |
| B-11 | the Kerr loops of Sec. 3 independently support the statement | yes: the inference from erasure is invalid on its own, and the loops are B-09 | none | — |
| F-01 | p. 5 lists several possible origins and p. 9 says "may facilitate" | no | answered: abstract and Conclusions drop the hedge; added to F-01 and synthesis I-2 | — |
| F-02 | the statement is taken from [31] | yes | p. 5 mention of interdiffusion added | — |
| E-07 | no conclusion uses the 36 mT VSM value; twofold local Hc and the anisotropy rise have their own evidence, and the inset shows the increase | no | severity lowered Major to Minor; former finding I-3 moved to §4 | Conclusions p. 9 (rests on in-plane saturation field and local coercivity map); Figs. 3a,b and Fig. 4. After correcting the number every conclusion stands; only "similar to the local observations" fails |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-07 rated Major | Minor (see §5) | group_E, synthesis, claims.json | E-07 | severity only |
| 2 | Paper's own hedge on mechanism not addressed | added with reply | group_F, synthesis | F-01, F-02 | no |
| 3 | B-10 did not answer the obvious reply; B-11 basis mislocated | reply added; location fixed | group_B | B-10, B-11 | no |
| 4 | Reference triage said no mismatch in unresolved records | lookups repeated: [16] printed title does not match its volume and page; [19] printed journal is wrong | 01, synthesis, citations.json (C-010, C-011) | none | no |
| 5 | C-009 left unverified | abstract read, confirmed | citations.json, synthesis | none | no |
| 6 | JCGM citations not marked unverified | marked | 05_methods, synthesis | none | no |
| 7 | Shortened quotation of p. 3 | restored | group_B, synthesis | B-06 | no |
| 8 | A possible lead on [23] | noted in G-01, labelled unverified and unused | group_G | G-01 | no |

Final sweep: no source is marked as an error; a search of the phase files found no remaining use of the removed finding number I-3.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [23] (C-006): the 50 % softening attributed to it (G-01, Cannot Evaluate). JCGM 100:2008 (C-008): the standard-practice expectations on uncertainty, fit and sample reporting in 05_methods. No Critical or Major finding and no Contradicted verdict rests on either.
