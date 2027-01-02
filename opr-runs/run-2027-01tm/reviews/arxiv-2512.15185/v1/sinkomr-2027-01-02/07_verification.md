# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Raikh, Solid State Commun. 75, 935 (1990) | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-011 | Nguen, Spivak, Shklovskii, Zh. Eksp. Teor. Fiz. 89, 1770 (1985) | none | could not open (JETP archive gave no response) | — | stays unverified; no verdict rests on it |

Valid: C-001 to C-009 (9 sources). The record lookup matched every entry with an identifier (C-001 to C-010); the two titles it could not match (C-001, C-006) differ only by mathematical markup. Full texts C-001, C-002, C-005 to C-009 were searched for the recorded statements; C-003 and C-004 were re-read as OpenAlex abstracts. The recorded quotations of C-006, C-007 and C-009 were replaced with passages that support the statement the review uses.

The paper's own references listed in the triage table of Phase 1 (for example [28], [34], [60]) are not used to support any statement of the review and have no entry in the citations table.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-08, I-3 | mean hop 0.38 ξ at 2 K | 0.376 | 0.375 × (2.03/2)^0.25 | yes |
| B-09, I-3 | 0.17 ξ at 50 K (x = 15 %) | 0.168 | 0.375 × (2.03/50)^0.25 | yes |
| B-09 | 0.61, 0.88, 0.95, 1.06 | 0.61, 0.88, 0.95, 1.06 | 0.375 × (T0/T)^0.25 for 480/70, 2531/85, 4430/110, 9432/150 | yes |
| B-09 | about 1.0 and 1.1 with figure T0 | 0.99, 1.11 | 3400/70, 8500/110 | yes |
| B-10, I-3 | T0 ≈ 3.4×10³, 8.5×10³ K | 3.3–3.5×10³, 8.1–8.5×10³ K | slopes of Fig. 1c re-read on a 300 dpi crop, 7.6–7.7 and 9.5–9.6, to the fourth power; Supp. Fig. 5 fit lines give the same | yes |
| B-10 (x = 30 %) | 1.1×10⁴ K | 1.04×10⁴ K | 10.1⁴ | no: corrected to 1.0×10⁴ |
| B-10 | factor about 5 in ρ at T^(-1/4) = 0.795 | 5.2 | e^(15.97 − 14.32) | yes |
| B-10 | Supp. Fig. 9 slopes reproduce 480 and 4430 K | 488 K, 4.4×10³ K | 4.7⁴, 8.15⁴ | yes |
| E-06, I-4 | out-of-plane two to three times in-plane | 2.0 (peak), 3.1 (7 T) | 5.3/2.7, 25/8 from Fig. 4c | yes |
| D-01, D-02 | α(10 %) = 0.86 > α(0) | 0.86, 0.41 | Fig. 4a | yes |
| A-03 | c ≈ 30.4 Å | 30.39, 30.44 Å | 18 × 1.5406/(2 sin 27.15°), 21 × 1.5406/(2 sin 32.1°) | yes |
| B-05 | g = 0.32 | 0.32 | 25.8/80 | yes |
| B-06 | g = 2.6 at 10 kΩ | 2.58 | 25.8/10 | yes |
| B-08 | ρ changes about 16 % | 16.5 % | 88/75.5 − 1 (Fig. 2) | yes |
| E-02 | e²/πħ is g = 2 | 2 | e²/(π h/2π) = 2e²/h | yes |

## 3. Quotations

All 38 claim texts were matched against the paper and supplement text: 35 exact, 1 (C-01) as words only because of dashes, and 2 (E-05, E-07) not found by the program. Both were checked by hand in the layout text (pp. 5–6 and p. 6) and are verbatim; a figure caption and a line-break hyphen interrupt them. Quotations from the paper in the synthesis and in the blocks added here were checked against the text.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` before the changes below. After them, `claims.json` was rebuilt from the registry and the blocks and the appendix table updated (B-09, C-04).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Critical) | In removes the inversion in a related host, and two parameters turn over at 7 % | in part | answered with evidence; kept | — |
| D-02 (Critical) | The sentence is hedged: "can be interpreted as" | no | answered: the Abstract and Sec. IV drop the hedge; kept | — |
| D-05 (Critical) | One series shows both crossovers, so the link is the comparison itself | yes, D-05 | none | — |
| E-09 (Critical) | The claim is qualitative; signs, trends and the fall of T0 fit a competition of two terms | in part | answered with evidence; kept. A reader could argue that a narrower "candidate" reading stands (Major); the review treats that reading as an untested hypothesis, not a result the evidence establishes | — |
| B-02 (Major) | The host is a known topological insulator and α points to 2D channels | no | answered in the block; kept | — |
| B-03 (Major) | The minimum follows α | yes, B-03 | none | — |
| B-08 (Major) | ln ρ is linear in T^(-1/4) over a wide range for x ≥ 18 % | yes, B-08 | none | — |
| B-09 (Major) | The upper limits describe the linear range (Supp. Fig. 5) and no conclusion uses them | no | severity lowered to Minor; verdict kept because the 15 % range fails outright | Abstract and Sec. IV state no upper limit; magnetoconductance data stop at 30 K (Supp. Fig. 8). The headline statement about hopping is judged separately under B-08, so every conclusion stands after the ranges are corrected |
| B-10 (Major) | Supp. Fig. 9 reproduces the quoted values | in part | answered with evidence (Supp. Fig. 5 fit lines agree with Fig. 1c, not with the quoted values); kept, since E-11, E-12 and the p. 8 inference rest on the Supp. Fig. 9 data | — |
| C-03 (Major) | The main text (p. 5) says α can reflect several kinds of channel | yes, the alternatives in C-03 | none: the supplement states the two-surface reading without that caveat | — |
| E-06 (Major) | A factor of 2–3 in anisotropy is large | yes | answered in the block; kept | — |
| E-07 (Major) | Spin terms are isotropic, so anisotropy excludes them | yes | none | — |
| E-08 (Major) | Sign and turnover match interference plus shrinkage, as in δ-doped GaAs | in part | answered in the block; kept | — |
| E-12 (Major) | Fig. 6 gives a second route to a higher density of states | no | answered in the block; kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Severity of B-09 did not meet the Major test | Major → Minor; moved out of the I-3 heading into the minor list | group_B, 06_synthesis, claims.json | B-09 | no (severity only) |
| 2 | B-10 omitted the paper's own VRH fit figure | Added Supp. Fig. 5 as evidence and basis | group_B, 06_synthesis | B-10 | no |
| 3 | T0 for x = 30 % from the figure miscalculated | 1.1×10⁴ → 1.0×10⁴ K | group_B, 00_extraction | B-10 | no |
| 4 | C-04 confidence too high for an ambiguous "this regime" | High → Medium; ambiguity stated | group_C, 06_synthesis | C-04 | no |
| 5 | E-09 did not say how the paper accounts for the negative high-field MC at low T, or mention the qualitative evidence offered | Reworded; reply added | group_E, 06_synthesis | E-09 | no |
| 6 | E-08 asserted the wording error from background knowledge alone | Based on the paper's own inconsistent descriptions, with the recollection marked | group_E | E-08 | no |
| 7 | A-04 overstated where the Raman spectra start | x = 0 spectrum starts near 60 cm−1; no peak near 66 cm−1 | group_A | A-04 | no |
| 8 | Quotations of C-006, C-007, C-009 did not show the point used | Replaced | citations.json | D-01, D-02, A-04 | no |
| 9 | Replies to Critical and Major findings missing from blocks | Added | group_B, group_D, group_E | B-02, D-01, D-02, E-06, E-08, E-12 | no |

Final sweep: no source was marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-010 (Raikh 1990): the paper's attribution of the mechanism to it (E-09) was not checked; no verdict rests on it.
- C-011 (Nguen et al. 1985): the paper's attribution of the low-field linear law to it (E-08) was not checked; no verdict rests on it. The remark on time-reversed paths in E-08 draws partly on the reviewer's background knowledge.
- C-003 and C-004 were read as abstracts only; C-003 supports the E-02 formula verdict, which also follows from arithmetic once the source's threshold is read.
