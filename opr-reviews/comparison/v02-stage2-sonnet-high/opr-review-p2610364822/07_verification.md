# Verification log

Done in a fresh context: yes (a separate agent that had the skill files, the paper and the review files, and no part of the reasoning that produced them; same model and effort as Phases 0 to 6)
Web access: yes

## 1. Sources

Fourteen entries in `citations.json`. Only sources whose result is error or could not open are listed here.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Kulkarni et al., Int. J. Hydrogen Energy 37, 19092 (2012) (paper's Ref. [18]) | metadata (Crossref, OpenAlex, Semantic Scholar; abstract withheld) | could not open beyond the record | none found | G-01 stays Unsupported on the title alone, marked unverified in the synthesis |
| C-009 | Blatter et al., Rev. Mod. Phys. 66, 1125 (1994) (paper's Ref. [39]) | abstract | the abstract does not mention Nb or its penetration depth; the 470 A of Table 2 is the paper's own table | other (statement attached to the source was not supported by what was opened) | C-05 and C-06 now say the value is the paper's Table 2, not checked against [38] or [39]; status unverified |
| C-010 | Bean, Phys. Rev. Lett. 8, 250 (1962) | metadata | could not open beyond the record | none found | recall, marked unverified (G-02) |
| C-011 | Chen and Goldfarb, J. Appl. Phys. 66, 2489 (1989) | abstract | opened; no statement of the review depends on it | none found | checklist benchmark only; unverified |
| C-012 | Ambegaokar and Baratoff, Phys. Rev. Lett. 10, 486 (1963) | metadata | could not open beyond the record | none found | recall behind F-02, marked unverified |
| C-013 | IEC 61788-3 | none | could not open | none found | checklist P-25; unverified |
| C-014 | Quantum Design PPMS low-field application notes | none | could not open | none found | checklist P-28; unverified |

C-010 to C-014 were named in the review but had no entry; they were added in this phase. Statements that rest only on recall and name no source (Anderson's theorem in A-06, the T^5 phonon term of Cu in D-03, the Fermi velocity of Nb in C-01, typical PPMS residual fields in D-05) are not entries and stay marked as recall in the blocks.

Valid: C-001 (arXiv full text re-opened, the D_m < 2.2 um, 1.0475 um, 48 h, 0.03 to 0.05 s drop time and the 85-grain histogram all re-read; histogram bins 15, 27, 30, 9, 3, 1 give 85 grains and a mean of 2.02 um), C-002, C-003, C-004, C-005, C-007, C-008 (abstracts re-read; each supports what the review attaches to it) (7 sources). Record lookups with `scripts/verify_citations.py`: all 11 DOI records and the arXiv record match author, year and title.

## 2. Numbers

All recomputed in Phase 7 (Phi0 = 2.0678e-7 G cm^2, CGS).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, E-09 | 8.6e-9 cm^2 = 0.86 um^2 | 8.616e-9 cm^2 | 2.0678e-7 / 24 | yes |
| E-09 | R = 0.524 um, d = 1.047 um; 13 % from 1.20 um | 0.5237 um, 1.0474 um, 12.7 % | sqrt(a/pi); (1.20 - 1.0475) / 1.20 | yes |
| E-02 | 3.8 um^2 and 5.4 Oe for D = 2.2 um | 3.80 um^2, 5.44 Oe | pi (1.1)^2; Phi0 / area | yes |
| E-02 | 1.8 to 2.1 Oe for a 3.4 um cell | 1.79 (square), 2.07 (hex) | Phi0 / (3.4^2) and / (0.866 x 3.4^2) | yes |
| E-02 | period 23 Oe from zeta = 0.27; 97 Oe from 0.065 | 23.3 Oe; 96.7 Oe | zeta = 2.7 x 1.5 / 15; 2 pi / zeta | yes |
| A-03 | max density 0.24 and 0.10 grain/um^2; 0.56 um^2 per grain, 0.84 um disk | 0.239, 0.0999; 0.560; 0.844 | 1 / (0.866 D^2); 1 / 1.785 | yes |
| A-02 | about 2700 K/s | 2667 K/s | 800 K / 0.3 s | yes |
| A-06 | about 2 eV against the paper's 1.0 eV | 2.0 eV | 1e22 x (1 meV / 5 eV) x 1e-15 cm^3 x 1 meV | yes |
| B-06 | 0.90e-22 to 0.97e-22 J for 6.5 to 7.01 K; Eqs. 32 to 35 right | 0.897e-22 to 0.968e-22 J; 1.0093e-22, 1.0549e-22, 0.8781e-22, 0.9485e-22 J | kB x T | yes |
| C-01 | xi0 x Tc = 1.38 um K; 168 nm; 27 % below 1 | 1.381 um K; 168.5 nm; 1 / 1.381 = 0.72 | hbar vF / (pi x 1.76 kB Tc) | yes |
| C-02 | 210 A; xi(TcJ) 143 nm | 1430 - 1220 = 210 A; 142.7 nm | | yes |
| C-03 | 129 to 148 A | 128.8 and 148.1 A | sqrt(Phi0 / (2 pi 15000)) with and without (1 - 2/8.2) | yes |
| C-04 | 1285 and 1118 A; 1248 within 3 % | 1285.2, 1117.5; 2.9 % | same relation at 199.25 Oe | yes |
| C-05 | 532 A; 536 A; kappa 3.6 to 4.2 | 531.8 A; 535.95 A; 3.62 to 4.16 | free-electron lambda; lambda0 / sqrt(1 - (2/8.2)^4) | yes |
| C-06 | 470 A "14 % below" 535.94 A | 470 is 12.3 % below; 535.94 is 14.0 % above 470 | 470 / 535.94 | no, corrected (see 6) |
| D-02 | 5e-23 ohm; 2e-22 ohm for the other geometry | 5.0e-23; 2.0e-22 | 1e-24 x 0.20 / (0.01 x 0.40); x 0.40 / 0.002 | yes |
| D-03 | 0.57 rho_Cu = 1.2e-9; 7.8e-7 ohm cm; about 900 times | 1.21e-9; 7.8e-7; 920 | (1 - f) / (1 + 2f); R A / L | yes |
| D-04 | 0.81 A; 80 to 95 A/cm^2; 20 A/cm^2 | 0.812 A; 80, 95; 17.5 to 20 | 406 x 0.002; Ic / 0.002 | yes |

Figure readings checked on my own renders: Fig. 18 right panel (Ic about 0.16 A at 0 Oe falling to about 0.095 A at 16 Oe, monotonic), Fig. 17 (onsets near 35 to 40 mA with no visible field dependence, 1.9 to 20 Oe), Fig. 16 (lowest-field onsets near 0.17 to 0.19 A), Figs 1-2 (TcJ labels 7.01 and 6.8 K, sample Cu10wt%Nb), Table 2 (Nb 470 A), pages 25 to 36 (no image after Fig. 18; the Ic(H) figure and "Ref. [XX]" captions have no image).

## 3. Quotations

The 45 claim texts all match the paper text exactly (`build_claims.py --paper`). Every other double-quoted passage in files 00 to 06 (329) was matched by machine against the paper and Ref. [16]; the misses were hand-checked. Fragments of the matcher, symbol-only differences and figure labels were fine; the ones that were not verbatim are corrected (see 6): "in excellent agreement" (paper: "at excellent agreement"), "EDS and EDX" (paper: "EDX and EDS"), "normalised" (paper: "normalized"), "to see the oscillations" (paper: "we can see the oscillations of current with the magnetic field in greater amplitude"), "result shows an evolution of the response with field" (paper: "show an evolution of the response with the applied magnetic field"), "measured at 4 K" (paper: "measured in the curve M x H (T=4 K)"), "Nao muda" (figure label: "Não muda"), "more than 50" (paper: "exceeded 50"), two descriptive phrases in quotation marks that are not in the paper, a paraphrase of a caption and a translated note in Portuguese presented as a quotation. Page locations of 25 spot-checked passages were confirmed by page-by-page text search.

## 4. Consistency

Verdict, severity and confidence agree between the scrutiny blocks, the Appendix A table of the synthesis and `claims.json` (built from the registry and the blocks by `build_claims.py --write`; 0 problems). Differences found and repaired: none before this phase's own changes; after them the table was updated for B-05, D-03 and E-09. One basis entry of E-09 was split by a semicolon inside parentheses and was reformatted.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-02 (Critical) | The Conclusion (p. 33) gives <D_m> = 1.0475 um, a cross-section of 0.86 um^2, which is the loop area; the ">" on p. 6 is a typo; the interference reading is then consistent | partly: E-09 and A-08 say 1.0475 um is the number derived from the 24 Oe period and is not in the SEM histogram (about 2 um, C-001), but E-02 did not say it | answered with evidence: clause added to E-02 and to the synthesis. The second argument (zeta from R/lambda = 1.5 and H1 = 15 Oe gives 23 Oe, a sample-scale parameter) and the absence of any test remain; Critical kept |
| E-03 (Critical) | Hc2J = 199.25 Oe is an independent magnetization measurement of where intergranular coupling ends, and the oscillations vanish there | yes: Hc2J is from 2 K and Ic from 4 K, Eq. 45 is stated valid only for H < H1 = 15 Oe, and a spread of loop areas gives the same loss | none; Critical kept (the validator's headline rule, and no narrower form of the oscillation statement stands because its figure is missing) |
| A-03 (Major) | The numbers are copied from Ref. [16] and ">" is a typo; the density may be in other units | yes: with D = 2.2 um density cannot exceed 0.24 grain/um^2 in any units that give 1.785 per um^2; Ref. [16] has the same inconsistency | none; Major kept |
| A-04 (Major) | The image captions say grains are "smaller than 1 um", so "nanometric" is loose usage for sub-micron | yes: the captions are cited as a third value; none of the three values is below 100 nm | none |
| A-08 (Major) | The Conclusion value is the authors' corrected statistic | yes: it is unsupported by the histogram in C-001 and equals the value derived from the 24 Oe period | none |
| B-01 (Major) | Page 20 says the transport curves were not taken to show the double transition; the abstract's "and transport" refers to the current dependence of Ic | yes (B-01 block) | none |
| B-04 (Major) | The labels are measured features of the loops | yes: criteria, uncertainties and demagnetisation are absent, and the labelled values are read by eye at +/-50 Oe | observation added: the caption of Fig. 12 names Cu10wt%Nb while its image label and the text name Cu20wt%Nb; severity kept |
| B-05 (Major) | The loops show no flux entry below Hc1J, so "completely Meissner" is a fair reading | partly: a linear shielding slope is not shown | severity lowered to Minor: replacing "completely Meissner" by "strongly shielding" leaves every conclusion, including the headline B-04, as written; the Hc1J inconsistency is already carried by B-04 |
| D-03 (Major) | The 900-fold gap depends on a contact scheme the review itself says is unknown, R is "normalized", and no conclusion uses the resistivity | partly (the review notes the contact caveat) | severity lowered to Minor: a clarification (contact scheme, tap spacing) after which every conclusion stands |
| D-05 (Major) | Calibration data are in the supplementary material | yes: not supplied, hence Cannot Evaluate | none; Major kept because every claim below 20 Oe depends on it |
| E-01 (Major) | The figure exists in the authors' full manuscript | yes: not in the PDF supplied | none |
| E-05 (Major) | The magnetization and Ic(H) data are qualitatively described by the model | yes (Partially Supported) | none |
| E-07 (Major) | The fit is in the missing figure | yes | none |
| E-09 (Major) | The two numbers differ by 13 %, which the authors call excellent agreement; they are not required to be independent | partly: the 13 % is stated, but "Contradicted" claimed more than the paper's numbers show | verdict changed from Contradicted to Unsupported (the numbers are close; the step that treats them as a confirmation compares unlike quantities); severity Major kept |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-09 judged Contradicted though the paper's two numbers (1.0475 and 1.20 um) are 13 % apart; what fails is the inference | verdict Unsupported, verdict note added, group E counts updated | 03_scrutiny/group_E.md, 06_synthesis.md (Appendix A) | E-09 | yes: Contradicted to Unsupported (severity Major, confidence Medium unchanged) |
| 2 | B-05 rated Major; no conclusion changes if the wording is softened | severity Minor; moved from the Major paragraph to the Minor list | group_B.md, 06_synthesis.md | B-05 | severity Major to Minor |
| 3 | D-03 rated Major; a caveat on contacts and an aside explanation | severity Minor; moved to the Minor list | group_D.md, 06_synthesis.md | D-03 | severity Major to Minor |
| 4 | E-02 used the p. 6 grain statistic without saying why not the Conclusion's 1.0475 um | clause added to E-02 and to synthesis 3.1; support from the paper's own p. 25 statement of the model (single peak at zero field) added | group_E.md, 06_synthesis.md | E-02 | no |
| 5 | Review missed that Fig. 12's caption names Cu10wt%Nb while its image and the text name Cu20wt%Nb; Q-13 in 00_extraction had the labels reversed | B-04 evidence and Q-13 corrected | group_B.md, 00_extraction.md | B-04 | no |
| 6 | C-06: "470 A, 14 % below 535.94 A" (it is 12 % below; 535.94 is 14 % above) and the Table 2 value was attached to C-009 | percentage corrected; value attributed to the paper's Table 2 and marked not checked against [38], [39] | group_C.md | C-06 (C-05 already flagged the table as unopened) | no |
| 7 | A-02: the source gives a drop time ten times shorter than this paper (0.03 to 0.05 s against 0.3 to 0.5 s) | added to A-02 | group_A.md | A-02 | no |
| 8 | Quotations that were not verbatim (see 3) | corrected or unquoted | 00_extraction.md, 01_checklist_and_references.md, 02_claims_registry.md, group_B.md, group_C.md, group_D.md, group_E.md | none of the 45 claim texts | no |
| 9 | Sources named in the review without a table entry; statuses still "to be checked in Phase 7" | C-010 to C-014 added; Appendix B, header row, Appendix C and the first paragraph of the synthesis updated; unverified statements listed | citations.json, 06_synthesis.md, prompt.md | G-01, G-02, F-02, C-05, C-06 | no |
| 10 | Group E basis entry split by a semicolon | reformatted | group_E.md | E-09 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. (The wrong citations in the paper, its Refs [18], [34] and [47], are findings of the review, not sources the review relies on.)

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (G-01, title only), C-009 (the table value of 470 A in C-05 and C-06, which is the paper's own table), C-010 (Bean 1962 as the proper source in G-02), C-011 (checklist P-26), C-012 (F-02, recall), C-013 (checklist P-25), C-014 (checklist P-28 and the residual-field remark in D-05). No Contradicted verdict and no Critical severity rests on an unverified source.

After this phase: 45 claims; verdicts 3 Supported, 11 Partially Supported, 20 Unsupported, 7 Contradicted, 4 Cannot Evaluate; severities 2 Critical, 10 Major, 30 Minor, 3 none; 8 headline claims (A-04, B-01, B-04, D-05, E-01, E-02, E-03, E-05).
