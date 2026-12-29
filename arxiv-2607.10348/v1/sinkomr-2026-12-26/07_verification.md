# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Dalmas de Réotier and Yaouanc 2011 (Ref. 16) | metadata | could not open (Phase 4 search for an open copy logged) | — | stays unverified; the verdicts that mention it (E-01, E-03, E-04) rest on the paper's own text and figures |
| C-012 | Sonier, Brewer and Kiefl 2000 | metadata | could not open | — | stays unverified; checklist items P-12, P-13 marked as unverified judgement |
| C-013 | Bianchi et al. 2008 (Ref. 17) | metadata | could not open (not opened) | — | entry added: the review named it but had not listed it; nothing rests on it |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-011 (9 sources). Each recorded quotation was found mechanically in the downloaded preprint text. For C-002 the values 43 T (x = 0.12) and 77 T (x = 0.32) and the two compositions were re-read in the text.

Record lookup (`verify_citations.py`): 11 of 11 records then listed match; C-013 was checked separately and matches. Titles of C-002, C-003 and C-009 differ from the record only in markup or capitalization. C-001 carries a published correction (doi:10.1038/ncomms4058) that Phase 4 had recorded as "no notices"; the publisher page returned HTTP 503 and Europe PMC has no copy, so its content is not known. No Critical or Contradicted finding rests on C-001; F-03 (Major) uses its SC2 doping range only as context.

## 2. Numbers

Figs. 2 and 3 are vector graphics, so the marker positions were extracted from the PDF (pdfplumber) and calibrated on the axis frames. This replaces reading by eye.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, group D table, 4–16 K maxima | 3 T (4–10 K), 2 T (12–16 K) | same | sqrt(σ² − σ(28 K)²) from extracted markers | yes |
| D-02, 18–22 K | no local maximum | same: 18 K .349, .266, .247, .208, .172, .067 | as above, 0.1 to 8 T | yes (entries within 0.007) |
| D-02, 1 T minus 2 T at 18 K | 0.019 | 0.019 | .2657 − .2467 | yes |
| D-02, 16 K height over 1 T | 0.015 | 0.015 | .3248 − .3098 | yes |
| D-02, dashed line at 18 K | about 1.2 T | about 1.3–1.4 T | rendered Fig. 3(f) | no: changed to about 1.3 T |
| D-01, "one grid step" | no continuous shift shown | peak positions 3.5, 3.6, 3.5, 2.9, 2.2, 2.0, 1.7 T at 4–16 K | parabola through highest point and neighbours | no: see section 5 |
| F-01, reduced field | 0.04 | 0.040 | 3/75 | yes |
| F-01, Zeeman energy and gap scale | 0.17 meV, 3.6 meV, 5 % | 0.174, 3.59, 4.8 % | µB·3 T; 1.76 kB·23.7 K | yes |
| E-04, ratio of field scales | about nine | 9.4 | 75/8 | yes |
| B-04 refit | k = .0555(19), .0545(10); σnm = .090, .158 | same | unweighted fit of Eq. (1) | yes |
| C-03, linear subtraction | .36 … .15 | same | σ(4 K) − σ(28 K) | yes |

## 3. Quotations

All 25 claim texts were matched with `build_claims.py --paper`: 11 exact, 9 as words only, 5 not found (B-04, C-02, C-03, E-04, F-01). The five were checked by hand against the text; each is verbatim, split by figure text, a page break or hyphenation. Page locations of the main quoted passages were checked page by page.

## 4. Consistency

`claims.json` was built from the registry and blocks; no differences were reported. The synthesis table was updated for D-01 and E-02.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (I-1) | The data do show the shift: 3 T at 4–10 K, 2 T at 12–16 K, with the neighbouring points moving steadily; the part above 16 K is a separate statement | no | verdict raised to Supported (was Partially Supported, Major) | Fig. 2(b)–(e), p. 3, and Fig. 3(f), p. 4: the maxima move down over 4–16 K. The claim as quoted gives no temperature range; its end point is D-02, so keeping both counted one defect twice |
| D-02 (I-1) | The dashed line is a guide and "near Tc" is loose; the ridge fades on warming | partly | none; verdict and Major kept | No passage answers it: plotted data show no maximum from 18 K (0.76 Tc) and the line runs to 23.5 K. Major rather than Minor because an abstract statement on the temperature evolution must be narrowed; a close call, as the 4 K results do not depend on it |
| E-02 (I-2) | The fields were called "representative", and only 60 and 75 T are named; 75 T stands for the SC2 regime | no | verdict lowered from Contradicted to Partially Supported; Major kept | p. 3, "fixed to representative experimental values, namely Hc2 = 60 T … and Hc2 = 75 T": holds for the two named values. It does not cover Hc2,2 = 8 T, which makes the peak |
| E-03 (I-2) | The non-monotonic data plainly differ from SC1; the microscopic reading is left open | yes | none | p. 3 leaves the interpretation open, but the conclusions state the data "require a two-component description" with no single-component fit |
| E-04 (I-2) | The model is declared phenomenological | yes | none | p. 3 caveat; the conclusions still draw a Zeeman strength from R |
| F-01 (I-3) | The abstract says only "consistent with" | yes | none | The conclusions call it the most natural interpretation, with a "strongly enhanced Zeeman response" |
| F-03 (I-4) | The samples are offered as representative compositions | yes | none | No passage shows that one composition stands for a dome |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-01 said no continuous shift is shown | verdict and text revised; summary, strengths, I-1, tables updated | group_D.md, 06_synthesis.md, claims.json | D-01, D-03 (wording) | yes: D-01 to Supported |
| 2 | E-02 judged Contradicted although the sentence holds for the two values it names | narrower statement given | group_E.md, ref_11.md, 06_synthesis.md, claims.json | E-02 | yes: E-02 to Partially Supported |
| 3 | Dashed-line position at 18 K | 1.2 T changed to about 1.3 T | group_D.md, 00_extraction.md | D-02 | no |
| 4 | Correction notice on Ref. 4 missed | recorded | ref_4.md, citations.json, 06_synthesis.md | — | no |
| 5 | Ref. 17 named but not in the citations table | C-013 added | citations.json, ref_17.md, 06_synthesis.md | — | no |

Final sweep: no source was marked as an error, so none remains in use; a search of the phase files found no remaining "Contradicted" for E-02.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (the form and validity range of the model behind Eq. (4); the range is taken from the paper's own statement); C-012 (benchmark for checklist items P-12, P-13); C-013 (none). The content of the correction to C-001 is unknown.
