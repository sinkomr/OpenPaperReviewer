# Verification log

Done in a fresh context: yes
Web access: yes (record lookups this phase; sources read from the copies downloaded in this run)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Batlogg et al. 1985 | metadata | could not open | — | stays unverified; no finding rests on it |
| C-018 | Pippard 1955 | metadata | could not open | — | stays unverified; B-07 uses its formula only as a flag |

Valid: C-001 to C-013 and C-015 to C-017 (16 sources). The record lookup matched all 18 records (for C-015 to C-017 the titles carry markup and were compared by eye). Quotations were matched against the downloaded texts; C-013's matched by eye across a line break. The quotations of C-005, C-013 and C-016 were replaced by ones that support the statement more directly; C-007 and C-008 notes were completed. Correction notices on C-005, C-006 and C-010 remain unread (the two publisher pages saved in this run are HTTP 503 error pages).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Figure, B-05, D-01 (1% C66, 0 T minus high field, 1.15-4.5 K) | within about ±0.6 dB/cm | −0.39 to +0.57 | digitisation script rerun; spot-checked against Figs. 2d,f by eye | yes |
| D-02 (1% drop at 0.45 K) | 2 and 3.5 dB/cm; C11 about 0.3 | 2.05, 3.52, 0.28 | same | yes |
| B-05 (2% C44 by 1 K; 2% C66 dip) | about −1.6; about 0.8 dB/cm | −1.54 at 1.15 K, −1.70 at 0.9 K; −0.59 at 2 K, trace minimum about −0.85 | same, and the plotted difference | yes |
| C-03 (change 4.5 to 0.45 K, high field) | 0.75, 3.0; 9.5, 14 dB/cm | 0.75, 3.03; 9.52 (39.9 MHz; 8.58 at 39 MHz), 14.21 | same | yes |
| B-05 (added: raw 1% C66, 0 T) | — | 3.06-3.25 dB/cm (3 to 1.15 K); 3.53-5.28 (1.15 to 0.45 K) | 39 and 39.9 MHz traces | new |
| Methods, I-1 (electronic viscosity) | 1.1e-6 Pa s | 1.13e-6 | v_F² m²/(5 e² ρ0) | yes |
| Methods, I-1 (electronic attenuation) | 3e-5 dB/cm | 3.2e-5 | η ω²/(2ρv³) = 3.7e-4 Np/m | yes |
| B-07 | order 1e-4 dB/cm | 3e-5 | as above; disagreed with Methods | no, corrected |
| A-04 | 6.85e3 kg/m³; 38.8 GPa; ±1.8, ±3.6 GPa | 6845; 38.8; 1.34%, 9.2% | C/v²; 2δv/v | yes |
| D-04 | jump ratio about one sixth | 1/5.7 | (52−35)/3 = 5.7 mJ/mol K² | yes |

## 3. Quotations

All 33 claim texts were matched against the paper's text (33 exact). Paper quotations inside blocks of Major findings are the claim texts themselves.

## 4. Consistency

No difference in verdict, severity or confidence between blocks, synthesis table and `claims.json` before the changes below; `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | The Results restrict the statement to C66 of the 1% crystal and say Tc is resolved in the 2% attenuation | no | answered in the block: the abstract carries neither restriction; confidence High to Medium; severity kept Major | — |
| B-07 | The missing drop is observed, and field-removable changes far exceed the free-electron estimate | partly | answered with evidence; estimate marked a flag; kept Major | — |
| D-01 | The fall below the field-suppressed curve under T* shows loss above T* that the lower state removes | no | answered in block and I-1; kept Partially Supported, Major | — |
| D-03 | The same fall shows that damping which survived Tc is removable, so it is not all fixed background | no | verdict raised from Unsupported to Partially Supported; severity kept Major | p. 3, Fig. 2b,d,f: the 1% traces fall below the high-field curves under T* |
| C-02 | All three 2% modes show a weak feature | yes (C-02 allows the two-crystal statement) | none | — |
| C-03 | In the 2% crystal C44 and C66 attenuation responds at Tc; the high-field totals include background and do not measure the excitations | no | verdict Contradicted to Unsupported; severity Major to Minor | Abstract and Summary, p. 4: only the weakening of the lower anomaly is claimed, so every headline conclusion stands without this sentence |
| D-09 | Se weakens the anomaly, so unsubstituted crystals would show it more strongly | yes, through C-02 (one crystal each) | none | — |
| E-06 | The preceding sentence specifies the electronic contribution | no | severity Major to Minor | p. 1, "the electronic contribution to ultrasonic attenuation is expected to decrease below Tc": the rule is about electronic residual; its application is judged in D-01 and D-03 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-007 called an independent study; it shares authors with the paper | described as a companion preprint, not an independent check | groups A, B, D, 05, citations.json | A-01, A-05, B-01, D-04, D-09 | no |
| 2 | C-03 judged Contradicted from totals that the review elsewhere treats as possibly background | Unsupported, Minor; synthesis summary, I-2 and §4 rewritten | group C, 05, 06 | C-03, C-02 | yes |
| 3 | D-03 said no step shows the absorbing modes are removable, against the review's own D-02 | Partially Supported | group D, 06 | D-03 | yes |
| 4 | D-01 and I-1 did not answer the reply from the drop below T* | reply added and answered | group D, 06 | D-01 | no |
| 5 | B-05 did not address the paper's own restriction; confidence High on a scope judgement | reply added, raw-trace numbers added, Medium | group B, 06 | B-05 | no (confidence) |
| 6 | B-07 gave 1e-4 dB/cm against 3e-5 in Methods, and the synthesis omitted that field-removable changes exceed the estimate | corrected and caveat added | group B, 05, 06 | B-07, D-01 | no |
| 7 | E-06 rated Major although p. 1 specifies the electronic part | Minor; moved to §4 | group E, 06 | E-06 | severity only |
| 8 | E-07: the source body reports 1T Fermi pockets and incomplete depletion, which supports the hedged "can be metallic" | Supported; reference verdict Supports | group E, group D (D-08), ref_15, 06, citations.json | E-07, D-08 | yes |
| 9 | D-01 literature sentence on thermal conductivity contradicted itself | rewritten | group D | D-01 | no |
| 10 | 2H-TaS2 Tc range 0.5-0.8 K attributed to C-009, which gives 0.5-0.6 K | 0.5-0.6 K | group D | D-05 | no |

Final sweep: no source was marked as an error. A search of the phase files found no remaining "independent" description of C-007 and no remaining Contradicted verdict.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (Batlogg), cited only as reference [10], not opened; C-018 (Pippard), the free-electron attenuation formula used in Methods, B-07 and I-1, stated as a flag and not the sole basis of any finding.
