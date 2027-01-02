# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | [27] Li et al., Phys. Rev. Lett. 126, 027001 (2021) | metadata | could not open | none | kept as unverified; no Contradicted verdict or Critical severity rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009 (8 sources; read from the saved copies, passages searched). Record lookup: 9 of 9 match.

- C-005 had only its title as quotation. Read: abstract, Landau-level passages and conclusion. It supports the statement attached to it (Landau quantization in bulk crystals, direction-dependent); it gives no g-factor value. Quotation replaced.
- C-004: the recorded quotation did not cover the non-monotonic Q(T) attributed to it in D-07 and D-08. The source does say it, for strong magnetization; quotation replaced and the qualifier added.
- C-002: quotation shortened to drop a symbol.
- C-001: the source also argues that its 1 µm junction is ballistic with surface-carried supercurrent, which the review had omitted (see corrections 3 and 4).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05, B-08, I-3: Fig. 2f at 6 V | 25 %, -31 % | 22 %, -29 % | 600 dpi; axis ±32 %, 16.97 px per % | no, corrected |
| Fig. 2f at 10 V | 16 %, -18 % | 16 %, -17 % | same | corrected |
| B-04, I-2: screening phase | about 5 rad | 5.1 rad | q = eBλ/ħ = 3.2e6 1/m (15 mT, 140 nm); 2qL, L = 800 nm; film of 100 nm lowers it by a few | yes |
| B-04, I-2: Zeeman phase | 0.08 rad | 0.08 rad | gμB B = 32 µeV; ħvF = 6.44e-10 eV m; q = 5.0e4 1/m; 2qL. With bulk vF: 0.22 rad | yes |
| Sec. 4: parallel Rn | 713 Ω | 714 Ω | 890·3600/4490; Fig. S2a about 850 Ω | yes |
| Sec. 4: Rn for N = 4 | 3.2 kΩ | 3.23 kΩ | h/(2e²·4·0.9999) | yes |
| D-03: Δ* | 250, 622 µeV | 250, 622 µeV | 1.76 kB Tc | yes |
| C-04: angle of maximum | 43, 57, 74° | 43.4, 57.0, 74.2° | arccos(10.9/Br); Fig. 3b about 48, 57, 75° | yes |
| D-04: Fig. 5a | bulk 77, surface 70 nA; crossing 0.35 K | same | figure at 250 dpi | yes |
| D-06: Fig. 5b | shoulder, no peak at 1.3 K | same | figure at 250 dpi | yes |

## 3. Quotations

All 42 claim texts matched against the plain text: 39 exact, 2 as words only (B-01, C-05), 1 not found (A-04); the three were checked by eye against the layout text and are verbatim. Page numbers of A-05, D-07, E-04, E-05 and E-06 were p. 2 and are p. 3.

## 4. Consistency

No verdict, severity or confidence differed between blocks, table and claims.json before the changes below. claims.json and the appendix table were rebuilt from the blocks. The synthesis said there were no error bars on ΔIc and Q; Fig. 5d has error bars on Qmax (corrected).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | Fig. 5d puts the 800 nm maximum at Vg - Vd = 0 | partly | answered with evidence (three gate points miss the 6 V maximum of Fig. 2f) | — |
| B-02 | [30] does report a dome and explains it by surface-bulk interplay | no | severity lowered to Minor | Sec. II.B, p. 7, citing [30]; the source's main text gives the account; use of it for the 11 V maximum is judged in A-05 and E-04 |
| B-04 | Worded as a suggestion; first lobe really is smaller | yes | none | — |
| B-08 | Q is high over a broad range | yes | none (values corrected) | — |
| B-10 | Trends with gate are measured | yes | none; blocked-by removed, as it fails on its own | — |
| C-04 | The calculation is defined openly and reproduces the angles | no | finding withdrawn: verdict now Supported | Sec. II.C, p. 9, and Fig. 3b,h-l; the claim says only that the angle dependence is captured, and the wider model is C-05 |
| C-05 | The projection is a phenomenological model | yes (C-04) | none: it has no momentum, harmonics or channels | — |
| D-01 | [30] shows ballistic surface transport in a longer junction | no | verdict raised to Partially Supported; severity lowered to Minor | Sec. II.D, p. 11, citing [30]; ballistic regime stands for surface states, caveat on the mean free path |
| D-04 | Legend or wording slip | yes | none | — |
| D-05 | "Consistent with" is cautious and the fit does show persistence | no | verdict to Partially Supported; severity stays Major | — |
| D-06 | A shoulder on a falling curve is an enhancement; Q carries the argument | no | severity lowered to Minor | Fig. 5c and Abstract, p. 1 (anomaly stated for efficiency only); no further conclusion uses a ΔIc peak |
| D-08 | Ic(T) also indicates two channels | yes (D-02) | none: the efficiency bump does not reveal them | — |
| D-09 | Q bump lies where surface dominates | yes | none; blocked-by removed | — |
| D-12 | Offered with a doping caveat | no | severity lowered to Minor | Sec. II.D, p. 12 (doping), Conclusion, p. 12 (does not use harmonics) |
| E-01 | A two-channel decomposition is a standard analysis | partly | confidence lowered to Medium; verdict kept, labels are assigned | — |
| E-02 | Worded as "highlighting" | yes | none | — |
| E-03 | Q bump and larger Q at 500 nm are real | yes | none | — |
| E-04 | Fig. 5d | yes | none; blocked-by removed | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 2f values misread | 22 %, -29 % | group A, B; synthesis; claims.json | A-05, B-08 | no |
| 2 | "No error bars on ΔIc and Q" | Fig. 5d has undefined ones | synthesis, 05, group D | D-10, D-11 | no |
| 3 | D-01 used only the mean free path of [30] | ballistic argument of [30] added | group D, ref_30, synthesis | D-01 | yes: Unsupported/Major to Partially Supported/Minor |
| 4 | B-02 severity | lowered | group B, ref_30, synthesis | B-02 | severity only |
| 5 | C-04 narrower form equalled the claim | Supported | group C, synthesis | C-04 | yes |
| 6 | D-05 verdict | Partially Supported | group D, synthesis | D-05 | yes |
| 7 | D-06, D-12 severity | Minor | group D, synthesis | D-06, D-12 | severity only |
| 8 | E-01 confidence | Medium | group E, synthesis | E-01 | no |
| 9 | Blocked-by on claims that fail on their own | removed | groups B, D, E | B-10, D-09, E-04 | no |
| 10 | Page locations, quotations of C-002, C-004, C-005, "only calculation" wording, estimate assumptions | fixed | registry, blocks, citations.json, synthesis | several | no |

Final sweep: no source is marked as an error; no superseded value remains in the phase files.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 ([27]); the paper's attribution in B-02, which cites [27] with [30]. B-02 is judged on [30] alone.
