# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Li et al., Nat. Electron. 2023 ([51]) | metadata | could not open | — | keep unverified; A-08 stays Cannot Evaluate |
| C-007 | Seo et al., Sci. Adv. 2020 ([28]) | abstract | could not open (abstract silent on the convex hull) | — | keep unverified; no verdict rests on it |

Valid: C-001 to C-005, C-008 (6 sources). `verify_citations.py`: 8 of 8 records match; titles it could not match in the reference text (C-002, C-004, C-005, C-008) agree by eye. Quotations of C-002 to C-005 and C-008 and those in the reference files matched the source text mechanically; C-001's matched by eye (a column and page break splits it); C-007's matched the OpenAlex abstract. [48] (text, Figs. 3 and 4) and [22] (Fig. 2b) were reopened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01, Ni balance | Fe-rich holds "up to about 1 Ni unless Ni-rich is almost pure Ni" | at least 0.14–1.0 | f = (5.38−n)/(6−n); pure-Ni Ni-rich: y = (1.94−(1−f)n)/f, n = 4–4.5 | no: inverted bound, corrected |
| E-02 | 10.3 µB/f.u. | 10.3 | V = 0.866×4.04²×9.75 = 137.9 Å³; 700×137.9e-24/9.27e-21 | yes |
| E-02, [22] | (not read before) | ≈10 µB/f.u. | ≈2 µB/Fe × ≈4.9 Fe | supports the verdict |
| B-06 | moment falls, no peak | yes, also per Fe | [48] Fig. 3e: 10/4.96 = 2.0; 7.1/3.44 = 2.1; higher again above x = 0.6 | yes |
| F-03 | 84, 140, 1.5 meV/f.u. | 84.5, 140.5, 1.5 | (4.743−4.574)/2; (7.228−6.947)/2; (6.947−6.944)/2 | yes |
| F-04 | T·S ≈ 0.30 eV/f.u. | 0.303 | 5.38×0.653 kB×1000 K | yes |
| C-07 | ≈630 meV | 630 | Fig. 6d: −0.72 to −0.09 eV | yes |
| F-02 | 1.62 µB | 1.62 | 8.83−7.21 | yes |
| Topic 7 | f×8.33 = 4.9–5.7; Ni-rich "about 4" | 4.9–5.7; 4.2–5.1 | (7−f×8.33)/(1−f) | partly; now "about 4–5" |
| G-04 | about 20–160-fold | about 12–155 | 500/40; 1550/10 | no: now "about 10–160-fold" |

## 3. Quotations

`build_claims.py`: 41 of 47 claim texts found exactly. A-01, A-04, B-01, C-02, D-02 and G-06 were not matched (two-column layout) and were checked by eye against the layout text: verbatim. Claim locations agree with the PDF pages. Quotations from the paper used in the Major-finding blocks were read against the text.

## 4. Consistency

Severities of A-01, B-06, C-01 and F-05 were changed in blocks, synthesis appendix and `claims.json` together. A-01 was also marked headline "no" in the registry, block and synthesis headline table. No other difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The paper says Ni enters the Fe-rich domains and departures from ideal Fe6GeTe2 are expected; DFT treats Ni on Fe(1)/(2) | no | severity lowered Major → Minor; headline yes → no | Sec. II, p. 3 ("deviations from an ideal Fe6 GeTe2 structure are to be expected"); Sec. VII, p. 10. The caveat is stated and the title writes (Fe,Ni)6−δ. The abstract's structural conclusion is carried by A-07 and B-05, so this body observation is not a headline claim |
| A-07 | Body hedges with "may" | yes | none | — |
| B-03 | Pre-edge division removes Ni but not Fe stripes; none on substrate; L2 reversal | partly | answered with evidence (supplement Sec. 2) | — |
| B-05 | [48] links the Fe-rich layer spacing to TC and the preserved domains to robust TC | partly | answered (inference, and TC high in single phase) | — |
| B-06 | An aside; elsewhere the paper states that moment falls with Ni | no | severity lowered Major → Minor | Sec. I, p. 2 ("decreasing overall magnetization"). The argument needs TC to stay high while moment falls, which survives correcting the sentence |
| C-01 | Flat A and rough B match the XRD disorder contrast | partly | severity lowered Major → Minor | Sec. IV, p. 6 ("also observed by XRD"); Figs. 2b, 4b. The assignment holds without the Fig. 4c match |
| C-07 | Broad feature from kz broadening (supplement Sec. 3) | yes | none | — |
| D-03 | Channels fixed by net spin balance, consistent with DFT | wrongly stated before | wording corrected; Major kept (no reversal) | — |
| E-04, E-05 | Abstract says DFT combined with ARPES | yes | none; ARPES does not resolve sites or show the dispersion | — |
| F-03, F-04 | Supplement says sampling is not exhaustive and gives a "possible mechanism" | partly | none: abstract and Sec. VI state it without that limit | — |
| F-05 | Offered only as a coincidence that "suggests" | no | severity lowered Major → Minor | Sec. VI, p. 10 ("This coincidence suggests"). The onset is experimental [48]; the energetic gap is rated under F-04 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said the printed XMCD formula divides each helicity ratio by the other's maximum; each is divided by its own (supplement Sec. 2) | statement removed | group_B, 05 | B-03 | no |
| 2 | Ni-balance bound inverted | restated as a lower bound | group_A, 06 | A-01 | no |
| 3 | Spin sign described as set with DFT, omitting net spin balance | both stated | group_D, 05, 06 | D-03, D-05 | no |
| 4 | Methods and synthesis said SR-ARPES was reproduced over samples (and "samples 3 and 4"), and that XPEEM lacked off-resonance controls | removed; pre-edge maps exist and show dichroism | 05, 06 | D-group, B-03 | no |
| 5 | [22] marked as not locating the comparison value | read Fig. 2b; added to E-02 | ref_22, citations, group_E | E-02 | no |
| 6 | Citation table: used_for lists incomplete or extra (C-001 listed A-06; C-008 omitted E-02) | updated | citations.json | — | no |
| 7 | G-04 range | 10–160-fold | group_G, 06 | G-04 | no |
| 8 | Severities and A-01 headline flag (section 5) | as above; Major findings renumbered I-1 to I-5 | blocks, registry, 06 | A-01, B-06, C-01, F-05 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 ([51]), the prior epitaxial Fe6GeTe2 statement (A-08, Cannot Evaluate); C-007 ([28]), the convex-hull statement (no verdict rests on it).
