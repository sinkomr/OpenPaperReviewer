# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked by the network policy)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Barghi et al. (2014) | metadata | could not open | — | kept, marked unverified; no finding rests on it |
| C-011 | Shevitski et al. (2013) | abstract | could not open (value not in abstract) | — | kept, unverified; C-01 stays Cannot Evaluate |

Valid: C-001 to C-008, C-010, C-012 (10 sources). C-001, C-002, C-003, C-006, C-007, C-008, C-010, C-012 were reopened or opened as abstracts through OpenAlex in this phase; C-004 and C-005 were checked against the arXiv v1 texts read earlier. C-010 moved from metadata to abstract; C-012 (Soper) was missing from the table and was added. All 12 records match the registries (`verify_citations.py`). No source was misattributed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Topic 2 table, B-01, B-04 | shifts of g by site and loading | −0.06/−0.19 to −0.31/−0.45 to −1.56 (interstitial); −0.15 to −1.14 (surface); +0.06 to +0.56 (inside) | appendix scripts rerun | yes |
| B-02 | peak 4.0 → 3.0 → 2.25 | 4.00, 3.00, 2.25 | same scripts | yes |
| B-01 | missing amplitude "tens of per cent" at 1–3 wt% | about 13 % to 34 % | √(3.00/4), √(1.75/4) | no; reworded |
| B-05 | 7 % and 12 % of g; 1.0 % and 1.6 % of spacing | 7.5 %, 12.4 %; 0.95 %, 1.57 % | 0.23/3.07, 0.38/3.07; /24.17 | yes |
| B-06 | 3.23–3.31 Å above 2.7 MPa | 3.23–3.31 Å | read from Fig. 4 | yes |
| E-08 | hop rates at 50, 77, 150 K | 26–260, 1.3×10⁵–10⁶, 3×10⁸–10⁹ s⁻¹ | ν exp(−0.105 eV/kT) | yes |
| E-08 | barrier for 100 s: 0.2, 0.4 eV | 0.21–0.23, 0.42–0.45 eV | kT ln(ν × 100 s) | yes |
| E-01, Topic 5 | +25, −80, −73 meV | same | two-disk Lennard-Jones at r = 1.70 and 1.85 Å | yes |
| A-03 | 0.266 and 0.300 Å⁻¹ | same | 4π/(√3 d), d = 27.24 and 24.17 Å | yes |
| A-04 | 128 Å | 127.9 Å | √28 × 24.17 | yes |
| D-01 | 1201 Da | 1201 Da | (40 + 60) × 12.01 | yes |

## 3. Quotations

All 41 claim texts match the paper's text exactly (`build_claims.py --paper`). Source quotations in `citations.json` were compared with the opened abstracts and arXiv texts.

## 4. Consistency

`claims.json` was built from the registry and the blocks; no problem reported. The synthesis table was updated for B-02 and B-05 and for the source rows.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | Fits capture the peak; lower quality is stated | yes | none | — |
| B-02 | The expansion comes from model fits, not peak height, and the paper says inelasticity hinders reading the peak | no | severity lowered (Major → Minor) | §3.2, p.7 ("hinders the ascertainment of the bundle expansion by a direct assignment of the peak location"; Fig. 4 from fits): no conclusion rests on the cause of the weakening; the missing H2 term is rated under B-01 and B-04 |
| B-04 | Branches agree; interstitial H2 would bias g downwards; dilation is predicted | yes | none | — |
| B-05 | The percentages refer to the gap discussed just above | no | verdict Unsupported → Partially Supported, confidence High → Medium, blocked by B-04; severity kept Major | §3.2, p.7 (gap evolution, Fig. 4): answers the reading of the figures as gap growth, not the model bias in their size |
| B-10 | The earlier study's scattering data identify interstitials | yes | none | — |
| C-03 | The 2D simplification is called drastic and qualitative (§1, §3.3) | yes: conclusions still claim the origin | none | — |
| E-03 | Fig. 7 shows activation switching on with load; rigid loops show it | yes | none | — |
| E-05 | Thermal flexibility explains the larger σ | yes | none | — |
| E-06 | Larger gaps lower barriers, and Fig. 4 shows larger gaps | yes | none | — |
| E-07 | The video is cited as journal supplementary material | yes | none | — |
| E-08 | Metastability is defined on about 10 ns (§3.4); real chunks and defects restrict motion (§3.3) | yes, except that 0.105 eV is the rigid value | answered with evidence (flexible barrier not reported) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 rated Major | Minor; main problem I-2 removed, moved to minor points | group_B, synthesis, claims.json | B-02 | no (severity) |
| 2 | B-05 judged Unsupported although the figures hold for the fitted gap | Partially Supported | group_B, synthesis, claims.json | B-05 | yes |
| 3 | Size of the missing amplitude overstated | "roughly 13–35 %" | group_B | B-01 | no |
| 4 | Rigid barrier applied to 150 K without saying so | caveat added | group_E, synthesis | E-08 | no |
| 5 | Soper cited without a table entry and marked unread | C-012 added; wording in Topic 3 and P-11 | 01, 05, citations.json | none | no |
| 6 | [23] and [46] listed as unread | abstracts opened | ref_23, ref_46, synthesis, citations.json | E-03, C-01 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (the paper's statement on room-temperature hysteresis from chemisorption; no finding) and C-011 (graphene displacement values; C-01, Cannot Evaluate).
