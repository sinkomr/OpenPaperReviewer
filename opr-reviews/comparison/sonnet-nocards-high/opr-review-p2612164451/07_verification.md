# Verification log

Done in a fresh context: no. No sub-agents were available in this run, so one agent ran all phases, and Phase 7 was done by the same agent that wrote Phases 0 to 6, with the reasoning still in context. The checks below were therefore made against the files and the sources again, with scripts where possible, rather than by a separate reader. Treat it as a weaker check than a fresh-context pass.
Web access: yes

## 1. Sources

All ten sources in `citations.json` were opened in this run, and each was checked for its record (authors, title, venue, year, identifier) and for the statement the review attaches to it. None was found to be in error. The table lists only the sources that could not be opened (none of them has a citation id because no statement in the review rests on them) and the access limits on valid ones.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | [45] Hikami, Larkin, Nagaoka 1980 (publisher page) | none (403) | could not open | not applicable | no verdict rests on it; the 2D HLN scale was taken from [30] and [56], and the amplitude check is the paper's own alpha of about 1e6 |
| none | [33] Ali et al. 2015 (publisher page) | none (403) | could not open | not applicable | A-02 is judged on arithmetic and on the quotation of the same value in [30] |
| none | [58] Lee and Ramakrishnan 1985 | none (not opened) | could not open | not applicable | not used in any verdict |
| none | [55], [57] (field-scale ranges for LAO/STO) | record check only | not opened | not applicable | D-04 set to Cannot Evaluate, Low confidence |
| C-004, C-006, C-009 | [43], [29], [65] | abstract (OpenAlex) | valid | none | statements limited to what the abstracts say; no Contradicted or Critical verdict uses them as its only basis |
| C-005 | [31] Ohtomo and Hwang | abstract (publisher page) | valid | none | E-10 (Contradicted, Major) rests on this abstract and on [28] (C-002, full text), whose statement that STO 2DEGs exceed 100,000 cm2/Vs is by itself enough |
| none | NCBI eutils page for [31] | none (403) | could not open | not applicable | replaced by the publisher landing page |

Valid: C-001 to C-010 (10 sources). No source is marked as an error, so no statement was patched or dropped for that reason.

## 2. Numbers

Every figure derived by the review was recomputed with `calc.py` and `hallsim.py` in the work folder (run again in this phase).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02, synthesis section 2 | strain about -2.55 percent | -2.546 percent | (3.905 - 4.007)/4.007 | yes |
| D-01, 3.1.1 | zero-field conductivity about 1.1e3 S/um | 1.11e3 S/um | 1/(8.98e-8 ohm cm) = 1.11e9 S/m = 1.11e3 S/um (Table S1, 22.3 nm) | yes |
| D-01 | field change is about 45 percent of sigma0 | 0.449 | 5e2/1.11e3 | yes |
| D-01, D-02 | sheet change about 11 S | 11.15 S | 5e8 S/m x 22.3e-9 m | yes |
| D-01, D-02 | about 9e5 times e^2/(pi h) | 9.04e5 | 11.15 S / 1.233e-5 S | yes |
| D-02 | about 56 unit cells | 55.8 | 22.3 nm / 0.4 nm | yes |
| E-07, 3.1.3 | measured sheet conductance 32 S | 32.3 S | t/rho0 = 11.4e-7 cm / 3.5e-8 ohm cm | yes |
| E-07 | STA channel at 300 K mobility about 9e-3 S | 9.1e-3 S | e n t mu with n = 2e21 cm^-3, t = 11.4 nm, mu = 25 | yes |
| E-07 | implied STA mobility at 2 K about 9e4 cm2/Vs | 8.8e4 | 1/(e n rho0), n = 2e21, rho0 = 3.5e-8 ohm cm | yes |
| E-07, 3.1.3 | model sigma_xx(0) 0.01 to 0.02 S | 0.0110 to 0.0198 S | `hallsim.py` evaluation of Eqs. (3, 4), STO thickness 0.1 to 100 um | yes |
| E-07, 3.1.3 | model 1600 to 3000 times too resistive | 1630 to 2940 | 32.3 / 0.0198 and 32.3 / 0.0110 | yes |
| D-11, 3.1.3 | 2DEG carries about 0.04 to 0.15 percent | 0.045 to 0.149 percent | (0.0144 to 0.0481 S)/32.3 S, from Fig. 6(c,d) values n = 3e13 to 1e14 cm^-2, mu = 3000 | yes |
| E-03 | n x t about 2.3e15 cm^-2 for both films | 2.28e15 and 2.275e15 | 2e21 x 11.4e-7; 0.7e21 x 32.5e-7 | yes |
| E-04 | 13 percent of 1.55e22 | 12.9 percent | 2e21/1.55e22 | yes |
| C-02 | ratios 6.7, 6.3, 3.5 | 6.67, 6.32, 3.48 | 1220/180; 1220/190; 1220/345 | yes |
| B-02 | about 4.6 and 2.4 orders | 4.63 and 2.38 | log10(3e-3/7e-8); log10(6e-2/2.5e-4) | yes |
| B-08, B-09 | table means A about 1.2e-4, B about 2.9e-6 uohm cm; B T^3 above A T^2 beyond about 17 to 19 K for three films | 1.23e-4; 2.89e-6; crossovers 17.7, 19.1, 17.0 K | A/B from Table S1 rows (11.4, 22.3, 32.5 nm); the other three films give crossovers above 780 K | yes |
| D-08 | 1.2e-12 eV m needs m = 2.8 m_e and l_so about 11.3 nm | 11.34 nm | l = hbar^2/(2 m alpha); hbar^2/2m_e = 3.81e-20 eV m^2 | yes |
| D-08 | free-electron mass gives 3.4e-12 | 3.37e-12 | 3.81e-20/11.3e-9 | yes |
| D-08 | free-electron mass with l_so = 4 nm gives 9.5e-12 | 9.52e-12 | 3.81e-20/4e-9 | yes (after clarifying that the free-electron mass is meant; see section 6) |
| D-08 | spread about a factor of 8 | 7.9 | 9.52e-12 / 1.2e-12 | yes |
| D-08 | the paper's relation gives alpha larger by sqrt(2) than the DP relation of [56] | 1.414 | from tau_so = hbar^4/(4 alpha^2 m^2 2D), l_so = sqrt(D tau_so) | yes |
| D-05 | B_so over B_phi 2 to 70 at 2 to 30 K | 1.1/0.13 to 10/0.15 | values read from Fig. 5(b,c) | yes, as readings from the figure, approximate |

## 3. Quotations

All 49 claim texts were compared with the text of the paper by script (`checkq.py`): each segment (split at an ellipsis) is a substring of the extracted PDF text after whitespace and hyphen normalisation, and no claim text exceeds 60 words. The result is 0 failures. Seven texts that first failed (A-02, B-07, D-06, D-08, E-02, E-03, E-05) were fixed during Phase 2 by adding ellipses or trimming at a column break; none was a mislocated or altered quotation. The ten source quotations in `citations.json` were compared with the source texts by script: seven are found in the saved full text or landing page of the source; three (C-004, C-006, C-009) come from the OpenAlex abstract record and were compared by eye with that record. Each is 40 words or fewer (longest 29).

## 4. Consistency

A script (`consist.py`) compared verdict, severity, confidence and tier for all 49 claims between the Phase 3 files, the synthesis Appendix A and `claims.json`. Result: 0 mismatches. The headline assessment table in the synthesis uses the same verdicts. The claim counts in the synthesis summary (11 Supported, 17 Partially Supported, 10 Unsupported, 9 Contradicted, 2 Cannot Evaluate) equal the `claims.json` counts. The claim ids in each citation's `used_for` were generated from the citation ids that appear in each claim's Phase 3 block, so they match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-01 | The HLN form fits the curves to 5 T and the low-field cusp is visible in Fig. 4; alpha in a 3D conductivity (S/um) need not equal its 2D value. | yes. The review converts to sheet conductance (about 11 S, 9e5 times e^2/(pi h)), so the unit choice does not matter; the verdict is Unsupported, not Contradicted, so a small WAL term is left open. | none |
| D-02 | In a multi-layer or 3D conductor alpha counts coherent layers, so a large alpha is allowed. | yes: 1e6 layers cannot fit in about 56 unit cells, and the paper says l_phi exceeds the thickness. | none |
| D-08 | The relation and the mass are those of [30] and [59], published; the result agrees in size with them. | yes: it agrees only because it uses the same assumed mass and relation; [56] gives a relation sqrt(2) smaller; the film, temperature and l_so are unstated, so the value spans a factor of 8; and the l_so comes from the fit in D-01. | none |
| D-10 | "Among the highest" is a general statement, and the paper's value is comparable to LAO/STO. | yes. In Fig. 5(d) the oxide interfaces AlOx/KTO, EuO/KTO and CaZrO3/STO lie about 6 to 10 times above this work and LAO/STO about 1.7 times above; only SrNbO3/STO and SrIrO3/STO lie below, so it is fifth of seven oxide points. The verdict rests on the paper's own figure. | none |
| D-11 | The 2DEG exists in [28], and the interface is the only place spin-orbit coupling can be of Rashba type. | yes: [28] does not isolate a Rashba splitting; [30] gives the same size on insulating LSAT; the 2DEG carries about 0.1 percent of the conductance. | none |
| D-12 | alpha_R and k_F give the splitting, as in [30], and "observation" is loose wording. | yes: even so, nothing in the paper measures a splitting, and the inference rests on D-08. | none |
| E-07 | The fixed values are a standard way to reduce free parameters, and Rxy(9 T) is fitted well. | yes: the fixed mu_STA is 30 times below the paper's own 100 K value, the conductance sum is 1600 to 3000 times too small, and a good Rxy fit with free n_2DEG, mu_2DEG and n_STO does not test that. | none |
| E-08, E-09 | [28] reached the same several-thousand mobility, so the value is not unusual. | yes, in E-08 and E-09: a second fit of the same kind is not independent evidence, and the hole sign is described in [28] as a choice. | none |
| F-01 | The paper claims platform potential, not a finished device. | yes: it states "establish", and the two premises fail; the verdict is Unsupported rather than Contradicted. | none |
| B-05 | The paper only says channels beyond the film are present, which [28] also says. | yes: Partially Supported; the extra channel is accepted, the 2DEG/substrate split is not shown. | none |
| E-03 | Equal n x t may reflect a surface or interface sheet of fixed density, not an inconsistency. | yes: that is also a non-bulk picture, which is the review's point; confidence is Low because two films and a plot reading. | none |
| E-06 | A nonlinear Rxy needs at least two carriers; the sign follows from the slope pattern. | yes: the review accepts multi-channel conduction; the sign is a model choice in [28], with an alternative reading (negative curvature). | none |
| E-10 | The paper compares interface-specific mobility at 2 K with typical LAO/STO values. | yes: [31] (abstract) gives above 10,000 cm2/Vs, and [28] gives above 100,000 cm2/Vs for STO 2DEGs. | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Seven claim texts did not match the PDF text verbatim (column interleaving, hyphenation, epsilon glyph) | Added ellipses or trimmed the segments, then re-ran the check | `02_claims_registry.md`, `claims.json` | A-02, B-07, D-06, D-08, E-02, E-03, E-05 | no |
| 2 | `00_extraction.md` first said the arXiv abstract page had not been opened | Page opened; the line was replaced with the result (v1 only, no notices) | `00_extraction.md` | none | no |
| 3 | First reading of Fig. 6(a) took the 2 K Hall curve as sublinear; zoomed, it steepens with field | E-06 and E-09 rewritten (multi-channel shown, hole sign a model choice) | `03_scrutiny/group_E.md`, `claims.json` | E-06, E-09 | no (both were set after the zoom) |
| 4 | D-08 and Topic 6 gave 9.5e-12 eV m for "4 nm" without naming the mass, and Topic 6 attached it to m = 2.8 m_e (which gives 3.4e-12) | Stated that 9.5e-12 is for the free-electron mass and l_so = 4 nm; the factor of 8 spread is unchanged | `03_scrutiny/group_D.md`, `05_methods.md`, `06_synthesis.md` | D-08 | no |
| 5 | Synthesis section 6 first described the E-10 contradiction as the paper's mobility being "an order of magnitude below" LAO/STO | Reworded: the paper's mobility is not an order of magnitude above LAO/STO | `06_synthesis.md` | E-10 | no |
| 6 | B-09 location typo ("pp.6") | Corrected to "p.6" | `02_claims_registry.md`, `claims.json` | B-09 | no |

No correction changed a tier, verdict or severity. The validator was run after writing; see the final report for its result and for any edit it prompted.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error, because none was marked as one; sources that could not be opened ([45], [33], [58], [55], [57]) appear only as unopened, in `01_checklist_and_references.md`, `04_references/ref_45.md`, `04_references/ref_33.md`, `03_scrutiny/group_D.md` (D-04), `06_synthesis.md` Appendix C and above.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none that the review relies on. The unopened sources ([45], [33], [58], and the ranges in [55] and [57]) support no verdict; D-04 is marked Cannot Evaluate because of them. The erratum to [61] was noticed in the record check and not read; no statement rests on it.
