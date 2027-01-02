# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Sankar et al., Fe3Sn films, Nat. Commun. 17, 423 | full_text (published main text and arXiv v1; supplement refused by the network proxy) | error | other: the review quoted that the buffer "could shunt" and left out what followed (v1: effect modest, neglected; published: data corrected by a factor of at most 1.19) | patched: statement rewritten, C-01 and C-08 re-judged, verdicts unchanged |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009 (8 sources; supporting passages matched in the downloaded texts, the Pt value re-read from Fig. 3 of C-004). The record lookup reports year mismatches for C-005, C-006, C-008 and C-009: the references give the journal year and the arXiv record the preprint year, so these are not errors. The C-008 and C-009 statements support no Critical or Major finding beyond C-02 and E-01/E-04.

Could not open (left unverified, no Critical or Major verdict rests on them): C-010, C-011, C-012 (bibliographic records confirmed).

Not a cited source: one web search for the ion-gauge sensitivity rule found nothing that states it; it stays marked as unverified knowledge.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01, I-1: atomic-ratio reading | 0.8 Co per Sn | 0.77 | 1/1.3 | yes |
| A-01, I-1: pressure-ratio reading | 1.8 | about 2.0 | (1/1.3) x (2.54/1.56) x sqrt(1700 x 118.71 / (1400 x 58.93)) = 0.769 x 1.63 x 1.56, eta = 0.4 + 0.6 Z/14 (coefficients had been exchanged) | no; corrected, still short of 3 |
| C-002 flux ratio | about 1:1 | 1.00 | 0.78 x 9.1e22 against 1.91 x 3.7e22 | yes; now marked as the reviewer's conversion |
| A-03: c and d | 4.241, 2.120 A | same | 1.5406 / (2 sin 21.3 deg) | yes |
| A-03: (0001) forbidden in P63/mmc, allowed in CoSn | 2theta 20.8 deg, 1-10% | 20.9 deg; a few percent to about 10% | 6_3 axis extinguishes 000l, l odd; B35 F = 3f_Co - f_Sn (approximate form factors) | yes (calculation, no source) |
| A-07: coherence; Scherrer | 1.7 um; 20 nm | 1.74 um; 21 nm | lambda/(2 sin theta dw); 0.9 lambda/(B cos theta) | yes |
| A-08: 2theta of (11-23) | 76.4 deg | 76.4 deg | 1/d^2 = 0.644 | yes; wording qualified, since "2theta-chi" is undefined |
| C-01: Pt share; film rho | 15-60%; 176-375 uOhm cm | same | 30 Ohm/sq against 50-200 Ohm/sq | yes |
| C-03: RRR | 1.063 | 1.063 | 151.38/142.44, re-read from Fig. 3(b) | yes |
| C-07: R0; share of rho_AHE | 1.25e-10 m3/C; 1% | same; 0.95% | 1/(ne); 1.5 T x 0.0125 / 1.98 | yes |
| C-09: sigma_AHE | 98, 85; 13% fall | 97.7, 84.6; 13.4% | rho_AHE/rho_xx^2 with 1.981, 1.940 re-read from the inset | yes |
| C-09: Pt does not bias sigma_AHE | sheet Hall conductances add | holds to first order in the Hall angle | sigma_meas = G_xy/t; G_xy = sigma_f t_f if Pt has no AHE | yes |
| D-04 | 10-28% | 10.5%, 27.7% | 108/97.7, 108/84.6 | yes |
| D-06: film sigma_xx | 2700-5700 | 2670-5670 | 6670 x (0.40 to 0.85) | yes |
| D-07 | rho_AHE +13% if sigma constant | +13.0% | (151.4/142.4)^2 | yes |
| B-06: rho_AHE/sat at 0.1, 0.2 T | 0.37, 0.69 | 0.31, 0.61 | pixel reading of Fig. 3(e) | within stated +/-0.1; values updated |
| B-03: in-plane coercivity | 0.15 kOe | about 0.2 kOe | half-width of the loop in Fig. 2(f) | no; corrected |

Field-independence argument (C-05): physically sound for a magnetization that follows the field, given an out-of-plane transport field, which the paper does not state. The Fig. 3(a) caption ("magnetization is fixed along Mx") had not been addressed; it is now.

(0001), AMR angular form, gauge conversion and Sn volatility rest on the reviewer's knowledge; the synthesis limits now say so.

## 3. Quotations

All 37 claim texts were matched mechanically against paper_raw.txt: 35 exact, A-01 and A-02 match as words only and were checked by eye (line breaks and "Co3 Sn" spacing). None not found. Short quotations behind Major and Critical findings (flux ratio, "fixed along Mx", Hall-analysis reference) were compared by eye.

## 4. Consistency

claims.json rebuilt from the registry and blocks. Synthesis appendix updated for A-07, C-05 and C-07; C-group summary counts updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01, A-02 (Critical) | Flux misprinted or Sn lost; CoSn is not ferromagnetic; c nearer Co3Sn's 4.23 A | partly | answered with evidence (no composition, no absolute moment, CoSn films at 4.254 A) | — |
| A-03 (Critical) | Six-fold phi scans, streaks, predicted c | yes; CoSn is also hexagonal | none | — |
| D-05 (Critical) | Calculated 108 matches; sigma nearly constant | yes | none | — |
| E-01 (Critical) | Properties differ sharply from Co3Sn2S2 | yes; the stacking is not established | none | — |
| A-05 (Major) | Wide scan in supplement shows one phase | partly | blocked by A-01; purity itself noted as not judgeable | — |
| A-06 (Major) | Value is right | yes; does not discriminate | none | — |
| A-07 (was Major) | "(001)" is a misprint; epitaxy is shown otherwise | no | severity lowered to Minor | p. 3, Fig. 2(c): phi scans show alignment independently; no headline claim rests on the width |
| B-03, B-04 (Major) | Remanence and coercivity in plane; Hall signal persists to 300 K | yes | none | — |
| B-06 (Major) | Both saturate at hundreds of mT | yes; curves differ in shape | none | — |
| C-01, C-08 (Major) | Shunt is modest on this buffer (authors' Fe3Sn analysis) | no | answered with evidence (C-007: correction up to 1.19 for a more conductive film) | — |
| C-05 (Major) | Fig. 3(a): magnetization fixed along Mx | no | answered; confidence High to Medium | — |
| C-07 (Major) | Hall analysis in supplement may treat two layers | no | verdict Unsupported to Cannot Evaluate | p. 4: analysis referred to Ref. [30], not supplied |
| C-09 (Major) | 13% is small; Pt does not bias sigma | yes | none; "temperature independent" stays narrowed | — |
| D-06 (Major) | 6700 is above Onoda's 3e3 | yes | none | — |
| D-07 (Major) | M(T) could compensate | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Shunt citation incomplete | Rewritten; published text added | group_C, 05, 06, 01, ref_10, citations | C-01, C-08 | no |
| 2 | Gauge-factor coefficients exchanged; formula not clearly marked unverified | 1.8 to about 2.0; marked | group_A, 06 | A-01 | no |
| 3 | Flux called Sn-rich and "more tin than cobalt", false in the pressure-ratio reading | Reworded | group_A, 06 | A-01 | no |
| 4 | A-05 relied on absent supplement without saying so | Blocked by A-01; note added | group_A | A-05 | no |
| 5 | Caption statement "fixed along Mx" and undefined field direction ignored | Added | group_C, 05, 06 | C-05 | confidence High to Medium |
| 6 | C-07 judged Unsupported although its analysis is in the supplement | Cannot Evaluate | group_C, 06 | C-07 | yes |
| 7 | A-07 rated Major | Minor; moved to minor points | group_A, 06 | A-07 | severity |
| 8 | A-08 angle mismatch stated more firmly than geometry allows | Qualified | group_A, 06 | A-08 | no |
| 9 | Coercivity, rho_AHE readings; "loops normalized separately" unfounded | Corrected or removed | group_B, 00 | B-03, B-05, B-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the incomplete shunt statement.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 ([32], XPS assignments and satellites; B-01, B-02), C-011 ([31], database value of c; A-06), C-012 ([34], AMR; C-05, whose verdict rests on the paper's Fig. 3(c), not on this source).
