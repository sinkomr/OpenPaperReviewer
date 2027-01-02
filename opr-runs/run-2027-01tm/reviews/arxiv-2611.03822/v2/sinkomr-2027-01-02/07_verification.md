# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the paper, the sources and the fit scripts, without the reasoning that produced the review)
Web access: yes

## 1. Sources

Records of 15 entries were looked up with `verify_citations.py` (all match; C-014's title is not in its reference string and was compared by hand); C-012 has no identifier. The 12 quotations recorded as supporting were found in the downloaded texts (three of them by hand, across column breaks). The structural transition (C-005) was read at its source: same 3:2:7:52 growth as Yb0.48, kink at 95 K, P63/m at 50 K, ρ0 ≈ 14.7 µΩ cm.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Kawabata 1980 | metadata | could not open | — | stays unverified; C-06 rests on an independent estimate and C-005 |
| C-012 | Schlottmann 1983 | none | could not open | — | stays unverified; the curve was checked independently (section 2) |
| C-013 | Stewart 1984 | metadata | could not open | — | stays unverified; no finding rests on it |
| C-014 | Bravo et al. 2023 | metadata | could not open | — | stays unverified; A-05 does not depend on it |

Valid: C-001–C-009, C-011, C-015, C-016 (12 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Topic 3, calibration | axis scales | same | tick paths: 4.407 pt/T, 2.807 pt/% (panels a, b), 3.163 pt/% (panel c) | yes |
| Topic 3, baseline | curve digitized from Fig. 2a | same to 0.0003 | 1 − ρ/ρ(0) = sin²(πM), M from the Wiegmann–Tsvelick j = 1/2 solution, one field scale fitted | yes |
| Topic 3, model | parallel channel | consistent with §3.4 and the Fig. 3 caption | 1/ρ = 1/ρ_K + (B/Bch)²/ρ0 reproduces Bch 110, 142, 157, 333 T (paper 110, 148, 149, 338) | yes |
| C-02, Topic 3 table | standard errors, Yb0.48 and Yb0.37 | same | rerun of `fit.py` on all isotherms | yes |
| C-02 | n = 1.12, 1.21, 1.76, 2.8, 5.8; Yb0.37 0.9, 1.1 | same | free-exponent rerun | yes |
| C-02 | ordering stable to fit range and loss | same | rerun; exponent additionally tested against range, curve shape and fixed B* | yes, exponent less certain than its formal error |
| E-02 | Zeeman 3.7 meV; (338/149)² = 5.1 | 3.70; 5.15 | 2 × 5.788e-5 eV/T × 32 T | yes |
| C-06 | 1.7×10³ S/m; 0.025 % | 1.64×10³; 0.024 % | 0.605 e²/(2π²ħ l_B), l_B = 4.54 nm; σ0 = 6.7×10⁶ S/m | yes |
| A-06, A-07 | Δ 4.3–4.8 K; Cp/T 0.71; S(2.2 K) 0.47–0.50, S(20 K) 0.90 R ln 2 | 4.31–4.84; 0.705; 0.47–0.50; 0.90–0.91 | Δ = πR/3γ, resonant-level C(T) integrated | yes |
| E-07 | DOIs unregistered | same | doi.org handle API: responseCode 100 and HTTP 404 for both; a registered 4TU DOI resolves. DataCite is blocked here | yes |

## 3. Quotations

All 35 claim texts were matched by `build_claims.py`: 30 exactly, 2 ignoring symbols (A-05, E-03), 3 not found (B-04, D-01, E-02). The five were checked by hand against the text and are verbatim; they break at symbols, columns or hyphenation.

## 4. Consistency

Scrutiny blocks, synthesis table and `claims.json` (rebuilt) agree after the change to C-02. E-01 listed C-02 under Blocked by; C-02 no longer fails, so it was removed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | B² fits to 0.32 pp, is the anomaly form, and is near the best exponent at 2.7–4.3 K; the exponent rests on a reconstructed baseline and moves with B* | partly | verdict lowered (Contradicted → Partially Supported), severity lowered (Critical → Major) | §3.4 and Fig. 3c,d: a term beyond one Schlottmann curve reduces the residual from 1.18 to 0.32 pp and persists to 32 T, so the narrower claim of an unsaturated extra contribution stands. The B² form remains unshown at base temperature |
| E-01, E-02 | The wording is "Weyl-like" and "consistent with"; the sign and an unsaturated excess are what an anomaly would give | yes | none: §2 and §4 go on to treat it as a Weyl transport signature of distinct states | — |
| E-03 | ARPES and DFT show dispersive host states beside 4f states (§3.5) | yes (coexistence of states is not separation of transport) | none | — |
| E-05 | Only "suggests a route" | yes | none: headline claim with no support beyond E-01 | — |
| B-05 | The mismatch is offered only as an additional indication (§3.3) | yes: it persists after the channel is added | none | — |
| C-08 | Claim is limited to "descriptions tested"; free-parameter variants are in Figs. S7, S8 | yes; the Fig. 3c alternatives replace the Kondo term rather than add to it, and the conclusions drop the limit | none | — |
| E-04 | The excess does persist below coherence (Fig. 3) | yes | none | — |
| D-05 | The text also says only "near-Fermi-level" 4f states (§3.5), and a small Co distortion may change little | partly | none: the effect of the distortion is not shown either way | — |
| A-06 | The paper calls the values "extrapolated" and the heavy-fermion conclusion holds on measured Cp/T (§3.2) | yes | none: the quoted T → 0 numbers still lack data and a model uncertainty | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-02 rated Contradicted, Critical although a narrower form stands and the exponent depends on the baseline | Partially Supported, Major; narrower statement written out; finding moved to Major (now I-2); totals and headline table updated | group_C.md, 06_synthesis.md, 05_methods.md, claims.json | C-02 | yes |
| 2 | Exponent sensitivity understated | Added independent curve check and dependence on range, shape and B* | group_C.md, 05_methods.md, 06_synthesis.md | C-02 | — |
| 3 | "All thermodynamics" and "the measurements" said to be below 95 K, but heat capacity reaches 200 K and magnetization 300 K | Limited to transport fits, ARPES and low-temperature thermodynamics | group_D.md, 06_synthesis.md | D-05 | no |
| 4 | E-01 blocked by C-02 | Removed | group_E.md, claims.json | E-01 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (the weak-localization formula in C-06), C-012 (attribution of the Kondo curve; its shape was checked independently), C-013 (the heavy-fermion threshold), C-014 (the Y-analogue value quoted in A-05).
