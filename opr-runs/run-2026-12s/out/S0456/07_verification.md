# Verification log

Done in a fresh context: yes
Web access: yes (some publisher and repository hosts blocked)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Binnemans 2015 | metadata | could not open | none | stays unverified; C-05 does not rest on it |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-011 (10 sources).

Record lookup (verify_citations.py): 10 records match; C-006 returned HTTP 429, and a retry by direct Crossref request matched (first author, year, volume, article number, title). Opened again in this phase: C-001, C-002, C-003, C-011 (saved copies); C-006 (Crossref abstract) and C-007 (OpenAlex abstract). For C-004, C-008, C-009 and C-010 the recorded quotation was compared with the statement attached to it; none of them carries a Critical or Major finding.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04 | I2/I1 = 0.012; n=2-5 sum 2.7e-4 | 0.0115; 2.67e-4 | S/2; S²/2+S³/6+S⁴/24+S⁵/120, S=0.023 | yes |
| C-04 | (2-5LO)/BX = 2.7; about 1e4 too large | 2.7; 1.0e4 | 2.1e5/7.8e4; /2.67e-4 (Fig. 3b re-read) | yes |
| C-04 | 2LO about 7× 1LO | 6-7 | Fig. 3d heights; Fig. 3e log trace | yes |
| B-04 | 2e-8 (n=5, 300 K); 1e-93 (n=1, 5 K) | 1.9e-8; 2e-93 | exp(-460/25.85); exp(-92/0.4309) | yes |
| C-05 | 3.024 eV; PLE peaks 31 meV low | 3.024; 32 and 30 meV | 24390 cm⁻¹; 2.667-2.635, 2.314-2.283 | yes |
| C-11 | 5e-11 | 5.4e-11 | 0.023⁵/120 | yes |
| A-02 | Eu/Ga 8.4e-4; Lα/Kα 1.6e-3 | 8.4e-4; 1.57e-3 | 3.7e19/4.4e22; cross-section ratio 6.16 × yield ratio 0.303 × 8.4e-4 | yes |
| C-08 | 0.032 | 0.032 | 2.5e3/7.8e4 | yes |
| D-02 | 85% of plotted lines | 84.5% | 35.5/42 | yes |
| D-05 | 252.6 µs | 252.6 | mean of four values | yes |
| D-09 | about 9× | 8.7-9.7 | Fig. 3b markers | yes, but near the threshold of 10 |
| D-10 | 18.2, 23.3, 22.2, 36.0 cm⁻¹ | same | 1e7/λ differences | yes |

Physics checks: the PLE statement was compared with Fig. 3e (no maxima at 376, 387, 398.5 or 411 nm). The single-site argument was right in its line-ratio part; its lifetime part was overstated (correction 1). The SIMS wording was narrowed (correction 3).

## 3. Quotations

All 32 claim texts were matched with the paper text: 26 exact, 1 as words only (D-08), 5 not found by the script (A-01, B-01, C-07, C-10, D-01). All six were matched again ignoring spaces, line breaks and hyphens, and are verbatim.

## 4. Consistency

claims.json was rebuilt from the registry and the blocks after the corrections; the synthesis table was edited to match. The validator compares the three.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | The departure from Poisson is the non-equilibrium effect claimed; free-exciton replicas can have 2LO above 1LO | no | answered with evidence | — |
| C-05 | A literature value puts 5D3 at 3.019 eV | yes | none | — |
| C-06 | "Overlap" means the same spectral range | no | answered with evidence | — |
| C-07 | Sub-gap excitation follows the replicas | yes | none | — |
| C-10 | The two sets quench differently | yes | none | — |
| C-11, E-01 | The energies line up and Eu emits | yes | none | — |
| D-06 | Suppl. Fig. S5 shows consistent splitting; cited site lifetimes agree | partly | wording corrected; confidence High to Medium; severity stays Critical | — |
| A-02 | EDS is illustrative; incorporation shows in SIMS and in the emission | no | severity Major to Minor | p. 5 (SIMS, Suppl. Fig. S1) and Fig. 2b: Eu is in the film and optically active without the EDS spectrum |
| A-04 | Oxygen was measured but not plotted | partly | wording narrowed; stays Major (D-11 uses the exclusion) | — |
| B-02 | A side observation in one film | no | severity Major to Minor | Abstract and Summary, p. 16: the coupling claim rests on Fig. 3d of the 3.7×10¹⁹ cm⁻³ film |
| B-04 | Room-temperature broadening merges the transitions | yes (Fig. 3e at 5 K) | none | — |
| C-02 | Line absent from the control | yes | none | — |
| D-03 | Sharp lines, 80% in two of them | yes | none | — |
| D-08 | Slow part may still be radiative for some ions | yes | severity Major to Minor | Summary, p. 16, and abstract: no conclusion uses the 168 µs lifetime |
| D-11 | Extra lines show low symmetry | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Same lifetime whatever the number of sites" overstated: windows dominated by sites of different lifetime could differ | Equal values show similar lifetimes only and cannot count sites; S5 statement added; confidence Medium | group_D, synthesis | D-06 | no |
| 2 | A-02 severity higher than its effect | Major to Minor; moved to minor points | group_A, synthesis | A-02 | no |
| 3 | SIMS objection did not allow for an undescribed mode | Wording narrowed | group_A, synthesis, 05_methods | A-04 | no |
| 4 | B-02 severity higher than its effect | Major to Minor; removed from the main problem on sub-gap excitation | group_B, synthesis | B-02 | no |
| 5 | D-08 severity higher than its effect | Major to Minor; moved to minor points; later problems renumbered | group_D, synthesis | D-08 | no |
| 6 | Rests on a plot reading close to the threshold | Confidence High to Medium | group_D, synthesis | D-09 | no |
| 7 | Replica argument left two replies open and did not flag the weak point of the alternative band | Replies answered; needed coupling of order one stated; undoped-control progression added to the summary and I-1; shoulder wording made exact | group_C, synthesis | C-04 | no |
| 8 | "Overlap" reply not addressed | Added | group_C | C-06 | no |

No source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (Binnemans), cited only as the paper's source for 3.019 eV in C-05; the verdict rests on the paper's figures and C-003.
The free-exciton replica reply in C-04 uses a recalled selection rule and is marked so in the block.
