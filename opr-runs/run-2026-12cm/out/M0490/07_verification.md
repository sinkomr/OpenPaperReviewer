# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open. Records of all eight were looked up by identifier (verify_citations.py: 8 match; the C-007 reference gave a shortened title, now given in full). Recorded quotations were compared with the downloaded texts (C-001, C-002, C-003, C-008) or with abstracts re-opened through OpenAlex (C-004, C-005, C-006) and Crossref (C-007). Abstract-only sources stay at abstract access.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources).

## 2. Numbers

Plotted points were re-extracted independently from the PDF's vector drawings (Figs. 2a, 3, 6).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03, I-4: Fig. 3 divisors | 619, 461, 349, 156 µm²/s | 619, 461, 349, 156 | y(Fig. 6)/y(Fig. 3) at equal T0−T; these four explain 625 of 626 markers | yes |
| E-03: ratios to Table I | 1.96, 1.91, 1.78, 1.81 | same | 619/316, 461/241, 349/196, 156/86 | yes |
| C-04, I-1: corrected D | 497, 379, 308, 114 | 496.6, 378.7, 308, 113.5 | ×4.4/2.8 (chlorides), ×6.6/5 (MgSO4) | yes |
| C-04: internal flow | 0.36 v_b | 0.36 | 1 − 1/1.571 | yes |
| C-04: physical liquid velocity | −0.1 v_b | +0.08 v_b | (1 − ρ_i/ρ_l) v_b, from mass conservation at the face | no: sign fixed |
| C-04: interface balance | v_b = D G_b/(T0−T) | same | zero salt flux into ice, u ≈ 0; with density, ×ρ_l/ρ_i, so D is 8–20% lower | yes; direction added |
| A-03, I-2 | Gi/G0 = 0.85–0.96 | 0.846, 0.964 | (K_i+K_w)/(2K_i), parallel conductances | yes (rests on the stated assumptions) |
| D-03 | 1.8–3.4 times below | 1.84–3.30 (KCl), 1.80–3.42 (NaCl) | Table I ratios | yes |
| A-04 | ratio 40–50 | 40, 47.5 | A G_i/(B ρ L v) | yes |
| C-01 | 1e2–6e2 | 95, 593 | 1.43e-7/D | yes |
| D-01, A-02 | 241 ± 8 from Fig. 2a | 243 ± 8 | fixed slope above 1.5 K, six series | yes, within 1% ("exactly" reworded) |
| B-05 | series exponents −0.76 to −0.99 | −0.76 to −0.98; over 1.5–6 K all six −0.70 to −0.84 | log-log fits | exponents yes; "five of six" corrected |
| B-03 | 8–18% | 7.7–18% | ratio on 0.5 K grid above 2 K | yes |
| B-05 offset | δ ≈ 1.2 K | 1.2 K | least scatter of ln[y(ΔT+δ)] | yes |
| C-05 | exponents −0.88, −0.95, −0.92, −1.43 | −0.87, −0.95, −0.92, −1.43 | log-log fits above 1.5 K | yes (KCl rounded anew) |
| C-05 | above 6 K −1.0 to −1.1 | −1.01 to −1.19 | pooled panels | no: now −1.0 to −1.2 |
| E-02 | 73 of 251 KCl beyond 10.74 K | 72 | extracted points | no: corrected (MgSO4 73 of 121 agrees) |
| D-04 | 200 against 119 µm²/(s·K) | 200, 119 | 0.3/1.5e-3; 2.469×241/5 | yes |

## 3. Quotations

All 27 claim texts were matched mechanically against the pdftotext extraction: 27 exact. The source quotations were checked as in section 1; the C-004 quotation now includes the gradient that D-04 uses.

## 4. Consistency

build_claims.py rebuilt claims.json from the registry and blocks. The synthesis table was updated for B-05 (severity) and D-03 (confidence).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Methods 1.1 states 1e-1 M was used; the other salts' panels may contain it | partly | kept Major (a headline claim that stands only in narrower form is Major by rule; no result identifies 1e-1 M); I-7 now says Methods lists it and a table would settle it | — |
| A-03 | The slides may be thin cover glass, as in ref. [20] | yes: even 0.15 mm slips give 0.85 | none | — |
| B-05 | The claim says "most of the temperature range"; above about 3 K it follows the law and the fit cut hardly matters | no | severity lowered Major to Minor | p. 4 ("In most of the temperature range…", and the stated near-front deviation). Above 3 K, most of 0–19 K, chloride exponents are −0.96 to −1.02; NaCl D moves about 3% with a 3 K cut, so the conclusion survives |
| C-04 | The thermal field moves with the inclusion, so concentration changes in time and Methods 6 balances it by a flow | no | answered with evidence: a uniform flow cannot supply it; curvature of c does, leaving the face balance unchanged at leading order | — |
| C-05 | The MgSO4 departure is stated on p. 4 and in Methods 7.1 | yes: the abstract and p. 5 generalise regardless | none | — |
| D-01, D-02 | The values are labelled "effective" | yes: they are compared with molecular diffusivities and called diffusion coefficients | none | — |
| D-03 | "Compatible" means the same order; concentration dependence is neglected, as Methods 7.2 says | partly | verdict and severity kept; confidence High to Medium; block and I-3 now say that the I-1 correction nearly closes the gap | — |
| D-04 | Velocity does carry D, up to a known geometry factor | yes | none | — |
| E-01 | Dividing by D is what the law prescribes; two branches are stated on p. 4 | yes | none | — |
| E-02 | Three chemically different chlorides agree | yes: stated as the narrower form | none | — |
| E-03 | A plotting constant; salt-to-salt factors differ by under 10% | no | answered: true for the new data (now said in E-03 and I-4); literature normalisation remains unstated; kept Major | — |
| E-05 | The literature points of ref. [9] represent sea-ice brine | partly | answered: [9] is a laboratory measurement by its abstract; sample origin unchecked | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-05 severity overstated | Major to Minor; main issue I-6 rewritten around C-05; minor bullet added | group_B.md, 06_synthesis.md, 05_methods.md, claims.json | B-05 | no |
| 2 | Sign of density-driven flow wrong; direction of the density correction missing | +0.08 v_b; D lower by 8–20%; reply to the moving-field argument added | group_C.md, 06_synthesis.md | C-04 | no |
| 3 | "MgSO4 does not at any temperature" overstated (exponent near −1 in part of the range) | reworded | group_C.md | C-05 | no |
| 4 | KCl count 73; chloride exponent range; KCl exponent | 72; −1.0 to −1.2; −0.87 | group_C.md, group_E.md | C-05, E-02 | no |
| 5 | "reproduce exactly" | "within 1%", with the point-for-point match of Figs. 2a and 6b | group_A.md | A-02 | no |
| 6 | D-03 did not say the gap nearly closes under the review's own correction | added; confidence Medium | group_D.md, 06_synthesis.md | D-03 | no |
| 7 | E-03 and E-05 did not answer the authors' likely reply; ref. [9] described as involving sea ice | added; reworded | group_E.md, 06_synthesis.md, ref_9.md, citations.json | E-03, E-05 | no |
| 8 | Plain summary did not give the direction of the D error | "too low" | 06_synthesis.md | D-01, D-02 | no |

Final sweep: no source was marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-004 to C-007 were read as abstracts only, and nothing beyond their abstracts is attributed to them.
