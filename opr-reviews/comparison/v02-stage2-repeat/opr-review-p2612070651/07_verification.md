# Verification log

Done in a fresh context: yes. A separate agent (same model and effort as the other phases) had the skill, the paper and files 00 to 06 with run.json and prompt.md, but not the reasoning that produced them.
Web access: yes (publisher and record sites for AIP, Warwick, MDPI and JPS Japan were not reachable; see section 1).

## 1. Sources

No source was found to be misattributed, unsupported or nonexistent, so no citation has an error type and none was patched, redone or dropped. Sources that could not be opened beyond their record:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Erratum to Wang et al. 2025 (ref. 37 of the paper) | metadata | could not open (JPS Japan site not reachable) | none | stays unverified; no claim rests on it |
| C-015 | Publisher Correction to Amano et al. 2024 (ref. 51) | metadata | could not open | none | added to the table; unverified; no claim rests on it |
| C-016 | Publisher Correction to Buzzi et al. 2018 (ref. 31) | metadata | could not open | none | added to the table; unverified; no claim rests on it |
| C-019 | Wang et al. 2025 (ref. 37) | metadata | could not open (JPS Japan site; no abstract in the record) | none | added to the table; unverified; only the note in A-01 (SI ratio 1.5 vs 1.2 in ref. 25) rests on it, and that note now says the two were not compared |

Valid (opened, and supporting what the review attaches to them): C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-013, C-014, C-017, C-018 (15 sources). Full text was re-opened in this phase for C-001 (arXiv preprint version, not the published one), C-002 and C-003; the rest at abstract level. Points checked against the text: ref. 22 tau1 0.12 ps and tau2 0.29 ps, "hardly returns" at 200 ps, d11/d12/d26 down about 14%, d33 up about 3%, 1.5-eV band called the Fe2+ to Fe3+ d-d transition; ref. 25 Cm fit 1 : -1.1 : 1.2, 12.9 uC cm^-2 tilted 16.5 deg, SHG measured from the (00L)h plane and tied to the c-axis coherence length, SHG "minor change between 300 and 400 K"; ref. 8 decoupling "within 350 fs"; ref. 48 correction of 30 April 2020 (affiliation only). C-005 is confirmed at abstract level only: the sound velocity 5.88 nm ps^-1 is not in the abstract, so B-04 stays Cannot Evaluate (Low), as written.

Changes of access in this phase: C-009 (Tan et al., graphite shear mode) metadata to abstract (the abstract gives ~43 cm^-1 for bulk graphite, as the paper says); C-011 (Thomsen) metadata to abstract; C-013 (Durbin Comment) metadata to abstract. Added to the table because the review names them: C-015, C-016, C-017, C-018, C-019.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 | Delta c/c 0.049%, Delta c 0.0123 A | 0.049%, 0.0123 A | q = 2 pi 9 / 25.11 = 2.252 A^-1; 1.1e-3 / 2.252 = 4.88e-4; 25.11 x 4.88e-4 = 0.01226 | yes |
| B-02, B-04 | 100/15 = 6.7; 100/5.88 = 17 ps; agreement about 13% | 6.67; 17.0 ps; 12 to 14% | (6.67 - 5.88)/5.88 = 13.4%; /6.67 = 11.8% | yes |
| D-03 | v/2d about 0.03 THz, v/4d about 0.015 THz, about 50 times below 1.4 THz | 0.0294, 0.0147 THz; 48 times | 5.88 nm/ps / (2 x 100 nm); 1.4 / 0.0294 | yes |
| D-07 | 26.6 deg is about 53 fs; "about 1.5 times the 30-fs IRF"; lag arctan(omega tau) about 25 deg for 50 fs | 52.9 fs; 1.76 times; 23.7 deg | 26.6/360 x 715.9; 52.9/30; omega = 2 pi/715.9 fs = 8.78e12 s^-1, x 50 fs = 0.439 | no, 1.5 was 1.8; corrected |
| C-02 | prompt step about 10% of intensity, about 14% of the maximum, "about 85% of the suppression arrives after 50 ps" | 9.5%; 14.6%; 75% after 50 ps (85% after the prompt step) | 0.095/0.65; (0.65 - 0.16)/0.65 = 0.75; (0.65 - 0.095)/0.65 = 0.85 | no, the 85% belonged to "after the prompt step"; corrected |
| C-02 | eta change 5% for -0.095 in intensity; 13% for -0.25 (SHG), if intensity goes as eta squared | 4.9%; 13.4% | 1 - sqrt(0.905); 1 - sqrt(0.75) | yes |
| B-05 | SR Delta q at 1 ns is 88% of its maximum; recoveries 75% (Delta q) and about 55% (Delta I/I) between 1 and 100 ns; ordering factor 2.5 to 5 | 88%; 74%, 58%; 2.5 to 5 | 1.15/1.3; (1.15 - 0.3)/1.15; (0.6 - 0.25)/0.6; 0.5 to 1 ns over 0.2 ns | yes |
| E-04 | atom density 8.2e22 cm^-3; C = 3.4 J cm^-3 K^-1; E = 110 to 260 J cm^-3; Delta T 30 to 80 K; static Delta T about 55 K | 8.16e22; 3.38; 111 to 259; 33 to 77 K; 52 K | V = 0.866 x 3.44^2 x 25.11 = 257 A^3, 21 atoms; 3 k_B x 8.16e22; 3.7e-3 x (0.3 or 0.7) / 1e-5 cm; E/C; 0.35 x 13.5 = 4.7, read at about 352 K in SI Fig. 2b | yes (assumed absorbed fraction and Dulong-Petit heat capacity are the review's own, labelled as such) |
| F-03, C-03 | in-plane P 3.7 uC cm^-2, 28% of |P|; c component 12.4; loss of the in-plane part lowers |P| by 4% | 3.66; 28.4%; 12.37; 4.1% | 12.9 sin 16.5 deg; cos 16.5 deg = 0.959 | yes |
| 00 extraction | (1/3 1/3 14.5) at q about 3.81 A^-1 | 3.83 A^-1 | sqrt((2.109 x 0.577)^2 + (2 pi 14.5/25.11)^2) = sqrt(1.483 + 13.16) | yes (within the reading) |
| D-04 | 43 cm^-1 is 1.29 THz, 32 cm^-1 is 0.96 THz, 46.6 cm^-1 is 1.4 THz | 1.289, 0.959, 1.397 THz | x 0.029979 THz per cm^-1 | yes |

Plot readings (Fig. 2a to 2e, Fig. 3a,b, SI Fig. 2b, 4, 6, 7) were re-read from pages rendered in this phase: Fig. 2b first minimum about -0.095 at 0.3 ps, about -0.16 at 50 ps; Fig. 2c minimum about -0.35, plateau about -0.22 to -0.24; Fig. 2d about -1.3e-3 A^-1 at 0.2 ns and about -0.3e-3 at 100 ns; Fig. 2e about -0.6 at 0.5 to 1 ns; Fig. 3b main peak at about 1.5 THz with features at about 1 and 2 THz at about 60% of its height; SI Fig. 4b,d points scatter far less than the shaded bands and are sampled every 1 to 2 ps; SI Fig. 6c plateau at about -0.26; SI Fig. 7a dip about -0.08 at 3.7 mJ cm^-2. All agree with the review within its stated reading uncertainty.

## 3. Quotations

All 36 claim texts were matched against the paper's text with `scripts/build_claims.py --paper` (28 exact, 2 on words only, 6 not found) and then by a letters-only comparison that ignores hyphenation, superscript reference numbers, page numbers and symbols: all 36 are found, in the page stated. The apparent misses were line-break hyphen losses in the text extraction ("inplane", "chargeorder", "latticeimposed", "hightemperature"), citation numerals and a page number inside a sentence (A-03). Symbol-heavy claims (A-02, C-03, C-04, D-01, D-06) were also read by eye against the extracted sentence in context; their symbols were not compared on the rendered page.

Page locations were checked by locating each claim in the extracted text by page. Two were off: C-04 is on p. 21 (the registry said pp. 20-21) and E-04 is on p. 22 (pp. 21-22); both corrected in the registry and the blocks.

Quotations from the paper elsewhere in files 00 to 06 and from the three full-text sources were matched the same way. Not verbatim, now fixed: F-04 "considers the disordered picture more likely" (paper: "we consider ..."); D-04 "the coherent shear oscillation" (paper: "a coherent shear oscillation"); the synthesis "can circumvent the speed limit" (paper: "... the fundamental speed limit"). Paraphrases that had been put in quotation marks were unquoted (C-04, D-06, D-08, E-05, synthesis M4, Phase 1 table). Source abstract quotations in 04_references were compared with the abstracts opened in this phase and agree.

## 4. Consistency

`claims.json` was built from the registry and the blocks with `scripts/build_claims.py --write`. The synthesis table (Appendix A) was compared with it row by row for tier, verdict, severity and confidence: 36 rows, no difference after the two severity changes in section 6 were made in both. The headline table (section 9) lists the 11 headline claims in the registry. The citation-verification line, run.json and citations.json agree (partial).

## 5. Defence pass

Fifteen Major findings (no Critical). The reply is the strongest the authors could make from their own text.

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-05 | The text itself places the SR extremum at about 200 ps (pp. 14-15), so the SR trace is the later relaxation; pump geometry differs between facilities | yes, both are in the block | none |
| C-02 | The paper calls the melting "partial" (p. 14), says the decay "continues gradually" (p. 14, Abstract) and that Fig. 4 exaggerates the extent; the timing is visible in Fig. 3a | partly; the block did not mention these passages | answered with evidence (added the three passages); kept Partially Supported, Major: the headline wording "collapse within ~100 fs" is what is narrowed, and tau_bg is not reported |
| C-03 | Ref. 22, by the same group, concluded that the in-plane SHG fall shows disturbed in-plane charge order; p. 14 says it is "rather than a loss of the polarization as a whole" | partly | answered with evidence (ref. 22's conclusion added); kept: no independent probe, no reflectivity control, SHG saturates while X-rays do not |
| C-04 | SHG shows no oscillation; ref. 25 ties SHG to the charge-order correlation length | yes (noise estimate; ref. 25 ties SHG to c-axis correlation) | none |
| D-04 | The text says "suggests", the abstract says "consistent with"; the (0 0 9) null and ref. 46 support it | yes | none; later text treats the shear as established, so the stated hedge does not hold throughout |
| D-05 | Fig. 2a gives (0 0 9) at 0.1-ps steps and SI Note 3 states no oscillation in all three channels; intensity and width at that sampling probably exist | partly | answered with evidence (reply added to the block); kept: the channel that senses breathing is shown only at 1 to 2 ps |
| D-06 | The Landau argument and the manganite precedent (ref. 48); SHG plateau as proxy for eta | yes (C-004; resonant versus non-resonant) | none |
| D-08 | The abstract says only "consistent with"; the prompt drops precede the first quarter-cycle | yes (strongest reading says the same) | none |
| E-03 | The shapes differ at 5 to 50 ps and the maxima are 0.2 and 1 ns | yes | none |
| E-04 | Heating would act within a few ps, yet the suppression keeps growing to 1 ns | partly | answered with evidence (sentence added, marked as my judgement without a source); kept: a 55 K rise reproduces the static curve and neither temperature nor fluence scaling at 1 ns was measured |
| E-05 | The abstract says "suggesting"; p. 22 states that a homogeneous Fe2.5+ state is not excluded | partly (the Fe2.5+ admission is cited) | none; the "must therefore" sentence is unhedged and the ref. 25 point (SHG falls with c-axis decorrelation) is not answered by the paper |
| F-03 | The paper says "we infer" and the Fig. 4b caption says "The inferred polarization" | no | severity lowered Major to Minor (passage: p. 21 "we infer"; Fig. 4b caption "inferred"); no headline claim depends on it (F-05 does not list it) |
| F-04 | p. 22: "we consider the disordered picture more likely"; discriminating it "requires a probe with direct sensitivity to local valence"; "left for future work" | no | severity lowered Major to Minor (passage: p. 22, the paragraph before the claim sentence); F-05 does not depend on F-04 |
| F-05 | The abstract's "establish" is supported by Figs. 2 to 4 | yes (the block lists what is and is not established) | none |
| F-06 | The paper separates a transient reduction by carriers from the evolution of the polarization ("even when photoexcited carriers transiently reduce its magnitude", p. 23) | yes (quoted in the block; ref. 8) | none |

Severities were then re-rated on the rubric's tests alone. The two Minors above are the only changes. The 13 remaining Major findings each narrow a headline claim or a substantial conclusion that survives in narrower form, and no limitation the paper states answers them. Verdicts did not change.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-03 rated Major although the paper labels it an inference and no headline claim depends on it | severity Minor, reason added | 03_scrutiny/group_F.md, 06_synthesis.md (Appendix A, M6, section 4, counts) | F-03 | no (severity Major to Minor) |
| 2 | F-04 rated Major although p. 22 states the limitation and no headline claim depends on it | severity Minor, reason added | same | F-04 | no (severity Major to Minor) |
| 3 | C-02: "about 85% of the suppression arrives after 50 ps" (75%) | corrected; the paper's own "partial", "continues to decay" and Fig. 4 caption passages added | group_C.md | C-02 | no |
| 4 | D-07: "about 1.5 times the 30-fs IRF" (1.8) | corrected | group_D.md | D-07 | no |
| 5 | Mislocated claims: C-04 p. 21, E-04 p. 22 | corrected | 02_claims_registry.md, group_C.md, group_E.md, 04_references/ref_25.md | C-04, E-04 | no |
| 6 | Non-verbatim quotations (F-04, D-04, synthesis) and paraphrases in quotation marks | fixed or unquoted | group_C.md, group_D.md, group_E.md, group_F.md, 01_checklist_and_references.md, 06_synthesis.md | none in substance | no |
| 7 | A-01 and the synthesis implied a mismatch between the SI (1.5) and ref. 25 (1.2) although the SI cites refs. 36 and 37 for 1.5 | reworded as a note: the two were not compared | group_A.md, 06_synthesis.md | A-01 | no |
| 8 | C-03 did not mention that ref. 22 itself reads the in-plane SHG fall as disturbed in-plane charge order; D-05 and E-04 had no answer to the likely replies | sentences added | group_C.md, group_D.md, group_E.md | C-03, D-05, E-04 | no |
| 9 | Access levels out of date: C-009 (graphite value), C-011, C-013 | upgraded to abstract after opening the pages; D-04 Literature, B-02, ref_44.md, Phase 1 table and synthesis updated | group_B.md, group_D.md, 04_references/ref_44.md, 01_checklist_and_references.md, 06_synthesis.md | D-04, B-02 | no |
| 10 | Sources named but missing from the table (corrections to refs. 31 and 51, FAIR and reproducibility benchmarks, ref. 37) | added as C-015 to C-019 | citations.json, 06_synthesis.md (Appendix B) | none | no |
| 11 | Synthesis header said verification was pending; run.json incomplete | header set to partial; run.json finished date, citation_verification, verification_context and Phase 7 model added | 06_synthesis.md, run.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was). Verdict counts are unchanged (17 Supported, 13 Partially Supported, 5 Unsupported, 0 Contradicted, 1 Cannot Evaluate); severities are 0 Critical, 13 Major, 6 Minor, 17 none.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (erratum to ref. 37), C-015 and C-016 (corrections to refs. 51 and 31): none; they are notices only. C-019 (ref. 37): the SI's quoted d-ratio 1 : -1.1 : 1.5, mentioned as a note in A-01 (Minor), which says the two ratios were not compared. B-04 (Cannot Evaluate, Low) rests on C-005, which is confirmed only at abstract level: the velocity 5.88 nm ps^-1 could not be checked. No Contradicted verdict or Critical severity exists, so none rests on an unverified source.
