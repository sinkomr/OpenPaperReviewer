# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Lee et al. 2023 (Ref. [15]) | full_text (arXiv v3) | error: the source does not oppose the linear-MR use as strongly as the review said | unsupported | statement narrowed; D-10 re-judged; status corrected |
| C-021 | Ma et al. 2026 (Ref. [21]) | none | could not open | — | stays unverified; no finding rests on it |

Valid: C-001 to C-006, C-008 to C-020, C-022, C-023 (21 sources).

Records: `verify_citations.py` matched 22 of 23; C-021 has no DOI or arXiv identifier. Where the script did not find the title in the reference string, the returned titles were compared by eye and agree.

Content: C-001, C-002, C-005, C-007, C-010, C-017 and the fourfold searches of C-006, C-008, C-009 were re-checked in the saved full texts. Abstracts of C-011 to C-016, C-018, C-019, C-020 and C-022 were fetched again from OpenAlex and hold the recorded statements. C-003, C-004 and C-023 rest on the recorded quotations (C-003 and C-004 also searched for the ARPES statement). C-011, C-012 and C-015 carry Major findings and were read as abstracts only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03, 12 T MR from Fig. 4(b) | 28.7, 37.5, 37.4, 38.6, 38.3, 40.8% | 28.5, 37.4, 37.2, 38.5, 38.1, 41.3% | pixel positions against the axis ticks, page at 600 dpi, mean of ±12 T (90°: −12 T only) | within reading error; replaced |
| E-03, ρ(θ)/ρ(0°) − 1 | 6.8, 6.8, 7.7, 7.5, 9.4% | 6.9, 6.8, 7.8, 7.5, 10.0% | 137.4/128.5 − 1, and so on | 90° changed (9% → 10%) |
| E-03, Fig. 4(c) | 3.4, 5.1, 6.0, 6.7, 7.0% | same | read from the markers | yes |
| E-05, harmonic ratios | 0.20, 0.086; fit 0.23, 0.07 | 0.20, 0.086; about 0.24, 0.09 | \|sin θ\| series 1/5 and 3/35; Fourier sum of Fig. 4(c) read at 15° steps: A0 4.42, A2 −3.06, A4 −0.72, A6 −0.27 | yes, within reading error |
| D-01, 9 K dip | about 2% below about 1 T | −1.6% at 0.5 T, zero near 0.85 T | Fig. 3(a) pixels | yes |
| D-02, Fig. 3(b) 9 K | 0.4, 1.8, 4.8%; exponent 1.1–1.4; 1.1% | 0.34, 1.81, 4.77%; 1.2, 1.4; 1.10% | 5.8 × (1/2.3)² | yes |
| C-02 sum rules | 0.036, 0.374, 0.41 µB; ratio 9.6% | 0.036, 0.371, 0.41; 9.6% | −4/3 × (−0.02/3.7) × 5; −2 × (−0.098/3.7) × 5 × 1.4 | yes |
| C-02, C-04 against M | 1.29 µB at 250 K, 1.1 T; 0.32; 0.46 | 1.30; 0.32; 0.46 | Fig. 2(c) pixels; 0.41/1.30; 0.59/1.30 | yes |
| D-08 estimate | 0.0125 m²/Vs; ωcτ 0.15 (0.05–0.5); 14 meV | same | 1/(neρ); × 12 T; ħeB/(0.1 mₑ) | yes |
| C-05, M(0.3 T)/M(1.1 T) | about a quarter | about a third | 0.44/1.30 at 250 K | no; corrected (verdict unaffected) |
| B-02 shape field | 0.70 T | 0.70 T | 6 × 2.35 µB / 236 Å³ × µ0 | yes |

## 3. Quotations

All 46 claim texts matched the paper's text exactly (`build_claims.py --paper`). Quotations from sources that carry findings (C-001, C-002, C-007, C-015) were compared with the source text or abstract.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. Synthesis Appendix A was updated for D-10, E-04 and E-05. Group D's verdict tally was updated. No other mismatch was found by `validate_review.py`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| G-02 (Critical) | The Conclusion claims only symmetry, anisotropy and transport, and the ARPES limit is stated | partly | none: the Abstract keeps the link, and a headline claim judged Unsupported is Critical under the rubric (a lowering to Major was tried and rejected by the validator) | — |
| D-01 | 50 and 100 K are negative; "predominantly" covers the whole set | yes | none | — |
| D-02 | Fig. 4(b) at 0° is close to quadratic below 2 T, and "more quadratic" is only comparative | yes | none: headline claim with a narrower form is Major | — |
| C-01 | Multiplets are also seen in the dilute Mn systems cited | yes | wording "sharp" removed | — |
| C-02, C-03 | TEY probes the surface, which explains the deficit | yes | none: the Conclusion quotes the moments without that caveat | — |
| C-04 | Sec. V says the value is lower and gives surface sensitivity as the reason | yes | none: "slightly less" and "agrees well" do not fit a factor of three | — |
| D-07, D-08 | Wording is hedged ("unlikely", "suggesting"); RRR 34 is high | yes | none | — |
| D-10 | The sentence cites Ref. [15] only for Dirac-like bands, which it shows; its transport remark concerns 2D features and the Hall effect | no | verdict lowered from Contradicted to Partially Supported; severity stays Major (the linear-MR reading loses its cited support) | Sec. VI sentence itself; Ref. [15] abstract |
| E-03 | Fig. 4(b) and 4(c) may be separate mountings; the definition of ADMR may differ | yes (no such statement in the paper; other definitions do not remove the factor of two at 30°) | numbers updated | — |
| E-04 | The section also attributes the angle dependence to magnetic anisotropy, and the conclusions use only that | no | severity lowered, Major → Minor | Sec. VI, ADMR paragraph ("reflects the underlying magnetic anisotropy…"); Sec. IX. Removing the sentence leaves both standing |
| E-05 | The origin of the fourfold term is explicitly left open; the headline says only "higher order contributions" | no | severity lowered, Major → Minor | Sec. VI, end of ADMR paragraph ("cannot be conclusively established"); Abstract and Sec. IX, which stand as written |
| F-03, F-04, F-05 | Broad features and no band-by-band assignment are stated (Sec. VIII, IX) | yes | none: the Abstract states agreement without the caveat | — |
| F-07 | 120 eV data are in the supplement (Fig. S7) | yes (listed as not available) | none | — |
| G-01 | Low-field slope change tracks saturation | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. [15] said to conclude the opposite of the use made of it | Narrowed to what it states | group_D.md, ref_15.md, 06_synthesis.md, citations.json, claims.json | D-10, D-08 | yes, D-10 Contradicted → Partially Supported |
| 2 | E-04 rated Major | Minor; moved to section 4 | group_E.md, 06_synthesis.md, claims.json | E-04 | no |
| 3 | E-05 rated Major | Minor; moved to section 4 | group_E.md, 06_synthesis.md, claims.json | E-05 | no |
| 4 | Fig. 4(b) readings, 90° ratio 9.4% | Re-digitized; 10.0%; figure redrawn | group_E.md, 06_synthesis.md, figures/admr_vs_sweeps.png, claims.json | E-03 | no |
| 5 | 0.3 T / 1.1 T magnetization "about a quarter" | "about a third" | group_C.md | C-05 | no |
| 6 | L3 multiplets called "sharp" | Word removed | group_C.md, 06_synthesis.md, claims.json | C-01 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the narrowed C-007 statement.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-021 (Ref. [21]); only the listing of that reference as not accessed. Also not checked: the published version of the paper (doi:10.1103/h3jq-t1pz), the supplementary material, and the published versions of sources read as preprints.
