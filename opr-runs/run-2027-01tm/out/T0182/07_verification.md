# Verification log

Done in a fresh context: yes
Web access: yes (arXiv copies opened earlier in the run, Crossref and OpenAlex; the publisher page was not retried)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Li et al., APS March Meeting abstract (2016) | none | could not open | — | stays unverified; no verdict of Contradicted and no Critical severity rests on it (E-02 is Cannot Evaluate) |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-014 (13 sources).

How checked: `verify_citations.py` matched 13 records and had no identifier for C-013; titles it could not match (MathML or shortened in the record) were compared by eye. Passages for C-001, C-002, C-004, C-007 and C-008 were re-read in the arXiv text copies (the automatic quote match fails on C-004, C-007 and C-008 only because of two-column layout). The abstracts for C-003, C-005, C-006, C-009 to C-012 and C-014 were fetched again from OpenAlex and each recorded quotation is in them.

## 2. Numbers

Figure values were measured again from the images embedded in the PDF and from 600 dpi page renders.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-2: Fig. 3(e) period | 0.52 ± 0.02 nm | 0.523 nm | 10 maxima, first to last 1359 px; 288.5 px per nm from ticks 1–5; 1359/9/288.5 | yes |
| D-02: arrow in Fig. 3(e) | about 0.5 nm | about 0.58 nm | 168 px / 288.5 | no, corrected |
| A-02, I-2: Fig. 1(g) period | 0.49 nm | 0.493 nm | 13 maxima; 1576 px / 12 / 266.2 px per nm | yes |
| A-02: arrow in Fig. 1(g) | not stated | 0.54 nm | 145 px / 266.2 | added |
| D-02: line in Fig. 3(d) | about 3.6 nm; image diagonal 4.4 nm | 3.58 nm; 4.43 nm | line end points over the 1 nm bar (162 px); √(4.0² + 1.9²) | yes |
| D-02: span of Fig. 3(e) | 5 nm | 5.08 nm | 1465 px / 288.5 | yes |
| D-02: period seen in image 3(d) | 0.41–0.47 nm | 0.41 nm along the line direction; 0.47 nm cell sides | spectrum of sampled lines; rhombus sides in pixels | yes |
| A-02: period seen in image 1(c) | about 0.44 nm | 0.446 nm (line), 0.45–0.46 nm (2D transform) | 2 nm bar = 134 px | no, corrected to 0.45 nm |
| A-01, A-02: line in Fig. 1(c) | about 5.1 nm | 5.2 nm | 349 px / 67 | no, corrected |
| A-01: step in Fig. 1(f) | 1.1 nm | labelled "~1 nm" | read from the panel's axis and label | no, corrected |
| A-06: atoms per cell | 1.27e15 cm-2 for two; 6.54e14 is 1.03 | same | (√3/2)(0.427 nm)² = 0.1579 nm²; 2/1.579e-15 | yes |
| A-06: covered fraction, 1 BL RT | 0.45–0.50 | 0.40–0.53 | threshold at 30–70 % between background and island brightness | roughly; restated as 0.4–0.5 |
| A-06: covered fraction, 200 K and 150 K | about 0.6 | 0.55–0.73 | same method | roughly; restated as 0.6–0.7 |
| A-06: covered fraction, 0.5 BL | about 0.35 | 0.32–0.44 | same method, Fig. 2(c,d) | yes; range restated as 0.3–0.45 |
| D-07: triangle sides, Fig. 3(c) | "compatible" | 5.5 nm (substrate), 6.2 nm (bismuthene) | pixels over the 5 nm bar | added |
| C-08: rate ratio | twelvefold | 11.7 | 0.7/0.06 | yes |
| E-03: mismatch | about 7 % | 6.6 % | (0.454 − 0.426)/0.426 | yes |
| A-01: quintuple layer | c/3 = 1.015 nm | 1.015 nm | 3.045/3, c from C-001 | yes |
| C-10: bulk repeat | 0.394 nm | 0.394 nm | 0.159 + 0.235 | yes |

## 3. Quotations

All 37 claim texts were matched against the paper's text by `build_claims.py`: 35 exactly, E-03 and E-04 as words only (symbols in "Sb2Te3" and "β"), none missing. Both were read against the text and agree.

## 4. Consistency

Verdicts, severities and confidences agreed between blocks, synthesis table and `claims.json` before this phase. `claims.json` was rebuilt after the corrections. The headline list in `00_extraction.md` (nine items) is wider than the six headline flags in the registry; the registry follows the title and abstract, and was left as it is. E-04 is the closing sentence of the Conclusions but is not in the abstract, so it stays a non-headline claim.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-07 (Critical) | The body only says a correspondence "suggests" propagation; the marked feature matches in size and shape; other dark patches are visible on the bismuthene | partly | answered with evidence; Critical kept | — . The abstract says such defects "were identified throughout". The marked triangle runs off the image edge, the other patches are unmarked, and nothing ties any of them to a substrate defect. What is left ("one faint feature") keeps neither "substrate-induced" nor "throughout", so no narrower form of the claim stands. That the statement is secondary and absent from the Conclusions does not change the rubric's headline test; the synthesis now says both |
| A-06 | A slip in the definition; all coverages are nominal and relative comparisons hold | yes | none (Major) | — . B-04 states an absolute minimum of 0.5 BL, and about half-covered surfaces at "1 BL" fit the quoted density being one atom per cell |
| B-04 | The value is "approximately" and coalescence is visible | yes | none (Major) | — . Coalescence stands; the minimum and the onset of bismuthene do not |
| C-08 | Both rates are stated in Sec. II, the Fig. 3 row labels and Sec. III | yes | none (Major) | — . Sec. IV attributes the change from RT to 150 K to temperature alone, so the stated rates are ignored in the conclusion; RT to 200 K at one rate shows shape only |
| D-01 | Heights are about 0.5 nm at all temperatures and (d) is called representative | yes | none (Major) | — . No 200 K lattice image; height does not show a lattice |
| D-02 | The image itself shows a spacing near 0.43 nm; the profile axis is a plotting error and (d) may be a crop | partly | answered with evidence (crop allowed for); Major kept | — . The image gives 0.41–0.47 nm depending on how it is read, so the stated value still needs the corrected profile; it is the only film lattice constant behind the matching claims |
| D-03 | Common island orientation and hexagonal lattice imply registry | yes | none (Major) | — . Orientation does not fix the spacing; no substrate in (d) |
| D-04 | The paper admits the blurred boundary and still sees matching rows | yes | none (Major) | — . No period or phase is given for either side |
| D-05 | Flat van der Waals growth gives a sharp interface | yes | none (Major) | — . STM does not see the buried interface |
| E-04 | Sec. I says Bi on related tellurides and selenides is "naturally governed by vdW interactions", and "can be considered" is hedged | yes (C-006) | none (Major) | — . The sentence says "these results establish"; topography does not probe coupling, and the passage in Sec. I concerns other substrates and does not answer the cited hybridization |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-04 was Contradicted on a study of MBE films; the paper's samples are cleaved bulk crystals, so the source does not rule out the claim | Unsupported, confidence Medium; severity stays Minor | group_A, synthesis, ref_47, claims.json | A-04 | yes: Contradicted to Unsupported |
| 2 | C-05 was High confidence with refs. [25] and [32] read only as abstracts | confidence Medium | group_C, synthesis, claims.json | C-05 | no (confidence only) |
| 3 | Step in Fig. 1(f) given as 1.1 nm | about 1 nm | group_A, extraction | A-01 | no |
| 4 | Substrate image period 0.44 nm, "image agrees"; line 5.1 nm | 0.45 nm, 5–7 % high; 5.2 nm | group_A, extraction, methods | A-02 | no |
| 5 | Arrow in Fig. 3(e) given as about 0.5 nm; length mismatch stated without the crop possibility | 0.58 nm; crop possibility stated | group_D, synthesis, methods | D-02 | no |
| 6 | Covered fractions narrower than the threshold range supports | restated ranges | group_A, synthesis, extraction, methods | A-06 | no |
| 7 | D-07 did not mention the clipped triangle, the unmarked patches, the body's hedge or the secondary role of the claim | added | group_D, synthesis | D-07 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (E-02, and the note in Sec. 4 and Sec. 6 that earlier growth on Sb2Te3 could not be checked).
Also not verified: ref. [57] (C-10 says it was not read); the supplement; the published journal version; the Fourier analysis of Fig. 3(c) reported in D-04 was not repeated.
