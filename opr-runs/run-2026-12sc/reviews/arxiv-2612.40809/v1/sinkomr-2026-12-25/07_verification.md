# Verification log

Done in a fresh context: yes
Web access: yes (source files fetched in this run by the earlier phases were reread; OpenAlex abstracts queried again)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-019 | Sonier et al., Rev. Mod. Phys. 72, 769 (2000) | abstract | error | unsupported | dropped from the single-Gaussian statement (Methods Topic 1), now marked as unsourced field knowledge; kept for C-02, which the abstract supports |
| C-017 | Greenblatt et al., Solid State Commun. 51, 671 (1984) | metadata | could not open | - | unverified; only its title wording is used (A-01) |

Valid: C-001 to C-016, C-018 (17 sources). Record lookup: all match except the year on C-006 (arXiv 2015, journal 2016) and C-010 (no year had been given; arXiv 2024), both explained in the reference text. Full texts were checked by searching for the quoted or attributed passages; C-009 and C-015 by abstract. Ref. [36] of the paper is unpublished and has no entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-07, Methods 2, I-3 | earlier FC σsc about 0.55 µs⁻¹ | about 0.53 µs⁻¹ | Fig. 3 of arXiv:1505.05743, rendered and read | no, corrected |
| B-07, Methods 2 | 35% lower | about 33% | (0.53 − 0.355)/0.53 | corrected to "about a third" |
| Methods 2 | λ ≈ 555 nm | 554 nm | sqrt(0.0609 γµ Φ0 / 0.35 µs⁻¹), γµ = 2π × 135.53 MHz/T | yes; the relation is recalled, now said so |
| C-01, Methods 3 | t² coefficient 0.08 ± 0.16 and 0.36 ± 0.20; t⁴ 0.8 ± 1.2 and 2.9 ± 1.8 | same | weighted least-squares fit rerun on the recorded read-off points | yes |
| C-01 | flat within 2-3% below 0.35 Tc | about 4% | 4 kG points near 0.337 against 0.351 (Fig. 2b, 300 dpi) | no, corrected |
| C-03 | nodal curves 0.92 and 0.75 at T/Tc = 0.2 | same | Fig. 2 | yes |
| D-03 | in-plane term not C3 invariant | same | complex form g = i(kx + i ky)² kz, and rerun of the numerical rotation check (k·p and lattice) | yes |
| D-09 | χzz(0) 0.30 and 0.55 | same | Fig. 3b | yes |
| B-04, B-06, C-05 | 0.0049; 0.356 µs⁻¹; 1.18 meV | same | 0.030/6.1; sqrt(0.427² − 0.236²); 2.25 × 6.1 K × 0.08617 meV/K | yes |

## 3. Quotations

All 40 claim texts were matched against the paper's text by build_claims.py: 39 exact, 1 (A-05) as words only, because of the vector symbol; it belongs to no Major finding. Source quotations in citations.json were compared with the source texts or abstracts.

## 4. Consistency

claims.json was built from the registry and blocks. No difference in verdict, severity or confidence from the synthesis table.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-07 | The claim only says "suggesting"; onset near the best Tc and the powder was protected from air | partly | answered with evidence (Tc is insensitive to sample quality, C-003); stays Major | — |
| C-01 | The computed nodeless (activated) curve follows the data | yes: flatness does not show activation and nothing is fitted | none | — |
| C-04 | Low-energy power laws depend on the node type, not the pairing symmetry | yes, direction dependence | answered with evidence: the plotted point nodes lie along kz (SM p. 9), so only the component along the node axis is shown | — |
| C-06 | A flat σs to 30 mK at two fields excludes nodes | yes: excludes the drawn curves, not a T⁴ law or small nodal weight | none | — |
| C-07 | The paper admits the discrepancy is unexplained and only asks for re-examination | yes: the narrower form is exactly that; "strong evidence for nodeless" still has to be weakened | none | — |
| D-13 | The paper says "likely", states λ2 ≪ Δ as a condition and uses "may" | partly | answered with evidence: p. 4 itself argues for an ASOC noticeably larger than Δ, and no reason is given for a much smaller in-plane part; stays Major | — |
| D-14 | The abstract separates the µSR result from the symmetry proposal | yes: the title attributes both to µSR | none | — |

Re-rated on the rubric's tests, all seven stay Major: each headline claim survives in a narrower form, or (B-07, C-01, C-04) a headline claim must be weakened or given evidence it lacks. D-03 (Contradicted, Minor) was rechecked and stands.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Earlier σsc read too high (0.55) | 0.53; "about a third" | group_B, 05, 06, ref_25 | B-07 | no |
| 2 | Plateau flatness overstated (2-3%) | about 4% | group_C | C-01 | no |
| 3 | C-019 cited for a statement its abstract does not make | citation removed there | 05 | none | no |
| 4 | Recalled penetration-depth relation and recalled quasi-1D status not clearly sourced | relation marked as recalled; A-01 now cites C-005 | 05, group_A | A-01 | no |
| 5 | Stronger evidence available against the authors' replies | added to B-07, C-04, D-13 and I-4 | group_B, group_C, group_D, 06 | B-07, C-04, D-13 | no |
| 6 | Verification status pending | partial; source statuses filled | 06 | - | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source for the statement marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-017 (the title of the paper's Ref. [6] calls Li0.9Mo6O17 quasi two-dimensional, A-01; no verdict depends on it).
