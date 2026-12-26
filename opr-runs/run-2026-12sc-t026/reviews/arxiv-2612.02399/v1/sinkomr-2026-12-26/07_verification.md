# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Yeshurun, Malozemoff, Shaulov 1996 | metadata | could not open | none | kept as unverified; no verdict or severity rests on it |
| C-006 | Charpentier et al. 2025 | full_text | error | misattributed (preprint title given with the published venue) | patched: published title and DOI |
| C-010 | Emery and Kivelson 1995 | metadata | could not open | none | kept as unverified; D-01 marks it so |

Valid: C-001, C-002, C-003, C-004, C-007, C-008, C-009, C-011 (8 sources). `verify_citations.py`: 10 records match; the one mismatch (C-006, year) is the preprint year, and the published record (2025) confirms the year given. The recorded quotations of all opened sources were matched mechanically in plain text extractions of the arXiv copies.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02: 80 nm pristine ³He/⁴He moment at 1.8 K, 23.8 pWb | 8.7 / 6.6 (1.32) | 8.75 / 6.66 (1.31) | marker centres from the SVG of Fig. 1b, 1d | yes |
| B-02: low-flux ratio, pristine | 1.17–1.21 | 1.10–1.20, mean 1.16 (1.2–4.8 pWb) | interpolation at equal flux | about |
| B-02: hybrid "agrees within 7% at 4.8 pWb" | ratio ≤ 1.07 | mean 1.11 (1.07–1.17, 1.2–4.8 pWb) | same | no: corrected; the hybrid offset equals the coil-geometry expectation |
| B-02: "about 1.3 (pristine) and 1.66 (hybrid)" if ³He is high | 1.3 vs 1.66 | not justified | it rescales only the pristine ring although the hybrid also differs between setups | no: removed |
| B-02: 80 nm difference | 8%, 1.4 σ | 8%, 1.41 σ | 0.12 / sqrt(2 × 0.06²) | yes |
| B-02, new: 80 nm slopes at 0.4–0.9 K, 10–25 pWb | — | pristine 1.19–1.25, hybrid 1.23–1.27 nA·m²/pWb | linear fit to Fig. 1c,d markers | supports equality |
| A-03: flux at ring over 2πRpl·Aec | 1.14 (30 mm), 1.04 (60 mm) | 1.144, 1.038 (1.13–1.15 over ρ = 0.5–2.5 mm) | sqrt(8.5² + (L/2)²) / sqrt(1.5² + (L/2)²) | yes; Eq. A1 source term (A + Rpl/r) confirms the 1/r form is used |
| E-01: m/m1 at t/t1 = 10⁶ | 0.392 vs 0.394 | 0.391 vs 0.394 | [1 − 1.01 × 0.0439 × 13.82]^(1/1.01) | yes |
| F-03: relative Tc shifts | 3, 9, 6% | 3.3, 8.7, 6.2% | 0.07/2.13, 0.2/2.3, 0.17/2.75 | yes |
| F-04: 150 nm hybrid stiffness at 2.8 K | about one fifth | about one fifth | Fig. 2c, about 1 of 5.1 nH⁻¹ | yes |
| B-04: Λ = 1.42 mm to kelvin | 4.4 K | 4.40 K | (Φ0/2π)² / (μ0 Λ kB) | yes |
| B-03: stiffness from Λ⁻¹ = 1.6 mm⁻¹ | 1.27 nH⁻¹ | 1.27 nH⁻¹ | 1600 / (4π × 10⁻⁷) | yes |
| 05, Topic 1: κ | 3.778e10 V/Wb | 3.778e10 | 100 × 2W / (μ0 Rpl² m) | yes |

## 3. Quotations

`build_claims.py` matched 22 of 27 claim texts exactly. A-05, B-01, B-04, D-01 and F-01 (symbols and line breaks) were checked by hand against the layout text and are verbatim and correctly located.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after the corrections; `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The low-temperature values come from one setup and protocol for both rings; a mismatch where the curve is steep does not move them | no | verdict lowered from Partially Supported, Major to Supported | Table I and EM (p. 7): ρ0 is the mean of the seven lowest-temperature points, all ³He; SM p. 6 reports weak thermal coupling in ³He and unstable control near 2.0 K. Equality at low temperature therefore does not depend on the join. The join mismatch is kept as a Minor point under A-04 |
| C-03 | The claim compares rings at the same temperature, where the pristine ring cannot hold a current | partly | verdict lowered from Partially Supported, Major to Supported | p. 3, Fig. 3 (same-temperature traces; no resolved decay at 0.2 pWb, 150 nm) and Summary p. 5 ("show no detectable response or relax rapidly"). The decay of other traces stays as a caveat; dependence on the Tc shift is weighed under F-03 |
| E-03 | Relaxation was run in the critical-flux regime, so each ring starts at its own critical state whatever the applied flux | no | verdict lowered from Partially Supported, Major to Supported | p. 3 ("critical-flux regime (Φec > Φc)") and p. 5; Table S1 shows the hybrid larger at every shared temperature |
| E-06 | Larger Ueff is a larger barrier in the creep description, which the paper calls phenomenological | partly | verdict lowered from Partially Supported, Major to Supported | p. 4–5 (phenomenological collective-creep analysis) and Table S1; "collective" names the framework and no conclusion depends on the size of a slip. Blocked-by E-03 removed |
| F-03 | A uniform change through a film far thicker than graphene is unlikely; Ueff also rises | yes | none; Major kept. Blocked-by B-02 removed | p. 4 states the alternative but the abstract and Summary do not carry it, and no measurement tests it |
| F-04 | Prior gating work shows graphene couples InO clusters; cited theory supports a mechanism | yes | none; Major kept | — |
| A-03 (Contradicted, Minor) | The numerics may include the finite coil | partly | answered with evidence: Eq. A1 uses Rpl/r | — |
| E-01 (Contradicted, Minor) | μ is not exactly −1 at all temperatures | yes | none | — |

Severity changes: B-02, C-03, E-03, E-06 from Major to none (with the verdict), for the reasons and passages above. All four are headline claims, for which the rubric allows Partially Supported only with severity Major; on the rubric's tests each remaining caveat leaves the claim standing as written.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 overstated the pristine/hybrid difference between setups and did not use the SM's thermometry statement or the one-setup origin of the low-temperature values | Block rewritten; issue I-1 removed; mismatch moved to A-04 | group_B, group_A, 05, 06 | B-02, A-04, D-01 | B-02 yes |
| 2 | C-03 severity rested on a comparison the claim does not assert | Block rewritten, caveats kept | group_C, 06 | C-03 | yes |
| 3 | E-03 missed that relaxation starts in the critical-flux regime | Block, methods topic 4 and synthesis corrected | group_E, 05, 06 | E-03, E-04, E-06 | E-03, E-06 yes |
| 4 | F-03 relied on a "20% setup discrepancy" and was blocked by B-02 | Text and block corrected | group_F | F-03, F-05 | no |
| 5 | A-03 left open whether the inversion includes the coil geometry | Eq. A1 cited; comparison with the 80 nm moments added | group_A, 05, 06 | A-03 | no |
| 6 | B-01 described the Daptary result loosely | "gate-dependent Tc" | group_B | B-01 | no |
| 7 | C-006 title and identifier | Published title and DOI | citations.json, ref_12, 06 | D-01, F-03, F-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (origin of the creep formula; benchmark for checklist item P-10) and C-010 (background remark in D-01). No verdict rests on either alone. All opened sources were read as arXiv versions.
