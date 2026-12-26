# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Polyakov et al. (ref. 15) | abstract | error | misattributed | page range in the review's entry corrected to 1020–1029 (record); statement unaffected |
| C-009 | Liu et al. (ref. 40) | full_text | error | unsupported | the review presented 4.67 eV as that paper's HSE value and 4.03–4.67 eV as one set; 4.67 is quoted there from a work in preparation and the rest use PBE-optimised structures. Statement rewritten (C-07, I-1, ref_40); source kept |
| C-010, C-011, C-012 | refs. 8, 12, 27 | metadata | could not open (record only) | — | title-mismatch statements rest on the records; marked unverified |
| C-013 to C-020 | refs. 22–24, 32–35, 41 | metadata | could not open (not attempted beyond the record) | — | added to the table; marked unverified |
| C-021 | correction notice on ref. 47 | metadata | could not open (record only) | — | added; no claim depends on it |

Valid: C-001 to C-007 (7 sources). C-009 is valid after the correction. C-001, C-002 and C-009 were checked against the Phase 4 full-text copies (arXiv 2412.13987v2, 2205.04412v1, 2412.07576v1). The abstracts for C-003, C-005 and C-006 were fetched again from OpenAlex and hold the recorded statements. C-004 and C-007 were checked against the recorded quotation.

Record statements: the Crossref records for refs. 5, 8, 11, 12, 15 and 27 were fetched again. Each printed title differs from the title at the cited DOI, as the review says. The other entries the record script could not match on title were compared by eye with the printed titles and no further mismatch was found.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-08, I-1 | bulk vs present edges 0.06–0.12 eV | 0.06–0.12 | 4.50 − 4.44; 4.50 − 4.38 | yes |
| C-07, I-1 | expected edge about 4.2 eV | 4.2 | 4.5 − (4.8 − 4.50) | yes, as an estimate |
| C-07 | offsets γ − β | −0.25, −0.15, −0.14 eV | 4.13 − 4.38; 4.67 − 4.82; 4.55 − 4.69 | yes |
| B-05, I-4 | (200)β 5.9 Å, "within 4 %" of 6.2 | 5.94 Å; 4.2 % of 6.2, 4.4 % of 5.94 | 12.23 sin 103.8° / 2 | reworded to "about 4 %" |
| D-03 | [132]β to [201]β 46.7° | 46.7° | direct-lattice vectors, a, b, c, β as listed | yes |
| B-06 | [021]β at 90° to [201]β | 90.1° | same | yes |
| D-02, A-07 | [010]β variant needs (001) | yes | (100)β contains [010]β; the {100} plane containing [110] is (001) | yes |
| B-01 | Ga:O = 2:3 | 16:24 | 3/4 of 32 O and of 24 cation sites, less 2 vacancies | yes |
| C-02 | means about −29.37 and −29.48 eV | −29.38, −29.48 | values read from Fig. 2f | yes within reading error |
| E-01 | film of about 7 nm | 7.0 nm | 10¹⁶ cm⁻² / (8 / (8.26 Å)³) | yes |

Figure values checked on the page images: Fig. 2f, 2h, 2i; Fig. 1e labels r1 and r4 (both printed 1/4[110]); Fig. 3a–h.

## 3. Quotations

All 34 claim texts were compared mechanically with the paper's text: 30 exact, 4 matching as words only (C-05, D-02, E-01, E-04, because of symbols, footnote markers and ellipses), none missing. The quotations behind C-05 and D-02 were also read in the text and are correct.

## 4. Consistency

`claims.json` was built from the registry and the blocks; verdict, severity and confidence in the synthesis table were updated to match. No other differences were found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-08 (Critical) | The claim says "potential"; the edge is below the film values for β, α, κ and γ; literature β is 4.8–5.0 eV; bulk β at 4.50 still differs by more than the quoted ±0.02 eV | partly | answered with evidence; severity kept | — (no APB-free control anywhere in the paper; bulk (010) and (001) β differ by 0.10 eV in ref. 37; the cited 4.8–5.0 eV works are film studies by title) |
| D-02 (Critical) | Fig. 3a–d shows a structural route; inclined boundaries cannot be imaged edge-on in [110]; a possible pathway is a narrower claim that stands | partly | answered; severity kept | — (the claim and §3, p. 13 assert observed nucleation at APBs; a geometric possibility is not a narrower form of it, and B-06 is itself only partly supported) |
| A-03 | Fig. S3 simulations reject maghemite-type overlap | no | answered in block and I-5; severity kept | §2.1, p. 4 covers one family only, in material not supplied |
| A-05 | {100} is known for implanted γ; all patterns are reproduced (Table S4) | yes, I-3 | none | — |
| A-07 | The paper states the other reading itself | no | severity lowered Major → Minor | §2.1, p. 6 (option i) states the limitation; §3, p. 12 concludes {100} planes, which stands either way |
| B-02 | Face-sharing forces vacancies at boundaries and DFT favours the model | yes, B-02 and I-4 | none | — |
| B-03 | Model, image match and DFT together determine it | yes | none | — |
| B-05 | A β precipitate was simulated and rejected | yes | none | — |
| B-06 | Fig. 3b,d show the same chains | yes | none | — |
| C-03 | The conclusion only claims preference over random distributions | yes, I-6 | none; severity kept, since §2.3 and the abstract do not restrict the energetic claim that way | — |
| C-05 | Relaxation confirms stability (§2.3, p. 9) | no | verdict Unsupported → Partially Supported; severity lowered Major → Minor | §2.3, p. 9 establishes the relaxed arrangement; no abstract claim or conclusion is derived from the distortion, and the strain comparison (§3, p. 13) is argued from the boundary planes |
| C-07 | The two numbers do match | partly | answered in block; severity kept (headline claim standing only in a narrower form) | — |
| F-02 | The wording is an outlook supported by the whole study | yes, I-7 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. 40's γ gaps described without their structure basis; 4.67 eV is a quoted value | both bases and the β values given; comparison made through offsets | group_C, ref_40, 06, citations | C-07, C-08 | no |
| 2 | "When sample form is matched" overstated: a bilayer is not a bulk crystal; the cited 4.8–5.0 eV was not addressed | reworded and answered | group_C, 06 | C-08 | no |
| 3 | "Orientations follow from" oxygen continuity, and "§2.1 concludes" (001) is not created, stated too firmly | softened | 06, group_D | D-02 | no |
| 4 | A-07 severity | Major → Minor; moved from I-3 to section 4 | group_A, 06 | A-07 | severity only |
| 5 | C-05 verdict and severity | Partially Supported, Minor; former I-7 moved to section 4, I-8 renumbered I-7 | group_C, 06 | C-05 | yes |
| 6 | Fig. S3 test omitted from the synthesis | added | group_A, 06 | A-03 | no |
| 7 | "Within 4 %" | "about 4 %" | group_B, 06 | B-05 | no |
| 8 | Sources named in the review but missing from the citations table | C-010 to C-021 added | citations, 06 | — | no |
| 9 | Ref. 15 page range | 1020–1029 | citations, 06 | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its erroneous form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- Refs. 8, 12, 27 (C-010 to C-012): that their printed titles do not match the records at their DOIs.
- Refs. 32–35 (C-016 to C-019): that, by their titles, the cited 4.8–5.0 eV β values come from film studies. The verdict on C-08 does not depend on it.
- Refs. 22–24 and 41 (C-013 to C-015, C-020): named as not opened; no verdict depends on them.
- Ref. 47 correction notice (C-021): its existence only.
