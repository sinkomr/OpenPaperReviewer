# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the paper, without the reasoning that produced them; same model)
Web access: yes

## 1. Sources

All nine records were looked up again with `verify_citations.py`: 9 matches. Supporting quotations were matched mechanically against the copies downloaded in Phase 4; all were found. C-001, C-002 and C-008 were read again in the passages the findings use; the others were checked for the statement attached to them by searching their text. No source was re-fetched.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Evrard et al. 2021 | full_text | error (one attached statement) | unsupported | patched in place: the source accounts for its pair-population data with truncated Wigner; that such a treatment gives two-mode correlations here is now labelled as judgement. Status corrected. C-10 verdict unaffected. |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009 (8 sources).

Version notes: C-002 carries a "correction" flag with its own DOI and C-004 a correction that was not opened; the points used come from the preprints. C-001's supplement says |δc| < 2π × 10 MHz while its table and δ± = δc ± ωz imply larger values; B-03 now allows for either reading of which detuning is compared.

## 2. Numbers

Recomputed with independent scripts (three-mode model with seed, from Eqs. M14 and M17); the main run's model script was not used.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05 | atom displacement 70 nm, ωt 0.38 | 67 nm, 0.379 | √2 ħk t/m; ω = ħk²/m, t = 8 µs | yes |
| B-05 | ω = 0: 130–170 atoms | 127–170 | 2χ²t², χ/2π = 158–183 kHz | yes |
| B-05 | full: 680–1,150 | 680–1,150 | 2(χ/λ)² sinh²λt, λt = 2.43–2.62 | yes |
| B-05 | 6–11 times fewer | 6.2–11 | 1,060/170; 1,406/127 | yes |
| B-05, E-01 | about 1,060 atoms at 8 µs | about 1,050 | read from Fig. 4a | yes |
| B-02 | factor about 40 | 42 | χ/(ω/2) | yes |
| C-07 | raw ξ² ≈ 0.47; −3.3 dB | 0.47; −3.3 dB | 10^(−0.82) + 515/1,600 | yes |
| C-07 | half to two thirds is subtracted noise | two thirds | (515/1,600)/0.47 = 0.68 | yes |
| C-07 | ±18 atoms² gives ±0.3 dB | ±0.3 dB | 10 log10(1 ± 0.011/0.151) | yes |
| C-07 | 16 bins, −7.3 to −8.1 dB in neighbours | 16; −7.4 to −8.1 | read from Fig. 3f | yes |
| E-04, E-06 | theory 0.09 at χs/χ = 0.31; σ/N 0.08 at 18 | 0.089; 0.083 | seeded Gaussian solution at N = 1,300 | yes |
| E-08 | n̄s ≈ 1.0×10⁻³ | 0.99×10⁻³ | η²N/Δc² at χs/χ = 1 | yes |
| D-02 | n̄ ≈ 0.062 | 0.062 | (1,800 − 300)/(2 ε_eff κ) | yes |
| F-03 | about 2.6 photons per pulse | 2.6 | 2κ × 0.02 × 8 µs | yes |
| B-03 | ratio 6–9 | 6.2–8.6 (two-photon); about 5–8 (drive–cavity) | 160/(18.7 to 25.7); 160/(20 to 33) | widened to 5–9 |
| D-05 | bound 10⁻⁴–10⁻³ photons | order 10⁻³ | no change seen at χs/χ = 0.31 (10⁻⁴), so no bound that low | no, corrected |

## 3. Quotations

All 37 claim texts were matched by `build_claims.py`: 27 exact, 7 as words only, 3 not found (D-03, E-01, E-03). The ten not matched exactly were checked by hand against the layout text and are verbatim. Page locations of a sample were checked page by page; A-02 is on p.8, not p.9. Two recorded source quotations were cut short or did not bear on the point (C-006, C-007, ref_23 note) and were replaced with the supporting sentence from the same copy.

## 4. Consistency

Scrutiny blocks, synthesis table and `claims.json` agreed before the changes below, and agree after rebuilding `claims.json` from the blocks. The registry listed B-04 and B-05 as claims A-03 depends on; the anisotropy rests on the model (A-01) and Fig. 3, not on either.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | "Phase imprinting" refers to the negligible displacement of atoms (ωt < 1); the full analysis keeps the kinetic term and nothing uses the phrase | partly | severity lowered, Major to Minor; confidence High to Medium; verdict kept | Sec. I D–E (Eqs. M14, M17) keep ω; Fig. 4 theory curves come from them; p.4 describes exponential parametric amplification. Every headline claim and number stands after the sentence is corrected. The verdict stays Contradicted because "predominantly phase imprinting" is inconsistent with those equations and Fig. 4a. |
| C-10 | The sentence names its comparison, a classically fluctuating grating, which is excluded; the vacuum covariance is the interaction kernel and the cavity is near vacuum | yes, after adding it to the block and issue I-1 | none; Major kept | Sec. I C and p.4 support the narrower statement only. It is the paper's one piece of evidence offered for nonclassicality of the grating, so it is a substantial conclusion that must be narrowed. |

Checked for leniency: C-07 (Supported; subtracted noise and best-bin selection are noted, raw data already show squeezing), D-05 (Supported at Medium; bound corrected), F-01 (Supported at Medium, within the model). No change of verdict. Checked for harshness: B-03 changed to Supported, since 5–9 times is an order of magnitude in ordinary usage.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-05 rated Major although no conclusion depends on the sentence | Minor, confidence Medium; moved from section 3 to section 4; C-10 issue renumbered I-1 | group_B.md, 06_synthesis.md, claims.json | B-05 | no |
| 2 | B-03 judged too strictly | Supported, no severity | group_B.md, 06_synthesis.md, 05_methods.md, ref_35.md, claims.json | B-03 | yes |
| 3 | C-008 credited with a statement about two-mode correlations it does not make | reworded as judgement; citation corrected | group_C.md, citations.json, 06_synthesis.md | C-10 | no |
| 4 | D-05 coherent-field bound stated lower than the data reach | order 10⁻³ photons | group_D.md | D-05 | no |
| 5 | Wrong page for A-02 | p.8 | 02_claims_registry.md, claims.json | A-02 | no |
| 6 | Wrong dependency of A-03 | depends on A-01 only | 02_claims_registry.md, claims.json | A-03 | no |
| 7 | Weak or truncated source quotations | replaced | citations.json, ref_23.md | C-10 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement that was wrong.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Statements marked as the reviewer's judgement: the need for a phase-sensitive measurement (Phase 5, P-12) and the classical-mediator alternative in C-10.
