# Verification log

Done in a fresh context: yes
Web access: yes (the record lookup ran; source texts were checked against the copies Phase 4 downloaded in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Nakamura et al. 2012 | metadata | could not open | none | kept as unverified |
| C-010 | Liang et al. 2015 | metadata | could not open | none | kept as unverified; no verdict rests on it |
| C-011 | Xue et al. 2017 | metadata | could not open | none | kept as unverified; C-12 confidence already Medium |
| C-012 | Christensen et al. 2018 | metadata | could not open | none | kept as unverified; no verdict rests on it |
| C-013 | Santander-Syro et al. 2014, cited without name in B-08 | none | error | other (from recollection, never opened) | statement dropped |

Valid: C-001 to C-008 (8 sources; C-008 at abstract level). All 12 records looked up match; titles the script could not compare (MathML markup) were compared by eye.

Quotations and the statements attached to them were checked in the downloaded texts for C-001, C-002, C-004, C-005, C-006, C-007, C-008 and, for Eq. 21b, C-003 (page image).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-07 | 26.1 meV | 26.1 meV | ħ²(πn1/2)^0.5/(m* Lso), n1 = 4.3e19 m⁻², m* = 1.2 m0, Lso = 20 nm | yes |
| B-07 | kF = 1.64e10 m⁻¹, 2 × π/a, EF = 8.6 eV | same | (2πn1)^0.5; π/0.3905 nm = 8.0e9; ħ²kF²/2m* | yes |
| B-07 | 4, 2, 0.2 meV | 3.7, 2.2, 0.22 | 26.1 × (3π²n1/t)^(1/3)/1.64e10 | yes |
| B-07, I-1 | τso ≈ 1e-17 s, Δτ/ħ ≈ 1300 | 9e-18 s, 1350 | τ = m*μ/e = 3.4e-11 s; D = vF²τ/2 = 43 m²/s; Lso²/D | yes |
| B-01 | −5e5 G0 | −5.0e5 G0 | (1/0.031 − 1/0.026)/1.23e-5; values from Fig. S1 | yes |
| B-01 | l ≈ 54 µm, field about 1e-7 T | 54 µm, 1.1e-7 T | ħkFμ/e; ħ/(4eDτ) | yes |
| C-07 | Δσ about 1e6 G0 | 2.3e6 and 3.6e6 G0 | 28 S and 44 S over 1.23e-5 S | yes (order) |
| C-07 | α///α about 1/40 at 30 K | 1/40 (S001), 1/20 (S111) | Figs. 3c,d and 7f | corrected to 1/20 to 1/40 |
| C-10 | 49 and 18 nm | βd² = 8e-16, 1.15e-16 m² | (3βd²)^0.5 | yes |
| D-05 | factor 2 | 2.0 | 2 × 0.027 / 0.027, Fig. 9a,c | yes |
| D-08 | factor 14 | 13 | 2 × 0.065 / 0.010, Fig. 9b,d | corrected |
| B-08 | density 10–100 times larger | at least 11; 20–430 against the stated range | 4.3e15 over 4e14, 2e14, 1e13 | corrected |
| A-05 | 3.3 times | 3.3 | 4.3e15 / (2/a² = 1.31e15) | yes |
| C-03 | 131% and 112% | 131%, 112% | 2.93/1.27 − 1; 3.03/1.43 − 1 | yes |

## 3. Quotations

All 43 claim texts were matched by build_claims.py: 29 exact, 11 as words only, 3 not found (A-06, D-01, D-03). The three were checked by hand against the text (pp. 9, 14, 15) and differ only in extracted symbols. Of the 11, those of Critical or Major claims (B-02, D-05, C-14) and B-06 were read against the text or page image and agree.

## 4. Consistency

claims.json was built from the registry and the blocks. build_claims.py reports 0 problems. The synthesis table was updated for B-05, C-13, C-14 and D-08.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | the attribution follows earlier work and a standard formula fits | yes | none | — |
| A-05 | two Hall components show two channels | yes | none | — |
| B-01 | the low-field feature is plainly in the processed data | yes (B-03 Supported) | none | — |
| B-02 | p. 7 says the origin of large α is unclear | yes: the conclusions go on to use the fit, so the stated limitation does not cap the severity | none | — |
| B-07, B-09 | the same formula is standard and reproduces Fig. 4f | yes | none | — |
| B-08 | the number exceeds every plotted value | yes: the value is not established | wording of the density ratio corrected | — |
| B-10 | Fig. 4f shows the two samples alike | yes | none | — |
| B-12 | supp. 1 shows the 3D fit is unphysical | yes | none | — |
| C-05 | Kisslinger calls magnetoresistance essentially two-dimensional | yes (ref. 73 note): the same passage expects the mechanism to hold in 3D | none | — |
| C-06 | field along current with Rxy ≈ 0 | yes | none | — |
| C-07 | large α is a count of channels, as for WAL | yes: two effective layers cannot give 1e5 | none | — |
| C-09 | Fig. 8a shows Lφ from the parallel fit | yes: Eq. (4) cannot separate it | none | — |
| C-10 | a bound far above 0.4 nm survives any β ≤ 1 | partly | answered: β ≤ 1 gives 11–28 nm; verdict rests on model and degeneracy | — |
| C-11 | offered as one plausible picture (p. 13) | yes: the abstract states it as an indication | none | — |
| C-13 | agreement is meant to order of magnitude; a side check | yes on the data; weight overstated | severity lowered Major → Minor | Abstract (p. 1) and Sec. IV (p. 17) use neither γ nor mass anisotropy; C-07 is judged on the size of α// and the regime, so those passages are unchanged by dropping the relation |
| C-14 | "hints"; supp. 3 says further study is needed | partly | severity lowered Major → Minor | Supp. 3 (the reason needs further study); abstract and Sec. IV do not use it, so no conclusion changes |
| D-05 | a crystal allows different longitudinal and transverse coefficients | no; the review called equality a mathematical identity | answered: block, I-8, Topic 4 and P-15 rewritten; verdict and severity unchanged, because the paper's Eqs. (5), (6) still do not hold and artefacts are untested | — |
| D-08 | tetragonal domains or current paths could break the equality | no | answered in the block and I-3; confidence High → Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Equal planar Hall amplitudes treated as an identity for any film | Limited to isotropic films and threefold surfaces | group_D, synthesis, methods, checklist | D-05, D-08 | no; D-08 confidence Medium |
| 2 | Bilayer β said to remove both bounds on d | Lower bound becomes 11–28 nm; the verdict rests on other grounds | group_C, synthesis | C-10 | no |
| 3 | Density ratio 10–100 | At least 10 times; 20–400 against the stated range | group_B | B-08 | no |
| 4 | Recalled SrTiO3 surface spectroscopy result | Dropped | group_B, citations | B-08 | no |
| 5 | Ref. [53] described without being opened | Reworded to what the title says | group_A | A-07 | no |
| 6 | ln T shorthand not acknowledged | Added; confidence Medium | group_B, synthesis | B-05 | no |
| 7 | α ratio at 30 K; D-08 factor 14 | 1/20 to 1/40; 13 | group_C, group_D, synthesis, methods | C-07, D-08 | no |
| 8 | C-13, C-14 rated Major | Minor; moved to section 4 | group_C, synthesis | C-13, C-14 | no (severity only) |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (the paper's statement that the k-linear term is negligible, B-01), C-010 (the paper's cubic-Rashba relation, B-07), C-011 (the thickness formula, C-12), C-012 (the interface carrier capacity, A-05). No Critical severity or Contradicted verdict rests on them.
