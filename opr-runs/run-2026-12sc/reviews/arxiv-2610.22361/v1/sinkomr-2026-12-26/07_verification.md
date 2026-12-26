# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Gerguri et al. (2026) | full_text | error | other | ∆max range in F-07 corrected to 0.69-0.83 meV |
| C-006 | Hedo et al. (1995) | abstract | error | unsupported | A-01 no longer cites it as stating compensation |
| C-007 | Higuchi, Hasegawa (1996) | abstract | error | unsupported | A-01 no longer cites it as stating compensation |
| C-012 | Caroli, Cyrot (1965) | metadata | could not open | none | stays unverified; marked in the synthesis |

Valid: C-001, C-002, C-003, C-005, C-008 to C-011, C-013 to C-016 (12 sources). All 16 records matched on identifier lookup (`verify_citations.py`). Quotations of C-002, C-003, C-004, C-010, C-011, C-013 to C-016 were found in the downloaded preprint text; those of C-001 and C-005 to C-007 were compared with the OpenAlex abstract. C-008 and C-009 were not reopened; no verdict rests on them.

## 2. Numbers

Recomputed in Python. The Debye, mass and specific-heat rows were rerun from the review's own script, so they are a repeat and not an independent derivation.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-06 | kF 3.76 nm⁻¹; ℓe 63 nm, ℓh 42 nm | 3.76; 62.9, 42.1 | kF = (3π²·1.8e27)^(1/3); ℓ = ħkFµ/e | yes |
| A-06 | ξ0 7.1 nm; ℓ/ξ0 9 and 6 | 7.12; 8.8, 5.9 | sqrt(Φ0/(2π·6.5 T)) | yes |
| D-04 | curves need field-suppressed gaps | rms 0.001-0.016e-3 with sqrt(1 − H/Hc2(T)), Tc 5.8 K; 0.18-0.85e-3 without | own extraction of the six curves | yes |
| D-04 | (test added) | zero-field R(T) with free be, bh needs negative bh at 2-4 T | least squares against the drawn curves | supports D-04 |
| D-04 | Fig. 3(d) coefficients are those of the curves | free be, bh with the scaled gaps: within 0.02 T of the values used | least squares | yes |
| D-05 | curves within about 0.3e-3 of data | rms 0.34e-3, max 0.61e-3 at 0.5 T | marker coordinates minus curve | no: corrected |
| D-07 | 0.26-0.46e-3 at 2.1 K, 0.25-1 T | 0.26-0.44e-3 (zero-field), 0.26-0.47e-3 (scaled), Tc 5.8 or 5.95 K | Eq. (1) | yes |
| D-07 | bound R ≤ 1 exceeded "by a large margin" | 1.1e-3 at 0.25 T against 2.1e-3; at 0.5 T the bound (1.6e-3) exceeds the data | λ0·bh | partly: reworded |
| D-02 | 0.30e-3 at 2.23 K, 0.5 T | 0.29-0.30e-3 | 0.13e-2 × 0.5 / 2.23 | yes |
| D-02 | 1.4e-3 at 2.1 K, 0.5 T; ±0.4e-3 at 0 T | same | Fig. 2(b) inset | yes |
| A-04 | 1.75e-3, 2.13e-3 | 1.75e-3, 2.13e-3 | (Lxy/L0)·L0σ·(µe − µh) | yes |
| B-04 | 29.1 | 29.13 | 1.01 × 28.1 + 0.75 | yes |
| C-02 | Casimir 0.44 mm; prefactor ratio 25 | 0.437; 25.0 | rerun | yes |
| A-05 | m* 37 and 8 me | 37.1, 8.0 | rerun | yes |
| B-01 | 5.7% and 1.9% rms | 5.71%, 1.86% | rerun | yes |

## 3. Quotations

All 38 claim texts were matched by `build_claims.py` and then compared again with all end-of-line hyphenation and punctuation removed. Four carried extraction artefacts or lost a symbol and were corrected in the registry, blocks and `claims.json`: A-04 ("mea- (n) sured"), E-01 ("(n) (n)"), E-03 (square root missing from the gap law) and E-04 ("vortex- state", "re- (n) covery"). The script still lists some texts as not found because words are hyphenated across lines ("temperature-independent", "low-field", "two-gap" and similar) or because superscripts and the radical sign extract differently. C-02 differs only by a page number inside the extracted sentence.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis appendix was updated for A-05 and D-04. Counts: 10 Supported, 16 Partially Supported, 9 Unsupported, 2 Contradicted, 1 Cannot Evaluate; 13 Major, 15 Minor, 10 none.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | The labels come from κxy and the paper says so; the ratio follows from them | no | severity lowered | p. 2, "assignments are established by κxy below": the fault is the word "confirms"; no conclusion depends on the ratio being independent |
| A-06 | None from the paper: its printed inputs give ten times the printed ℓ | yes | none | — |
| A-07 | RRR 5-8 and Lxx → L0 show impurity scattering dominates, clean or dirty | no | answered with evidence; verdict kept, since neither constrains the vortex state | — |
| B-03 | The two-gap fit is good and reproducible | yes | none | — |
| C-03 | Eq. (18) has no fitted number | yes | none | — |
| D-02 | The temperature sweeps stop at 2.23 K, so a steep T dependence is possible | yes | none | — |
| D-03 | κxy is linear and near Wiedemann-Franz above Tc | yes, for the normal state only | none | — |
| D-04 | The supplement states the sqrt(1 − H/Hc2) gap scaling | no: the review said the text does not state it | verdict lowered to Partially Supported; severity lowered to Minor | SM, "BRT model in the mixed state": the scaling is disclosed for κxx with no extra free parameter; writing it into Eq. (1) leaves the fits as drawn |
| D-05 | The curves follow the sign change and trend | partly | residual corrected; Major kept | — |
| D-07 | The claim is about the sign and the 1 T scale | yes | none | — |
| E-02 | The paper says the intercept is not the zero-field response | yes | none: it still calls it a direct signature | — |
| E-04 | p. 4 leaves the range of the linear regime open | yes | none | — |
| F-02, F-03 | Within the model only the stated assignment gives the sign change | yes | none | — |
| F-04 | The statement is cited to Ref. [31] | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said the gap field law is not stated anywhere | The supplement states it for κxx; I-2 moved to the minor points | 03 D and F, 05, 00, 06 | D-04, D-05 | D-04: Contradicted, Major → Partially Supported, Minor |
| 2 | Said curves follow data within 0.3e-3 | 0.34e-3 rms, up to 0.6e-3 at 0.5 T | 03 D, 05, 06 | D-05 | no |
| 3 | Severity of the circular mass-ratio statement | Major → Minor | 03 A, 06 | A-05 | severity only |
| 4 | Gave the dirty limit as the only support for fixed lifetimes | Added RRR and Wiedemann-Franz support and its limit | 03 A, 06 | A-07 | no |
| 5 | "13.0 K is above, not near" 12.8 K; µSR range mixed isotropic and anisotropic values | Reasoning and range corrected | 03 F, 06, citations | F-07 | no |
| 6 | Compensation attributed to abstracts that do not state it | Sentence rewritten | 03 A, citations | A-01 | no |
| 7 | Bound argument overstated | Restricted to 0.25 T | 03 D | D-07 | no |
| 8 | Four claim quotations not faithful | Corrected | 02, 03 A and E, claims.json | A-04, E-01, E-03, E-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement that was in error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (Ref. [37], Caroli-Cyrot), which only its title informs: E-04 describes it as a dirty-alloy result on thermal conductivity. E-04's verdict rests on the paper's own length scales.
