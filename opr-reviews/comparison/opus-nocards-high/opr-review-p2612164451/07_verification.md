# Verification log

Date: 2026-12-15.

Done in a fresh context: no. No sub-agent tool was available in this session, so the whole method, Phase 7 included, ran in a single agent (SKILL.md allows this). The checks below were made against the paper text, the rendered pages and the downloaded sources, not against memory of why the review said what it says, but a checker that wrote the review is not independent.
Web access: yes

**Run interruptions.** (1) The conversation context was compacted once during Phase 3/4; work continued from the saved phase files. (2) During Phase 4 the run stopped at a usage limit; on the coordinator's message that the limit had reset, the brief and the saved files (run.json, prompt.md, 00-03 outputs, the six reference files already written) were re-read before continuing with the remaining reference files, Phases 5-7. The same isolation rules were kept throughout. No phase was redone; nothing written before the interruption was lost.

## 1. Sources

All 15 sources in `citations.json` were looked up again with `scripts/verify_citations.py` (15 matches; title mismatches reported for C-007, C-008, C-009, C-011, C-012 are MathML markup in the Crossref titles, checked by hand and found to agree). Each quotation in `citations.json` was compared with the downloaded text (C-001, C-002, C-003, C-004, C-011: arXiv full texts) or with the abstract fetched in this run (others). The one notice found, the corrigendum to C-005 (doi:10.1038/nature04773), was opened: it corrects the units of Fig. 2a,b and does not affect the mobility statement used.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 | Ali et al., Mater. Chem. Phys. 162, 308 (2015) [33] | metadata | could not open | none | keep as unverified; used only in A-03 (Partially Supported, Minor) for the record's title, alongside paper evidence and C-001 |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014 (14 sources).

C-014 is valid as a record of what its abstract says (no mobility value); its citation verdict on the paper's use is "Could not access" (`04_references/ref_62.md`).

## 2. Numbers

All recomputed with `work/2612.16445v1/scripts/calc.py` (constants: hbar = 1.0546e-34 J s, e = 1.6022e-19 C, m_e = 9.109e-31 kg).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | strain -2.5 % (paper), -3.6 % with a = 4.05 A | -2.55 %, -3.58 % | (3.905 - a)/a | yes |
| A-11, E-03 | n/n(1 e per cell) ~1/8 | 0.129 | 2e21 / (4.007e-8 cm)^-3 = 2e21/1.554e22 | yes |
| E-02 | n ~2e21 cm^-3 | 2.40e21 (300 K), 1.97e21 (100 K) | 1/(e t dR_xy/dB), t = 11.4 nm, slopes read from Fig. S9(a) | yes |
| E-04 | mu(300 K) ~25 cm2/Vs | 24.8 | 1/(e rho n), rho = 1.05e-4 Ohm cm | yes |
| 05 Topic 4, E-04 | mean free path 190-270 nm at 740-1060 cm2/Vs | 190, 272 nm | l = hbar kF mu / e, kF = (3 pi^2 n)^(1/3), n = 2e21 | yes |
| B-05 | implied mu 8.8e4 cm2/Vs, l ~23 µm | 8.84e4; 22.7 µm | 1/(e n rho0), rho0 = 3.53e-8 Ohm cm | yes |
| B-08 | main-text FL parameters give A/B = 100 K and rho(250 K) = 1.3 µOhm cm | 100 K; 1.31 | A/B; rho0 + A T^2 + B T^3 | yes |
| B-08 | Table S1 rho(250 K) vs Fig. S7 (three of six disagree; the synthesis and Topic 3 first said four) | 8.9, 67, 88, 129, 9.2, 15.5 µOhm cm vs plotted ~170, 67, 88, 130, 228, 235 | same formula, Table S1 values | B-08 block yes (8.3, 44.6, 56.8 nm disagree); synthesis and Topic 3 no, corrected (row 8 of section 6) |
| B-09 | A/B = 17-19 K for three films | 17.7, 19.1, 17.0 K | Table S1 | yes |
| C-02 | ratios 3.6-6.9 | 6.85, 6.59, 3.59 | 1220/178, 1220/185, 1220/340 | yes |
| B-02 | ~4.7 orders at 2 K, ~2.4 at 300 K | 4.69, 2.43 | log10 of the ratios read from Fig. 3(a) | yes |
| C-06 | e^2/(pi h) = 1.23e-5 S | 1.233e-5 S | e^2/(2 pi^2 hbar) | yes |
| C-06 | sheet Delta sigma 11 S, 9e5 times e^2/(pi h) | 11.15 S; 9.04e5 | 5e8 S/m x 22.3 nm | yes |
| C-06 | 3D scale ~370 S/m, 1.3e6 below observed | 374 S/m; 1.34e6 | e^2/(2 pi^2 hbar l_phi), l_phi = 33 nm | yes |
| C-06 | Delta sigma/sigma = 45 % | 0.45 | 5e8 x 9e-10 Ohm m | yes |
| C-07 | 55 unit cells | 55.1 | 22.3/0.4046 | yes |
| C-11, 05 Topic 4 | l from B: 33, 6.6, 4.1, 11.7 nm | 33.1, 6.58, 4.06, 11.7 | l = sqrt(hbar/(4 e B)) at 0.15, 3.8, 10, 1.2 T | yes |
| D-01 | alphaR(m_e) 3.3-9.5e-12 eV m; m* 2.7-7.9 m_e | 3.26e-12 (11.7 nm), 9.52e-12 (4 nm); 2.71, 7.94 | hbar^2/(2 m l_so) | yes |
| E-09 | tan theta ~18, mu_min 2.0e4 cm2/Vs | 18.3; 20,388 | R_xy(9 T) = 7.5 Ohm / (0.031 Ohm x 13.2); /9 T | yes |
| E-09 | fitted mu B = 2.7 at 9 T | 2.7 | 0.3 m2/Vs x 9 T | yes |
| E-09 | fitted zero-field G 0.016 + 0.009 + (1.6 or 0.08) S vs 32 S; 20-300 times short | 0.0156, 0.0091, 1.60/0.080; 32.3 S; 19.8-308 | e n mu per channel; 1/R_sheet(0) | yes |
| E-10 | n_2DEG falls 3-5 times | 3.19, 5.18 | ratios read from Fig. 6(d) | yes |
| A-02 | c from RSM 4.04 A | 4.04 | 3/7.42 nm^-1 | yes |

## 3. Quotations

All 53 claim texts in `claims.json` were compared programmatically with `paper.txt` after removing layout (line breaks, hyphenation, symbols): 49 matched directly. The other four (A-03, D-02, E-02, E-04) were checked by hand: each is broken in the text extraction by an inline equation or a page break (Sec. III.A p. 3; Sec. III.B p. 9; p. 8-9) and is verbatim on the rendered page. In C-07 the extraction renders the superscript as "106"; the review writes "10^6". Quotations from sources in `04_references/` and `citations.json` were compared with the downloaded texts; one (C-003) had straight instead of typographic apostrophes and was made exact.

## 4. Consistency

`claims.json` and the synthesis Appendix A were both generated from the verdict, severity and confidence lines of the Phase 3 blocks, so they agree; the headline table in synthesis section 9 was checked by hand against them. No claim differs. Rubric rules checked: severity is null exactly for Supported; every headline claim that is Unsupported or Contradicted is Critical (C-06, D-01, D-03, D-05, E-09, F-03); the headline Partially Supported claim (E-05) is Major; blocked claims (C-09, C-11, D-03, F-03) are not Supported and fail only through the claims they list; every Contradicted or Critical verdict has a paper location in its basis.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-06, C-07 (Critical) | HLN is "routinely adapted to 3D systems, with an enlarged effective alpha" (p. 8); a large alpha only counts parallel channels. | yes, in C-06, C-07 and Topic 4: an enlarged alpha counts independent coherent channels, and a 55-cell film with l_phi above its thickness has about one; the fitted Delta sigma equals the whole classical MR | none |
| D-01 (Critical) | With m* = 2.8 m_e, as used in [30], and the largest l_so (~11.7 nm), alphaR = 1.16e-12 eV m, matching the quoted value. | partly: D-01 shows the value needs an unstated m* of ~2.7-7.9 m_e. The reply recovers the number only by choosing one end of the l_so range (4-12 nm gives 1.2-3.4e-12 with 2.8 m_e), and l_so comes from the fit rejected in C-06 | answered with evidence; verdict stays Unsupported (not Contradicted), consistent with an input that is merely unstated |
| D-02 (Critical) | The relation is the standard one used in [30], [56], [59]. | yes, in D-02: the relation is standard, but those works first establish DP relaxation; this paper does not | none |
| D-03, F-03 (Critical, blocked) | They are summaries of the results. | yes: they fail through C-06, D-01, D-02, E-09 | none |
| D-05 (Critical) | The caption says "one of the largest", a soft ranking in a field spanning four decades. | yes, in D-05: the abstract says "ranking among the highest"; the paper's own Fig. 5(d) puts four of six other oxide interfaces above it, one ten times higher | none |
| E-06 (Critical) | Constraining three of six parameters is needed for a unique fit; [28] did the same. | yes, in E-06: [28] fixed mu_STA from a low-temperature insulating-substrate control (~1 cm2/Vs), not from the 300 K value that the paper's own Fig. S9(b) shows rising 30-40 times | none |
| E-09 (Critical) | The fit reproduces R_xy at every temperature (E-07), and the substrate depth for n_STO is unknown, so the conductance check is uncertain. | yes, in E-09: even the most generous reading of n_STO leaves the conductance 20 times short; the Hall-angle bound uses only measured rho_xx, MR and R_xy of the same film. Confidence is already Medium because the inputs are read from figures | none |
| D-06 (Major) | Fig. 5(d) compares only with metallic films in other materials. | yes, in D-06: the claim says "other metallic oxide thin films"; [30]'s STA films are such films, and reach 1.7e-12 eV m | none |
| E-04 (Major) | Linear Hall with temperature-independent n at 100-300 K means one dominant carrier. | yes, in E-04: holds near 300 K (Partially Supported); at 100 K the extracted mobility already points to the substrate | none |
| E-05 (Major) | Non-linear Hall with a sign change is the textbook signature of electrons and holes. | yes, in E-05: a hole-sign term can come from Fermi-surface curvature, as [28] says of its own data; the narrower statement (two channels, hole-sign term) is accepted | none |
| E-08 (Major) | n_STO ~1e16 matches the literature range. | yes, in E-08: the range spans five decades and the fitted quantity's units and depth are unstated | none |
| E-12 (Major) | Well-oxygenated LAO/STO has low-temperature mobility of order 1000 cm2/Vs, not 10,000. | partly: the cited source [31] reports above 10,000; even a 1000 cm2/Vs benchmark makes ~3000 three times higher, not ten. Confidence already Medium | answered; no change |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-003 quotation had straight apostrophes ("D'Yakonov-Perel") | made verbatim ("D’Yakonov-Perel’") | citations.json, 04_references/ref_59.md | D-02, D-04 | no |
| 2 | Draft of 05_methods gave the optimum growth temperature as 650 C (the value of [28]) | corrected to 750 C (Sec. II, p. 2) | 05_methods.md | none | no |
| 3 | Draft of 05_methods wrote Eq. 1 with a T^5 term | corrected to B T^3 (Eq. 1) | 05_methods.md | B-08, B-09 | no |
| 4 | A-08 strongest reading said the wrong comparison "favours the paper" | reworded: it understates the paper's own result | 03_scrutiny/group_A.md | A-08 | no |
| 5 | Synthesis said rho(2 K) "matches [28]"; [28]'s values are 1e-8 to 1e-9 Ohm cm, the paper's 3e-8 to 1.5e-7 | reworded to "of the kind [28] reports" | 06_synthesis.md, claims.json summary | B-05 | no |
| 6 | Synthesis gave an article number for C-013 that was not checked | removed | 06_synthesis.md | E-11 | no |
| 7 | ref_56 described the source's field ranges without having read them | Fig. 2 of the source viewed on the rendered page; values added | 04_references/ref_56.md | none | no |
| 8 | Synthesis, Topic 3 and the B-08 summary said Table S1 disagrees with the plotted rho(250 K) for "four of six" films (synthesis: "Fig. 3(c)") | corrected to three of six, against Fig. S7, as in the B-08 block | 06_synthesis.md, 05_methods.md, claims.json | B-08 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error). C-015 appears only in A-03, 01_checklist_and_references.md and the synthesis appendix, marked unverified.

No verdict, tier or severity was changed in Phase 5 or 7, and none was changed to satisfy the validator.

Validator note: `validate_review.py` reports one warning by design whenever `method.modified` is true ("prompt.md must contain the full modified instructions"). prompt.md quotes in full the two files that differ from v0.1.0 (checklists/INDEX.md and phases/01-checklist-and-references.md) and states that the technique and claim cards were removed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015 (Ali et al. 2015, paper ref. [33]): reached only as a bibliographic record. A-03 cites it for the bulk lattice parameter being a calculated value (from the record's title, "Theoretical studies ..."); A-03's verdict (Partially Supported, Minor) also rests on the paper and on C-001, and would stand without it.
