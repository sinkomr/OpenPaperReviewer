# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Rao et al., J. Appl. Phys. 83, 6995 (1998) | abstract | error | unsupported | The review said the authors discussed the negative MR in terms of magnetocrystalline anisotropy. The abstract (Crossref, OpenAlex) attributes it to spin fluctuations near Tc and to AMR. Corrected in E-04, the synthesis, ref_37 and citations.json; the argument is strengthened, no verdict changed by it. |
| C-010 | Tsunoda et al., Appl. Phys. Express 3, 113003 (2010) | metadata | could not open | — | Kept as unverified; no finding rests on it. |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-011, C-012, C-013 (11 sources).

Record lookup (verify_citations.py): 12 match; C-011 was flagged only because the reference text had no year, now added. Titles that could not be compared because of markup (C-004, C-007, C-008, C-012) were compared by eye. Quotations from C-001, C-003, C-006, C-007, C-011, C-012 were matched mechanically against the text read; those from C-002, C-008 and C-013 were checked by eye where two-column extraction broke the match. The C-013 quotation was replaced by one that mentions higher-order crystalline terms, which is what C-06 uses it for.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03 | τ = 11.4 ps | 11.45 ps | β·2πh(ε−εF)²/(e⁴υ³) with β = 2.4×10⁴, 2.66 meV, 1.34×10⁵ m/s | yes |
| E-03 | Landau spacing 18 meV at 14 T | 18.2 meV | υ√(2eħB) | yes |
| E-03 | quantum limit 0.30 T | 0.299 T | µ²/(2eħυ²) | yes |
| E-03 | 2×10⁵ S/m, 23 times below 4.7×10⁶ | 2.0×10⁵, ratio 23.4 | e³υτB/(4π²ħ²), one node pair; β·14² = 4.7×10⁶ | yes; the matching τ is about 270 ps, longer than 12 ps (added) |
| E-03 | 380 ps, 10 T for µ = 15.4 meV | 382 ps, 10 T | scale by (15.4/2.66)² = 33.5 | yes |
| D-01 | 25° at 12 T, 21° at 14 T | 24.6°, 20.7° | numerical minimisation, K sin²θ with 10 T, easy axis 20° off [110]o | yes |
| E-05 (added) | M at 29° in plane, 19° out of plane for H at 22.5°, 12 T | 29.1°, 18.9° | same model | new |
| B-05, E-05 | Δρxx/ρxx at 2 K: −0.14, −0.23, −0.01 (22.5°); −0.03, −0.14, −0.06 (45°); −0.13 (90°) | same within ±0.01 | read by eye from the 300 dpi crop of Fig. 3 | yes |
| E-05 | no node within about 50 meV at αM = 22.5° | closest plotted about 54 meV | Fig. 5(d) by eye | yes |
| C-02, E-09 | Fig. 4(a) MR and ΔMR values | same within ±0.005 | read by eye from Fig. 4(a) | yes |
| C-03, C-04 | ratios 0.73, 0.79, 1.4, 1.8, 3; 0.16–0.17, 2.7, 2.2 | same | read from Fig. 4(b),(c) | yes |
| E-08 | "sin 2α, not sin α" | the paper's sin α multiplies \|Ea\| ∝ cos α | \|Ea\| sin α = (Δρa j/2) sin 2α | **no**: the finding was wrong |
| A-02 | 19.4 % | 19.4 % | 1.8/9.3 | yes |
| E-02 | about 1600 e²/h | 1590 | 4.5×10⁶ × 13.7 nm / 3.87×10⁻⁵ S | yes |
| B-02 | 1.67×10⁷ at 14 T | 1.67×10⁷ | 1.2×10⁷ + β·196 | yes |
| C-07 | 10.7 arb. units per Δρ/ρ | about 10.7 | 1.28 / 0.12 | yes |
| E-06 | 0.5 µΩcm | 0.5 µΩcm | 10⁻¹⁵ Ω m² / 200 nm | yes |

## 3. Quotations

All 32 claim texts were matched mechanically against the paper's text: 32 exact. The paper's phrases quoted in the synthesis and in the blocks that bear on Critical and Major findings were checked against the same text.

## 4. Consistency

claims.json is built from the registry and the scrutiny blocks. The synthesis appendix was updated for E-03, E-08 and E-09.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-04 (Critical) | At 2 K the H ⊥ I MR is near zero while H ∥ I is strongly negative | no | answered with evidence (AMR gives the same contrast; ref. 37 attributes it to spin fluctuations and AMR) | — |
| E-05 (Critical) | The picture is only qualitative; M need not follow H at 22.5° | partly | answered with evidence (estimated M direction lies at no calculated angle and gains no nearby node) | — |
| F-03 (Critical) | Fig. 1(d) shows a large anisotropy, which must matter | yes (A-02, E-07): a field-independent term cancels in the field-induced change | none | — |
| B-05 | The sentence refers to the local dips at the principal axes | partly | answered with evidence; severity kept, since the α = 22.5° value bears on E-05 | — |
| C-02 | "NLMR" in the caption means ΔMR | no | answered: p. 2 defines NLMR as the MR at φ = 0° | — |
| C-03 | "≈ 1" is loose and meant against 0.2 and 2.3 | yes | none; at α = 45° the 100 K ratio (1.8) is close to the low-T one, so main characteristic (ii) is narrowed | — |
| C-04 | The 2–5 K values are what is quoted | yes | none | — |
| C-06 | p. 3 ties C4φ to cubic crystalline AMR [24], absent in a monoclinic cell | yes: fourth-order terms are allowed in lower symmetry, and M may lag H | none | — |
| D-01 | "Mostly along" allows a 25° deviation | partly | none; the out-of-plane tilt is outside the calculated geometry | — |
| E-03 | Only a lower bound is claimed, and the correct regime needs a still longer τ | no | verdict lowered: Contradicted to Unsupported; severity kept Major | p. 4, "thereby justifying the criterion of τinter ≫ τintra": the bound is used only as an inequality, which is not shown false; no lifetime follows from either formula, so the bound itself is not established |
| E-07 | The anisotropy term dominates below 25 K (p. 4) | yes: it has no dependence on the field angle | none | — |
| E-09 | ΔMR does rise below 25 K | no | verdict lowered: Contradicted to Unsupported; severity kept Major | Fig. 4(a), lower panel, and p. 3: the rise the sentence names is in the data; what is missing is any sign that it is anomaly-specific (α = 90° has the same ΔMR at 100 K) |
| F-02 | p. 2 limits the exclusion to noncrystalline AMR | yes | none: the Summary drops the qualifier and the anomaly attribution needs the wider exclusion | — |

No severity was changed for any Critical or Major finding. E-08 (Minor) was withdrawn, see below.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-08 overlooked that \|Ea\| itself contains cos α, so the paper's sin α expression is the sin 2α form | Block rewritten; minor point and methods entry removed | group_E, 05, 06 | E-08 | yes: Contradicted (Minor) to Supported |
| 2 | E-03 verdict stronger than the evidence | Defence added; verdict changed | group_E, 06 | E-03 | yes: Contradicted to Unsupported |
| 3 | E-09 verdict stronger than the evidence | Defence added; verdict changed; 06 I-4 reworded | group_E, 06 | E-09 | yes: Contradicted to Unsupported |
| 4 | Rao et al. misdescribed | See Sources | group_E, 06, ref_37, citations.json | E-04 | no |
| 5 | E-04 and E-09 listed blocked-by although each fails on its own grounds | Blocked-by removed (dependencies remain in the registry) | group_E | E-04, E-09 | no |
| 6 | Defences not recorded | Added | group_B, group_C, group_E, group_F, 06 | B-05, C-02, E-04, E-05, F-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error; C-005 is used only with its corrected description.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (Tsunoda et al.), listed only in the reference triage and the sources table; no verdict or finding rests on it.
