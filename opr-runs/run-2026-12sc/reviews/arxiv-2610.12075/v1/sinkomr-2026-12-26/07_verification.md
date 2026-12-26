# Verification log

Done in a fresh context: yes (a separate agent with the phase files, inputs and analysis scripts, not the drafting reasoning)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 to C-022 | paper refs. [1–8], background | metadata | could not open (not attempted) | — | kept as unverified; no finding rests on them |
| C-023 | paper ref. [18] | metadata | could not open (not attempted) | — | kept as unverified; only the record year (2005, paper gives 2018) rests on it |

Valid: C-001 to C-014 (14 sources). Record lookup: all 23 identifiers resolve and match after adding the years to C-013 and C-014. Quotations matched in the local copies (C-001 to C-003, C-005, C-007, C-008, C-010 to C-014) or in the publisher or index abstract (C-004, C-006, C-009; Crossref rate-limited C-009, so its quotation was matched on OpenAlex). Ref. [14] Fig. 2 and ref. [15] Fig. 3 were looked at as images: the zero-resistance boundary with 0.23 T, and field fits ending near 1.3 and 1.6 kOe, are as the review states.

C-006 was cited in B-01 for the value G(0)/GN = 2 at Z = 0, which its abstract does not state; it was dropped from B-01 (C-005 states it) and stays for the BTK reference.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-07 | Z = 0.51 gives G(0)/GN = 1.09; Z ≈ 0.63 needed | stated values reproduce the curve | angle-averaged BTK (Z/cos θ, weight cos θ): fit to red curve of Fig. 3a gives Δl 1.133, Δs 0.531, Z 0.509, Γ 0.284, w 0.098, shift −0.016, rms 0.0001. 1D formula with stated values: G(0) = 1.092, rms 0.032 | no: draft wrong |
| D-01, D-02 | Z ≈ 0.46 needed for Fig. 4a | stated Z = 0.36 works | angle-averaged, five curves, rms 0.0001–0.0004, amplitude 0.49 (0.67 at 5 kG) | no: draft wrong |
| D-02, D-06 | fixed gaps with shrinking fraction do about as well | they fit worse at 3–6 kG; the reverse gap assignment fits about as well | rms 0.0023, 0.0032, 0.0012, 0.0009 against 0.0009, 0.0014, 0.0003, 0.0005; with Δs = 0.59 and Δl, Γ free: 0.0004, 0.0014, 0.0003, 0.0005 | no in the first part |
| B-05 | RSS ratios 1.6, 4.8, 2.0 | 1.1, 8.8 (9.2 with amplitude ≤ 1), 3.0 | refit of Fig. 2a data: no offset; offset free; offset and amplitude free | no: draft wrong |
| B-06 | 2–5 when baseline and amplitude freed | 8.8–9.2 with offset free; 3.0 only with amplitude 2.3 for one gap | as above | no: draft wrong |
| D-03 | Fig. 4b changes 0.83 %; Fig. 4a excess 3.5 %; factor 4 to 8 | 0.82 %; 3.46 %; 4.2, 5.7, 8.4, 6.3, 4.5 at 0, 3, 4, 5, 6 kG | 1.0715/1.0628 − 1; digitized G(0) − G(±2.8 mV) | yes |
| D-07 | Hs 4.6–8 kG, Hl 6.3–10 kG; linear χ² 0.5 against 1.6 | 4.55–8.11, 6.25–10.02; 0.49, 1.58 | weighted fits of the Fig. 4c points, four forms | yes (upper Hs now 8.1) |
| D-04 | zero-resistance Hc2 2.3 kG ([14]), 1.47 kG ([10]) | same | 0.23 T = 2.3 kG; 1471 Oe | yes |
| D-02 | 5 kG: data rise 0.009 above wings, fit 0.015 | 0.0088, 0.0147 | peak minus mean of ±2.8 mV | yes |

The refits use the drafting pass's digitized arrays (and its digitizing script for Fig. 3a), with model and fitting code written anew. The digitization itself was not repeated; the images of Figs. 4a–c and of ref. [14] Fig. 2 agree with the values used.

## 3. Quotations

All 28 claim texts were matched against a non-layout `pdftotext` extraction of the PDF: 25 exact, 3 as words only (A-05, B-02, C-03; symbols and subscripts, checked by eye), none missing. Against `paper.txt` many fail only because its two columns are interleaved.

## 4. Consistency

Before correction, verdicts, severities and confidences agreed between blocks and the synthesis table. After correction, `claims.json` was rebuilt from the registry and blocks and the synthesis table and Section 4 updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 | p. 5 says "of the same order"; other crystals and field directions differ | partly | answered in block; confidence High → Medium; verdict and Critical kept | — |
| D-05 | [14] onset does extend higher | yes: the sentence assigns the higher field to the zero-resistance criterion | none | — |
| A-02 | [15] does not treat zero resistance | yes | none | — |
| C-03 | p. 4 calls the curves guides to the eye; 5 K spectrum is flat | yes, but the abstract and p. 4 still conclude a common Tc | none | — |
| D-02 | constraint is stated and reduces covariance; fixed gaps fit worse | no, and the draft said the opposite of the second | block rewritten with the corrected test; Major kept, since the assignment of the surviving gap is not fixed | — |
| D-03 | two slope changes are visible by eye | yes | none | — |
| D-06 | a response plainly persists | yes | none; support rewritten | — |
| D-07 | Eq. (4) is named phenomenological; same form as [15] | yes: the conclusion "consistent" ignores the form dependence | none | — |
| E-01 | p. 5 lists anisotropy and surface response as open | yes: the hierarchy itself is still asserted | none | — |
| E-03 | the sentence is hedged and further study is called for | no | severity Major → Minor | p. 5, "Further microscopic studies of the surface electronic structure and surface density of states will be needed": no conclusion rests on the premise |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | All BTK recomputations used the 1D formula; the paper's curves are angle-averaged, so the stated Z values are right | B-07 rewritten; Z statements removed everywhere | group_B, group_D, 05, 06, claims | B-07 | yes: Contradicted (Minor) → Supported, High |
| 2 | RSS ratios from the same wrong model | B-05 and B-06 rewritten | group_B, 05, 06, claims | B-05, B-06 | B-06: Partially Supported (Minor) → Supported |
| 3 | "Data do not choose" between fixed and shrinking gaps, from the wrong model | corrected test reported | group_D, 06, claims | D-02, D-06, B-04, D-01 | no |
| 4 | D-04 confidence too high for a comparison across crystals | High → Medium | group_D, 06, claims | D-04 | confidence only |
| 5 | E-03 severity | Major → Minor; moved to minor points | group_E, 06, claims | E-03 | severity only |
| 6 | C-006 cited for a statement its abstract lacks | dropped from B-01 | group_B, citations, claims | B-01 | no |
| 7 | C-005 quotation did not cover B-01 | replaced by the Z = 0 sentence | citations | B-01 | no |
| 8 | Refs. [1–8], [18] had no entries | added as unverified (C-015 to C-023) | citations, 06 | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. Phases 00–02 pose questions and list claims and needed no change.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015 to C-023 (refs. [1–8], [18]), checked as records only; nothing in the findings rests on them. No Critical or Major finding and no Contradicted verdict rests on an unverified source. C-004, C-006 and C-009 were read as abstracts only; the others as arXiv versions, not the published ones.
