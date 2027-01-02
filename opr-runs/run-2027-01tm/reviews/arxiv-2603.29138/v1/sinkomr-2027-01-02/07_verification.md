# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the opened source copies, not the reasoning that produced the review)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-009 (9 sources). Records were looked up by DOI or arXiv id (eight matched at once; C-009 did not match only because its reference text had no authors, now added). Quotations were compared with the copies opened in Phase 4 for C-001 to C-007 and C-009, and with the OpenAlex abstract, fetched again, for C-008. C-004 is used within its own statement: the Raquet expression it quotes holds for Tc/5 to Tc/2, which the review had not carried over (correction 2). Raquet et al. was not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, Fig. 1c | bar 205.3 px, spots 199.0 px, a = 5.84 Å | 205.5 px, 199.2 px, 5.84 Å | six spots 198.4–200.2 px, 60 ± 0.4° apart; g = 199.2/205.5 × 5; a = √8/g. Bar read between tick centres; outer edges (209.5 px) would give 5.95 Å | yes, with the reading convention now stated |
| I-1, Fig. S1 {220} | 188.6, 191.1 px; 5.86 Å | 189.3, 189.4 px; 5.85 Å | bar 196 px | yes |
| I-1, Fig. S1 other axis | 6.12 Å; ratio 1.35 | 6.11 Å; 1.355 | 4/(256.7/196 × 5); axes 88° apart | yes |
| I-1, strain scan | gap 33 meV at 5.80 Å, 22–28 at 5.83–5.89 Å, closes near 6.00 Å | 32.5; 28, 22, 22; 0 at 6.00 | read from Fig. S15b | yes |
| I-2, line in Fig. S13a | 14.2 meV | 14.25 meV | pixel position against axis frame | yes |
| I-2, curve values | 220 at 11 meV, 1380 at 14 meV; peak 2080, width 4.4 meV | 190–200; 1280–1300 (1390–1400 at 14.25); peak 2150, width 4.4 | own digitisation of the embedded image | corrected |
| I-2, σ(T), E_F = 11 meV | 220, 470, 310, 160 | 197, 463, 312, 166 | σ(T) = ∫σ(E)(−∂f/∂E)dE | corrected (rounding) |
| I-2, σ(T), drawn line | 1370, 570, 330, 160 (14 meV) | 1412, 571, 328, 163 (14.25 meV) | same | corrected |
| I-2, any E_F at 300 K | hardly depends on E_F | at most 170 S/cm for −40 to +60 meV | same | yes; added |
| I-3, cancellation angle | 39° | 39.5° | atan √(0.18/0.27) | yes; the cos²/sin² form is only approximate at 30° and 60°, now said |
| C-02 | 1140 and 1400 S/cm | 1135, 1401 | ρ_yx/(ρ_xx² + ρ_yx²) | yes |
| I-9 | ρ_xx(0) = 1.19 µΩ cm; peak 0.133; MR +23 % at 33 T | 1.194; 0.134 at 2.8 T; +22.9 % | Drude two-carrier tensor, printed parameters | yes |
| I-9 | μ₀M = 1.5 T | 1.51 T | μ₀ × 6.5 µ_B / (5.85 Å)³/4 | yes; holds for a thin plate only, now said |
| I-10, Fig. 4a | ΔΦ = 41, 48, 40, 29, 1, 170, 135° | 40.9, 48.2, 40.0, 29.6, 1.3, 169.5, 135.4° | separate colour-tracing and least-squares fit | yes |
| I-4 | rise 0.0037 µΩ cm; R² 0.737 and 0.735 | 0.00369; both printed in the Fig. 1f inset | 4.42e-4 × 4^1.53 | values yes; the stated source ("this review's refit") was wrong |
| E-02 | factor 2 "inserted by argument" | factor = 1 + (positive MR)/(negative MR) = 2 if equal; 2.4 at 2 K, 9 T | single tensor; Fig. 3c,d | no; corrected |
| I-7 | about 5 A/(K m) (Sakai) | 5.2 peak, computed maximum 3.0 | C-001 text | yes |
| A-03 | RRR 2.6–2.8 (Sakai) | about 2.6 | Extended Data Fig. 6a | yes |
| F-02 | γ about 20 mJ/(mol K²) | about 0.019 J/(mol K²) | Extended Data Fig. 7a inset | yes |

Also read again on the figures and found as stated: Fig. 3a values at 0° and 90°, the near-linear 90° curve, the flat 45° and 135° curves, Fig. 3c,d percentages, the relative signs of PHE and PLMR at 2 and 300 K in Fig. 3b, the contact layout in Fig. S8.

## 3. Quotations

All 39 claim texts were compared mechanically with the paper's text: 33 exact, one as words only, five not found. The five (C-04, D-02, D-06, G-02, G-04) were checked by eye on the page and are verbatim apart from mathematical glyphs, hyphenation, a superscript reference number and table layout. F-02 had carried an extraction artefact ("D01 - Fe1 Ga"); the page reads D0₃–Fe₃Ga, and the claim text is corrected. C-01's "mΩ cm" is what the page prints.

## 4. Consistency

`claims.json` is built from the registry and blocks by `build_claims.py`. After the change to E-02, its block, the synthesis table, the group summary and `claims.json` agree. Counts: 9 Supported, 8 Partially Supported, 12 Unsupported, 10 Contradicted; 9 Critical, 11 Major, 8 Minor, 2 Cosmetic.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (Critical) | Camera-length error of a few percent; Fig. S1 has an axis giving 6.12 Å | partly | answered with evidence: calibration cannot then support an expansion either; the isotropic Fig. 1c and XRD literature decide; said in I-1 | — |
| B-01 (Critical) | The calculation used the measured cell and Fig. S15 shows the strain dependence openly | yes | none | — |
| B-04 (Critical) | "11 meV" is a label slip for 14; the Weyl points are close by | no | answered: the circularity remains, and Fig. S13b puts the Weyl points at 11–12 meV | — |
| B-05 (Critical) | Agreement is meant at low T; magnetisation changes with T | yes (rigid-band assumption stated) | answered: the text says the AHC persists at all T; M changes about 10 % (Fig. 1d), the gap is a factor of seven for any E_F | — |
| D-04 (Critical) | Flat angles are those expected (SI S6); magnons are frozen out at 1.8 K, so the negative MR is not magnetic scattering | no for the second | answered: the magnon alternative is now limited to 100–300 K; cancellation still needs no anomaly, and the anomaly's B² onset is absent | — |
| D-06 (Critical) | Negative longitudinal with positive transverse MR at 2 K, squeeze test, carrier densities far from jetting | partly | answered, wording changed; none identifies the anomaly | — |
| D-08 (Critical) | Flat curves to 33 T are real (D-03) | yes | none: the priority claim is about a Weyl-induced effect and no like-for-like comparison is given | — |
| F-01 (Critical) | Best R² is at n = 1.53 | yes | none | — |
| G-01 (Critical) | Many independent signatures together | yes | none | — |
| A-01 (Major) | Fig. S1 carries the superlattice evidence | yes | none | — |
| B-06 (Major) | Unit or typing slip | yes | none | — |
| C-02 (Major) | 300 K and sample 2 give 1100–1300 S/cm | yes | none | — |
| C-03 (Major) | Scattering-independent AHC | yes | none | — |
| C-04 (Major) | The fit is only to ρ_yx | yes | none: ρ_xx(0) follows from the same parameters | — |
| C-05 (Major) | Knee is not at saturation (M saturates at 0.4 T) | partly | answered: 0.4 T is for another field direction; plate caveat added | — |
| D-02 (Major) | "B²" is a slip; the conclusion needs only non-saturation | no | none: the sentence is used to support the pumping mechanism | — |
| E-01 (Major) | Wiring or sign convention changed between panels | yes | none | — |
| E-02 (was Major) | The factor 2 follows from comparable positive and negative MR, and SI S4 states that condition | no | verdict lowered to Partially Supported; severity lowered to Minor | SI S4, last paragraph: (3)–(4) "are not universal, since their applicability requires that the magnitudes of the positive and negative MR components be approximately comparable"; no other conclusion depends on the exact factor |
| E-04 (Major) | AMR and anomaly differ in the sign of Δρ | partly | answered: the sign flips PHE and PLMR together | — |
| E-05 (Major) | Two-fold signals follow the anomaly form | yes | none | — |
| F-02 (Major) | Jacko scaling needs only A | yes | none: A itself is not resolved | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 treated the factor 2 as unjustified | It follows from one tensor for comparable MRs; remaining faults are "exactly", the Weyl attribution and an unexplained sign | group_E, synthesis (I-10, §4, §6, App. A), ref_20, claims.json | E-02 | Contradicted/Major → Partially Supported/Minor |
| 2 | Magnon suppression offered as an alternative for the 1.8 K negative MR, outside the range its source gives | Limited to 100–300 K; low-temperature origin stated as not identified; case for the authors added | group_D, synthesis (I-3, I-5, §7), 05_methods, citations (C-004 note) | D-04, D-06 | no |
| 3 | Fig. 1f R² values described as this review's refit | They are printed in the paper's inset | synthesis, group_F | F-01 | no |
| 4 | Fig. S13a values and thermal averages slightly off | Own digitisation values; label-slip defence and "no E_F works at 300 K" added; figure caption made to match the three curves | group_B, synthesis | B-02, B-04, B-05 | no |
| 5 | Calibration limit of SAED not carried into the conclusion | Stated; scale-bar reading convention stated | group_A, synthesis | A-02 | no |
| 6 | Fig. S5 (MnGe) used against the record claim, although those points are not scattering-independent | Removed | group_B | B-03 | no |
| 7 | Sakai's +74 meV described without saying the fit puts E_F there | Added | group_B, synthesis | B-07 | no |
| 8 | Demagnetisation argument assumed a plate without saying so | Stated | group_C, synthesis | C-05 | no |
| 9 | Squeeze-test layout | Separate current contacts in Fig. S8 schematic noted | group_D | D-05 | no |
| 10 | Extraction artefact in a verbatim claim | Corrected | group_F, registry | F-02 | no |
| 11 | C-009 reference without authors | Added | citations, synthesis App. B | — | no |

Final sweep: after corrections, no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the cited entries. Raquet et al. is quoted only as stated by C-004. Published versions of C-001, C-002, C-003 and C-005 were not opened.
