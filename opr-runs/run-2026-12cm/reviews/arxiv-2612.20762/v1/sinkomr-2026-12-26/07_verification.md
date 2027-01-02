# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Sources with result error or could not open:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Hill 1988 (ref. 34) | abstract | could not open full text; abstract gives no timescale | — | kept unverified; D-01 is Cannot Evaluate |
| C-009 | Dye and Eckhardt 1989 (ref. 39) | abstract | abstract gives no velocity value | — | kept unverified |
| C-010 | Kamencek and Zojer 2022 (ref. 40) | abstract | abstract gives no velocity value | — | kept unverified |
| C-013 | Benderskii 1974 (ref. 38) | metadata | could not open | — | kept unverified; no verdict rests on it |

Valid: C-001 to C-006, C-008, C-011, C-012, C-014 (10 sources). The record lookup matched all 14 records.

Quotations in `citations.json`: C-001 to C-005, C-011 and C-012 were matched mechanically in the downloaded arXiv texts; C-006, C-008 and C-014 were matched in the abstracts fetched again from Crossref or OpenAlex. The quotations in the deep-dive files for refs. 34, 39 and 40 also appear in those abstracts.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05 heat power | ≤ 2.6 pW | 2.6 pW | 3e7 s⁻¹ × 2.55e-19 J × 0.34 | yes |
| C-05 energy density | 1.0e-2 J/m³ | 1.03e-2 | 2.6e-12 / (4π × (1e-7)² × 2000) | yes |
| C-05 heat capacity | 1.2e2 J/(m³ K) | 122 | (2π²/5) kB (kB·2 K / ħ·2000)³ | yes |
| C-05 equivalent rise, ratio | 85 µK, about 500 (250–1000) | 84 µK, 550 (250–990 for v = 3 to 1.5 km/s; ΔT ∝ v²) | u/C; 47 mK / ΔT | yes |
| C-05 Fig. 3B axis | about 47 mK | 46 mK | ln(28/17.6) × (1.98 K)² / 40 K | yes |
| C-06 saturation heat | 11 pW (30 MHz: 8 pW) | 10.9 pW (8.2) | π × linewidth × 2.55e-19 J × 0.34 | yes |
| D-04 rate mismatch | 0.6–0.7 | 0.63–0.70 | Fig. 4B r_fast over Fig. 2D r_fast at r_slow = 16, 19.5, 29 ms⁻¹ (296/470, 370/580, 560/800) | yes |
| D-04 slopes | about 0.6 and 20 | 0.56 (end points; dashed line 0.64) and 20 | (335−296)/(86−16); (560−370)/(29−19.5) | yes |
| C-11 exponent | −1.50 ± 0.11; −1.45 to −1.59 | −1.50 ± 0.11; −1.455 to −1.59 | unweighted log-log fit to the eight points in `00_extraction.md`, checked against the panel | yes |
| C-11 depth offsets | median −1.66 (−1.5 to −1.9) | −1.66 (−1.52 to −1.91) | 20 000 draws, uniform offsets ±150 nm | yes |
| C-07 | 9 ms⁻¹; 24 aW at saturation | same | 5e-18 J/s / (kB × 40 K); 3.5e-4 × 1.26e8 × kB × 40 K | yes |
| B-08 | about 100 mK | 99 mK | 7 mK / √0.005 | yes |

## 3. Quotations

All 39 claim texts were matched against the paper's text: 30 exactly and 3 as words only (A-05, C-04, C-11) before edits. The six not found (B-02, C-01, C-03, C-07, C-13, D-04) were checked by hand against the two-column text and are verbatim, apart from symbol and line-break rendering. C-12 dropped the paper's opening words "To our knowledge,"; they were restored.

## 4. Consistency

`claims.json` was built from the registry and blocks. No verdict or confidence differed. C-05's severity changed (section 5) in the block, synthesis and `claims.json` together.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 Contradicted, Major | The axis is an equivalent temperature; the paper argues molecular heating is non-equilibrium, and no conclusion uses the mK value | partly | verdict kept (the caption calls it a deduced temperature rise); severity lowered to Minor | pp. 3–4 state the heater results as rates, β, pW and aW, with no molecular ΔT in the text; p. 5 treats the molecular heater as non-equilibrium. Relabelling the axis leaves these as written. Whether the carrier is heat stays Major under C-08 |
| C-08 | Response follows the resonance and falls with distance; non-equilibrium phonons need not obey a thermal estimate | yes: the block allows surviving high-frequency phonons and says other couplings are untested | none | — |
| C-12 | Hedged by "to our knowledge"; the earlier SQUID work locates dissipation sites in graphene with electrical sources | partly | answered: hedge restored and addressed; rating kept, as the priority statement must still be narrowed | — |
| D-05 | Stated as an explanation ("can be understood"); both rates follow excited-state population | yes: population dependence does not separate phonons from direct switching | none | — |
| D-06 | Fig. 3 gives propagation and Fig. 4 non-equilibrium | yes: the two are not linked by any fast/slow ratio for distant heaters | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-12 claim text omitted "To our knowledge," | restored | registry, group C block, synthesis, claims.json | C-12 | no |
| 2 | C-05 severity above what the rubric test gives | Major to Minor, reason added | group C block, synthesis, claims.json | C-05 | no |
| 3 | C-06 did not consider another reading of "saturation" | added: saturation parameter one gives about 5 pW, still not 3 | group C block | C-06 | no |
| 4 | Synthesis lacked the required header table, numbered issues, claim and source tables | rewritten on the template, same findings | 06_synthesis.md | — | no |
| 5 | C-002 note did not say where the mapping statement was read | note extended | citations.json | C-12 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (phonon decay times, D-01), C-009 and C-010 (2 km/s group velocity, D-01 and the velocity used in the C-05 estimate, which is given over 1.5–3 km/s), C-013 (thermal phonon mean free path, "measurement field"). No Contradicted verdict or Major finding depends on the content of these sources; the C-05 factor stays above 250 over the velocity range.
