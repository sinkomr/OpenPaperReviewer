# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by `scripts/verify_citations.py`). Source texts were checked against the copies downloaded in this run.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Willsch et al., Nat. Phys. 20, 815 (2024), read as arXiv:2302.09192v3 | full_text | error | unsupported | d0 = 0.21 nm there is d0 = hbar/sqrt(2 m phi), a tunnelling decay length (Eqs. S35-S36), not a monolayer thickness. Statement removed; D-03 now rests on the paper's own atomic step (p11). The other uses of the source stand. |

Valid: C-001, C-002, C-004, C-005, C-006, C-007 (6 sources). Records: 7 of 7 match (C-006's title compared by hand: the record title carries markup). C-001 Eq. 30, C-002's SIS-to-SIN suppression and pinhole conclusion, and C-004's 10 pH fit, simulation and 0.1 % bound were opened and agree with the review.

## 2. Numbers

My own code: an independent-channel sampling of the model (all channels drawn, 600 junctions per case) and a single-channel Floquet-Keldysh calculation.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-06, I-1: 16th-84th ratio, Square A | 16-21 | 16-24 | 30 and 120 Torr·min, 0.080 and 0.141 um2 | range widened |
| D-06, I-1: same, HAR A | 6-8 | 6.4-8.7 | 0.045-0.62 um2 | range widened |
| D-06, I-1: sampled median / order statistics | 2-3 | 1.3-2.0 | same draws | no, corrected |
| D-06: replicate agreement | about 20 % | mostly within about 30 % | Fig. 3b,e at 350 dpi; larger at 0.054 (240) and 1.71 um2 (15) | no, corrected |
| D-03: thinnest channel | 0.17-0.39 nm | 0.19-0.40 nm | d0 + sigma Q(1/(N+1)) over measured areas; HAR C stops at 0.45 um2 | no, corrected |
| D-05: HAR C model against data | 4e-2 against 2.5e-2 | 3.2e-2 against 2.1e-2 | at 0.45 um2 | no, corrected |
| D-05, D-07, B-08 | tau_e 1.7e-2, 3.4e-2, 2.6e-3; top ten 90-94 %; I2 rises under 3 % | same | Eqs. S16, S18 | yes |
| C-01: top channel, participation ratio | 55-60 %, about 3 | 54-59 %, 2.7-3.1 | (sum tau^2)^2 / sum tau^4 | yes |
| C-02: mean transparency | 3e-6 to 2e-5 | 4e-6 to 2e-5 | sum tau / N | corrected |
| A-03, A-05: lineshape | 0.88 to 2.77; step ratio 0.5 tau | 0.90 to 2.92; 0.53 tau | Floquet-Keldysh, tau = 0.01; Eq. 30 gives tau/2 | yes, within 5 % |
| E-01: inductive term | 0.35 % | 0.353 % | 231 GHz / (4 x 16.35 THz) | yes |
| E-01: paper's HAR tau_e/16 | at most 0.05 % | HAR A, B 0.05 %; HAR C 0.16 % | 8e-3/16; 2.5e-2/16 | only for A and B, corrected |
| B-02, B-08 | 6.4, 7.5, 3.7 times; falls of 14-46 % | same | Figs. 3b, S4a | yes |
| A-02: tb | 37 nm | 37 nm | (0.141 - 0.34^2)/0.68 | yes |
| A-01, D-10 | 134; 2 kappa b = 0.50 | 134; 0.505 | Table S1; 2 x 5.49 x 0.046 | yes |

## 3. Quotations

`build_claims.py` matched the 40 claim texts against the paper: 39 exact, 1 (A-01) as words only, 0 not found. The B-08 claim text was the two words "saturating at"; it was replaced by the longer phrase "to a constant value as Ajj increases (Fig. S4)". The quoted "randomness 1-2 orders of magnitude larger than experimentally observed" (p33) is verbatim.

## 4. Consistency

No mismatch of verdict, severity or confidence between blocks, synthesis table and `claims.json` before the changes below; `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-06 (Critical) | Monte Carlo lacks spatial correlation, which exaggerates the tail (Figs. S5, S8 captions); the typical value tracks the data | partly | answered with evidence: correlated blocks do not narrow the spread (HAR A 0.15 um2: 7, 7, 10, 16 for blocks of 1, 10, 100, 1000). Severity kept: the abstract drops the limitation | — |
| A-03, C-02 | Current below the gap scales as expected for Andreev processes [theory refs]; subgap filtering | yes: onset shape and no control (Greibe) | none | — |
| B-05 | HAR sets keep rising past Square A's turnover area | no | answered in the block: thresholds differ between batches | — |
| B-08 | "constant or slowly varying" (p7) | yes: the fall is opposite to what added parallel channels can give | none | — |
| C-01 | The number is for qubit-sized junctions (p7, EJ/h below 14 GHz); "effective channels" is defined by Eq. 3 | no | reasoning rewritten; Major kept because the bound depends on A-03, now listed as blocked-by | — |
| C-03 | I2/A rises in small and HAR sets (Fig. S4b) | yes | none | — |
| D-01 | The fit needs a second, more uniform region (Table 1) | yes: model result, not a measurement | none | — |
| D-03 | No fitted parameter depends on either cutoff (p25) | in part | severity lowered Major to Minor; confidence High to Medium | p25, Sec. S4.1.2: "so no fitted parameter depends on either cutoff". The fit and every conclusion drawn from it are unchanged; the sentence "well above one monolayer" needs correcting and a caveat on the barrier formula |
| D-05 | Fig. 4f,g reproduce the trends; MC median tracks the order-statistics value (p33) | yes: typical value only, not I2 | none | — |
| E-01 | Different process from Ref. [21]; "can equally arise" is only a possibility | yes: the inductance was simulated independently | numbers limited to HAR A, B; HAR C added | — |
| E-06 | tau_e/16 gives EJ2/EJ1 from the current-phase relation | yes: rests on A-03 and B-05 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Willsch cited for a 0.21 nm monolayer | removed; source marked corrected | group_D, ref_16, citations.json, synthesis | D-03 | no; severity Major to Minor |
| 2 | Sampled median overstated (2-3 times) | 1.3-2 times | group_D, synthesis | D-06 | no |
| 3 | Sampled spread and replicate agreement | 16-24, 6-9; about 30 % | group_B, group_D, 05, synthesis | B-01, D-06 | no |
| 4 | Thinnest-channel range used an unmeasured HAR C area | 0.19-0.40 nm | group_D, 05, synthesis | D-03 | no |
| 5 | "HAR tau_e/16 at most 0.05 %" ignored HAR C | restricted to A, B; C is 0.16 % | group_E, ref_21, synthesis | E-01 | no |
| 6 | HAR C model value | 3.2e-2 against 2.1e-2 | group_D | D-05 | no |
| 7 | C-01 counted larger junctions against a qubit-size bound | reasoning rewritten, blocked-by A-03 | group_C, synthesis | C-01 | no |
| 8 | Fragmentary claim text | lengthened | registry, group_B | B-08 | no |
| 9 | Mean transparency lower end | 4e-6 | group_C | C-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the withdrawn statement from C-003.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The preprint versions were read for C-001, C-002, C-003, C-005, C-006, C-007; C-007 at abstract level. Checklist item P-14 rests on basic sampling statistics, not on a source.
