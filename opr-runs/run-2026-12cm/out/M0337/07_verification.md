# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Outside sources cited in phases 1 to 6 are all in `citations.json` (refs. 12, 20, 23, 24, 25, 28, 30, 31, 39, 47, 49). Records were looked up with `verify_citations.py`: 11 of 11 match (titles of C-002, C-008, C-010 and C-011 compared by eye).

No source was found in error and none that the review cites could not be opened. Ref. 40 (the Supplemental Material) was not obtained; no statement is attributed to its content.

Valid: C-001 to C-011 (11 sources).

Re-read in this phase:

- C-001 (Lygouras et al., arXiv v1, text). Confirmed: dispersive crystal-field excitons; hardening and broadening in the incommensurate state; splitting with modes near 0.8 and 2.3 meV; 27 fitted parameters including one set of nine CEF parameters, with separate widths at 10 K and 0.2 K, fitted to the 11 meV data of both temperatures together. The incommensurate spectra were not part of the RPA fit. The preprint also states that three perceptible levels alone cannot fix nine CEF parameters.
- C-002, C-003, C-004, C-009, C-010: quoted passages or searches rechecked in the preprint text.
- C-005 to C-008, C-011: abstracts re-read through OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | printed form peaks at 0.439 R = 3.65; ratio 4 gives 10.4 at 15.5 K | 3.65; 10.36 at 15.48 K | C = R x² r e⁻ˣ/(1+r e⁻ˣ)², x = Δ/kBT, Δ = 4 meV, r = 1 and 4 | yes |
| A-05 | saturation 5.76 (r = 1), 13.38 (r = 4); with R ln 2 added 7.5, 14.0, 17.9 at 10, 20, 40 K; no form gives the curve (0.45, 1.75, 3.8 at 10 K) | same (7.51, 13.96, 17.88; 0.45, 1.75, 3.77) | S = R[ln(1+r e⁻ˣ) + x r e⁻ˣ/(1+r e⁻ˣ)], r = 1, 4, 9 | yes |
| B-03, C-03 | 15 K: about 4.0 at H = 0.5 and 4.2 to 4.3 at H = 1; calculated 3.98 to 4.14 | data 3.95–3.98 and 4.18–4.25; calculated 3.98 to 4.12 | colour values of the Fig. 3(a) panel images mapped to the colour bar, column average, peak and centroid | yes, within ± 0.07 meV |
| B-05, C-03 | 5 K: 4.2 to 4.65 observed; calculated dispersion 0.30 | 4.19 to 4.60–4.65; calculated 4.31 to 4.60 | same, Fig. 3(b) | yes |
| B-03 | (1,1/2,0) is not an N point | not equivalent | body-centred cell: N is (0,1/2,1/2); the difference (1,0,−1/2) is not a reciprocal-lattice vector | yes |
| C-04 | shifts of 0.43 and 1.16 meV | 0.435 and 1.155 | Δ0/2 with Δ0 = 0.87 and 2.31 | yes |
| C-01, Topic 2 | maximum 8.5 at 15.7 K; S(80 K) = 18.7 | 8.47 at 15.7 K; 18.70 | five doublets at 0, 2.51, 4.06, 4.44, 6.78 meV | yes |
| A-04 | mean of four levels 4.45 meV | 4.45 | (2.51+4.06+4.44+6.78)/4 | yes |
| B-06 | 0.30 ± 0.14 meV | 0.297 ± 0.137 | 1.657 − 1.36; √(0.11² + 0.082²) | yes |

## 3. Quotations

All 30 claim texts were matched by `build_claims.py`: 24 exact, 1 as words only (C-08, subscripts) and 5 not found (A-03, A-04, B-01, B-08, C-04). The five and C-08 were checked by hand against the text and page images. They differ only through the displayed equation, the Δ glyph, line-break hyphenation or page and column breaks. The registry's reference list for D-01 included ref. 49, which the quoted sentence does not cite; corrected.

## 4. Consistency

No claim differed between scrutiny block, synthesis table and `claims.json` before the change to D-01. After it, `claims.json` was rebuilt from the blocks and the synthesis table updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The sentence is hedged ('mainly', 'largely'), concerns itinerant systems in general, and claims no priority; a preprint and a powder study do not make a field explored | in part | verdict lowered from Contradicted to Partially Supported, confidence High to Medium; severity kept Major | p.2, the gap sentence: its hedges mean it is too broad rather than false. The finding stays Major because the paper's case for what it adds has to be restated: it does not say that the same phase evolution was reported for this compound |
| C-04 | Note 4 of the SM shows the rejected fit; the statement is about the PM parameter set, and C-001 fitted neither PM data alone nor the 5 K phase | yes, apart from the SM note, now added | none; verdict Cannot Evaluate, Major kept | — |
| C-05 | Fitted values are in Table S2, and the two-set model reproduces all spectra | yes: a good fit shows sufficiency, not need | none; Partially Supported, Major kept (headline claim narrowed) | — |
| C-06 | The body says 'likely', and rests on nesting, RKKY-like exchange and band reconstruction | yes; the unhedged wording on p.2 added | none; Partially Supported, Major kept | — |
| D-03 | Itinerant involvement is shown by sign-changing exchange and the nesting vector (p.5), whatever the CEF mechanism | in part | answered in the block: the exchange result is earlier work's (C-001) and the CEF role is not established; Major kept | — |

No Critical findings.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-01 rated Contradicted on a hedged, general sentence | Partially Supported, confidence Medium; defence and narrower statement written | group_D.md, ref_20, 23, 24, 25, 49, 06_synthesis.md, claims.json | D-01 | yes |
| 2 | Wording could be read as saying C-001 modelled all three phases with RPA | stated as paramagnetic and commensurate data | group_D.md, 06_synthesis.md | D-01 | no |
| 3 | C-04 did not mention the unread SM note or C-001's non-uniqueness statement | added | group_C.md, 06_synthesis.md | C-04 | no |
| 4 | C-06 did not cite the unhedged wording on p.2 | added | group_C.md | C-06 | no |
| 5 | D-03 did not answer the exchange-mediation reply | added | group_D.md | D-03 | no |
| 6 | Fig. 2(d) against Fig. 3(a) difference lacked the possible cause | caveat on incident energy and integration added | group_C.md | C-03 | no |
| 7 | Registry listed ref. 49 under the D-01 quotation; C-006 note did not say the metal identification is from general knowledge | fixed | 02_claims_registry.md, citations.json | D-01 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-005 to C-008 and C-011 were read as abstracts, C-009 and C-010 in part as preprints; that fcc Pr, Pr3Tl and Pr are metals is general knowledge and not stated in the abstracts of C-006 and C-007.
