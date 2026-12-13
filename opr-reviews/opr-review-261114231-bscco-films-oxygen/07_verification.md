# Verification log

Done in a fresh context: no. No sub-agent tool was available in this session, so the whole method, Phase 7 included, was run by a single agent, as SKILL.md allows. The checks below were done by re-opening the sources and the paper, and by script where possible, but not by a reviewer who had not seen the reasoning.
Web access: yes
Resumed run: no (the output folder did not exist when the run started).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Rosenthal et al., Appl. Phys. Lett. 59, 3482 (1991) | abstract | error (in the review's own draft entry) | misattributed | patched in place: first author's initials were written "M. S."; the Crossref record gives P. A. Rosenthal (M. S. Colclough is a co-author). The statement it supports is unchanged. An erratum (Appl. Phys. Lett. 60, 1519 (1992)) exists and was not read; noted in citations.json. |
| C-003 | Presland et al., Physica C 176, 95 (1991) | metadata | could not open | – | kept as unverified; no verdict rests on it (the relation is quoted from C-007, read in full) |
| C-009 | Nane et al., J. Alloys Compd. 566, 175 (2013) | metadata | could not open | – | kept as unverified; no verdict rests on it |

Valid: C-001, C-004, C-005, C-006, C-007, C-008, C-010 (7 sources). All ten records were re-checked with `scripts/verify_citations.py citations.json` (10 matches, no notices). Supporting quotations for C-005, C-006 and C-007 were re-located in the full texts (arXiv cond-mat/0312570 l. 57–60; arXiv 2212.06790 §Bi-2212; nature.com Results, Eq. 1 paragraph); those for C-001, C-002, C-004, C-008 and C-010 in the OpenAlex abstracts.

A statement removed before finalizing: in group D the draft attributed "δ of order 0.1–0.25" to C-005; the full text was searched and gives no such values, so the sentence was rewritten to an estimate from the paper's own p range (see Numbers, row 6). In group B a recalled statement about cuprate O 1s binding energies was marked as unverified recollection and is not used as evidence.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04 | c = 30.56 Å from 2θ = 29.2° | 30.56 Å | d = 1.5406/(2 sin 14.6°) = 1.5406/0.50414 = 3.0559 Å; c = 10d (assumes Cu Kα) | yes |
| E-05 | Aeff = 0.517 µm²; 2.07 mT for 1 µm² | 0.517 µm²; 2.068 mT | 2.068e-15/4e-3 = 5.17e-13 m²; 2.068e-15/1e-12 = 2.068e-3 T | yes |
| D-01 | p = 0.101 for Tc = 49 K | 0.1007 | (1 − 49/69)/82.6 = 0.003511; √ = 0.05925; 0.16 − 0.05925 | yes |
| D-01 | p ≈ 0.106 (or 0.214) for 69 K with Tc,max = 91 K | 0.1059 / 0.2141 | (1 − 69/91)/82.6 = 0.002927; √ = 0.0541 | yes |
| D-01 | p ≈ 0.085 for 49 K with Tc,max = 91 K | 0.0853 | (1 − 49/91)/82.6 = 0.005588; √ = 0.07475 | yes |
| D-04, synthesis 3.1.2 | Δδ ≈ 0.06, under 1 % of oxygen | 0.06; 0.75 % | each O adds 2 holes over 2 Cu, so Δp per Cu ≈ Δδ; 0.16 − 0.10 = 0.06; 0.06/8 | yes |
| A-03 | 840 °C FWHM within 4 % of minimum | 3.6 % | 0.2484/0.2398 = 1.036 | yes |
| A-06 | 0.5 h vs 3 h FWHM differ by 0.005° (2 %) | 0.0050°, 2.1 % | 0.2448 − 0.2398; 0.2448/0.2398 | yes |
| B-01 | satellite share varies by factor 2.6 | 2.60 | 32.14/12.35 | yes |
| C-11 | ΔTc differ by 0.4 K (6 %) | 0.406 K, 6.2 % | 6.554 − 6.148; 0.406/6.554 | yes |
| C-06 table | dR/dT peaks span 70.5–78.5 K (8 K) | 8 K | read from Fig. S14 (±1–2 K) | yes (reading) |
| E-04, E-07, synthesis | side-feature modulation "about 1 %" | 0.5–1 % | (109.9 − 109.3)/110 ≈ 0.5 %; (110 − 109.3)/110 ≈ 0.6 %, read from Fig. 5(d) | yes, within reading; wording "about 1 %" kept as an upper estimate |
| E-07 | V ≈ 0.7–0.9 mV at 113 µA, 55 K | reading | Fig. S16(a) bottom: 0.7 mV gridline lies near 100–115 µA | yes (reading) |

## 3. Quotations

All 47 claim texts in claims.json were compared by script with a whitespace- and hyphenation-normalized copy of the paper's text. 45 matched directly. A-04 differed only in the encoding of the character Å and was replaced by the exact string from the paper in claims.json, the registry and group A. E-05 is Eq. (3) transcribed from its typeset fraction (the extracted text runs the numerator and denominator on separate lines); its content matches. B-01 shows the superscript citation as "[50]", as stated at the head of the registry. Quotations from sources in citations.json were checked against the opened texts (Section 1).

## 4. Consistency

claims.json, the Appendix A table of the synthesis and the headline table were generated from the verdict blocks in `03_scrutiny/` by script, then checked against them: no differences. Group summaries were recounted after the changes in Section 6 (C: 5/2/3/2/0; F: 0/2/1/0/0). Totals: 15 Supported, 12 Partially Supported, 16 Unsupported, 4 Contradicted, 0 Cannot Evaluate.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-03 dome | The SI already says the Tc–p plot is not an independent demonstration. | yes, in D-03: the review agrees with the SI; the finding is that the abstract and main text still present the dome as a result | none |
| D-04 oxygen governs doping | Oxygen is known to set p in Bi-2212, and the XPS share and Tc both peak at 860 °C/3 h. | yes, in D-04: the general fact is accepted (B-06); the one coincident maximum does not survive the non-tracking at 850, 870, 880 °C and 1 h, and p is not measured | none |
| E-07 Josephson | Interference can modulate a current even in a weakly resistive state; "Ic" was defined by a voltage criterion. | yes, in E-07: if so, the 55 K data do not show a switching current or a Josephson junction, which is what the abstract and p. 11 claim; the 2 K data that could test it are not used | none; confidence kept Medium |
| C-06 Tc values | Tc may be defined by a criterion not stated (e.g. R below a threshold at the measurement current). | yes, in C-06: no criterion reproduces 49 K and 48 K when the plotted resistance is already zero near 58–60 K | none; confidence Medium |
| D-01 anchoring | Using the maximum Tc of the sample set as Tc,max is the practice in [11]. | yes, in D-01 and ref_11: there each device is swept through its own dome; here the SI itself concludes that all samples, including the best, are underdoped | none |
| C-02, C-07 doping | The discussion on pp. 8–9 already says annealing acts through several processes. | yes, in C-02 and D-06: that discussion is credited; the p. 7 sentences still attribute the changes to doping and oxygen content | none |
| B-01 satellite | Imperfect monochromation can leave a residual satellite. | yes, in B-01: a residual satellite would have a fixed ratio to its parent line; the fitted share varies 2.6-fold | none; confidence Medium |
| C-11 narrowest | 0.4 K is within fit error. | yes, in C-11: the strongest reading is "among the narrowest"; the claim as written is still contradicted by the paper's own table | severity set to Minor (see Section 6) |
| F-01, F-02, F-03, D-05, B-02, E-04 | The paper's limitations paragraph (p. 9) and device caveats (p. 10) qualify the conclusions. | yes: those passages are credited in A-09, E-03, D-06 | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-002 first author's initials | P. A. Rosenthal; status corrected | citations.json | E-06 | no |
| 2 | A-10 said the 830 °C pattern shows 2201/2212 peaks; on re-viewing Fig. 1(a) at 300 dpi it shows only STO and one weak Bi2O3 peak | rewritten | 03_scrutiny/group_A.md | A-10 | no |
| 3 | D-04 attributed δ values to C-005 that the full text does not contain | replaced by an estimate from the paper's p range | 03_scrutiny/group_D.md | D-04 | no |
| 4 | C-11 was first marked headline with severity Major by mechanical application of the headline rule. On the merits its failure changes no conclusion (the optimum rests on Tc, C-10, not on the width), which is the rubric's definition of Minor, and it is a descriptor within the abstract's optimum sentence rather than a claim the headline depends on | headline set to no; severity Minor; verdict unchanged (Contradicted) | 02_claims_registry.md, 03_scrutiny/group_C.md, claims.json, 06_synthesis.md | C-11 | severity only |
| 5 | F-01 was first judged Unsupported while its block already stated a narrower form that is established ("a coarse annealing optimization that gives ~70 K films usable for devices"); the rubric's definition of that situation is Partially Supported | verdict Partially Supported, severity Major (unchanged) | 03_scrutiny/group_F.md, claims.json, 06_synthesis.md | F-01 | yes, Unsupported → Partially Supported |
| 6 | A-04 claim text differed in the encoding of Å | exact paper string used | 02_claims_registry.md, 03_scrutiny/group_A.md, claims.json | A-04 | no |
| 7 | Q-13 in the extraction gave the Ic(B) modulation as 3–7 % | reworded to ~1 % side features on a ~7 % background | 00_extraction.md | E-04 | no |

Changes 4 and 5 were made on the merits described, not to satisfy the validator; both had been flagged by reading the rubric's headline rule against the blocks' own strongest readings.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (the only error, C-002, was a misattribution in the review's own entry and was corrected; "M. S. Rosenthal" appears nowhere).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-003 (Presland et al. 1991, reference [52]): the attribution of the Tc(p) parabola to this paper (ref_52, D-03). The relation itself was confirmed from C-007.
- C-009 (Nane et al. 2013, reference [31]): no statement in the review rests on it beyond noting that it was not read (A-02, C-10).
