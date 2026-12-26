# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records of all 11 citations were looked up by DOI: authors, year and title match (C-010's title differs only by markup). No source is in error. No Critical finding or outside-source-based Contradicted verdict exists. The sources under Major findings (C-004, C-012) were reopened at abstract level (OpenAlex), and their quotations are verbatim.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Pertsev et al. 1998 | metadata | could not open (not attempted beyond the record) | — | added as unverified; the range in B-06 is marked unverified |
| C-008 | Berlincourt and Jaffe 1958 | metadata | could not open (not attempted beyond the record) | — | same; the review's unchecked statement about what the sources cover was removed |
| C-009 | Matthews and Blakeslee 1974 | metadata | could not open | — | added as unverified; D-06 rests on the printed equation |
| C-010 | Maurice et al. 2003 | metadata | could not open (not attempted beyond the record) | — | added as unverified; B-01 rests on the paper's maps |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-012 (7 sources). Quotations of C-002 and C-005 were matched against the arXiv copies; C-001, C-003, C-004, C-006, C-012 against abstracts. C-006 has a published correction, not read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06, I-1: Q of 17 nm (103) | 1.595, 4.605 Å^-1 | same | 2π/3.939; 6π/4.093 | yes |
| B-04, I-1: ΔQx, Δa | 0.040–0.060 Å^-1; 0.10–0.15 Å | 0.0401–0.0602; 0.099–0.149 | 4π/4.093 × 0.01307; 4.605 × 0.01307; a ΔQx/Qx | yes |
| B-06: slopes, L = 5, 8, 12 nm | −0.10, −0.24, −0.49 | −0.098, −0.238, −0.485 | −QxQzσθ²/(Qx²σθ²+σz²) | yes; L = 17 nm (−0.83, dc/da −0.43) added |
| B-06: dc/da at L = 8 nm; observed slope | −1.5; −0.26 | −1.51; −0.262 | (c/a)(Qx/Qz)/slope; path end points in Q | yes |
| B-07: f = 0.51 | a 3.974 Å, c/a 1.027 | 3.9738, 1.0274 | mean-position complement | yes |
| B-07: f = 7.5/17 to 10.1/17 | 1.022–1.030 (added) | 1.0225–1.0301 | same | new |
| B-07: same step, 8 nm | a ≈ 4.05 Å (added) | 4.05 | (3.916 − 0.925×3.905)/0.075 | new |
| B-08 | 92% | 92.2% | 0.083/0.090 | yes |
| D-06 | 3.31; 3.03; 2.87 nm; 3.41, 3.13, 2.96 | same | iteration of Eq. (1) | yes |
| D-02, C-04 | −28%, +37% | −27.7%, +37.0% | 24.0/33.2; 7.4/5.4 | yes |
| C-03; D-03; A-03; B-06 ν | 14.6; 78%; 42%; 0.375–0.43 | same | from Tables I, II | yes |

## 3. Quotations

All 32 claim texts were matched against the paper's reading-order text: 30 exact. B-02 and E-06 are split by a column or page break and were checked by hand; both are verbatim. Neither is Major.

## 4. Consistency

After repair, `build_claims.py` reports no problems; synthesis rows for B-06, B-08, C-04, D-02 and E-02 were updated to match the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | Centroid shift plus a half-thickness coherent part means the film is not one lattice | partly | answered with evidence; verdict and severity kept | — |
| B-05 | Dislocation strain fields give a continuum by nature | partly | answered: plausible continuum, position on elastic line not shown; kept | — |
| B-06 | Table II film averages give the same elastic slope, free of first-order broadening effects | partly | verdict lowered from Unsupported to Partially Supported (narrower form holds); Major kept | Table II: c against a gives about −1.4 for film averages; the "local" relation remains unshown |
| B-07 | Mean position and the paper's coherent thickness reproduce 1.026 | no | answered: it does for 17 nm, the same weighting fails at 8 nm and rests on SI fits; kept. The earlier 1.038 bound was removed: a rocking-curve narrow fraction is not a volume fraction (0.62 in the coherent 5 nm film) | — |
| B-08 | Relaxed mean is R = 78%, so its tail exceeds it; no conclusion uses 90% | no | severity lowered from Major to Minor; verdict kept | Table II (relaxed part); Abstract and Sec. V use c/a values, not the 90% figure, so all conclusions stand |
| C-04 | Narrow intensity equal at 8 and 17 nm on a common scale; coherent thickness grows little | no | severity lowered from Major to Minor | Fig. 2(d) caption, Table I, Table II: little net growth of coherent signal is shown; saturation is judged separately in D-02 |
| D-02 | Fit and rocking intensity both change little from 8 to 17 nm | partly | answered; kept Major; confidence High to Medium | — (two films cannot show a plateau) |
| E-02 | Thin end follows from coherence at 5 nm; Sec. V says "partially relaxed"; RHEED has points at 11.8 and 14.8 nm | no | answered; lower end accepted; kept Major; confidence High to Medium | Sec. IV, Sec. V, Fig. 1b; film tetragonality near 10 nm is still not measured |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02/I-4 said nothing was measured near 10 nm; RHEED points exist at 11.8 and 14.8 nm | Restated | group_E, synthesis | E-02 | no |
| 2 | B-07/I-2 used the rocking-curve narrow fraction as a coherent volume weight | Removed; t_coh range and 8 nm counter-check added | group_B, synthesis | B-07 | no |
| 3 | Tilt estimate gave only L = 5–12 nm and did not state the all-tilt assumption | Range extended to 17 nm, assumption stated, wording softened | group_B, synthesis | B-06 | see 4 |
| 4 | Film-average elastic trend not credited in the verdict | B-06 now Partially Supported | group_B, synthesis | B-06 | yes |
| 5 | Severity of B-08 and C-04 above what the rubric tests give | Major to Minor | group_B, group_C, synthesis | B-08, C-04 | severity only |
| 6 | Common intensity scale of Fig. 2(d) not mentioned | Added | group_C, 05_methods | C-04 | no |
| 7 | [6], [21], [10], [19] cited without table entries; unchecked statement about [6], [21] | Entries C-007 to C-010 added as unverified; statement removed | citations.json, group_B, synthesis | B-01, B-06, D-06, D-07 | no |
| 8 | Methods stated a requirement as if it came from C-012's abstract | Separated source content from review judgement | 05_methods | B-04 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 and C-008 (the paper's elastic-constant range, B-06); C-009 (the attribution of Eq. (1); D-06 and D-07 rest on the equation as printed); C-010 (B-01's literature value for LSMO, not checked). No Critical or Major verdict depends on them. Supplementary material was not available.
