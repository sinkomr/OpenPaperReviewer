# Verification log

Done in a fresh context: yes
Web access: yes

Record lookup: `verify_citations.py` matched all 14 entries (first author and year; where it did not find the title in the reference string, the title printed by the record was consistent on reading). Claim check: `build_claims.py --paper` found all 40 claim texts exactly. Sources behind Critical and Major findings and Contradicted verdicts (C-001, C-003, C-009, C-010, C-012, C-014) were checked against the copies downloaded in this run; C-007, C-012 and C-013 are confirmed at the access level recorded (abstract or opening section).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Aarti et al., Phys. Rev. B 110, 144506 (2024) | abstract | could not open (full text) | — | stays unverified; only the CaPd2As2 field value in B-05 depends on it |

Valid: C-001 to C-007 and C-009 to C-014 (13 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-1 | T_c = 2.47, 1.82, 1.27, 1.11, 0.95, 0.82, 0.69 K for µ* = 0.10–0.20 | 2.47, 1.82, 1.27, 1.11, 0.955, 0.815, 0.688 | Eq. 7, λ = 0.65, ω_log = 1.79 THz = 85.9 K | yes |
| D-03, I-1 | 2Δ/k_BT_c ≈ 11 | 10.96 (14.8 against 0.94 K) | 2 × 0.6 / (0.08617 × 1.27) | yes |
| C-02, I-4 | 0.64, 0.52, 0.38, 0.28 µs⁻¹ | 0.642, 0.519, 0.376, 0.281 | Eq. 4, λ = 321 nm, H_c2 = 70 mT | yes |
| C-02, I-4 | (λ, H_c2) = (321, 42), (347, 40), (423, 42); 360 nm at 70 mT | (321, 42.5), (347, 40), (423, 42.5); 362 nm | least squares on curve values; on data points H_c2 = 42–42.5 mT | yes |
| C-02, I-4 | bulk H_c2 ≈ 14 mT at 0.8 K | 14 mT | 0.12 T/K × (0.92 − 0.80) K, linear near T_c | yes |
| C-03, I-5 | reduced χ² 0.09, 0.10, 0.10, 0.14, 0.43 | 0.092, 0.098, 0.101, 0.136, 0.433 | Eq. 5, gap ∝ (1 + a cos 4φ)/(1 + a), normalisation free | yes |
| E-09, I-2 | reduced χ² ≈ 5 (A = B) against about 0.1 (isotropic) | 1.57 against 0.09 (normalisation free); 4.35 against 0.12 (fixed) | same points; sphere, both branches | **no**: corrected |
| E-09 (new) | 0.26, 0.26, 0.28, 1.6, 8 for A/B = 0, 0.1, 0.3, 1, 3 | computed here | gap Δ0(sqrt(a² cos²θ + sin²θ) ∓ a \|cos θ\|), a = A/B, normalisation free | — |
| C-08 | n_s = 3.95×10²⁶ m⁻³, T_F = 1580 K, T_c/T_F = 5.95×10⁻⁴ | 3.95×10²⁶, 1581, 5.94×10⁻⁴ | paper's formulae, m* = 1.44 m_e | yes |
| B-04 | 0.0047 mT | 0.0047 mT | 0.004 µs⁻¹ / (2π × 135.53 µs⁻¹ T⁻¹) | yes |
| C-07 | 1.9 and 2.5 times; about two standard errors | 1.89, 2.47, 2.2 | 321/170, 321/130, (321 − 170)/70 | yes |
| E-04 | d × d* = 2iAk_z(Bk_x, Bk_y, −Ak_z) | same | component by component | yes |

Figure re-read for A-07 (Fig. 1(f), rendered again): the branch around M̄ has its minimum about 0.06 eV above E_F. Confirmed.

## 3. Quotations

All 40 claim texts match the paper exactly. Double- and single-quoted strings in the synthesis, methods and scrutiny files were matched mechanically: one quotation attributed to the paper was not verbatim ("indistinguishable from isotropic", I-2) and was removed. One quotation of [30] matches the source. The source values for C-09 (0.77(5), 1.03(8), α = 1.30 and 1.50) and for the disorder point (ℓ = 11.6 nm, ξ(0) = 69 nm, ξ0 = 509 nm) match arXiv:1304.7148v2.

## 4. Consistency

Before changes, the blocks and `claims.json` agreed (`build_claims.py`, 0 problems). `claims.json` was rebuilt from the blocks afterwards, and the synthesis table and headline table were updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | µ* = 0.16 lies in the usual range, and 1.27 K does exceed 0.94 K | partly | verdict Contradicted → Unsupported; severity stays Critical | App. B, Eq. 7: the stated range includes µ* ≈ 0.18, so the excess is not robust; the data do not invert the claim, they fail to establish it |
| D-03 | The anisotropic solution is the standard method and gives nodes | yes | none | — |
| D-04 | Nodes in theory against a full gap in data; TRS breaking also argues against plain s-wave | yes | none | — |
| E-08 | The nodes are on the k_z axis, where no band crosses E_F | yes (continuum form accepted; lattice form not evaluated) | none | — |
| E-09 | Point nodes miss the open sheets, so the state is gapped, and A, B are free | no: the review's comparison overstated the misfit and covered A = B only | recomputed; verdict Unsupported → Partially Supported; severity Critical → Major | Sec. IV, p. 8 and Fig. 1(d): full gap on the sheets for the continuum form; the reviewer's sphere fits show compatibility for A/B ≤ 0.3, so the narrower form stands |
| E-10 | GL theory gives a stable chiral state over a wide region, and other channels are excluded | yes: permitted is not selected | none | — |
| E-11 | "Consistent with" is a modest statement | yes | text updated for the new E-09 result | — |
| F-01 | The wording is "promising candidate" | yes (Major, narrower form stands) | none | — |
| F-02 | "Clean" means chemically clean and symmorphic (Sec. I, p. 1) | yes for the word; the platform is for triplet pairing, which is not shown | none | — |
| C-02 | Low-temperature flatness is visible in raw 5 mT data | yes: C-04 unaffected; λ and gap values still depend on H_c2 | none | — |
| C-03 | Table I prefers the isotropic model | yes | none | — |
| C-09 | 1.03 is also in [30], and the paper already reads the jump as reduced | yes for the first | severity Major → Minor (verdict unchanged) | Sec. IV, p. 6: the jump is already treated as reduced and at odds with an isotropic gap; 0.77 strengthens that reading, so a correction of the number leaves the conclusions standing |
| A-07 | Surface states do cross E_F, and the candidacy rests on the Z2 bulk | no | severity Major → Minor (verdict unchanged) | Abstract and Sec. III A (p. 3), Fig. 1(f): branches crossing E_F are shown (A-06); Sec. IV, p. 8: the topological route rests on the Z2 metal state, not on isolation |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | χ² ≈ 5 against 0.1 compared a fixed-normalisation fit with a free one; only A = B was tried; "nearly isotropic for small A" does not hold on a sphere | Recomputed like for like over A/B; E-09 rewritten | group_E, synthesis (I-2, tables, limits) | E-09, E-11 | yes, E-09 |
| 2 | D-02 marked Contradicted on a sensitivity argument | Unsupported | group_D, synthesis | D-02 | yes |
| 3 | C-09 rated Major | Minor; moved from section 3 to section 4 | group_C, synthesis | C-09 | no |
| 4 | A-07 rated Major | Minor; moved from section 3 to section 4 | group_A, synthesis | A-07 | no |
| 5 | E-02 said the paper misstates the criterion, although "inequivalent sites" is also the source's wording | Reworded: the paper omits "related by symmetry" | group_E | E-02 | no |
| 6 | B-05 summary said "two of the three values" | Reworded to what was checked | group_B | B-05 | no |
| 7 | D-04 summary wording | Reworded | group_D | D-04 | no |
| 8 | Non-verbatim quotation in I-2 | Removed | synthesis | E-09 | no |
| 9 | C-02 did not say whether the data points give the same H_c2 | Added that they do | group_C | C-02 | no |

Final sweep: no source was marked as an error, so none remains in use; no other phase file repeats the old χ² ≈ 5 comparison.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Aarti et al. 2024), the CaPd2As2 spontaneous-field value compared in B-05. No Critical finding or Contradicted verdict rests on it.
