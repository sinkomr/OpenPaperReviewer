# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No citation was found to be nonexistent, misattributed or unsupported. One source could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Thio and Aharony, PRL 73, 894 (1994) | metadata | could not open | — | kept as unverified; no verdict rests on what it says |

Valid: C-001 to C-011, C-013, C-014 (13 sources). Quotations of C-001 and C-005 to C-011 were matched against the downloaded texts; C-002 to C-004 against the OSTI abstracts; C-013 and C-014 against OpenAlex abstracts. Records of C-001 to C-012 matched in `verify_citations.py`; C-013 and C-014 were checked at Crossref. The C-008 value at x = 0.03 (about 4 mΩ cm at 300 K) was re-read from its Fig. 1.

Changes to entries: C-001 now rests also on the published main text; the C-002 quotation now includes the antiferromagnetic end composition; the C-003 quotation now states δ; C-013 and C-014 added for bibliographic statements and for C-04. Works from the paper's reference list that the review only names, without attributing content of its own reading to them, have no entry; "Z. Phys. B" for ref. 1 agrees with the reference list of C-001.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07, I-3 | J∥ = 0.119, 0.109, 0.098 eV; 18 % fall | 0.1186, 0.1090, 0.0976; 17.7 % | numerical root of Eq. (9), φ = 0.092, 0.0906, 0.0893 | yes |
| 05_methods | 17.7–17.8 % over C, κ | 17.6–17.8 % | same, C = 0.15, 0.5; κ = 1.0, 1.15 | corrected |
| C-07, I-3 | 9 % shorter ξ2D(TN) | about 8 % | sqrt[(266/323)/0.966]; 0.966 = ratio of (4θJDM + J⊥) at fixed J∥. Undoped form at 266 K gives about 390 Å against 138 Å at 323 K | corrected |
| C-04 | Ms 0.81, 0.75, 0.71 μB | same | MWF/θ | yes |
| C-04, C-05 | 74 %, 61 %, 0.68 μB | 73.6 %, 61.4 %, 0.675 | 0.81/1.1; 0.307/0.5; 0.307 × 2.2 | yes |
| A-06, I-1 | minority up to about 10 % | 0 to 10 % | (0.015 − δlow)/(0.06 − δlow), δlow = 0.01 to 0.015 | upper bound yes; range now stated |
| D-13, I-5 | 6×10⁵ Ω, 25 h/e², kF l 0.04; 3×10⁷ Ω | 6.4×10⁵, 24.8, 0.040; 3.2×10⁷ (about 1200 h/e²) | ρ/6.6 Å; h/e² = 25 813 Ω | yes |
| D-05, D-13, I-5 (Fig. 6) | ρ⊥ 26 → 6; ρ∥ 0.042 and 2.1 Ω cm | same | re-read from the figure | yes |
| D-13 (Fig. 5) | 2 % against 23–68 % | same | re-read from the figure | yes |
| A-02 | N ≈ 0.33 | 0.328 | (1.36/0.94 − 1)/1.36 | yes |
| C-03 | θ 4.18, 4.12, 4.06 ×10⁻³; φ(0.03) = 0.089 | same | φΔg/2g | yes |

## 3. Quotations

All 46 claim texts were matched by `build_claims.py` against a plain text extraction: 45 exact; D-08 not found by the match and checked by hand against §5, p. 20 (verbatim). Fig. 3 caption against panel (b) was confirmed on the figure.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was updated for C-02 (confidence), C-05 (severity, confidence) and D-09 (severity). No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-06 | Sharp split NQR lines with nothing between, 1/T1 gap on them, staging would give weak-field La sites; δ lies below the gap (§1, §4; ref. 25) | partly | answered with evidence: no detection limit; verdict and severity kept; C-002 nuance added | — |
| B-02 | Thio–Aharony picture, M–H curvature, NQR homogeneity; the p ≅ 0.015 crystal shows no such onset (§3.1) | yes | none | — |
| B-03 | NQR on the same crystal is homogeneous, and a separated state would persist to low T (§3.1 p. 7) | partly | reasoning narrowed to the missing detection limit; kept | — |
| C-04 | Absolute values are secondary; the ratios carry the conclusion (Table I) | yes | kept: Ms is stated as a result (§1, §5) and is about twice neutron values | — |
| C-05 | "~70 %" against 61 % is rough agreement | partly | severity lowered, confidence Medium | §3.1 p. 11 and abstract: the conclusions use the ratio of moments, which the comparison does not enter; the absolute values are judged under C-04 |
| C-07 | The ξ2D form reproduces neutron data for lightly doped crystals with TN ≳ 200 K (p. 12) | no | answered in the block and I-3: no J∥ measured on these crystals; kept | — |
| C-11 | "suggesting" only; moments and NQR show local moments in the ordered material (Figs. 3, 4) | yes | none: headline claim holding in narrower form is Major by the rubric | — |
| C-12 | ~100 % shielding and NQR gap on AF sites (§2.1, §3.1) | yes | none | — |
| D-08 | Worded "seem", further study called for (§5) | partly | kept: the hedge concerns the mechanism; χ and ρ are from different crystals | — |
| D-09 | Worded "might" and "could be explained qualitatively" | partly | severity lowered | Abstract; §4 p. 19: offered as a possibility with the lattice distortion stated to be unconfirmed; no other conclusion rests on it |
| D-12 | "several pieces" were studied (§3.2) | yes | none: none of the data is shown | — |
| D-13 | Worded "suggested"; weaker magnetoresistance and no 2D VRH law (§3.2, §5) | yes | none | — |
| D-17 | Earlier separation accounts have mismatched temperatures and predict falling ρ∥ (§4) | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Miscibility gap quoted without the same abstract's antiferromagnetic end at δ = 0.01–0.02 | stated; composition now "at the edge"; minority 0–10 % | group_A, group_D, ref_36, synthesis, citations | A-06, D-17 | no |
| 2 | "200–300 K window not examined" overstated: a separated state would persist to low T | limit restated as missing detection limit and line-shape study | group_B, synthesis | B-03 | no |
| 3 | "9 % shorter ξ2D(TN)" without saying relative to what; paper's justification of the ξ2D form not addressed | restated and answered | group_C, synthesis | C-07 | no |
| 4 | Ref. 25 published text read only in part | main text read; no 12 % figure | group_C, ref_25, synthesis, citations | C-02 | no (confidence Low to Medium) |
| 5 | Ref. 46 not used against the absolute moment | added as C-013 | group_C, synthesis, citations | C-04 | no |
| 6 | C-05 rated Major | Minor, confidence Medium | group_C, synthesis | C-05 | no |
| 7 | D-09 rated Major | Minor | group_D, synthesis | D-09 | no |
| 8 | Range 17.7–17.8 % | 17.6–17.8 % | 05_methods | C-07 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (Thio and Aharony, ref. 34). The review names it as the paper's basis for Eqs. (1)–(7) and for reading the χ peak and M–H curvature as correlation effects; these are reported as the paper's account, and no verdict rests on the source's content.
