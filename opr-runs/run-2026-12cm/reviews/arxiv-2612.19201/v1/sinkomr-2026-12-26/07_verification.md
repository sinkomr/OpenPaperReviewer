# Verification log

Done in a fresh context: yes (same model as Phases 1 to 6)
Web access: yes (some hosts blocked)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Zhang and Ma 2025 | full_text | error | unsupported | patched: the 30 Mohm device contains carbon-fibre-filled films; F-02, I-2 and ref_32 reworded |
| C-006 | Merindol and Walther 2017 | metadata | could not open | none | kept, marked unverified |
| C-007 | Diaz and Felix-Navarro 2004 | metadata | could not open | none | kept, marked unverified |
| C-009 | ISO 13314:2011 | none | could not open | none | entry added, unverified |
| C-010 | ISO 7743:2017 | none | could not open | none | entry added, unverified |

Valid: C-001, C-002, C-004, C-005, C-008 (5 sources). Quotations were rechecked in the arXiv copy (C-001, text search) or by page fetch (C-002, C-004, C-005). C-008 (ref 21 correction) was cited without an entry; added from its Crossref record. The record lookup matched C-001 to C-007 (C-007 title compared by hand: the record adds a subtitle).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | 3.8 MPa | 3.77 | 60.65 x 76.2 / 1227 | yes |
| B-02 | factor 1.7-2.3 | 2.26, 1.77, 1.93 | kL/A over E for alpha, beta, gamma | yes |
| B-02 figure | strain end about 0.13 | about 0.13 | Figs. 2k, 3k-o, 4g-k, S2m-n, S3a-e | yes |
| D-02 | 11.7 % vs 7.1 % | 11.7, 7.1 | 0.801/0.717; 0.585/0.546 | yes |
| D-02 | 0.26 MPa | 0.26 | a from (a+0.585)/(a+0.463)=1.169 | yes |
| E-02 | 0.0135, 0.0129, 0.0115 MPa/day | same | 0.404/30; 0.193/15; 0.172/15 | yes |
| F-02 | 4.7-fold | 4.7-4.8 | 292/62 (292/61) | yes |
| F-02 | 14 and 1.8 pF | 13.5, 1.75 | eps0 A/(g + t/eps) | yes |
| F-02 | 24 to 180 Gohm | 23.6 to 182 | 1/(2 pi 0.5 C) | yes |
| F-04 | 4.26 nW | 4.26 | 0.292^2/2e7 | yes |
| B-08 | 0.52, 0.80, 1.54 | 0.518, 0.801, 1.535 | -ln(E ratio)/ln(rho ratio) | yes |
| F-08 | about 390 mV | 392 before drift | 20 + 400 x 0.931 | yes |
| G-02 | 80 % | 80.3 % | 1 - 101/512 | yes |
| G-06 | 18.7 %, 4.7 % | 18.7, 4.7 | 814/1001; 1.271/1.333 | yes |
| B-03 | 13.4 %, 16.3 % | same | 30.32/35.01; 26.23/31.34 | yes |

## 3. Quotations

All 42 claim texts were matched mechanically: 39 exact. A-02 and B-11 match apart from a page break and a line-broken dash, and H-01 is interrupted by footnotes; all three were checked by hand and are verbatim. F-03 is worded as in the listing abstract and, apart from capitalisation, as on p.18.

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | E is a homogenised nominal value and only relative change matters | yes (B-01 judged separately) | none | — |
| B-06 | Stiffening is known elsewhere; the novelty is the density decrease (Fig. 1b caption) | partly | answered with evidence: drying also lowers mass [C-002] | — |
| D-02 | The model is first order and idealised (pp.7, 18) | yes: a fidelity caveat does not explain predictions that exceed the input ratio | assumption on G stated | — |
| E-02 | Visual closure, bridging and the killed control exclude passive causes (p.11) | yes: none excludes continued growth of an undamaged specimen | none | — |
| E-03 | p.10 says only "suggests" | yes | none | — |
| E-06 | Stiffness did not change and later rose, so the specimen had not finished evolving (pp.10-11) | partly; p.11 itself cites advanced maturity | kept; alternatives reworded | — |
| E-07 | Water would soften, so the rise after rewetting is biological | no | answered: credited to the paper; viability and scatter remain open | — |
| F-01 | Load-synchronous signal, silent killed control | yes (F-02) | none | — |
| F-02 | Silicone and killed controls, load maximum, force-voltage relation (p.17); parasitic capacitance could explain the waveform | no: the load-step bound applies to any linear source, so it cannot contradict triboelectricity in particular; the silicone trace is also one-signed | verdict lowered Contradicted to Unsupported; severity stays Major | p.17 and Fig. S3m: a conductive-filled device of the same architecture produces a load-synchronous signal, so a triboelectric source remains possible but is not shown for the living device |
| F-04 | p.13 says "apparent peak-to-peak" and that power is low, for sensing only | no | severity lowered Major to none; verdict raised to Supported; abstract wording kept as a minor point | p.13: the claim as quoted is the apparent value (0.292^2/2e7), and the paper draws no supply-power conclusion from it |
| F-05 | p.19 records that current was measured | yes: no data shown | listing-abstract statement corrected | — |
| F-06 | The claim says only "rather than solely" fungal activity (p.12) | yes: the substitute does not test the living device's source | none | — |
| G-01 | Artifacts and need for receiver validation are stated (pp.16, 18) | no | answered: the abstract still claims transmission, so Major stays | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-02 Contradicted rested partly on arguments that do not single out triboelectricity | Unsupported; block and I-2 rewritten | group_F, 06, 05 | F-02 | yes |
| 2 | F-04 rated Major although the quoted claim states "apparent" | Supported, no severity | group_F, 06 | F-04 | yes |
| 3 | 30 Mohm optimum attributed to a plain TPU/PLA device | carbon-containing device | group_F, ref_32, 06, citations | F-02 | no |
| 4 | "The listing abstract omits this sentence" was false | it keeps "electrical output ... growth, damage, and recovery" without current or power | group_F | F-05 | no |
| 5 | Water uptake offered as a cause of stiffening, against the review's own moisture benchmark | reworded | group_E, 06 | E-07 | no |
| 6 | Defence passages missing | added | group_B, group_D, group_G, 06 | B-06, D-02, G-01 | no |
| 7 | Sources without citation entries | C-008 to C-010 added | citations, 06 | none | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the C-003 device as plain TPU/PLA.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 and C-007 (the paper's refs 1 and 31; only the statement that they could not be read), C-009 and C-010 (ISO standards, named as not opened). No verdict or severity rests on any of them. C-001 was read as a preprint.
