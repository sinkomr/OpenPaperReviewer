# Verification log

Done in a fresh context: yes
Web access: yes (record lookup with verify_citations.py; source texts read from the arXiv copies saved in this run)

## 1. Sources

Records: all 12 entries of the citations table match (first author, year, title). Phase 1 reference check (47 matched, ref. 34 fixed through Crossref) was not repeated.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Nakatsuji et al., PRX 2023 | full_text | error | unsupported | cited in 05_methods Topic 4 for a standard-practice statement it does not make; citation removed, statement marked as unverified judgement; other uses hold |
| C-009 | Nichele et al., NJP 2016 | full_text | error | unsupported | D-03 attributed "smooth boundaries and confinement" to it; narrowed to edge conduction in a trivial 2D insulator |
| C-010 | Shtanko and Levitov, PNAS 2018 | full_text | error | unsupported | same sentence of D-03; narrowed to a boundary-condition mechanism at surfaces of Dirac materials; D-03 verdict does not depend on it |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-011, C-014, C-015 (9 sources). The recorded quotations were matched against the saved texts. C-002 quotation extended to include the ~100 meV gap. C-001 additionally reports magnetic-field measurements up to 2.5 T with no definitive Chern signature, which the review had not mentioned; added.

## 2. Numbers

Recomputed with new code unless noted. Estimates from figure rasters are indicative.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, Fig. 3e domain below 0.2 nS | −12 to +32 meV | −13 to +33 (47 meV) | digitized embedded raster | yes |
| C-01, Fig. 3d domain below 0.2 nS | −10 to +20 meV | −10 to +21 (31 meV) | same; 24 meV at 0.15, 40 at 0.3 nS | yes, but threshold-dependent |
| C-01, shaded windows of Fig. 3d,e | not considered | about 38 and 48 meV | axis positions on raster | omission |
| C-01, calculated gaps Fig. 3c | ~60 and ~70 meV | 57 and 70 meV | pixel positions of shading | yes |
| C-02, Fig. 2c,d remote peak ordering | opposite | BAA highest in 2c; AAB highest in 2d at both remote peaks | visual reading | yes |
| C-03, dashed-line offset | 16-17 meV | 17.1, 17.3, 17.4 meV | line positions against each panel's axis | yes ("16" corrected to "17") |
| A-05, S3 strains and second-direction mismatch | two solutions; 0.143°, 0.191° | reproduced exactly | independent solve of S3 equations | yes |
| A-05, \|l2\| excess | 2.5% | 2.50% | 0.25214/0.246 | yes |
| A-05, ±0.15° shift of l1 | (−0.09, 0.04, 0.02), (−0.11, 0.06, 0.08)% | (−0.089, 0.039, 0.023), (−0.108, 0.060, 0.081)% | same solver | yes; at +0.15° the preference between the two solutions also flips |
| A-05, rescaled frame | (−0.13, 0.02, 0.02) or (−0.12, −0.01, −0.05)% | only (−0.12, −0.01, −0.048)% found, 400 starts | same solver | first alternative not reproduced, removed |
| A-04, rescaled-frame twists | 1.759°, 1.634° | 1.761°, 1.635° | same solver | corrected |
| A-04, 1% distortion | 0.013° | 0.013°, 0.012° | Monte Carlo on moiré vectors | yes |
| A-03, period ratio and beat | 1.072, 1.070, ~115 nm | 1.072, 1.070, 114 nm | from Eqs. S12-S13 | yes |
| A-02, beat periods | 104, 104, 56 nm | 103.5, 103.4, 56.1 nm | same | yes |
| B-02, interior area | 17-37% | 17.1-36.6% | (1 − depth/inradius)² for L = 104-123 nm, period 8.1-8.8 nm | yes |
| E-01, zoom vertex difference | +0.04 to +0.05; −0.07 to −0.08 nS | odd-component sums −25 and +38 pS, i.e. about 0.04 and 0.065 nS, opposite signs | harmonic fit referenced to topograph | yes, lower end widened to −0.06 |
| E-01, strip demodulation | +8 pS left; −3 to −9 pS right | +3 to +14; 0 to −13 pS; one direction changes sign | Gaussian-window lock-in | yes |
| E-05, harmonic shifts h vs i | 160-180° | 176°, 122°, 157° | Fourier fit on the raster | no; now "about 120-180°" |
| E-05, honeycomb offset between h and i | about a third of a bond | none: same positions, other sublattice marked | marker centres located by colour | no; statement replaced |

## 3. Quotations

All 41 claim texts were matched mechanically: 38 exact, 3 as words only (B-03, E-01, E-04; the difference is the h̄ symbol in extraction), none missing. Short quotations from the paper in the Major blocks were found in the text. Page locations: F-05 and D-11 were given as p. 6 and are on p. 5; corrected, with related page mentions.

## 4. Consistency

No difference between scrutiny blocks and the synthesis table before the changes below. claims.json was rebuilt from the registry and blocks with build_claims.py.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | Fig. 3d,e shade the low-LDOS intervals, about 38 and 48 meV; the text says "tens of meV" and "∼40" is approximate; S4 states the hole-side residual | no | verdict lowered: Partially Supported/Major to Supported | Fig. 3d,e and caption; p. 4; S4. The quoted value sits inside the range the spectra give for reasonable thresholds; the missing criterion and the uncompared calculation are kept as a minor point. The earlier block also read p. 4's "remarkable agreement" as referring to gap widths; it refers to the wall spectrum |
| D-01 | "spectrally uniform" means flat in energy (p. 4) | partly | answered with evidence in D-01; kept Major | — |
| D-02 | remote peaks drop at the wall in data and model; Fig. 3g resembles 3f | yes | none; Major | — |
| D-03 | similar atomic distortion but different widths excludes atomic-scale origin | yes (strongest reading) | none; Major | — |
| D-05 | the claim says only "supports"; theory fixes a Chern mismatch | yes, but judgement could be weighed differently; F-05 is Supported on a similar "evidence for" wording, because it pools three observations and D-05 rests on agreement with one model without a non-topological comparison | none; Major, confidence Medium | — |
| D-06 | topological protection implies robustness; walls seen in several places | yes (no perturbation test) | none; Major | — |
| E-02 | C2z maps one domain onto the other with opposite valley Chern numbers, so the reversal shows it | yes: this needs the model's non-zero Chern number | none; Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-01 overlooked the shaded windows of Fig. 3d,e and the S4 statement; hole-side narrowness depended on one threshold | block rewritten; main problem removed, others renumbered; summary and tables updated | 03 group_C, 05, 06 | C-01 | yes: Supported |
| 2 | E-05 said the honeycombs in h and i are offset; they are not | replaced; shift range corrected | 03 group_E | E-05 | no |
| 3 | A rescaled-frame strain alternative not reproducible; twists 1.759/1.634 | removed; 1.761/1.635 | 03 group_A | A-04, A-05 | no |
| 4 | Dashed-line offset 16 meV | 17 meV | 03 group_C, 06 | C-03 | no |
| 5 | C-009, C-010 misdescribed in D-03 | narrowed | 03 group_D, citations.json | D-03 | no |
| 6 | C-004 cited for a standard-practice statement | citation removed; judgements marked | 05, citations.json | none | no |
| 7 | Recalled method name (a specific drift-correction method) and field practice stated without a source | name removed; practice statements marked as judgement | 03 group_D, 05 | none | no |
| 8 | Preprint's field test omitted; suggested field test over-sold | added | 03 group_D, 06 | D-05 | no |
| 9 | Page locations p. 6 for p. 5 | corrected | 02, 03 | D-11, F-05 | no |
| 10 | Ref. 44 role read as if opened; "et al. et al." in Appendix B | marked not opened; fixed | 01, 06 | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source for a statement marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources the review relies on. Not opened, and relied on for no finding: the paper's other references (including 41, 44 and 48, mentioned only as what the paper cites), the sources behind the method's checklist cards, and the content of ref. 32's correction. Judgements about standard practice are marked as the reviewer's own.

Verdicts: 24 Supported, 13 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate. Severity: 0 Critical, 6 Major, 11 Minor.
