# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Xu et al., npj Quantum Mater. 9, 79 (2024) | full_text (preprint) | error | misattributed (wrong DOI) | DOI replaced with 10.1038/s41535-024-00694-8 (Crossref title, volume, article and authors agree); status corrected |
| C-013 | Publisher Correction to ref. 26 | metadata | not opened | — | reference text now names the notice and year; stays unverified; no claim rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009, C-010, C-011, C-012 (11 sources).

- Record lookup: C-012 (Zenodo DOI) is not in Crossref; C-013 had mismatched on year only.
- Quotations in the citations table were matched against the downloaded texts (C-001 with one line or symbol break; C-002 against the abstract on nature.com).
- Opened for the attributions behind Critical and Major findings: C-001 (thermoelectric section of its supplement), C-005, C-007 (grounding test), C-010 (Figs. S10, S21).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02, C-01, I-2 | ρxx 35-40 h/e² at 1 nA, 4.4 at 2 μA | about 33-40 and 4.41 | SI Fig. S10 read at ±0.25-0.3 T; ED Fig. 1c deposit at Vg0; ratio about 8 | yes |
| C-01, Topic 2 | about 0.4 μW per square | 0.39 μW | (2e-6)² × 3.8 × 25.8 kΩ | yes |
| B-07 | A = −11.9 (field) vs −2.6 μV (gate) at −15 V; factor 4.5 | −11.8 vs −2.6; 4.5 | deposit Fig. 2a; ED 7b (Fig. 3a columns give −2.2 to −3.1) | yes; gate-offset reading added |
| B-07 | Axion-II gate values −43, −87, 61, 12.7 μV | −43.6, −87.0, 61.1, 12.7 | deposit ED 7d | yes |
| D-04, I-4 | \|S\| ≈ 2, \|A\| ≈ 0.4 μV at n-doping; 7.6 and 6.9 near −20 V | 1.1-2.2 and 0.23-0.44; 7.57 and 6.94 | deposit ED 7b | yes |
| B-01 | same-sign R, L in n-doped C = 1 | confirmed | deposit ED 7a | yes |
| E-02 | \|R/L\| 2-6 over parts of n-doped range | mostly 1.5-2.7, up to 6.5; below 1 beyond +110 V | deposit ED 7c | no; corrected |
| F-05, I-7 | R0 = 146 kΩ gives 1.22e-9 m²/A | 146.5 kΩ | √2 × 101.1e-6 / (R0 × 2e-6 × 4e5) | yes |
| F-05 | 245 A⁻¹ | 244 A⁻¹ | 1.22e-9 / (5e-4 × 1e-8) | yes |
| F-05 | 17 times MnBi2Te4 | 17.4 | 1.22e-9 / 7e-11 | yes |
| I-3, B-03 | deposit 2ω field sweeps exactly antisymmetric | confirmed for the field sweeps of Figs. 1, 2 and the Extended Data 2ω panels | X(H) = −X′(−H) on paired columns | yes |
| C-03 | L, R nearly unchanged; V_yx 200 to 235 μV | R nearly unchanged; L 226 to 260; V_yx 203 to 235 μV | ED Fig. 3 panel and deposit | no for L; corrected |
| E-03, I-1 | Nernst voltage obeys V_L = −V_R = −V_yx | confirmed | T even under C2z, ∇T and m ẑ×∇T odd, V even: V2 = V5, V3 = V6; V_yx = V2 − V6 = V2 − V3 = V_R | yes |
| Topic 6 | Mb ±0.6 in main text, ±0.2 E0 in supplement | supplement gives both | SI Fig. S21 caption vs its numerics text | partly; corrected |

## 3. Quotations

Claim texts were matched against the paper's text with `build_claims.py`; of 36 claim texts, 18 matched exactly, 15 in words only and 3 not at all (B-07, D-03, F-01). Checked by hand: B-07, D-03, F-01, C-01, D-01, D-04, D-07 and E-05 agree with the paper; the differences are lost symbols (μ, 2ω) and hyphens. The other unmatched-by-symbol texts belong to Minor or Supported claims and were not checked by hand. The passages behind C-01, C-03, D-02, E-03, F-05 were also read in place.

## 4. Consistency

No disagreement found before the changes below. `claims.json` was rebuilt from the registry and the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | Signal follows the edges, is near zero in the QAH plateau, and σxy ≈ 0 in the axion state leaves little Nernst response | in part | answered: Joule power follows ρxx, unequal surfaces need not cancel α_xy; verdict and severity stand | — |
| E-03 | Bulk second-order conductivity vanishes by C2z (p. 10-11), so the rest is boundary | yes | none: a temperature gradient is not a local σ(2) E E term | — |
| F-02 | The simulation reproduces the pattern | yes (E-04: C2z is built in, no thermal term) | none | — |
| B-03 | A large field-odd part cannot be made by processing; antisymmetrization is declared (p. 14) | in part | answered in the block; severity stays, since the total sign is not shown to reverse | — |
| C-01 | 2 μA is a compromise that limits heating relative to larger currents | yes | none: the state changes about eightfold from 1 nA | — |
| C-03 | Swapping grounds keeps every sign and most of the amplitude; a self-gating signal would reverse | no | severity lowered, Major to Minor | ED Fig. 3 (p. 31): half the trace difference is under 10 % of the peaks, so gate oscillation is not the main source at that setting and the conclusion stands with a caveat on 25 mK and other gates |
| D-01 | L = −R shows an edge-located source | yes (p. 11 symmetry holds for any source) | none | — |
| D-03, D-04 | A is by definition the side-dependent part and exceeds S | yes | none | — |
| D-06, D-07 | QAH plateau and gate peaks need carriers and boundary states | yes | none | — |
| D-08, F-01 | Edge-plus-surface mechanism is established | yes (kept for C = 1) | none | — |
| E-05 | SI Fig. S21 shows edge-localized in-band states | yes (existence, not share) | none | — |
| F-04 | Opposite signs at ±0.25 T are plain in Figs. 1e, 2b | yes | none | — |
| F-05 | Comparison is with refs. 28, 48-50 in size-independent units; ref. 43 is per current | in part | answered: size conversion and the QAH value quoted in ref. 43; confidence High to Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | V_L said to be nearly unchanged by the ground swap | L changes by about as much as V_yx; sign-reversal argument added | group_C, methods, synthesis | C-03, D-02 | no; severity Major to Minor |
| 2 | Wrong DOI for C-007 | replaced | citations, synthesis | C-03 | no |
| 3 | Nernst said to reverse with carrier type | "can reverse"; axion-state point addressed | group_D, synthesis | D-02 | no |
| 4 | \|R/L\| range | corrected | group_E | E-02 | no |
| 5 | Mb inconsistency misplaced | it is within the published supplement | group_E, methods, synthesis | E-04 | no |
| 6 | γ comparison left the geometry objection open | conversion and ref. 43's QAH value added | group_F, synthesis, ref_43 | F-05 | no; confidence Medium |
| 7 | Gate-offset alternative and odd-part point missing | added | group_B | B-03, B-07 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the wrong DOI.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (that ref. 26 has a correction notice no claim depends on). C-002 was read as abstract only; C-001, C-003 to C-008 as preprints.
