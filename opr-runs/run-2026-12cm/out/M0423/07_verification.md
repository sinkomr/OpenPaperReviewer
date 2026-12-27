# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Miller and Toner, PRE 109, 034606 | full_text (preprint) | error | misattributed | title corrected to "Spinodal decomposition and phase separation in polar active matter"; the statements attributed to it stand |
| C-005 | Das et al., PRX 14, 031008 | full_text (preprint) | error | unsupported | the recorded quotation on transient particle chains is from C-004's preprint; quotation replaced, A-07 now cites C-004 for that statement, ref_13 note repaired |
| C-010 | Raffel et al., Particle Image Velocimetry | none | could not open | — | stays unverified; checklist benchmark only |
| C-011 | Cates and Tailleur 2015 | metadata | could not open | — | stays unverified; checklist benchmark only |

Valid: C-001, C-003, C-004, C-007, C-008, C-009 (6 sources).

Records: the lookup matched 9 entries. C-009 is a DOI handle lookup, so "no record" is the expected result; the handle service still returned response code 100 (not found) during this phase. Quotations from C-001, C-002, C-003, C-004 and C-008 were matched in the fetched texts, and C-007's in the abstract re-read from OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, I-1 | denominator 2a | 2a | δQxx = γp0δpx/4Dr; δpx coefficient before elimination is a − 3bp0² − γ²p0²/8Dr = −(2a − γ²p0²/4Dr); adding −γp0δQxx gives −2a | yes |
| C-05 | factor 1 + γ²/(8Dr b) | same | 2a/(2a − γ²p0²/4Dr) = a/(b p0²) = (b + γ²/8Dr)/b | yes |
| C-05 | S.69a does not follow from S.68b and S.69b | same | S.68b with S.69b gives 2a + γ²p0²/8Dr | yes |
| B-13, I-2 | Σ ≈ 0 to 0.2 at φ0 0.17–0.22, v0 7.5–9 | 0.00 to 0.17 | pixel colours of Fig. 3g matched to its colour bar | yes |
| B-13 | Σ at v0 = 15: about 0.5 (φ0 0.175), below 0.1 (φ0 0.22) | 0.53, 0.05 | same method | yes (added in this phase) |
| B-13 | 0.97 implied by the angle | 0.973 | cos(2 × 6.7°) | yes |
| B-13 | theory line from about 12 µm/s, ends at φ0 ≈ 0.175 | same | read from Fig. 3g | yes |
| A-05 | in-stream peak about 14.5 µm/s | 14.4 | Fig. 1h | yes |
| A-05, B-13 | whole-field mean speed about 8.1 to 8.5 µm/s | 8.1 (black curve), 8.5 (two partial curves) | integration of curves traced from Fig. 1h | yes (added in this phase) |
| B-01, I-3 | 0.008 and 0.034 s⁻¹ | 0.0077 and 0.034 | 0.15/4.4², 0.15/4.4 | yes |
| B-03 | friction values follow | 32.7, 332 | needs η ≈ 0.89 mPa s and the mean of ∥ and ⊥ | yes, caveat added |
| B-10 | box about 1 mm at φ0 = 0.12 | 1.0 mm | √(10⁴ × 12 µm² / 0.12) | yes |
| A-11 | cell about 23 µm² | 23.4 µm² | 768 × 576 / (159 × 119) | yes |

## 3. Quotations

All 40 claim texts were matched against the paper's text: 32 exact, 2 as words only (B-01, C-06; numbers and primes checked by hand, correct), 6 not found (A-09, B-03, B-12, B-13, C-05, C-07). The six were checked by hand: they are split by a figure, footnote or page break, or are equations or a figure label, and are verbatim at the stated locations. The Movie 1 values (φ0 = 0.22 ± 0.01, v0 = 8.44 ± 0.02 µm/s) are verbatim in S5.

## 4. Consistency

`claims.json` was rebuilt from the blocks. The synthesis table was updated for C-01 (severity) and D-02 (confidence). No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | the comparison is with the slowed dilute phase; 8.44 µm/s is not the free speed; chains collide less | partly | answered: the argument resting on 8.44 µm/s was rewritten; verdict and severity kept because neither collisions nor free speed is measured and Sec. VIII concludes that motion is enhanced | — |
| A-09 | PIV shows locally coherent motion; Movie 2 shows flocks | yes | none (polar order outside is not quantified) | — |
| A-10 | Sec. III says streams emerge from flocks in experiment and simulation | yes | none (no experimental data shown for it) | — |
| B-01 | S1 C 2 openly states the value is an assumption | partly | answered; Major kept because the experimental conclusion (Sec. VII) does not carry the limitation | — |
| B-13 | the claim is qualitative; the free speed may exceed 8.44 µm/s | no | answered with Fig. 3g values at higher speed: helps at φ0 ≈ 0.17, not at 0.22 | — |
| C-01 | S3 D says openly that b was not derived | no | severity lowered Major → Minor | S3 D, p. 25: "we do not have an expression for the parameter b". The sentence in Sec. V needs rewording; the effect of the missing value on results is carried by C-04 (Major) and C-07 (Major) |
| C-04 | b enters only through p0, which could have been measured | no | answered: Eq. (6) defines p0 with b and the paper reports no measured p0 | — |
| C-05 | a density dependence of a coefficient gives the denominator | no | answered: γ′ changes the numerator and adds a term to B, never the denominator | — |
| C-07 | boundary uses flocking-phase values; nematic term survives the correction | partly | answered in the block | — |
| C-09 | "captures the behavior" is meant qualitatively | yes | none; the narrower, qualitative statement is what is recorded | — |
| D-01 | simulations and theory are the usual way to assign a mechanism | yes | none (the model gives no streams at the quoted point) | — |
| D-02 | the next sentence says the effects must be strong enough | partly | answered: covers size, not sign; confidence High → Medium | — |
| D-03 | Q is not a field of standard Toner–Tu; "usually" hedges | yes | none; substitution of Eq. (7) into −∂β(wQαβ) was rechecked and gives only λ-type and pressure-type terms | — |
| D-06 | Sec. VIII argues motion is enhanced and ordering precedes separation | yes | none (rests on A-05 and on the theory) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-005 carried a quotation from another paper | quotation replaced; A-07 cites C-004 | citations.json, group_A.md, ref_13.md, synthesis | A-07, A-09, B-04 | no |
| 2 | C-002 title wrong | corrected | citations.json, synthesis | — | no |
| 3 | A-05 and I-5 treated 8.44 µm/s as the established free speed | rewritten; v0 provenance and field mean added | group_A.md, synthesis, 05_methods.md | A-05 | no |
| 4 | B-13 did not address a higher free speed | added | group_B.md, synthesis | B-13, D-01 | no |
| 5 | C-05 did not say where the denominator comes from or address density dependence of γ | added, including the γ′ terms Eq. (8) lacks | group_C.md, synthesis | C-05 | no |
| 6 | C-04 and C-07 lacked the authors' replies | added | group_C.md | C-04, C-07 | no |
| 7 | C-01 rated Major for a limitation the paper states | Minor | group_C.md, claims.json, synthesis | C-01 | severity only |
| 8 | D-02 confidence; reply not addressed | Medium; reply added | group_D.md, claims.json, synthesis | D-02 | no |
| 9 | B-03 omitted the viscosity and averaging needed for Table I; B-01 wording | added | group_B.md | B-01, B-03 | no |
| 10 | synthesis said "cannot derive"; limits claimed a numerical check not logged here | reworded; limits updated | synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (PIV practice benchmark, A-03 and methods) and C-011 (checklist benchmark). No verdict of Contradicted and no Major finding rests on either.
