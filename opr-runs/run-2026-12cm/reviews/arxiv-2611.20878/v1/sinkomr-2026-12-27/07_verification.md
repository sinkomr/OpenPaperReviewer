# Verification log

Done in a fresh context: yes
Web access: yes (record lookup by verify_citations.py; source texts were the arXiv copies downloaded earlier in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Lemesh et al. 2017 | metadata | could not open | none | stays unverified; D-01 (Minor) rests on the review's own calculation and C-001, C-003 |

Valid: C-001 to C-011 (11 sources). All 12 records match by DOI. Nine quotations were matched mechanically in the downloaded text; C-006 and C-007, broken by two-column layout, were matched by hand. The C-007 record lists an erratum (doi:10.1016/j.ultramic.2021.113224), not opened; noted in the citation and in the limits. Published versions were not opened for any source.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, D = ΔMsB | 0.22 ± 0.11 mJ/m² | 0.225 ± 0.113 | 8.6e-9 × 1.31e6 × (0.020 ± 0.010) | yes |
| D-01/D-02, effective threshold | 0.19 (0.63 interfacial) | 0.189 (0.633) | Eq. 1, fMs, f = 2.55/8.55, t = 8.55 nm, Δ = 8.6 nm | yes |
| D-02, D_eff and ratio | 0.067 ± 0.034; 0.36 | 0.067; 0.356 | fD / threshold | yes |
| D-02, distance from threshold | 3.7 standard errors | 3.6 times the quoted uncertainty | (0.633 − 0.225)/0.113 | corrected |
| D-02, single layer | 0.25 | 0.252 | Eq. 1, t = 0.85 nm, full Ms | yes |
| D-02, Δ = 5.5 and 15 nm | 0.043/0.17; 0.117/0.20 | same | Eq. 1 and fD | yes |
| I-1, field needed | 56 mT | 56.2 mT | 0.633e-3/(8.6e-9 × 1.31e6) | yes |
| B-04, −15 mm Bloch/tilted | 0.66, 0.40; 0.30, 0.17 | same | rerun of the 1D Fresnel script (300 kV, 2.55 nm, 15°/25°, 0 and 100 nm blur) | yes |
| B-04, −100 µm, no blur | 2.0, 1.1 | 1.98, 1.14 | same script | yes; blurred ratios equal at both defoci, now stated |
| C-02, travel at 2.5e-2 m/s | 2.5 mm, frames 370 µm | 2.5 mm, 363 µm | 30 µm bar against frame width | yes |
| C-02, Fig. 4c advance | 33 µm, 3e-4 m/s, ten times below | about 52 µm, 5e-4 m/s, six times below | 71 px = 30 µm; edge moves about 125 px | no, corrected (33 µm is the disk diameter) |
| C-02, Fig. S3a left edge | not stated | at most about 3 µm per step | edge positions along three rows, 0.30 µm per unit | added |
| C-03, symmetric-model check | not stated | 7e-4 expected, 1.4e-4 plotted | v_left(72.5) = v_right(72.5 − 40), read from red curve | added, model-dependent |
| E-06 | 0.4 s | 0.398 s | 199 × 2 ms | yes |
| A-02 | shift 0.11 | 0.11 | 1.90 − 1.79 | yes |
| B-03 | 150 times | 150 | 15 mm / 100 µm | yes |
| D-04 | πΔ ≈ 27 nm | 27.0 nm | π × 8.6 | yes |

The like-for-like logic of D-02 was rederived: Eq. 1 follows from Dc = 4ΔK/π with the thin-wall demagnetizing factor; a D obtained with the Co-layer Ms is a Co-layer value and scales by f when compared with a threshold computed with fMs.

Sign statements: with Hx to the left and faster growth on the right, the right wall's moment is along −x, into the domain, which matches Fig. 4d for D > 0. The review's statement that the sign of Hz is not given was wrong: Figs. 4a–c draw Hz upward.

## 3. Quotations

All 32 claim texts were compared by build_claims.py: 31 exact, E-03 as words only. E-03 was checked by hand; the difference is a line-break hyphenation. None missing.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and claims.json. D-02 listed C-03 under Blocked by although it fails on the comparison independently of C-03; the line was removed.

## 5. Defence pass

No verdict or severity was changed.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 | The right edge follows the fitted curve and the minimum is quoted with ±10 mT | yes, I-2 | answered with evidence (symmetric-model check) | — |
| D-02 | The 3 nm Pt spacers decouple the layers, so the single-layer 0.25 applies and D agrees with it within uncertainty | partly | answered with evidence; I-1 and D-02 now say so. It would still not show an excess, and p. 6 states an effective-medium approach | — |
| D-03 | A slip of labels in the Conclusion | yes, D-03 | none; "sufficient" still does not follow | — |
| B-01 | p. 4 says only "suggesting" | yes | none; the Conclusion states it without the hedge | — |
| B-03 | The simulations only illustrate symmetry | yes, B-03 | none; Methods call −100 µm typical experimental conditions | — |
| B-04 | Bloch contrast is stronger under the simulated settings | yes, B-04 | answered; blur dependence added | — |
| B-05 | p. 4 already says "absent or too faint to detect" | yes | none; later conclusions treat the walls as Néel without that limit | — |
| B-06 | Azimuthal series would reveal Bloch lines | yes, B-06 | none | — |
| B-07 | Three azimuths cover the whole wall | yes, B-07 | none; no detection limit at the measured size | — |
| C-02 | Other pulse lengths or images were used | yes, C-02 | answered with further image readings | — |
| C-04 | Fig. 4 draws Hz upward and Fig. 4d defines D > 0 | no | answered; wording corrected. No reversal test, so severity stands | — |
| C-05 | Fig. S3 shows growth over hundreds of microns | yes | none; one nucleation site | — |
| D-05 | The statement is conditional, "when D exceeds Dthr" | yes | none; the paper applies it to this film as consistent with observation | — |
| E-02 | Earlier works use other materials or single pulses and did not image the written walls in this way | yes, E-02 strongest reading | none; the sentence as written has no such restriction | — |
| E-03 | Néel contrast and asymmetric growth show DMI at work | yes | none; "solely" is untested | — |
| E-04 | Three methods are combined across scales | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 4c advance given as 33 µm, ten times below the curve | about 52 µm, six times below | 00, 03 C, 06 | C-02 | no |
| 2 | "Sign of Hz not given; no D > 0 definition" | Hz drawn upward and D > 0 marked in Fig. 4; convention incomplete, no reversal | 03 C, 05, 06 | C-04 | no |
| 3 | "3.7 standard errors" | 3.6 times the quoted uncertainty | 03 D | D-02 | no |
| 4 | Single-layer case stated without saying it agrees within uncertainty; effective-medium basis not named in the summary | both stated | 03 D, 06 | D-02 | no |
| 5 | D-02 marked blocked by C-03 | removed | 03 D | D-02 | no |
| 6 | Blur dependence of the contrast estimate not explicit | stated | 03 B, 06 | B-04 | no |
| 7 | Fig. S3a edge readings and symmetric-model check absent | added | 03 C, 06 | C-02, C-03 | no |
| 8 | Erratum on C-007 not recorded | noted | citations.json, 06 | B-02, B-04 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (Lemesh et al.), cited beside Thiaville for the origin of Eq. 1 in D-01. No Critical or Major finding and no Contradicted verdict rests on it.
