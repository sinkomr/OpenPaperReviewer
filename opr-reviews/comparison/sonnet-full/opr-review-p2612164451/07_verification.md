# Verification log

Done in a fresh context: no (this run had no sub-agent tool, so the whole method, Phase 7 included, ran in one agent with the reasoning of Phases 1-6 in context; the checks below were done by recomputation and by script, not by an independent reader)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Hikami, Larkin, Nagaoka (1980) [45] | metadata | could not open (publisher paywall; not attempted beyond Crossref record) | not applicable | no statement about its content is attributed to it; marked unverified |
| C-010 | Lee and Ramakrishnan (1985) [58] | abstract | abstract does not settle the exponent statement | not applicable | the paper's use for l_phi ~ T^-1/2 is marked unverified in D-06 |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). Of these, C-001 and C-002 were read in full (preprint versions); the others at abstract level. Records of all ten match (verify_citations.py, one transient lookup failure on C-002 cleared on retry). Full texts were not reachable for C-003, C-004, C-005, C-006, C-007, C-008 (HTTP 403 or proxy block). No Contradicted verdict or Critical severity rests only on an unverified source: B-07 and E-11 (Contradicted, Minor and Major) rest on abstracts that settle the point (C-007, C-004); D-02 rests on the paper's own numbers with C-002 (full text); D-11 rests on Fig. 5d.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 (strain) | -2.5% in the paper | -2.55% | (3.905-4.007)/4.007 | yes |
| E-02, synthesis | n_theory 1.55e22 cm^-3 | 1.554e22 | 1/(4.007e-8 cm)^3 | yes |
| A-03, E-02 | 10.7% x n_theory = 1.7e21 | 1.66e21 | 0.107 x 1.554e22 | yes |
| E-01 | mu(300 K) about 31 vs 25 stated | 31.2 cm^2/Vs | 1/(e x 2e21 x 1.0e-4) | yes (25% apart) |
| E-01 | Rxy(9 T) = 2.5 Ohm | 2.46 Ohm | B/(n e t) with n = 2e21 cm^-3, t = 11.4 nm | yes |
| B-02 | 3897/31 = 126 | 125.7 | ratio | yes |
| B-02 | rho(2 K) 11.4 nm = 3.4e-8 | 3.45e-8 | 1.0e-4/2.9e3; Table S1: 3.53e-8 | yes |
| B-01 | 4.7 decades at 2 K; 2.6 at 300 K | 4.70; 2.59 | log10(3e-3/6e-8); log10(9e-2/2.3e-4) (values read from Fig. 3a) | yes |
| B-06 | A 13-38 times smaller than Table S1 | 12.8 to 38.1 | 0.71e-4/5.54e-6; 2.11e-4/5.54e-6 | yes |
| C-02 | MR ratios 6.7, 6.3, 3.5 | 6.67, 6.32, 3.53 | 1200/180, 1200/190, 1200/340 | yes |
| D-05 | l_phi 29-33 nm, 6.7 nm | 28.7, 33.1, 6.67 nm | sqrt(hbar/(4 e B)), B = 0.2, 0.15, 3.7 T (hbar/4e = 1.646e-16 T m^2) | yes |
| D-05 | l_SO 4-13 nm | 4.06, 12.8 nm | same, B = 10, 1 T | yes |
| D-08 | m about 3.2 m0 (2.5-8) | 3.17; 2.48; 7.94 | (hbar^2/2 m0 = 3.81e-20 eV m^2)/(1.2e-12 eV m x l), l = 10, 12.8, 4 nm | yes |
| D-01, D-02 | e^2/(pi h) = 1.2e-5 S | 1.233e-5 S | e^2/(pi h) | yes |
| D-01, D-02 | Delta sigma sheet about 11 S; ratio about 1e6 | 11.2 S; 9.0e5 | 5e8 S/m x 22.3 nm; /1.233e-5 | yes (read from Fig. 5a, about 10%) |
| D-01 | Delta sigma/sigma0 about -45% | -0.45 | sigma0 = 1/(8.98e-10 Ohm m) = 1.11e9 S/m; 5e8/1.11e9 | yes |
| D-09, E-05 | measured sheet conductance 32 S | 32.3 S | t/rho0 = 11.4e-7 cm/3.53e-8 Ohm cm | yes |
| E-05 | STA 9e-3 S; 2DEG 1.6e-2 S; STO 8e-2 S; total 0.1 S; ratio about 300 | 9.1e-3; 1.56e-2; 8.0e-2; 0.105; 308 | e n mu t for each channel (STO: 1e16 cm^-3, 1000 cm^2/Vs, 0.05 cm) | yes |
| D-09 | interface about 0.05% of conductance | 0.048% | 1.56e-2/32.3 | yes |
| E-05 | implied mu_STA at 2 K about 9e4 cm^2/Vs | 8.8e4 | 1/(e x 2e21 x 3.53e-8) | yes |
| E-06 | Hall angle 18; mu about 2e4 | 18.6; 2.07e4 cm^2/Vs | Rs = 0.0310 Ohm; Rxx(9 T) = 13 x 0.0310 = 0.403 Ohm; 7.5/0.403; /9 T | yes (inputs read from Figs. 6a, 4a, Table S1) |
| D-11 | 1.2e-12 eV m = 1.2e-3 eV nm | 1.2e-3 | unit conversion | yes |

## 3. Quotations

All 46 claim texts were compared with the extracted text of the paper after normalising spaces and hyphenation: 41 matched exactly. Five (B-04, B-06, B-09, D-08, E-03) did not match by machine because the extracted text breaks across a page or column, drops the "-" in "Room-temperature", or garbles formula symbols (for example "SO" inserted in the D-08 sentence); each was compared by eye with the page image or the extracted passage and is verbatim as printed. Hyphen-split words in the paper ("thickness-dependent", "power-law") are given as printed. Quotations from sources are from the pages opened in this run (preprint text of [28], [59]; abstracts of the others), and each is within the word limits. No quotation was mislocated.

## 4. Consistency

Verdicts, severities and confidences in the scrutiny blocks, in `claims.json` and in the synthesis table (Appendix A) are generated from one table in the same step; a diff after generation found no differences. Headline severity rule applied by the validator is met (headline Unsupported or Contradicted claims Critical, headline Partially Supported claim E-04 Major).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-01, D-02 (WAL not WAL, alpha 1e6) | "HLN is routinely adapted to 3D systems with an enlarged alpha, as the paper states; the Delta sigma units are per unit thickness." | yes: the enlargement needed is the sheet-conductance ratio e^2/(pi h) against 11 S, i.e. a quantity 45% of the conductance, outside any weak-correction regime; checked against C-002 which uses a prefactor of order one | none |
| D-09 (interface not identified) | "l_SO is a property of the Rashba interface; the metallic film shorts but does not carry WAL." | yes: the fitted 2DEG carries 0.05% of the conductance, and a correction 45% of the conductance cannot come from it | none |
| D-11 (not among the highest) | "Fig. 5d compares oxide interfaces ranked by metallic character; 'among the highest' meant among metallic-film oxides, as in [30]." | yes: the text says "oxide heterointerfaces" and "oxide interfaces", and Fig. 5d includes interfaces above STA | none |
| E-05, E-06 (fit unconstrained) | "The three fixed parameters are measured values; this is the method of [28]." | yes: the fixed 300 K STA mobility conflicts with the film's own RRR at 2 K; the parameter set gives 0.1 S against 32 S; [28] itself calls the analysis semi-qualitative | none |
| E-07 (hole-like 2DEG) | "[28] had the same assignment." | yes: [28] states "no physical hole-like pockets" and that the choice is a model choice | none |
| B-03 (RRR as defect metric) | "RRR is conventionally used so." | yes: with parallel conduction RRR is not film-only; the cited prior work shows the high RRR needs the STO substrate | none |
| E-11 (LAO/STO comparison) | "Typical LAO/STO mobilities are lower than the 10,000 of [31], which came from oxygen-vacancy-doped STO." | partly: the review says this is recollection and not used; the verdict rests on the cited source and the confidence is Medium; severity Major, not Critical | none (verdict kept) |
| F-02 | "Even if the Rashba value is lower, the combination is new." | yes: [28] and [30] each report part of it | none |

No finding was lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 basis listed a claim id ("D-02") as a basis entry, which the schema does not accept | The dependence is recorded under blocked-by only; basis lists the paper location | 03_scrutiny/group_D.md, claims.json | D-04 | no |
| 2 | First-draft wording in D-01 stated MR at 5 T "of order 100%"; Fig. 4b shows 180% at 9 T | Reworded to give both | group_D.md | D-01 | no |
| 3 | D-05 first draft said l_phi falls at 2-5 K; Fig. 5e shows flat or slightly lower (29-33 nm) | Reworded | group_D.md | D-05 | no |
| 4 | D-03 first draft called a B_SO anomaly "a feature of the fit rather than of the data", which was a guess | Replaced with the observed coincidence with l_SO and n_2DEG features near 10-12 K | group_D.md | D-03 | no |
| 5 | Phase 1 text said DOIs for [30], [60], [62] came from the paper; they came from a Crossref search | Corrected in the checklist file | 01_checklist_and_references.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. Sources marked unverified (C-009, C-010) are not relied on for any verdict.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (HLN 1980; no content attributed), C-010 (Lee and Ramakrishnan; the exponent statement in D-06 is marked unverified). Sources read at abstract level only (C-003 to C-008) support only the narrow statements quoted from their abstracts; statements about their full contents (for example the 80 nm critical thickness in [30]) are marked unverified in A-02.
