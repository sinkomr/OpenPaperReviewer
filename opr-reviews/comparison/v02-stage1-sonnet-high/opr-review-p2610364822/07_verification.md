# Verification log

Done in a fresh context: no. This run had no Agent tool, so the whole method, including this phase, was run by one agent that also wrote the earlier phases. The checker therefore remembers why each sentence was written, and the usual protection of a separate pass is missing. To compensate I re-read the paper pages (p. 5, 6, 32) and v1 Fig. 26 again during this phase, recomputed every derived number in a fresh script (work/2610.36482v2/calc2.py), and matched quotations by program.
Web access: yes

## 1. Sources

Sources whose result is "could not open" or that were reached only at record level (no source was found to be misattributed, unsupported or nonexistent in the way the review used it):

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Bean, PRL 8, 250 (1962) | metadata | could not open | none | kept as unverified; named only as the likely intended source for [47] |
| C-009 | Kulkarni et al. (2012), paper's [18] | metadata | could not open | none | A-06 is Unsupported, not Contradicted, and does not rely on it for a severity above Minor |
| C-010 | Fazio and van der Zant, Phys. Rep. 355 (2001) | metadata | could not open | none | no statement rests on its content; named only as a review |
| C-011 | Onnes (1911, 1922), paper's [1] | none | could not open | none | A-07 rests on the paper's own numbers and C-006 |
| C-012 | de Almeida et al. (2024), paper's [16] | metadata | could not open (SSRN host not reachable from this run) | none | A-03 and A-09 rest on the paper's own numbers; E-13 is Unsupported, not Contradicted |
| C-013 | Deutscher and de Gennes (1969), paper's [36] | none | could not open | none | no verdict rests on it; C-01 and C-06 are judged against C-006 and C-007 |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008 (7 sources; C-006 at full text, the other six at abstract level, read through the OpenAlex record of each DOI). C-004 is a finding about the paper's citation [47]: the abstract concerns the surface barrier, not the critical-state model. verify_citations.py returned 11 record matches and 2 entries without an identifier (C-011, C-013); it checks records only.

## 2. Numbers

Every figure the review derived was recomputed in calc2.py (CGS, Φ0 = 2.0678e-7 G cm²).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 | ξ0 = 169 nm; ξ0·T_c = 1.38 μm K | 169.4 nm; 1.389 μm K | ħ v_F/(πΔ), v_F = 1e8 cm/s, Δ = 1.75 k_B·8.2 K | yes; paper's 122 nm does not agree |
| C-02 | 210 Å | 210 | 1430 − 1220 | yes; paper's 21 Å does not agree |
| C-03 | 148 Å; 129 Å with factor | 148.1; 128.8 | [Φ0/(2π·15 000)]^½; times (1 − 2/8.2)^½ | yes; paper's 187.5 Å does not agree |
| C-04 | 1285 Å; 1118 Å | 1285.2; 1117.5 | same with 199.25 Oe | yes; paper's 1248 Å is 2.9 % below the first |
| C-05 | 532 Å | 531.4 | (m_e c²/(4π n e²))^½, n = 1e22, e in esu | yes (rounded to 532 in the text; 531 is the value) |
| C-05 | mean 535 Å | 535 | (600 + 470)/2 | yes |
| C-06 | κ = 2.858 | 2.858 | 535.94/187.5 | yes |
| C-07 | 2.0 eV | 2.00 | 1e22 × (1 meV/5 eV) × (1e-5 cm)³ × 1 meV | yes; paper's 1.0 eV does not agree |
| D-03 | 0.81 A; 78 to 90 A/cm² | 0.812 A; 80 to 90 | 406 × 0.002 cm²; 0.16 to 0.18 A / 0.002 cm² | yes (plot values read by eye) |
| D-03 | 156 A/cm² alternative | 160 | 0.16 A / 0.001 cm² (the review says "156", from 0.156 A) | rounded; the review's 156 is for 0.156 A |
| D-05 | 5e-23 Ω as printed geometry; 2e-22 Ω | 5.0e-23; 2.0e-22 | 1e-24 × 0.2/(0.01 × 0.4); 1e-24 × 0.4/(0.2 × 0.01) | yes |
| D-05 | ρ = 7.8e-7 Ω cm | 7.8e-7 | 1.56e-4 × 0.002/0.4 | yes |
| A-09 | coverage 6.8 and 1.54 | 6.79; 1.54 | 1.785 × π (D/2)² | yes |
| A-09 | 0.36 and 0.08 grains/μm² | 0.360; 0.082 | 6f/(πD²), f = 0.207 | yes |
| A-09 | f = 0.207 | 0.207 | (0.2/8.57)/(0.2/8.57 + 0.8/8.96) | yes |
| A-09 | spacing 0.75 μm | 0.748 | 1/√1.785 | yes |
| A-09 | D = 0.5 μm gives 1.6 grains/μm² | 1.58 | 6 × 0.207/(π 0.25) | yes |
| A-01 | densities 22.5 and 26 g/cm³ | 22.5; 26.25 | 0.0270/(0.50 × 0.15 × 0.016); 0.0210/(0.40 × 0.20 × 0.01), from Table 1 on p. 5 | yes |
| E-03 | a = 8.6e-9 cm²; d = 1.047 μm | 8.616e-9; 1.0474 | Φ0/24; 2√(a/π) | yes |
| E-03 | 18, 14, 7.8 Oe | 18.3; 14.4; 7.83 | Φ0/[π(0.6e-4)²], Φ0/(1.2e-4)², Φ0/(1.2e-4 × 2.2e-4) | yes |
| E-13 | 13 % | 12.7 | (1.20 − 1.0475)/1.20 | yes |
| E-13 | 0.2 Oe | 0.207 | Φ0/(10 μm)² | yes |
| E-07 | 23 Oe; 97 Oe; 155 Oe | 23.3; 96.7; 155.0 | 2π/ζ with ζ = 2.7 × 1.5/15; 0.065; 2.7 × 1.5/99.93 | yes |
| E-05 | Eq. 54 zero at H = 0, about 11 at 200 Oe | 6e-9; 10.99 | printed form with ζ = 0.27, H1 = 15 | yes (the plotted curves start at 1, so they differ) |
| E-10 | 10 to 15 % | 6.3e-4 to 6.6e-4 eV against 5.6e-4 to 6.0e-4 eV | k_B T for 7.31 and 7.64 K against 6.5 and 7.0 K | yes (difference 9 to 18 %, rounded in the text) |
| B-02 | 0.33 K; 0.51 K | 0.33; 0.51 | 7.64 − 7.31; 6.87 − 6.36 | yes |
| B-03 | about 7.7 K extrapolated | not recomputed | linear extrapolation of 7.64, 7.57, 7.44, 7.31 K at 1, 2, 3, 5 Oe to 0 | approximate; read from the plots by eye |
| D-03 | factor 4 | 4.0 | 0.16 A / 0.04 A (Fig. 17 against Fig. 18) | yes (read by eye) |

Values read from plots (T_c and T_cJ at 1 to 5 Oe, χ' magnitudes, the I_c plateaus of Figs 17-18, the points of v1 Fig. 26) are by-eye readings of rendered pages and are labelled as approximate in the blocks.

## 3. Quotations

All 48 claim texts were matched against the paper text by build_claims.py: 48 exact, 0 as words only, 0 not found. Two texts that the extraction had interleaved with math lines (A-07, E-11) were given in pieces that match. All other quoted strings in 03_scrutiny, 05_methods, 06_synthesis and 04_references (122 quoted phrases of two or more words) were matched by program after normalising case and punctuation: 100 matched and 22 did not. Of the 22, 17 are quotations or titles from outside sources (abstracts and record titles of C-001, C-002, C-003, C-004, C-008, and C-005), checked by hand against the text I read in this run; 4 are the paper's text as scrambled by the extraction (the "without strict control" caption of Fig. 14, the T_c-Bulk(Nb) = 9.25 ± 2.02 K line of p. 29, the v_F line of Eq. 6, and the reference text of [23]), checked by hand against the page images or the reference list; and 1 is a verdict label. An earlier run of the same check found 7 of my own paraphrases in quotation marks (A-05, B-05, B-07 with the synthesis, C-01, the "typical R/λ" wording of the synthesis, and one phrase each in ref_23 and ref_24); these were rewritten as plain text or made verbatim.

## 4. Consistency

claims.json was built from the registry and the scrutiny blocks by build_claims.py and was not retyped. The Appendix A table of 06_synthesis.md was generated from claims.json, and a program found 0 differences in tier, verdict, severity or confidence over 48 rows. The verdict counts of each group summary equal the counts in claims.json (A 6 Unsupported and 3 Contradicted; B 1, 6, 1, 1; C 2 and 5; D 1, 2, 1, 2; E 5, 7, 2; F 1, 1, 1). Headline severities follow the rule: B-01, B-02 and E-06 are Partially Supported and Major; E-02, E-03 and F-01 are Unsupported and Critical. No Supported claim is blocked. Two inconsistencies found and fixed: the group A and group E summaries first stated wrong counts; the registry still marked E-04 and E-05 as headline claims, although the extraction's headline list and the scrutiny set six.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-02 | The maxima in the Fig. 26 data fall on the marked 65, 88, 112 and 136 Oe lines; the period is clear to the eye. | yes, in E-02: the maxima are acknowledged, but the amplitude is 1.5 to 2 times the scatter at 150-200 Oe, there are no error bars or repeats, and the figure is absent from v2 | verdict kept; confidence Medium; the block says that v2 alone would be Cannot Evaluate |
| E-03 | The period gives a contact diameter of 1.05 μm that agrees with the SEM 1.2 μm, an independent structural test. | yes, in E-03 and E-13: the geometry is a choice (7.8 to 18 Oe for others), the SEM numbers conflict, the Conclusion reuses the interference value as the SEM size, and the model explains the period by sample size | none |
| F-01 | Quantum interference of the Josephson phases is a quantum phenomenon and is part of the coherence studied. | yes, in F-01: the title's phrase is "quantum fluctuation", not interference; Eq. 27 has no charging term; the paper says Coulomb effects are not at issue | none |
| B-01 | The resistive curves have an onset at 8.2 K and zero resistance at 6.5 to 7 K, the two scales of a double transition. | yes, in B-01: a broad single transition, no separate step, and the paper says they were not taken to show it; the verdict is already Partially Supported | none |
| B-02 | Both steps depend on field, as for Josephson coupling; the grain T_c(H) is the onset, which can shift with field. | yes, in B-02: the grain-step shift of 0.33 K in 4 Oe is large against the benchmark; percolation and two-phase alternatives are not excluded | none |
| E-06 | "Supporting" is not "proving"; magnetization, transport and the model together point to an array. | yes, in E-06: each strand is partial; the verdict is Partially Supported | none |
| A-03 | The captions and list refer to different samples and quantities, and a symbol in the list is garbled. | yes, in A-03 and A-04 after re-reading p. 6: the conflict for sample 11-02 (above 2.2 μm against 1.0475 μm) stands, with the garbled sign noted | wording made sample-specific; verdict kept at Medium |
| A-09 | The density of 1.785 per μm² is consistent with sub-micrometre grains of about 0.5 μm. | yes, in A-09 after this phase: that fits the density but not D_m above 2.2 μm, 1.0475 μm or a spacing of 1.2 μm for sample 11-02 | block extended; verdict kept |
| A-05 | The images in [16] show regular spacing; regularity does not require a statistic. | yes, in A-05: one by-eye reading of a v1 micrograph, and regularity needs a statistic that is absent | none |
| E-05, E-08 | The solid curve follows the data; the dotted curve is for display of the oscillations only. | yes, in E-05, E-08 and E-09: the solid curve has no oscillations and misses the 55 Oe step; the dotted curve is described in the paper as "excellent agreement" | none |
| E-07 | H1 is taken from the M(H) data and R/λ from the sample geometry, which are measurements, not adjustments. | yes, in E-07: Eq. 45 defines H1 as H_c1 (400.03 Oe) but 15 Oe is used; R/λ is obtained from the ζ that gives the period; the exponent is changed | none |
| E-13 | Agreement within 13 % between two independent length estimates is good. | yes, in E-13 (see E-03) | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-04 and E-05 flagged as headline in the registry | set to non-headline to match the six headline claims of the extraction | 02_claims_registry.md, 00_extraction.md | E-04, E-05 | no (set before scrutiny) |
| 2 | F-01 mixed a part that stands with one that does not | split into F-01 (quantum fluctuation) and new F-03 (behaviour and coherence studied) | 02_claims_registry.md, 03_scrutiny/group_F.md | F-01, F-03 | n/a (new claim) |
| 3 | A-09 first stated coverage above 1 as if sections showed full diameters | corrected for random sectioning of spheres (0.36 and 0.08 grains/μm²) | group_A.md, 06_synthesis.md | A-09 | no |
| 4 | A-03 and A-04 mixed statements about sample 10-01 and sample 11-02, and missed the garbled sign on p. 6 | made sample-specific and noted the garbled sign; A-09 got the sub-micrometre alternative | group_A.md, 05_methods.md, 06_synthesis.md | A-03, A-04, A-09 | no |
| 5 | Basis lines were not in the form "paper: ..." or a citation id | rewritten so each entry is checkable | group_A.md to group_F.md | all with a Basis | no |
| 6 | Quotation marks around paraphrases | rewritten (A-05, B-05, B-07, C-01, synthesis) | group_A.md to group_C.md, 06_synthesis.md | A-05, B-05, B-07, C-01, E-11 | no |
| 7 | Summary counts of groups A and E | corrected to the counts of claims.json | group_A.md, group_E.md | none | no |
| 8 | An earlier note said v1 Fig. 26 shows no clear 24 Oe periodicity | on re-viewing: local maxima do lie near the marked lines; E-02 block now says so and rests on missing error bars, repeats and amplitude against scatter | group_E.md, 06_synthesis.md | E-02, E-04, E-12 | no (Unsupported, Medium) |
| 9 | Blocks above 350 words (A-03, A-09) | trimmed | group_A.md | A-03, A-09 | no |
| 10 | Muddled sentences (C-06 arithmetic; ref_23 grain count; "[42] to [43]" in the checklist) | rewritten | group_C.md, 04_references/ref_23.md, 01_checklist_and_references.md | C-06 | no |
| 11 | The registry and extraction (earlier phases): Q-31 and a registry count (47) | corrected earlier; count now 48 | 00_extraction.md, 02_claims_registry.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error; no source in this review has an error status. Recalled statements (D-04 on the T^5 law; C-07 on defects in Nb) are labelled as recall and do not support a Contradicted or Critical verdict.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (the intended source for the Bean model; noted in section 6 of the synthesis only); C-009 ([18] is a fuel-cell paper, A-06); C-010 (a review of quantum effects in networks; named in E-14 and F-01 as a record only); C-011 ([1], the 9.25 ± 2.02 K value; A-07); C-012 ([16], the microstructure; A-03, A-09, E-13); C-013 ([36], v_F and resistivity values; C-01, D-05 are judged on recomputation and C-006, C-007). No Contradicted verdict and no Critical severity rests on an unverified source. The three Critical findings rest on the paper's own pages and on v1 Fig. 26, with C-001 (abstract level) as supporting context.
