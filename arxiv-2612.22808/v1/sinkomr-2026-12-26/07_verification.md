# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Zhang et al., STS critical-point energies | full_text (arXiv v2) | error | misattributed | Publication year (2015) stood with only the arXiv identifier (2014). Venue and DOI added; status corrected; the statements resting on it are unchanged |

Valid: C-001, C-003, C-004, C-005, C-006, C-007, C-008 (7 sources).

Records: the lookup matched all 8 entries after the correction. C-001 (published text) and C-002 (preprint text) were reopened and their statements confirmed. The abstracts of C-003, C-004 and C-006 were fetched again. C-005, C-007 and C-008 were checked against their recorded quotations. The Phase 1 lookup of the paper's 40 references was not repeated.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, I-1: dI/dV at 0.8, 1.0, 1.2, 1.32, 1.48, 1.6, 1.8, 1.92 V (10⁻⁶ S) | 0.36, 0.62, 0.88, 0.93, 1.10, 1.31, 1.92, 2.15 | 0.35, 0.60, 0.86, 0.91, 1.08, 1.28, 1.87, 2.10 | pixel trace of the Fig. 2a raster | yes within 0.05; stated reading error widened from 0.03 to 0.05 |
| B-02: size of the flattening | a few per cent of the peak | about 2 % | linear 1.20→1.48 V gives 0.955 at 1.32 V, against 0.906 traced; 0.049/2.10 | yes |
| B-07: quantum-capacitance compression | 0.71→0.63, 0.66→0.59, 0.72→0.65 | 0.630, 0.586, 0.646 eV | ΔEF = (E0/2)(√(1+4eV/E0)−1), E0 = 0.081 eV | yes |
| B-07: marker separations | 0.16, 0.71, 1.32; 0.08, 0.43-0.44, 0.72 V | same | Fig. 2a marker values | yes |
| B-06, B-07: ΓC − KC in DFT | 1.10 eV | 1.10 eV | 2.26 − 1.16 (Fig. 2b) | yes |
| B-06: M/2 to ΓC, calculated | 0.69 eV | paper states 0.665 eV | p. 4 | replaced by the paper's value |
| B-06: Γ density of states near 2.26 eV | no maximum | no maximum; also an M peak near 2.2 eV | enlarged Fig. 2c | yes; M peak added |
| B-10: excitons | 1.88, 2.00 eV | 1.884, 2.000 | 1239.84/658, /620 | yes |
| C-04: guide shifts in Fig. 3 | ΓC 70, QC 100, KC 100, M/2 85 mV | 71, 101, 101, 87 mV | guide end points against the voltage axis | yes |
| C-03: thermal width at 300 K | 90 mV; about 3 % | 90 mV; 2.5 % | 3.5 × 25.85 meV; √(0.4² + 0.09²)/0.4 | yes |
| D-02, D-03: separations and DFT | 0.66 V; 0.626, 0.631 eV | 0.66 V | 1.98−1.32, 1.94−1.28; Fig. 4g,h markers | yes |

## 3. Quotations

All 41 claim texts were matched by program against the paper text: 40 exact, 1 as words only (F-02, a reference range, checked by eye at p. 1 and verbatim), 0 not found.

## 4. Consistency

No verdict, severity or confidence differed between the scrutiny blocks and the synthesis table before the changes below. `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | The TMD is outside the strong field, and the spectrum changes when a layer is added | yes | none | — |
| B-02 | A shoulder can be a state; KV and KC are already called tentative | yes: the paper calls ΓV1 pronounced, not tentative | none | — |
| B-03 | "Consistent with" is modest and 0.71 V matches 0.68 eV | yes: one of the two "prominent" features is a shoulder | none | — |
| B-06 | The paper calls the comparison qualitative, offers QC2 and discusses the discrepancy (Table S2) | yes: abstract and conclusions still list these assignments | none | — |
| B-07 | "Broadly consistent", with weak shoulders called tentative | yes | none | — |
| B-10 | The sentence (p. 3) follows the MoSe2/WSe2 peaks of Fig. 1b and says "directly"; its peaks lie away from the A excitons, and no WS2/MoS2 peak sits exactly on an exciton | no | verdict lowered, Contradicted → Partially Supported; severity stays Major (the upper features still need the exciton channel excluded) | p. 3 with Fig. 1b: P1 (about 1.33 V) is below every A exciton, so the narrower statement holds for the lower features |
| C-02 | Peak positions differ between material stacks (Figs. 2a, 4) | no | answered in the block: each stack is also a different device and barrier | — |
| D-03 | Two independent DFT splittings match 0.66 V, and Fig. 1b shows two sharp peaks | yes | none | — |
| E-02 | [25] reports no emission from its thicker devices and uses a thinner one for WSe2 | no | verdict kept (the main [25] device emits at about 3.3 nm), confidence High → Medium, severity Major → Minor | Abstract and Conclusions (p. 8) state the electroluminescence result without any barrier comparison; rewording the p. 2 sentence leaves every conclusion, including E-01, standing |
| F-01 | The paper offers an introduction of a method, shown on five systems | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-10 judged without the sentence's context (Fig. 1b) and as fully contradicted | Block and issue I-3 rewritten | group_B.md, 06_synthesis.md | B-10 | yes: Partially Supported |
| 2 | E-02 rated Major, and [25]'s remarks on thicker and thinner devices omitted | Block rewritten; issue I-7 moved to the minor points; reference note extended | group_E.md, 06_synthesis.md, ref_25.md | E-02 | no; severity Minor, confidence Medium |
| 3 | Calculated M/2 to ΓC spacing given as 0.69 eV; M peak near 2.2 eV not mentioned | Paper's 0.665 eV used; M peak added | group_B.md, 06_synthesis.md | B-06 | no |
| 4 | Figure reading error understated | ±0.05 | group_B.md, 06_synthesis.md | B-02 | no |
| 5 | Defence on stack dependence not addressed | Sentence added | group_C.md | C-02 | no |
| 6 | C-002 record | Venue and DOI added | citations.json, 06_synthesis.md | — | no |
| 7 | Citation verification given as partial although every entry in the table is confirmed or corrected | Set to all; abstract-only access stays stated in Appendix C | run.json, 06_synthesis.md | — | no |

Final sweep: the one source with an error was corrected, not removed; no removed source remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Read as abstracts only: C-003 (C-02), C-004 (B-03, B-09), C-005 (D-05, F-01), C-006 and C-007 (A-06), C-008 (F-01). The content of [28] beyond its abstract was not checked, hence B-09 Cannot Evaluate. The supplement was not available.
