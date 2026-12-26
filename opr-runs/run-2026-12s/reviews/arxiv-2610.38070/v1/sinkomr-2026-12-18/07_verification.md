# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper text, not the reasoning that produced them)
Web access: yes

## 1. Sources

All outside sources named anywhere in phases 1 to 6 were collected by searching the files. Twelve were missing from the draft citations table and were added as C-016 to C-027 (GenX, Wagner, CRC Handbook, Dobrovolskiy and Huth, Karki et al., Tinkham, Fujioka, Refs. 21 to 24 of the paper, Chattaraj et al.); all are record-only or not reached, so `unverified`. The record lookup (`verify_citations.py`) found 23 records matching and 4 sources without an identifier (books and a thesis); the draft's Ref. 36 and Ref. 34 year differences are online-first versus issue-year differences (Crossref: June 2015, January 2026). C-027 was written with the record's year.

Opened again in this phase:

| Citation id | Source | Access reached | What was checked |
|---|---|---|---|
| C-001 | Pinto et al., Sci. Rep. 8, 4710 (2018) | full_text (article page and Table 1 page, nature.com) | Table 1 values used by D-01 to D-07, C-08, C-13 (see section 2); Methods (room temperature, about 2 × 10^-9 mbar, 0.65 nm/s); Tc by the 10%/90% midpoint; sapphire films #H14S, #H1S, #H11S; Eq. (1) with TC0 = 9.22 K, TD = 277 K; ρl = 3.75 × 10^-6 µΩ cm²; ξ0 = 38 nm; the Zhao data set described as on sapphire. All agree with the review. |
| C-002 | Morohashi et al., Jpn. J. Appl. Phys. 40, 576 (2001) | abstract (Crossref record) | "Nb layers of over 50 nm thickness have the transition temperature of 9.3 K and the ratio of residual resistivity of more than 3"; 4×10-9 Pa; 1.2 nm/min. Agrees; the abstract is silent on the substrate and its temperature. |
| C-003 | Glotzer, Kim, Falson, arXiv:2601.16313 | full_text (arXiv version, supplement appended) | Fig. S8 (page 23, rendered at 300 dpi): 600 °C film transition at about 9.7 K, 1200 °C film at about 7.7 K; caption and main-text sentence as recorded; Nb flux from an electron-beam evaporator. Agrees. |
| C-004 | Drimmer et al., arXiv:2403.12164 v1 | full_text | Room-temperature film polycrystalline (110, 200, 211, 220); [110] at 550 K; [111] dominant at 745 K; at 975 K "the 222 peak is the only visible peak associated with Nb"; 185 nm, sapphire, DC sputtering. Agrees. |

Sources with result error: none found in the sources. One statement of the review about sources was unsupported and was corrected:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006, C-017, C-027 | Refs. 33, 32, 34 of the paper | metadata | statement in B-08 that "Refs. 31-34 concern temperature and pressure, not rotation" was made for sources of which only Ref. 31 was read | unsupported (a statement of the review, not a fault of the source) | patched in place in `03_scrutiny/group_B.md`: only Ref. 31 was read; the others are described as the paper and their titles describe them |

Could not open (record only or no copy, status `unverified`): C-005 (Zhao, Ref. 36), C-006 (Sedai, Ref. 33), C-007 (Gubin, Ref. 35), C-008 (Waldram, book), C-009 (Smart thesis), C-010 (Kowsari), C-011 (Smart, Mannhart, Braun), C-012 to C-015 (benchmarks of the ad hoc checklist items, unverified judgement), C-016 to C-027 (background).

Valid (opened in this run and confirmed): C-001, C-002 (abstract), C-003, C-004 (4 sources).

## 2. Numbers

Recomputed from the paper's stated values and from Pinto's Table 1 as read in this phase. Rows 1 to 12 are the figures that the Major finding (I-1: D-02, D-03) and its comparisons rest on; rows 13 to 19 were chosen at random among the others.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, D-02, D-03: Pinto Tc at 19.5-25 nm | 7.5-8.2 K (D-01); 7.89-8.11 K at 22.5 nm | 7.48-8.40 K at 19.5-25 nm; 7.89-8.11 K at 22.5 nm | Table 1: 19.5 nm 7.91, 7.72, 7.48; 20.5 nm 7.83; 22.5 nm 8.108, 7.888; 25 nm 8.399 | D-01 upper bound corrected to 8.4 K; conclusion unchanged |
| D-02: sapphire against SiO2 (Pinto) | "+~0.5 K at 13.5 nm" | +0.5 K by Pinto's text; Table 1 gives 7.313 against 6.631 K at 13.5 nm; +0.2 K at 22.5 nm | 8.108 − 7.888 = 0.22 K; 7.91 − 7.72 = 0.19 K at 19.5 nm | yes (text of the source states ~0.5 K; wording made exact) |
| D-02: TLE above Pinto's sapphire film | 9.05-9.24 against 8.11 K | gap 0.94-1.13 K | 9.05 − 8.108 = 0.94; 9.24 − 8.108 = 1.13 | yes |
| I-1, D-01: metallic thickness 19.8 nm | "moves the Tc comparison by about 0.1-0.3 K" | about 0.3 K, widening the gap | comparator slope (8.399 − 8.0)/2.5 = 0.16 K/nm and (8.0 − 7.7)/3 = 0.10 K/nm; times 2.7 nm = 0.27-0.43 K lower at 19.8 nm; Pinto at 19.5 nm is 7.48-7.91 K against TLE 9.24 K | range corrected in I-1 and D-01; conclusion unchanged |
| I-1, D-02: rate ratio | 0.65 nm/s against 0.019 nm/s | 34.7 | 0.65 / (22.47 nm / 1200 s = 0.01873 nm/s) | yes |
| D-02, ref_37: pressure ratio | "about 13 times" | 13.3 | 2 × 10^-8 Torr / (2 × 10^-9 mbar × 0.7501 Torr/mbar) | yes |
| D-04: RRR against Pinto | 5.71/3.19 = 1.8; 5.71/2.17 = 2.6 | 1.79; 2.63 | 5.71/3.191; 5.71/2.165 | yes |
| D-05: RRR ratio | 1.7-2.6 | 1.70-2.64 | 5.44/3.191 = 1.70; 5.71/2.165 = 2.64 (19.5-25 nm) | yes |
| D-05: Tc ratio | 1.14-1.17 | 1.10-1.24 over 19.5-25 nm (1.14 against 22.5 nm films) | 9.24/8.399 = 1.100; 9.24/7.48 = 1.235; 9.24/8.108 = 1.140 | range was too narrow; corrected, finding (Tc ratio far from 1.5-2.5) unchanged |
| D-06, D-07: Pinto ranges | ρ300 20.7-42.3 µΩcm; ΔTc 15-79 mK (13.5-35 nm), 28-44 mK at 22.5 nm | 20.7-42.3; 15-79 (79 mK at 13.5 nm; 15-65 at 19.5-35 nm); 28-44 | Table 1 | yes |
| D-02: oxide-inclusive thickness | total 22.47, metal 19.77 | ratio 1.137 (total 13.7% above metal) | 22.47 / 19.77 | yes |
| A-01: rate | 0.187 Å/s; B 0.190; metal-only 0.165; "oxide inflates it by about 10%" | 0.1873; 0.1903; 0.1648; the oxide raises it 13.7% | 22.47/1200 = 0.018725 nm/s; 22.84/1200; 19.77/1200 | rates agree; "about 10%" was wrong, corrected to about 14% in A-01 and 05_methods.md; abstract value 0.19 and "0.17-0.19" stand |
| C-01: ρ with metallic thickness | Rs 9.61 Ω; 19.0 µΩcm (−12%); B +12.6% | 9.613 Ω; 19.00 (−12.0%); +12.6% | 21.60e-8/22.47e-9; 21.60 × 19.77/22.47; 24.32/21.60 = 1.126 | yes; 05_methods.md "inflates ρ by 12%" corrected to 14% above the metal-only value |
| B-05, B-06: Bragg strains | −0.020%, −2.186%; B +0.082%, −1.88%; d = 0.9321 and 0.9527 Å; sines 0.80826 and 0.82633 | −0.020%, −2.186%; +0.082%, −1.881%; d = 0.9319 and 0.9528 Å; sines 0.80849 and 0.82656 | Δd/d = sin θ_bulk / sin θ_obs − 1 with λ = 1.5406 Å; ratio 0.80849/0.82656 = 0.97814 | strains agree; intermediate numbers (sines, d, B strain −1.87) corrected |
| B-07: Scherrer widths | 0.448° at 38.55°; 1.62° at 111.5° | 0.448°; 1.622° | β = 0.9 × 0.15406 nm / (D cos θ): D = 18.77 nm, 8.70 nm | yes |
| C-08, C-14: mean free path, McMillan α | l ≈ 9.9 nm; Pinto 4.2 and 3.3 nm; α 0.11 and 0.28 nm; thinned film about 8 nm | 9.91; 4.21 and 3.33 nm; α = 0.104-0.106 and 0.274-0.277 nm; d = 7.6 nm | l = 3.75e-6 / (21.60/5.71 µΩcm); α = −d ln(Tc/9.22) / ln(3.56 × 277/(9.22π)); d = −α ln(...)/ln(8.78/9.22) | yes (the "about 8 nm" and "12 nm lost" agree: 7.6 and 12.4 nm) |
| C-11, C-12: Hc2 and ξ | 1.71 T at 2.3 K; ξ 13.03 and 14.22 nm; B −16% | 1.712 T; 13.031 and 14.222 nm; −16.0% | 1.938 × (1−t²)/(1+t²), t = 0.2489; sqrt(Φ0/(2π µ0Hc2)); 1.627/1.938 | yes |
| A-05, B-04, B-08: estimates | about 10 K rise (3-50); about 2% spread; about 5° | 16 K for the stated assumptions; 1.2% (cosine law) to 2.3% (cos^4); 5.07° | 0.3 × 5.67e-8 × 2700^4 × 3e-6 m² = 2.7 W; × A/(π r²) = 4.97e-3 gives 13 mW, half absorbed; 6 mW / (0.6 × 4σT³ × 1e-4 m² = 3.7e-4 W/K); cos³ and cos⁴ of atan(7.07/80); atan(7.1/80) | yes within the stated order-of-magnitude uncertainty |

Value read off a figure that the Major finding rests on: Fig. 3b was rendered at 300 dpi and looked at again. The TLE points lie at about 9.2 and 9.05 K at 22.5 nm; the plotted comparators at 20-25 nm lie between about 7.5 and 8.4 K (Pinto, Morohashi at 25 nm about 8.0 K, Sedai about 8.0 K), which fixes the D-01 range given above. Fig. 3b has no Zhao point near 22 nm (the sapphire series lies at about 7.6 K near 12 nm and 8.3 K near 32 nm).

## 3. Quotations

All 41 claim texts in the registry were compared with the paper's plain text by `build_claims.py`: 38 exact, 3 not found (C-02, D-01, D-06). Each of the three was checked by hand against `paper_raw.txt` and is verbatim in the paper: C-02 is split by a page break and a line-break hyphen ("propa-" / "gated", p. 8-9), D-01 starts at the foot of p. 10 and ends after the figure on p. 11, and D-06 contains the hyphen of "room-temperature" that the text extraction removed at a line break. A search of all phase files for other quoted strings of the paper (in a pair of quotation marks) found the following all verbatim and correctly located: the vdP, XRR, uncertainty, B-05 ("remains unexplained ..."), B-08 and E-05 passages; H2 "exceed[ed] 5 × 10^-7 Torr" is bracketed as an edited quotation. Quotations from outside sources (Pinto, Morohashi, Glotzer, Drimmer) were matched against the pages opened in this phase and agree. Quotations in the Phase 7 Defence passages are from the captions of Figs. 3 and 4 and the Discussion (p. 13) and were matched. None was mislocated.

## 4. Consistency

`claims.json` was rebuilt from the registry and the scrutiny blocks with `build_claims.py --write` (41 claims: 20 Supported, 15 Partially Supported, 5 Unsupported, 1 Cannot Evaluate; 20 no severity, 19 Minor, 2 Major; 10 headline claims). Appendix A of `06_synthesis.md` was compared with it for all 41 claims on tier, verdict, severity and confidence: no difference. The headline table (section 9) agrees with the verdicts of its ten claims. The script reported no problem on the headline severity rule (both Partially Supported headline claims, D-02 and D-03, are Major) and no Critical or Contradicted item exists.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| I-1 / D-02 | The sentence compares their films with prior reports at comparable thickness, as Fig. 3b shows; the plotted data include Pinto's sapphire films and the Zhao series (also on sapphire), so substrate is not ignored; and the Tc of both films (9.05-9.24 K) is above all of them. | partly: the review already stated that both films exceed Pinto's sapphire film; it did not mention the Zhao series or that the sentence scopes itself to "reported data" | answered with evidence: Defence paragraph added to D-02 and a sentence to I-1; severity kept Major | p. 11, Results: "This demonstrates that TLE preserves near-bulk superconducting transition temperatures at lower film thickness compared to prior reports." The comparison with prior reports stands; the attribution of the result to the technique does not, because the rate (0.019 against 0.65 nm/s), vacuum and thickness definition (oxide included, p. 6) differ and no control film by another method on the same sapphire is shown (pp. 3-4, 6). The conclusion survives only in the narrower form, which is Major on the rubric's test. |
| I-1 / D-03 | The captions of Figs. 3 and 4 name the techniques compared (sputtering, e-beam evaporation) and the Discussion limits the comparison to "conventional techniques without substrate heating"; the abstract is a summary of that. | partly: the review said the abstract states it for all other techniques | answered with evidence: Defence paragraph added to D-03; severity kept Major | Abstract: "Among films deposited without substrate heating ... those deposited by other techniques" has no list, while the list in the Fig. 3 caption and p. 13 scopes only the body; the paper gives no evidence that the comparators of Refs. 30, 33, 35, 36 were unheated (only Pinto states room temperature, opened in this run). The narrower form (five plotted sputtered and e-beam series) stands, so Major. |

The severity of D-02 and D-03 was re-rated on the rubric's tests alone (a headline claim that must be narrowed but survives in the narrower form: Major; not a caveat the paper already states, because the paper states neither the confounds nor the limit to the plotted series in the abstract). No change of verdict or severity.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Twelve outside sources named in phases 1 to 6 had no entry in the citations table | Entries C-016 to C-027 added (unverified, record or none); Appendix B and the not-reached lists in the synthesis updated | `citations.json`, `06_synthesis.md` | none | no |
| 2 | D-01 gave the comparators' range at 20-25 nm as 7.5-8.2 K; Pinto's 25 nm film is 8.40 K | 7.5-8.4 K, with the Table 1 ranges | `03_scrutiny/group_D.md` | D-01 | no |
| 3 | The effect of using the metallic thickness was given as 0.1-0.3 K; the comparator slopes give about 0.3 K and widen the gap | Corrected in D-01 and I-1 | `group_D.md`, `06_synthesis.md` | D-01, D-02 | no |
| 4 | D-05 gave the Tc ratio as 1.14-1.17 (22.5 nm films only) | 1.10-1.24 over 19.5-25 nm, 1.14 at 22.5 nm; summary and synthesis bullet and strongest reading adjusted | `group_D.md`, `06_synthesis.md`, `claims.json` | D-05 | no |
| 5 | A-01 summary and 05_methods.md said the oxide raises rate and ρ by about 10% and 12%; the ratio is 22.47/19.77 = 1.137 | "about 14% above the metal-only value" (ρ metal-only is 12% lower) | `group_A.md`, `05_methods.md`, `claims.json` | A-01 | no |
| 6 | B-05 and B-06 intermediate numbers (d = 0.9321 Å, sines 0.80826 and 0.82633, sample B strain −1.87%) | 0.9319 Å, 0.80849 and 0.82656, −1.88%; strains stand | `group_B.md` | B-05, B-06 | no |
| 7 | B-08 said Refs. 31-34 concern temperature and pressure; only Ref. 31 was read | Statement limited to what was read and to how the paper and the titles describe the others | `group_B.md` | B-08 | no |
| 8 | The review did not mention that the plotted set includes a series on sapphire (Zhao, per Pinto) and Pinto's sapphire films, which the authors can cite | Added to D-02, I-1 and the Defence passages | `group_D.md`, `06_synthesis.md` | D-02, D-03 | no |
| 9 | C-001 quote and notes did not record the sapphire statement or the Table 1 values that the Major finding rests on | Quote changed to Pinto's sentence on sapphire; notes record what was reopened; notes of C-002 to C-005 and C-027 updated | `citations.json` | D-02, D-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. The one unsupported statement about sources (B-08, Refs. 32-34) was replaced; "7.5-8.2", "1.14-1.17" as the whole Tc ratio, "about 10%" and "Refs. 31-34" no longer occur.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:
- C-005, C-006, C-007 (Zhao, Sedai, Gubin; record only): the plotted comparison values at 20-25 nm in D-01 and D-07 and the coherence lengths in C-13 for Refs. 33 and 39; these claims stay at Medium confidence and no Contradicted or Critical item rests on them.
- C-008 (Waldram, book) and C-018 (CRC Handbook): the bulk values behind C-05 (10 mK below bulk) and C-01 (bulk resistivity).
- C-009 (Smart thesis): the 0.34 Å/s rate behind A-04 and the morphology change behind A-02.
- C-010 (Kowsari), C-011 (Smart, Mannhart, Braun): A-03 (only Ref. 30 was opened) and E-04.
- C-012 to C-015: benchmarks for ad hoc checklist items P-24 to P-27 (unverified judgement).
- C-016 to C-027: background sources named in single Minor points (B-01, B-08, A-02, C-07, C-11, C-13, E-02, E-03).
- C-002 was read as an abstract only: D-04 and D-03 rely on its values for films above 50 nm, not on the plotted values.
- C-003 and C-004 were read in their arXiv versions; the published versions were not opened.

The Major finding (I-1) rests on C-001 (full text, confirmed), the paper itself, and C-002 (abstract, confirmed); no Contradicted verdict or Critical severity exists.
