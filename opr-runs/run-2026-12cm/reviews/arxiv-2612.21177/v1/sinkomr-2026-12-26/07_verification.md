# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Šmejkal et al., ref. 1 | metadata | could not open (not read) | — | kept as unverified; no finding rests on it |
| C-009 | P. Liu et al., ref. 4 | metadata | could not open (keyword search only) | — | as above |
| C-010 | Mazin et al., ref. 5 | metadata | could not open (not read) | — | as above |
| C-011 | Song et al., ref. 6 | metadata | could not open (not read) | — | as above |
| C-012 | Jungwirth et al., ref. 7 | metadata | could not open (keyword search only) | — | as above |
| C-013 | Alperin et al., ref. 48 | metadata | could not open: OpenAlex no open copy, arXiv title search none | — | E-04 kept at Medium confidence on a later paper's mention |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Record lookup: all 13 entries of `citations.json` matched; titles with markup (C-005, C-006, C-010, C-013) compared by hand. C-007 to C-013 were added in this phase.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06, asymmetry bound at (1-11), vertical [010] | 0.375 | 0.3749 | m along a*, a = 4.148, c = 6.71: abs(e_z.m_perp)/abs(m_perp); 0 at (101) | yes |
| C-06, asymmetry in Fig. 3b | about 0.6 | 0.60 (0.62 baseline subtracted) | (1950 - 480)/(1950 + 480) | yes |
| C-06, values read from Fig. 3c | 100 and 210 near +130; up to about 45 at zero | same | figure viewed at 350 dpi | yes |
| C-09, projection zero on (h0l) | k = 0 | k = 0 | e_z.m_perp = -(e_z.Ĝ)(m.Ĝ), zero for G in (h0l); Eq. (11) nonzero there unless h is a multiple of 3 | yes |
| B-02, eta from Pxy = 0.499 | 0.97, 0.96, 0.91 | 0.972, 0.964, 0.906 | (1 + Pxy/Pmax)/2 with Pmax = 0.528, 0.538, 0.614 | yes |
| B-02, Pzz - Pxx | 0.054, about 8 sigma | 7.6 sigma | 0.054/sqrt(0.005² + 0.005²) | yes |
| B-05, other orientations | 11%, d4 about 53% | f = 0.108; d4 0.534, d1 0.358 | solve Pyy = 0.946, then (a - b) = 0.091 x 1.105/0.572, a + b = 1 - f | yes |
| B-07, Im/Re | -0.036(9) | -0.036(9) | (-0.013 - 0.023)/(0.499 + 0.493) | yes |

## 3. Quotations

All 35 claim texts were matched against the paper's text by `build_claims.py`: 34 exact, C-04 matched on words only and checked by hand against Eq. (11). The C-002 and C-007 quotations were compared with the source text. The C-005 quotation did not support the statement attached to it (domain population) and was replaced by one that does.

## 4. Consistency

`claims.json` was built from the registry and blocks; no disagreement reported. The synthesis appendix was updated for A-06, C-09 and E-03.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-06 | The framework assumes sublattices related by symmetry (p. 2); filling-compensated ferrimagnets are not meant | partly | answered with evidence (ref. 3 places such magnets with ferrimagnets); confidence lowered to Medium; severity stays Major because the sentence and the Discussion classification need the condition added | — |
| C-06 | HPND data are uncorrected and in arbitrary units; signs of strong reflections agree | yes, in the strongest reading | none | — |
| C-09 | Measured points on k = 0 are nonzero, so the measured map's zeros are only the four planes | partly | answered with evidence (points are of the size of the null scatter; Fig. 3e vanishes there); confidence lowered to Medium | — |
| E-02 | The paper says balanced samples give zero (p. 3) and the correspondence runs one way (p. 5); the Introduction says "almost universal" | yes, in I-3 | none: the abstract's "general bulk probe" carries no prerequisite | — |
| E-03 | Domain engineering is a named step of the protocol, and a balanced sample is stated to give nothing | no | severity lowered Major to Minor | p. 3 ("the interference averages to zero in a balanced sample") and p. 6 ("The protocol of domain engineering, SNP and HPND mapping"): the requirement is built into the protocol; what is missing is a caveat on where domains can be imbalanced |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-02 block said McClarty et al. give the same result; they state a vanishing real part | Reworded | group_A.md | A-02 | no |
| 2 | Cited ref. 3 had not been read, though it addresses the A-06 premise | Read the passage; added C-007 | group_A.md, ref_classification.md, synthesis, citations | A-06 | no; confidence High to Medium |
| 3 | C-09 confidence High for a judgement resting on figure reading | Added the reply; Medium | group_C.md, synthesis | C-09 | no |
| 4 | E-03 severity | Major to Minor | group_E.md, synthesis | E-03 | no |
| 5 | E-04 implied the later paper corroborates field cooling and HPND | Stated what it says | group_E.md | E-04 | no |
| 6 | Summary called the orientation "stated geometry" | "the vertical axis the text implies" | synthesis | C-06 | no |
| 7 | Sources missing from the citations table (refs. 1, 3-7, 48); C-005 quotation off-topic; records of refs. 4, 5 unchecked | Added, replaced, checked | citations.json, 01, synthesis | — | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: refs. 1 and 4-7 (C-008 to C-012), only that they were not read for the A-06 premise; ref. 48 (C-013), E-04's account of the 1962 observation. No Critical or Major finding rests on an unverified source.
