# Verification log

Done in a fresh context: no (the tool offered no sub-agent, so one agent ran all phases, and the checks below were made by re-reading the files and by scripts; a separate checker that has not seen the reasoning was not available)
Web access: yes

## 1. Sources

Sources with a result other than "valid" (sources not opened beyond a record, or opened at abstract level and used only for what the abstract says):

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Zhang et al., SrTaO3/KTaO3, PRB 108, 235114 | abstract | valid for the mobility figure; the oxygen-dependence statement in B-02 could not be checked | none | B-02 keeps the note "unverified" for that part |
| C-008 | Erratum for [61] (Dill et al.) | metadata | could not open beyond the Crossref record | none | no claim leans on it; listed as unverified |
| C-009 | Hurand et al. [55] | metadata | could not open | none | D-03 comparison with the benchmark range is marked as unchecked; verdict Supported with Medium confidence |
| C-010 | Lin et al. [57] | metadata | could not open | none | same as C-009 |

Valid: C-001, C-002, C-003 (full text); C-004, C-005, C-007 (abstract; supporting quotation recorded) (6 sources). No misattributed, unsupported or non-existent source was found. All 44 DOI-bearing references of the paper that were checked with `verify_citations.py` matched their records; [61] carries an erratum.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 | strain about -2.5% | -2.55% | (3.905 - 4.007)/4.007 | yes |
| E-02 | 5d1 limit 1.55e22 cm-3 | 1.554e22 | 1/(4.007e-8 cm)^3 | yes |
| A-04 | Ta4+ 10.7% gives 1.7e21 cm-3 | 1.66e21 | 0.107 x 1.554e22 | yes |
| E-02 | n of about 2.4e21 at 300 K (Fig. S9c) | 2.46e21 | Rxy = 2.0 ohm at 9 T: n_s = B/(e Rxy) = 2.8e15 cm-2; divide by 11.4 nm | yes |
| C-05, D-01 | e2/(pi h) | 1.233e-5 S | (1.602e-19)^2 / (pi x 6.626e-34) | yes |
| D-01 | 5.5e-4 S/um per unit alpha for 22.3 nm | 5.53e-4 | 1.233e-5 S / 0.0223 um | yes |
| D-01 | alpha of 1e6 gives about 5.5e2 S/um | 5.5e2 | 1e6 x 5.53e-4 | yes (Fig. 5a shows about -5e2) |
| C-05 | quantum correction about 5e-7 of sheet conductance | 5.5e-7 | 1.233e-5 S / 22 S, where 22 S = 22.3e-7 cm / 1e-7 ohm cm | yes |
| C-05 | conductivity change 40-50% for MR of 60-100% | 37.5-50% | 1 - 1/(1+MR) | yes |
| Fig. 5b,c vs l | B 1 T gives 12.8 nm, 10 T gives 4.1 nm, 0.135 T gives 35 nm | same | l = sqrt(hbar/(4 e B)) | yes (Fig. 5e, f: 4-12 nm; 35 nm at 10 K) |
| D-07 | alpha_R = 1.1-1.4e-12 for m = 2.8 m0, l_so 10-12 nm | 1.13e-12 (12 nm), 1.36e-12 (10 nm) | hbar^2/(2 m l) | yes |
| D-07 | 3.2-3.8e-12 for m = m0; 6-8e-12 for m = 0.5 m0 | 3.17-3.81e-12; 6.3-7.6e-12 | same formula | yes |
| D-01 | mean free path about 200 nm at 100 K | 199 nm | hbar k_F mu / e, n = 2.4e21 cm-3 (k_F = 4.14e9 m-1), mu = 730 cm2/Vs | yes |
| E-05 | STA channel 9.2e-3 S | 9.2e-3 | 1.602e-19 x 2.3e15 x 25 | yes |
| E-05 | 2DEG 1.4e-2 S | 1.44e-2 | 1.602e-19 x 3e13 x 3000 | yes |
| E-05 | STO about 0.08 S | 0.08 | 1.602e-19 x (1e16 x 0.05 cm) x 1000 | yes (assumes a 0.5 mm substrate) |
| E-05 | measured sheet conductance 38 S | 38 S | 11.4e-7 cm / 3e-8 ohm cm (Fig. 3c, read) | yes; model about 370-400 times too low |
| E-05, E-06 | 2DEG carries about 4e-4 of measured conductance | 3.8e-4 | 1.44e-2 / 38 | yes |
| B-07 | mean A in Table S1 is 1.2e-4 | 1.23e-4 | (1.14 + 0.71 + 1.0 + 1.31 + 1.10 + 2.11)/6 x 1e-4 | yes; 22 times the text's 5.54e-6 |
| B-07 | text rho0 0.102 is about the mean of Table S1 | 0.101 | mean of 0.068, 0.035, 0.0898, 0.0898, 0.185, 0.138 | yes |
| B-07 | A T^2 and B T^3 at 20 K: 0.052/0.062 (32.5 nm), 0.028/0.032 (11.4 nm), 0.040/0.042 (22.3 nm) | 0.0524/0.0616; 0.0284/0.0321; 0.040/0.0418 | A x 400, B x 8000 | yes |
| B-04 | RRR increase 126 times | 125.7 | 3897/31 | yes |
| C-02 | 3.5-6.7 times | 3.5, 6.3, 6.7 | 1200/340, 1200/190, 1200/180 | yes (values read from Fig. 4) |
| D-11 | 1.2 times SNO | 1.2 | 1.2e-12 / 1.0e-12 | yes |
| B-06 | rho300K ratio 56.8/11.4 nm | 3.5 | 3.7e-4 / 1.05e-4 | yes (read from Fig. 3d) |
| B-02 | 2.4 orders at 300 K; 4.6 at 2 K | 2.4; 4.6 | log10(7e-2/3e-4); log10(3e-3/7e-8) | yes (values read from Fig. 3a) |

## 3. Quotations

Every claim text was compared with the paper's text by script (normalized for spaces, hyphens and exponent carets). 39 of 41 matched in a contiguous passage. D-07 (equation fragments interleave the sentence in the PDF text) and E-03 (the sentence is split by a figure and a page break) were compared by hand and are verbatim. Quotations from outside sources in `citations.json` and the reference files were taken from the pages read; the quotation attributed to [59] was a paraphrase in an early draft and was replaced by the abstract wording.

## 4. Consistency

A script compared verdict, severity and confidence for all 41 claims across the scrutiny blocks, the synthesis Appendix A and `claims.json`: no differences. Claims.json and the scrutiny blocks were generated from one source file.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-05, D-01 | HLN has been adapted to 3D conductors, where a large alpha counts parallel channels, and the fit is good | yes: in 3D the correction scales as e2/(pi h)/l_phi, giving about 4e-4 S/um, not 5e2 S/um; no mechanism gives 1e6 channels; the plotted change is a 40-50% change in conductivity | none |
| D-07 | The value is in line with [30] and [59] | yes: the value is plausible but needs m, a DP test and a valid fit; the review says so | none |
| D-08 | STA/STO is an ohmic interface with a 2DEG, and inversion symmetry is broken there, so "interfacial" is natural | yes: l_so is thickness independent (Fig. 5f) and [30] gets the same alpha_R on LSAT; no control separates the contributions | none |
| D-09 | The ranking refers to oxide films or to the metallic-oxide set; Fig. 5d includes semiconductors | yes: the abstract says "oxide heterointerfaces" and four oxide interfaces in Fig. 5d are above STA; the reading for metallic films is D-11 | severity set Critical (headline, does not stand as written) |
| E-04 | The sign choice follows [28] and the shape of Rxy | yes: C-001 itself says the sign was chosen; no alternative fit is shown | none |
| E-05 | The STA parameters at low temperature need fixing for a unique solution, and Rxy alone is fitted | yes: fixed values contradict Fig. S9b and the conductance; the review asks for a joint fit | none |
| E-06, F-01 | The 2DEG mobility is consistent with [28] and with prior STA/STO work | yes: that agreement is inheritance of the same model and assumptions, not independent confirmation | none |
| E-08 | Fit uncertainties could cover the changes | partly: no uncertainties are shown; the text says "nearly temperature-independent" against a factor 3-5 | none |
| E-09 | Typical LAO/STO mobilities are 1e3 cm2/Vs | partly: the cited source reports above 1e4; confidence is Medium for this reason | none |
| F-03 | The "spin splitting" is implied by alpha_R | yes: no splitting energy is computed in the paper; [30] does compute one | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-09 was first given severity Major | set to Critical: a headline claim contradicted by the paper's own figure does not stand; the narrower comparison is a different statement (D-11) | claims data, 03_scrutiny/group_D.md, 06_synthesis.md, claims.json | D-09 | severity changed on the merits, not to satisfy the validator |
| 2 | E-01 stated mu B of 0.003 at 300 K | recomputed: 0.027 (30 cm2/Vs x 9 T) | group_E.md | E-01 | no |
| 3 | E-05 said the model was 300 times short of the measured conductance | recomputed as 370-400 times | group_E.md, claims.json, 06_synthesis.md | E-05 | no |
| 4 | D-07 said m = 0.5 m0 gives about 6e-12 | 6-8e-12 | group_D.md | D-07 | no |
| 5 | D-01 said the mean free path is about 190 nm | 199 nm, written as about 200 nm | group_D.md, 06_synthesis.md | D-01 | no |
| 6 | The [59] deep-dive had a paraphrase as its supporting quotation | replaced by the abstract wording | 04_references/ref_59.md | none | no |

Final sweep: after corrections, a search of every phase file found no source marked as an error still in use (no source was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (erratum for [61], no statement rests on it); C-009 and C-010 (the LAO/STO B_so and B_phi benchmark ranges behind D-03, which is Supported at Medium confidence on the paper's own figure values only); the oxygen-pressure statement attributed to [29] in B-02 (C-006 abstract does not address it).
