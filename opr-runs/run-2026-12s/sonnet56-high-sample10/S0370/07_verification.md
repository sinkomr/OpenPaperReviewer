# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Gupta et al., FeRuMnGa (preprint of the PRB article) | full_text | error | unsupported (D-13 called the state a re-entrant glass) | patched in D-13; the argument is unchanged |
| C-005 | Panda et al., FeRuMnSi | metadata | could not open | — | kept as unverified; no verdict depends on its content |
| C-006 | Varaprasad et al. | metadata | could not open | — | kept as unverified; F-03 stays Cannot Evaluate |
| C-007 | Mydosh, Spin Glasses | metadata | could not open | — | kept as unverified; ranges rest on C-001 |
| C-008 | Souletie and Tholence (1985) | metadata | could not open (record only) | — | reading suggestion only |
| C-009 | Tholence (1984), paper ref. [56] | metadata | could not open (record only) | — | no statement rests on it |
| C-010 | Banerjee (1964), paper ref. [57] | metadata | could not open (record only) | — | E-08 applies the standard criterion; stays unverified |

Valid: C-002, C-003, C-004 (3 sources). C-001 is corrected after the patch.

C-008, C-009 and C-010 were cited in Phases 1 and 3 without a table entry; entries were added. Record lookup: 9 of 10 match; C-007 differs only by year (2014 e-book record of the 1993 book). Passages checked in the downloaded preprint of C-001 (neutron result, disorder type, parameter ranges, Mn-Mn statement, table values), in C-002 (cusp, domain walls, Vogel-Fulcher form) and in C-003 (no "radius" or "radii"). The C-004 quotation is from the abstract as served by OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01 | 1.64 µB = 32.2 emu/g; 0.61 emu/g = 0.031 µB; factor about 52 | 32.2; 0.0311; 52.8 | M = 284.48; µB/f.u. = emu/g × M / 5585 | yes |
| E-01 | 1.79 µB at 1 T; 1.61 µB at 0.1 T | 1.79; 1.61 | 1.00 × 10^4 / 5585; 9.0 × 10^3 / 5585 | yes |
| Synthesis §1 | scales differ "up to about 50" | about 62 at 1 T | (1.00 × 10^4 / 284.48) / 0.57 emu/g | no; now "50 or more" |
| I-1 | Fig. 6 about 10 to 12 emu/g | 3.2 to 12.4 | figure reading | no; now 3 to 12 |
| D-12 | demagnetisation limit 0.26, 0.86, 2.9 emu/g | same | 10 / (4πN × 9.21) | yes; holds only for N above about 0.01, now stated |
| D-06 | Fig. 5(c) reproduces with Tg = 72.40 K | yes | log10(Tf/72.4 − 1) = −2.68, −2.38, −2.23, −2.14, −1.92, −1.85 | yes |
| D-06 | zν 5.7, log τ0 −14.0 (71.7 K); 2.17, −8.6 (72.4 K) | 5.74, −13.95; 2.17, −8.56 | least squares, τ = 1/(2πν) | yes |
| D-06 | free fit Tg 72.26, zν 3.0, τ0 about 10^−10 | 72.26, 2.98, 10^−9.94 | scan over Tg | yes |
| D-06 | (added) 95% range | Tg 71.78 to 72.41; zν 2.1 to 5.4; log τ0 −13.4 to −8.4 | SSR ≤ SSRmin (1 + F(1,3)/3), F = 10.13 | — |
| D-09 | plot slope 0.49, intercept 75.3 | 0.489, 75.29 | Tf against x of Fig. 5(d) | yes |
| D-09 | implied ν0 5.8 × 10^7 | 5.79 to 5.83 × 10^7 | ν × 10^x at six points | yes |
| D-09 | Ea/kB 18, 25.7, 41, 73 K; T0 71.0, 70.57, 69.95, 69.0 K | 18.0, 25.8, 41.1, 73.3; 70.96, 70.57, 69.95, 68.96 | Tf against 1/ln(ν0/ν) | yes (25.7 changed to 25.8) |
| D-10 | T0 kB/Ea 1.7 to 3.9 | 1.70 to 3.94; 2.74 at 5.8 × 10^7 | from the fits | yes |
| D-11 | −0.033; about 0.03 | −0.0333; 0.027 | (72.5 − 75)/75; (Tf − 70.57)/70.57 | yes |
| D-04 | S = 0.0065 | 0.0065 | 0.87 / (72.55 × 1.844) | yes |
| D-08 | Ea/kB 2.4 × 10^4 K; ln ν0 337 | 24100; 337 | ln ν against 1/Tf | yes |
| C-11 | Debye 93.1, 95.5 with γT; 3nR 99.8 | 93.1, 95.5, 99.77 | numerical Debye integral, ΘD = 355 K, n = 4 | yes |
| B-13 | Table S2 moments sum to 2.96 | 2.946 | 0.149 − 0.051 + 2.850 − 0.002 | rounding; reworded |

Figure readings behind Critical and Major findings (Figs. 3, 4, 5, 6, 7) were looked at again and agree with the values used.

## 3. Quotations

All 63 claim texts were matched against the paper's text: 60 exact, 2 as words only (B-08, D-08), 1 not found (E-05). B-08 and D-08 were checked by hand and are verbatim. E-05 is verbatim; it runs across pp. 9-10 and is interrupted in extraction by Table I and Fig. 7. Short quotations from the paper in the blocks of Critical and Major findings were checked by eye against the text. The D-06 statement that the paper "does not say" its zν lies outside 4 to 12 was incomplete: the paper quotes that range without comparing; reworded.

## 4. Consistency

`claims.json` was built from the registry and blocks. All 63 rows of the synthesis Appendix A match it in tier, verdict, severity and confidence after the changes below. The build step rejected a headline claim judged Contradicted with severity Major (D-10); settled by the verdict change in §6.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | Fig. 7 axis is mislabelled (raw emu); 1.64 is right | no | answered with evidence: Fig. 4(b) still gives 1.79 at 1 T; Critical kept | — |
| D-06 | a free-Tg fit gives τ0 and zν close to the quoted ones | partly | answered with evidence (95% range); Critical kept | — |
| D-09 | only the axis label is wrong; T0 is close to the right value | partly | answered with evidence; Critical kept | — |
| D-10 | with a correct fit T0 still exceeds Ea/kB | partly | verdict to Partially Supported, severity to Major, confidence Medium | §III.D p. 9, Eqs. (10)-(11) and Fig. 5(d): at the plotted ν0, T0 is 2.7 Ea/kB, so "strong inter-cluster interactions" (p. 12) survives in weaker form |
| F-08 | Si is reported AFM, Ge is FM-like, and calculations show disorder changes exchange | yes, F-08 block | none; the causal attribution is the claim | — |
| A-02 | B2 is the standard reading and the Ge pattern needs both pairs mixed | yes, A-02 block and C-001 | none | — |
| B-09 | "magnitude" means the large new Fe-Fe and Mn-Mn couplings | yes, B-09 block | none | — |
| B-10 | total couplings are mostly positive | yes, B-10 block | none | — |
| B-11 | disorder creates new competing pairs | yes, B-11 block | none | — |
| C-04 | hysteresis, dM/dT minimum and Arrott intercepts show order | yes, C-04 block | none | — |
| C-10 | the inference also rests on ac and relaxation data | no | answered in block; Major kept (abstract clause must be weakened) | — |
| C-13 | the main text states the opposite and governs | no | severity to Minor | §III.C p. 7; abstract and conclusion follow it, so correcting the Supplement sentence leaves them standing |
| D-07 | 10^−9 s lies in the cluster range | partly | paper's own ranges added; Major kept | — |
| D-11 | only a supplementary criterion | no | severity to Minor | §III.D p. 9, "Further support"; no conclusion rests on the value alone |
| D-12 | it is an IRM measurement, so decay is expected | no | answered in block; Major kept | — |
| D-13 | frequency shift, small S and T0 suffice | yes, D-13 block | none (source wording patched) | — |
| E-04 | Fig. 4(b) alone puts the moment above Ga and Si | no | answered in block; Major kept (scale unresolved) | — |
| E-05 | the paper admits the measured moment is reduced | no | answered in block; Major kept | — |
| E-06 | the inference is from ferromagnetic character, not size | no | block rewritten; severity to Minor | §III.A p. 4 and §III.B.1 argue 50% disorder from XRD, so the conclusions do not need this sentence |
| E-07 | TC is taken from dM/dT | no | severity to Minor | §III.C p. 6, Fig. 4(b) inset; the abstract's enhanced response rests on χ(T) |
| F-01 | XRD suggests heavy disorder in the Ge compound | yes, F-01 block | none | — |
| F-04 | the large disordered Fe-Fe coupling controls magnetism | yes, F-04 block | none | — |
| F-07 | small Ea indicates small clusters | yes, F-07 block | none | — |
| F-09 | XRD, calculations and ac data together link the three | yes, F-09 block | none | — |

F-05 (Contradicted, Minor) was also re-read because its verdict rests on C-001: §III.G calls the Ga transition glassy (Tf), so "TC" is loose wording; the θ/T ranking holds. Verdict changed to Partially Supported.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-10 narrower form not credited | Partially Supported, Major, Medium | group_D, synthesis | D-10 | yes |
| 2 | F-05 Contradicted over loose "TC" wording | Partially Supported, Minor | group_F, ref_12, synthesis | F-05 | yes |
| 3 | Severity above the rubric test | Major to Minor | group_C, group_D, group_E, synthesis | C-13, D-11, E-06, E-07 | severity only |
| 4 | FeRuMnGa called a re-entrant glass | spin glass between canonical and cluster type | group_D | D-13 | no |
| 5 | "Similar magnetic anomaly" for FeRuMnGa | a transition-like anomaly near 41 K | synthesis | C-04 | no |
| 6 | Magnetisation factor, Fig. 6 range, demagnetisation condition | corrected and qualified | synthesis, group_D, methods | E-01, D-12 | no |
| 7 | D-06, D-07 omitted ranges the paper quotes | added, with Tg uncertainty | group_D, synthesis | D-06, D-07 | no |
| 8 | 25.7 K; ν0 origin not noted | 25.8 K; ν0 matches 1/(2πτ0) | group_D, synthesis | D-09 | no |
| 9 | Table S2 sum; C-02 wording ran source and inference together | reworded | group_B, group_C | B-13, C-02 | no |
| 10 | Defences unanswered | answers added | group_C, group_D, group_E, group_F, synthesis | C-10, D-09, D-10, D-12, E-01, E-04, E-05, E-06, F-05 | no |
| 11 | Three cited works had no table entry | C-008 to C-010 added | citations.json, synthesis Appendix B | E-08 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-005: the FeRuMnSi values in Table I and the Si side of E-04, F-01 and F-08. No verdict depends on the source's content.
- C-006: F-03 (Cannot Evaluate).
- C-007: none; reference ranges come from C-001.
- C-008, C-009: reading suggestion and record check only.
- C-010: the criterion applied in E-08 (Supported).
