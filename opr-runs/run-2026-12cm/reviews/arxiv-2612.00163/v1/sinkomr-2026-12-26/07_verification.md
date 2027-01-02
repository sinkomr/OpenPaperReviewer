# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source was found in error. Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010, C-011 (10 sources). C-009 (Novaco and McTague) was not opened (record only) and stays unverified.

The record lookup matched 10 records after C-001's identifier was changed to the journal DOI (the arXiv record is dated 2002, the article 2003). C-002 is a Zenodo DOI, which Crossref does not hold; the deposit itself was read. Quotations of C-001 to C-007 and C-010 were matched against the local copies. Those of C-008 and C-011 (abstracts; no Major finding rests on them) were not re-fetched.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, C-04, I-1 | 0.14 and 0.33 eV; 0.58 and 1.55 eV | same | deposit E* tables; 0.14/0.58 = 0.24, 0.33/1.55 = 0.21 | yes |
| C-04 | monotonic rise, about 25 standard errors | System 1 not monotonic | E*: 0.030 (6°), 0.016 (8°), 0.100 (20°), 0.046 (22°), 0.162 (28°), 0.139 (30°) | no |
| C-03, C-04 | plate model survival 0.21 | 0.205 | (1/136 − 1/445)/(1/36 − 1/345) | yes, but see next row |
| C-03, C-04 | residual matches the plate model, no second channel | components do not match | model: interface = 2 × total, graphene = −total. System 3, 30°: +0.147, +0.107, island +0.139 eV. System 1, 30° (per-atom files summed here): +0.055, −0.054, island −0.001 eV. The model's fraction also includes tether energy, which the deposited totals leave out | no |
| C-04 | System 1 residual | flat before correction | log potential energy 30° − 0° = −0.001 eV; excess kinetic energy −0.144 eV × 0.969 gives E* = 0.139 eV | new |
| C-05 / I-1 | 100 N/m is about three times 31 N/m | 3.2 | 100/31 | yes |
| D-03, I-2 | torque about 1/37 of static | 1/37 | Rω/v = 59 × 0.122/100 = 0.072; (Rω/4v)/(2/3) = 0.027 | yes |
| D-03, D-04 | τ ≈ 14 kPa; 1.04 MPa/30 kPa = 35 | 13.9 kPa; 35 | 1.5 × 0.0625 J/m² × 0.00873/59 nm | yes |
| D-04 | one 7° crossing for the 131.5 nm island; triangle 7500 nm² | same | one row in the crossings CSV; (√3/4) × 131.5² = 7488 | yes |
| E-02 | ΔRMSDz 0.34 at 3, 0.07 at 8 N/m, half gone near 1 N/m | 0.34 at 1, 0.07 at 3, 0.01 at 8 N/m | (rugosity(k) − 1.3414)/1.4015 | no |
| A-07 | 29 retained moiré-derived directions | 29 | measurements.csv: 11 + 6 + 6 + 6 | yes |
| C-02; D-02 | 6.7 meV/nm²; K/A = 0.063 eV/nm² | same | 1050/155.8; (2π × 0.638 GHz)² × 0.98e-37/155.8 nm² | yes |

## 3. Quotations

All 33 claim texts were matched mechanically: 30 exact, 1 (E-02) on words only, and 2 (B-05, C-01) not found because of two-column line breaks. All three were checked by hand and agree with the text. The SI and main-text passages behind the Major findings were read in the text extraction.

## 4. Consistency

No differences between blocks, synthesis table and `claims.json` after the changes below (`claims.json` rebuilt from the blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | k = 100 N/m is a finite foundation (SI S16); the model predicts about 0.21 survival; the ≈0.15 eV tolerance is stated (Sec. II.B, Fig. 3 caption) | partly, and with a wrong inference | answered with evidence; confidence High → Medium; Major kept (headline claim standing only in narrower form) | — |
| C-05 | the sentence is about complete suppression, where Eq. 1 gives zero (Sec. II.D: "vanishes for a rigid substrate") | no | answered with evidence; confidence High → Medium; Contradicted and Major kept, a judgement experts may weigh differently | — |
| D-03 | SI S15: the bound "does not depend on how the island rotates during the push"; SI S4: 20 crossings all end aligned, within seconds of retraction, so the tip cannot be supplying a random-sign torque | yes for S15 (it needs the island to arrive still misaligned); S4 does not show rotation at rest | none. Borderline with Unsupported; kept because a conditional static bound holds | — |
| D-04 | largest curvature estimate taken, so the bound is conservative (SI S15) | yes | none | — |
| F-05 | the sentence closes a paragraph that already says the rule "is expected to hold" for other crystals | no | severity lowered Major → Minor | Sec. III, the sentences before: "the same rule is expected to hold for rigid crystals physisorbed on two-dimensional sheets". The Pb/graphene conclusions and the hedged prediction (E-04, Minor) stand; only that qualifier is missing |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Restrained residual said to match the plate model and to need no other channel | replaced by the component comparison; origin left open | group_C, synthesis | C-03, C-04, C-05 | no |
| 2 | System 1 restrained rise called monotonic with few-meV errors | corrected; scatter and kinetic-correction origin stated | group_C, 05_methods, synthesis | C-04 | no |
| 3 | E-02 k values attached to wrong numbers | corrected; the sentence's "monotonic" holds | group_E, 05_methods, synthesis | E-02 | Contradicted → Partially Supported (Sec. II.D wording is about the monotonic trend); confidence High → Medium |
| 4 | F-05 rated Major | Minor, moved from main problems to minor points | group_F, synthesis | F-05 | no |
| 5 | E-03 said the restrained MD shows 0.21 survival | reworded | group_E | E-03 | no |
| 6 | C-001 identifier and note | journal DOI added | citations.json | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Novaco and McTague), used only as the origin of the construction in A-05; the 21° and 12° arithmetic was checked without it.
