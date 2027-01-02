# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error and none could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-014 (14 sources). The record lookup (`verify_citations.py`) matched all 14. C-002 and C-003 abstracts were re-read from OpenAlex. Quotations from full texts were matched against the downloaded copies (C-001, C-005 and C-006 by hand, because of line breaks). C-014 (the paper's ref. [61], arXiv:2603.23826) was added in this phase. C-003 moved from unverified to confirmed for what the review takes from its abstract; whether it supports the paper's own use stays "Could not access".

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, Eq. 4.1 constant | 0.0354 × t[nm] | 0.0354 | (e/ħ = 1.519×10¹⁵) × 0.8 T × 7 nm × 1 nm = 8.5×10⁻³; √(1 + 8.0/0.49) = 4.16 | yes |
| E-02, Fig. 6 and 5c ratios | printed V_S/V_A | agree at 2, 4, 8, 10, 15 nm | Lorentzian pair plus linear background fitted to the drawn curves: 1.91, 1.45, 1.71, 1.11, 0.70 | yes |
| E-02, 20 nm | ξ = 0.021; ξ(20)/ξ(10) ≈ 0.05 | ξ = 0.22; ratio 0.55 | drawn 45° curve has \|V_S/V_A\| = 0.30, 225° curve 0.03: the printed V_S values are exchanged | **no, corrected** |
| E-02, 45° series | 0.14, 0.21, 0.49, 0.39, 0.37 | same | (V_S/V_A) × 0.0354 × t | yes |
| E-01, D-02 current share | 0.02%, 0.13%; below 3% | 0.020%, 0.12–0.13%; 2.9% | (t/ρ)MoTe2 / (t/ρ)Py | yes |
| F-01, sin 2φ term of V_A | 0.11 µV without Au, 0.12 µV with | 0.11 and 0.00 µV | black fit curves digitized at 57°, 125°, 233°, 310°; the earlier value paired lobes wrongly | **no, corrected** |
| F-02, V_S fit amplitudes | 0.75, 0.50 µV | 0.75, 0.50 µV | same digitization | yes |
| E-06, MoTe2(3)/Py(7) | 0.17 and 0.38 | 1/6.0 = 0.17; Fig. 7a 0.38 | Fig. 7c point at 1/t = 0.143 | yes |
| B-04, B-06, B-07 linewidths | 68–104 Oe; Py 75–89 | 54–84 Oe; Py 66 | Lorentzian fits to the Fig. 2 image, 575 px/kOe | **no, corrected** |
| B-08, λ from drawn curve | 0.9 nm | 0.90–0.93 nm | offset 111, A = 139; tanh(t/2λ) at 1 and 2 nm | yes |

## 3. Quotations

All 42 claim texts were matched mechanically: 39 exact. B-06, E-09 and E-10 were checked by hand; they differ from the extracted text only by line-break hyphenation and reference superscripts.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis table and headline table were updated to the final blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Raman peaks are shown and no headline names 1T′ | yes | none; the material identity still underlies the thickness series | — |
| B-04 | Excess over Py is large and goes with Au | yes | none | — |
| B-06 | Raw current is flat over 3–20 nm | yes | none | — |
| C-01 | The rule is standard [53], [55] | yes, for one interface | none | — |
| C-03 | Total signal is negative at both resonances | yes | none | — |
| C-04 | Same sign excludes bulk ISHE; Co and Py differ, so α_R need not flip | no | answered with evidence in block and I-2; stays Critical: exclusion of bulk rests on an uncertain −7 nA remainder, and no sign is predicted for a Rashba effect | — |
| D-02 | Share does grow; ρ measured only at 3 nm, thick films may conduct better | no | verdict lowered, Contradicted to Unsupported | App. A, Fig. A1c: ρ is from a 3 nm film only |
| D-04 | sin 2φ term is visible in V_A of thin films | yes | none | — |
| D-05 | Labels only | yes: E-08 rests on the assignment | none | — |
| D-06 | "likely"; Au removes the term | no | verdict lowered to Partially Supported, severity to Minor | p. 10 "likely"; Fig. 8b,d |
| E-01 | Standard method, valid for any current share | partly | answered; stays Critical | — |
| E-02 | Plotted points are flat; recomputed series has no monotonic trend | partly | 20 nm value corrected; stays Contradicted and Critical (3.4-fold rise over 2–8 nm); confidence High to Medium | — |
| E-03 | Fig. 7a shows the rise; Fig. 7b has the reverse stack order | no | severity lowered to Minor | Fig. 7a, 7b captions: the contrast uses the rise, which is shown |
| E-04 | Pt rises from 0 nm | yes | none | — |
| E-05 | Ref. [61] reports 0.022 | no (not opened) | verdict to Partially Supported, severity to Minor | p. 12 cites [59] and [61]; no conclusion uses the Pt/Py value |
| E-06, E-07, E-10 | Fits, or other devices | yes | none | — |
| F-01 | The drawn V_A fit with Au has no sin 2φ term | no, the review's estimate was wrong | verdict Contradicted to Partially Supported, severity Critical to Major | Fig. 8d: fit shows the term gone; data scatter keeps it narrower |
| F-02 | The 60° data point falls 0.8 to 0.3 µV | yes | severity Critical to Major; marked not headline (title and abstract do not depend on the 63% figure) | Fig. 8b,d: a fall of about a third stands |
| F-03 | Au result disfavours bulk | yes | none | — |
| F-04 | Bulk effects should pass 1.5 nm Au | partly | verdict to Partially Supported, severity to Major | Fig. 8b,d,e,f: dependence on direct contact stands for one pair |
| G-01 | Flat thickness plus Au favour an interface | yes | stays Critical: this does not identify Rashba-Edelstein | — |
| G-02 | Hedged outlook | no | severity lowered to Minor | Abstract: "highlight the potential"; no conclusion rests on it |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Exchanged V_S labels at 20 nm taken at face value | ξ(20) = 0.22; argument now rests on 2–8 nm | group_D, group_E, 05, 06 | E-02, D-01 | no |
| 2 | Wrong sin 2φ amplitude with Au | zero in the drawn fit | group_F, group_D, group_G, 06 | F-01, F-04, D-06, G-01 | F-01, F-04, D-06 |
| 3 | E-05 judged without ref. [61] | C-014 added | group_E, ref_59, 05, 06, citations | E-05 | yes |
| 4 | D-02 contradiction extrapolated a 3 nm resistivity | Unsupported | group_D, 06 | D-02 | yes |
| 5 | Linewidth readings too large | re-digitized | group_B | B-04, B-06, B-07 | no |
| 6 | Severities of E-03, G-02, F-02 | re-rated (section 5) | blocks, registry, 06 | E-03, G-02, F-02 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-002 and C-003 were read as abstracts only, and most other sources as preprints.
