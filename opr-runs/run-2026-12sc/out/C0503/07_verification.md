# Verification log

Done in a fresh context: yes
Web access: yes

Scope: source records were looked up again with `verify_citations.py`; quotations and statements were checked against the copies of the sources downloaded for this review (converted text), not fetched again.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Borzenets et al., arXiv:1109.0769 | full_text | error | unsupported | statement narrowed: the source observes phase diffusion in underdamped graphene junctions, with the switching current at least 70% of the true critical current in its range; it does not show suppression at E_J near k_B T |

Valid: C-001 to C-009 (9 sources). C-004, C-005 and C-010 quotations do not match mechanically because of two-column extraction; C-004 and C-005 were read by hand and agree. The first record check gave year mismatches for six arXiv entries whose reference text had no year; years were added and all 10 records now match. [36], [37], [44] are not in the table and no finding rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, D-03 rms in ln I_c, diffusive / exponential | 0.10, 0.14, 0.038 / 0.13, 0.075, 0.037 | same | least-squares refit of the values read from Fig. 3d | yes |
| I-1, D-03 E_J/k_B T | 0.3, 0.1 | 0.29, 0.095 | 23.8 mK per nA; 3.6 nA at 300 mK, 1.0 nA at 250 mK | yes |
| I-1, D-03 I_c R_N | 1.3 to 1.6 µV, under 1% | 1.64, 1.28, 1.51 µV; 0.9% of 180 µeV/e | 36×45.5, 75×17, 12×126 | yes |
| D-02 delta E; L/xi | 190, 140, 220 µeV; 3 to 4 | 186, 142, 222; 3.0, 4.0 | 2 pi² k_B T0; pi Delta/delta E | yes |
| I-1, D-02 v_F | 2 to 4e4 m/s, 10 to 30 times below bulk | 1.8 to 4.0e4; ratios about 17 to 33 | delta E L/(pi hbar), against 6.85e5 (a), 4.1e5 (c) | yes, roughly |
| I-4, C-02 L_eff | 0.46, 1.2, 0.53 µm; 2.2 µm | 0.456, 1.21, 0.532; 2.24 | Phi_0/(dB W); 2.18 µm²/0.97 µm | yes |
| Topic 1 period × width | 4.5, 1.7, 3.9 mT µm | 4.54, 1.71, 3.89 | 0.72×6.3, 0.95×1.8, 0.72×5.4 | yes |
| I-6 tilt | 0.04 degrees | 0.041 | atan(0.72 mT / 1 T) | yes |
| C-06 resolution | 0.35 µm | 0.345 | Phi_0/(2×6 mT×0.5 µm) | yes |
| E-02 field-scale ratio | about 500 | 486 | 0.35 T / 0.72 mT | yes |

Image values re-read (Figs. 3a, 3b, 4b, 4d, 4e): Dev 2 flake about 1.75 µm wide, electrodes about 1.1 µm, gap about 0.27 µm; Dev 1 junction electrodes about 1.1 µm, gap about 0.4 µm. The voltage probes are on electrodes 4 and 5 (Dev 1) and 1 and 2 (Dev 2). Gap plus electrode width: Dev 1 about 1.5 µm, paths 1.9 µm apart; Dev 2 about 1.4 µm, paths 1.6 µm apart.

## 3. Quotations

All 35 claim texts were matched by `build_claims.py`: 25 exact, 5 as words only (C-05, D-03, D-06, E-07, E-09), 5 not found (A-02, A-05, D-02, D-10, E-01). The five not found were compared by hand and differ only by page breaks, hyphenation or symbols. The numbers in C-05 agree with the paper.

## 4. Consistency

Verdict, severity and confidence agree between blocks, synthesis table and `claims.json` after the C-04 change; `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-07 (Major) | STM gap and step-edge states, as in [22], [23] | yes, I-5 | none | — |
| C-02 (Major) | Note 5 finds integer flux spacing of the minima; dimensions are in Table S1 | yes, I-4: neither was supplied, and widths and periods do not follow one rule | none | — |
| C-04 (Major) | With gap plus electrode width as L_eff, the Dev 2 period puts the paths near the edges; only the x scale of Fig. 4e would be wrong | no | verdict lowered from Contradicted to Partially Supported; severity unchanged | Fig. 3b (electrodes about 1.1 µm) with Fig. 4b (0.95 mT): the data are compatible with edge paths, so they are not inconsistent with the claim; location is still not shown by Fig. 4e |
| C-07 (Major) | Three arguments against trivial edges (p. 7) | yes, E-01, E-02, D-04 | none | — |
| D-02 (Major) | Textbook law; Note 2 excludes bulk ballistic transport | yes, I-1 | none | — |
| D-03 (Critical) | Two signatures together; the exponential fits Dev 2 much better than the diffusive form; abstract says "signatures" | partly | answered with evidence: Dev 2 difference now stated; kept Critical, because "ballistic" in the title claim does not follow from shape over this range with E_J below k_B T | — |
| D-04 (Major) | Ballistic and diffusive transport are exclusive by definition | yes: the evidence offered is the exponential, which diffusive junctions also give [C-005] | none | — |
| D-05 (Major) | The estimate is in Note 2 | yes, Cannot Evaluate | none | — |
| D-07 (Critical) | Fig. 5b lobes are plainly pointed and resemble the sawtooth simulation | yes: one device and field direction, no I_c(B) fit; Al lobes rounded | none; Medium confidence already | — |
| D-09 (Major) | The paper says "similar to" and calls the edges puzzling | yes, I-6 | none | — |
| E-01 (Major) | Recurs across superconductors and orientations | yes, I-2 | none | — |
| E-02 (Major) | Doping at edges would not single out facets | yes: two side surfaces conducting, trivially or not, give the same pair | none | — |
| E-04 (Critical) | STM phase assignment plus orientation contrast | yes, I-2, I-5 | none | — |
| E-07 (Major) | Four signatures support a self-consistent picture | yes, I-1, I-3 | none | — |
| E-08 (Major) | Outlook; p. 8 words it more mildly | yes, I-7; the abstract states it as established | none | — |
| E-09 (Major) | Fig. 5 reads facet selectivity from interference | yes, I-2 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 judged Contradicted without considering the flux-focusing length, which makes the Dev 2 period compatible with edge paths | Partially Supported; reply and the failure of the same rule for Dev 1 stated | group_C, 06, 05, claims.json | C-04 (C-02, C-03, C-07 text) | yes, C-04 |
| 2 | C-010 cited for more than it shows | wording narrowed; source marked corrected | group_D, 06, citations.json | D-03 | no |
| 3 | SdH (Hall bar) data described as taken on the device flakes | attributed to the Hall bar | group_A, 05, 06 | A-07 | no |
| 4 | E-05 called Dev 2 "geometrically inconsistent" | reworded to what the plot shows | group_E | E-05 | no |
| 5 | "Data do not choose" omitted that Dev 2 favours the exponential | stated | group_D, 06 | D-03 | no |
| 6 | Figure caption did not give axis direction, scale or junction used | added | 06 | C-04 | no |
| 7 | Measured electrodes and electrode widths not recorded | added | 00 | C-02, C-04 | no |
| 8 | Year missing in six references | added | citations.json | — | no |

Final sweep: after corrections, a search of the phase files found no remaining use of C-010 for the suppression statement it does not support.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those cited as evidence. [36], [37] and [44] were not read, and no finding relies on them.

Verdicts: 14 Supported, 10 Partially Supported, 9 Unsupported, 1 Contradicted, 1 Cannot Evaluate.
