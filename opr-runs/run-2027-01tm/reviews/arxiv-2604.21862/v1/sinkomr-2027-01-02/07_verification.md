# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List of sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-019 (19 sources). Records: all 19 lookups match after the fix below; C-006 was first reported as a year mismatch because the reference string gave no year (added). Text checked again in this phase for the sources behind Critical, Major and Contradicted findings: C-001, C-002, C-003 (abstract), C-007, C-009, C-010, C-011. C-018 (Xiong et al.) had been unverified: a preprint under a different title (arXiv:1503.08179) was found and opened, giving n = 1.04 × 10¹⁷ cm⁻³. C-019 (Liu et al. 2012) was added for the HLN expression, which the review had used without a citations entry. Works named only in the Phase 1 triage as records of the paper's own bibliography are not entered, since no statement of the review rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, Fig. 3b | steepest near 53 K, about 6 × the slope at 68 K | about 5 to 6 × | (0.73 − 0.42)/(55.8 − 49) ≈ 0.046 /K; (0.25 − 0.19)/(71 − 65) ≈ 0.010 /K, read from a 300 dpi rendering | yes |
| E-06, 5 nm | Bϕ 0.49 T, bracket 0.307, 9.1 × 10² S/m, \|α\| ≈ 12 | 0.491 T, 0.3068, 908 S/m, 12.3 | HLN at 2 T, Lϕ = 18.3 nm, \|α\| = 1.2, over 5 nm; plotted 9.3 × 10³ | yes |
| E-06, 20 nm | Bϕ 2.48 T, bracket 0.0247, 18 S/m, \|α\| ≈ 68 | 2.477 T, 0.02474, 18.3 S/m, 68 | as above, Lϕ = 8.15 nm, over 20 nm; plotted 1.04 × 10³ | yes |
| E-03, σ(0) | 1.4 to 1.5 × 10⁶ and 1.0 × 10⁵ S/m | 2 K: 1.44 × 10⁶, 1.00 × 10⁵; 50 K: 1.50 × 10⁶, 1.01 × 10⁵ | 3.3e4 × 1.0234/0.0234; 7.4e3 × 1.08/0.08; 2.15e4 × 1.0145/0.0145; 6.35e3 × 1.067/0.067 | yes |
| E-03, sheet resistance | 140 Ω, 500 Ω | 139 Ω, 500 Ω | 1/(σ t) | yes |
| E-03, densities (added) | total ratio about 11; mobilities about 4 × 10³, 3 × 10³ cm²/Vs | 11.3; 3970, 3100 | (1.745 + 0.521) × 10¹⁹ / (1.34 + 0.67) × 10¹⁸; σ/(ne) | yes |
| E-05, Fig. 4a–e | notch about 2 × 10³ S/m, maxima ±0.25 T | same | read at 300 dpi; dσ/dH flat at ±5000 down to about 0.3 T | yes |
| E-07, Fig. 4e | sloped line follows 100 K points | same | 300 dpi crop: line runs through red points, horizontals through black | yes |
| B-01, Figs. 1i, 2d | 400 meV marked; interior floor about 0.25 eV, V-shaped | same within ±0.05 eV | marks at −0.185 and +0.22 V; embedded images | yes |
| C-01, Fig. 2d | only A#5, A#6 above | same | embedded image | yes |
| A-04 | 5.14/√2 = 3.63 Å; 3.8 Å is 4.6 % larger | 3.635; 4.55 % | arithmetic | yes |
| E-11 | 175, 17 | 174.5, 17.5 | 1.745e19/1e17, /1e18 | yes |

The Fourier periodicities of Figs. 1g and 1h (A-02, A-04) were not recomputed; no Critical or Major finding rests on them.

## 3. Quotations

All 40 claim texts were matched against the paper's text: 37 exact. A-04, C-02 and C-05 were not matched mechanically and were checked by hand: they are verbatim apart from line-break hyphenation, a page break and the square-root sign.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks after the corrections. The synthesis table was updated to match (E-03, E-05, E-06, E-07).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 (Critical) | The abstract and Conclusion say only "consistent with"; Lu et al. find non-trivial phases in Bi(110) bilayers | partly | Lu's positive result added to I-1; verdict and severity kept, since no form of the topological identification is established | — |
| C-03 (Critical) | Reis et al. also infer edge states from STS | yes, C-01 and I-4 (no terminated-edge profile or decay length) | none | — |
| D-03 (Critical) | "Enabling" means making possible; p. 5 says detection is beyond scope; the Conclusion claims only proximity | yes, I-2 quotes both | none: the sentence says "demonstrate", and the disclaimer does not withdraw it | — |
| F-02 (Critical) | Ingredients are only "anticipated"; EuO with in-plane anisotropy is shown | yes | none: gap topology and helical edges, two of the three, are not shown | — |
| E-03 (Critical) | Thin film has much higher carrier density (p. 8), "as surface conduction becomes prominent"; Hall sign changes | no | answered with evidence (density ratio exceeds what a common surface channel gives); overstatement about implausible conductivities removed; confidence High to Medium | — |
| A-01 (Major) | (012) orientation and atomic order are shown | yes | none | — |
| B-01 (Major) | Fig. 1i shows a flat 400 meV floor on the continuous film; Fig. 2d is on islands and a wider range | yes | none | — |
| B-04 (Major) | Both systems have a large room-temperature gap | yes | none | — |
| C-01 (Major) | Contrast reported on several islands (p. 5) | yes, C-04 | none | — |
| E-02 (Major) | Data are in Fig. S6 | yes | none | — |
| E-05 (was Contradicted, Major) | Figs. 3c and 4a show a sharp low-field cusp of the antilocalization sign; the notch is a separate localization term, as seen with magnetic doping | no: the review said the sign was opposite and Fig. 3c had no cusp | verdict lowered to Unsupported, confidence Medium; severity kept | Figs. 3c (2 K), 4a, 4e; p. 7 ("sharp low-field cusp") |
| E-06 (Major) | A background term was included in the fit | yes | confidence High to Medium; no passage states a background | — |
| E-07 (was Major) | The crossover used for the transport conclusions is the low-temperature one | no | severity lowered to Minor | p. 7 ("crossover from quadratic to linear field dependence") and Conclusion, which rest on the low-temperature and thickness behaviour, not on 100 K |
| E-08 (Major) | The 2 K cusp is absent in the thicker film | yes, apart from the wrong statement that no cusp exists | sentence corrected | — |
| E-12 (Major) | The notch itself shows phase coherence | yes, in the block | none | — |
| F-01 (Major) | The claim is about a platform, not a demonstrated phase | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-05 treated the notch as the claimed cusp and said Fig. 3c showed no cusp | Rewritten: broad maximum of antilocalization sign, opposite-sign notch at its tip, identification not established | group_E, 06 (summary, I-6), claims | E-05, E-08, E-12 | E-05: Contradicted to Unsupported |
| 2 | E-03 called the implied conductivities implausible and inconsistent, without weighing the paper's carrier densities | Replaced by the density comparison | group_E, 05, 06 (I-3) | E-03 | no |
| 3 | E-07 rated Major | Minor; moved from main problems to minor points and later items renumbered | group_E, 06 | E-07 | severity only |
| 4 | C-018 unverified | Preprint opened; confirmed | citations, ref_48_50, group_E, 06, run.json | E-11 | no |
| 5 | HLN expression used without a citations entry | C-019 added | citations, 01, group_E, 06 | E-05, E-06 | no |
| 6 | C-006 reference lacked a year | Added | citations | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none is).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several sources were read only as abstracts or preprints, as their entries record.
