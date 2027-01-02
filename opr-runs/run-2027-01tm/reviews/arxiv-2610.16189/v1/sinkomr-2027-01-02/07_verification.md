# Verification log

Done in a fresh context: yes
Web access: yes (record lookups run in this phase; source texts were read from the copies fetched in this run)

## 1. Sources

No source has the result error or could not open among those a Critical or Major finding or a Contradicted verdict rests on.

Records: `verify_citations.py` matched all 11 (C-006 matched once the author was written as Meilin Han).

Text re-read in this phase for C-001, C-003, C-004, C-008, C-011 (full text) and C-006 (abstract): the recorded quotations and the statements attached to them agree. C-002, C-005 and C-007: the recorded quotation was compared with the statement it supports; the source was not re-opened (no Critical or Major finding rests on it).

Valid: C-001 to C-008 and C-011 (9 sources). Not checked beyond the record, status unverified: C-009, C-010.

Access limits kept as recorded: abstract only for C-002, C-005, C-006, C-007; supplement of C-008 not read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-01, F-02 | β 0.594, γ 2.31, δ 4.83 | same | 1/(1+0.14×4.89); 0.594×3.89; 1+2.3/0.6 | yes |
| A-04 | a −0.26%; V 126.42, 125.47 Å³; −0.75% | same | 0.015/5.676; 0.866×a²×c | yes |
| B-04 | 760 times, 63 times | 762, 63 | 16000/21; (30000−16500)/(234−21) | yes |
| B-04 | Ioffe-Regel 0.4-1.6 mΩ cm | 0.41-1.6 | 3π²×4108 Ω/(k_F²×3 Å) | yes |
| A-05 | −1.34%, +0.57%, 5.503 Å | same | table values | yes |
| E-05, F-01 | n about 0.96 (2-6 T) | 0.96 | ln(207/72)/ln 3 | yes |
| D-08 | width about 8 K at 1 and 4 T | about 8 K | Fig. 4c re-read | yes |
| E-08 | Fig. 5e at θ = 1: 0.3-0.7 | 0.2-0.7 | panel re-read at 900 dpi | no, corrected |
| E-08, synthesis | Fig. 5f high field about 0.33 at θ = 1 | 0.33 | panel re-read at 900 dpi | yes |
| C-05 | c-axis never above in-plane | c-axis slightly above below about 180 K | Fig. 3b re-read at 600 dpi | no, corrected |

## 3. Quotations

All 51 claim texts were matched against the paper's text: 46 exactly. C-06, D-02, D-03, D-06 and E-05 were not matched because of symbols or a page break; all five were checked by hand against the layout text and are verbatim apart from symbol rendering.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; the synthesis table was updated for the changed claims. The Group C verdict tally was updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-10 (Critical) | High-field peak is single, n is near 1 and curves overlap | yes: broadening or a crossover gives the same | none | — |
| E-01 | The source's own figure caption says n > 2 indicates first order | no | answered: noted in the block; context still dropped | — |
| E-03 | Minima sit exactly at the transitions and stay above 2 | yes | none | — |
| E-04 | n on the T_S line is constant, as stated | partly | severity Major to Minor | Abstract and Conclusions (p. 1, p. 8) do not use n(T_S,H); the first-order SRT of Mn3Sn rests on hysteresis (p. 2-3, Fig. 2e inset), so no conclusion changes |
| E-05 | n at the peak falls to about 1 at high field | yes | none | — |
| E-07 | The overlap is visible in Fig. 5f | yes | none | — |
| E-08 | A different but consistent reference temperature leaves the shape comparison intact | partly: Fig. 6b values depend on it | none | — |
| E-09 | Eq. (5) defines the dispersion | yes: θ, fields and mean curve are not given | none | — |
| G-02 | The change at θ = 1.3 follows the visible change of shape | yes | none | — |
| G-03 | The lines come from measured anomalies | yes | none | — |
| C-04 | The authors' own undoped crystal shows no second transition | only briefly | answered with evidence (added to I-2); verdict kept | — |
| C-05 | The c-axis response rises 50-fold and passes the in-plane one | no | verdict Contradicted to Partially Supported; Major to Minor | Fig. 3b: c-axis slightly higher below about 180 K and gains more on cooling; Conclusions (p. 8) do not rely on c-axis dominance |
| C-10 | The anomaly is the only lower-temperature transition and is hysteretic | yes | none | — |
| C-12 | Substitution does change volume and disorder | yes: neither is tested against other causes | none | — |
| A-06 | Substitution on the 6h site breaks symmetry locally | yes | none: stated in Abstract and Conclusions without the local qualifier | — |
| B-04 | The values are direct measurements | yes | severity Major to Minor | Conclusions (p. 8) and Abstract state no resistivity value and the magnetic and entropy results do not use it |
| B-05 | It is offered as an attribution, and disorder scattering is ordinary | yes | severity Major to Minor | Conclusions (p. 8) do not carry the density-of-states explanation; the T_S statement is judged separately (C-12) |
| F-01, F-02 | The exponents are a supplementary characterisation | yes | severity Major to Minor (both) | Abstract (p. 1) and Conclusions (p. 8) do not use the exponents or the Widom check, so they stand without them |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "c-axis response never exceeds the in-plane one" was false below about 180 K | Text corrected and claim re-judged | group_C, 06, claims.json | C-05 | yes |
| 2 | "Contradicted" for spin-glass suppression was too strong: no 40 K upturn, split opens near 210 K | Unsupported | group_C, 06, claims.json | C-09 | yes |
| 3 | Fig. 5e range at θ = 1 misread | 0.2-0.7 | 00, group_E, 06, claims.json | E-08 | no |
| 4 | Severity did not meet the Major test | Minor | groups B, E, F, 06, claims.json | B-04, B-05, E-04, F-01, F-02 | no |
| 5 | Source's caption wording omitted | Added | group_E, ref_10 | E-01 | no |
| 6 | Reference strings lacked titles | Titles added from records | citations.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (that a published version exists; metadata only) and C-010 (the checklist item and Phase 5 remark on the M(H) protocol, marked as unverified judgement; no verdict rests on it). The textbook statement that a conjugate field rounds a ferromagnetic transition (E-10) has no source checked; E-10 does not depend on it alone.
