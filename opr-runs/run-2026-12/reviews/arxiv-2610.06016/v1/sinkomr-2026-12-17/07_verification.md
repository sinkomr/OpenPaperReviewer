# Verification log

Done in a fresh context: yes (a separate agent that had the skill folder, the paper and the review files, and not the reasoning behind Phases 0 to 6; Sonnet 5.5, claude-sonnet-5-5, effort high, 2026-12-17)
Web access: yes

## 1. Sources

All 16 entries of `citations.json` were checked. Each record was matched by `verify_citations.py` (15 matches; the handbook [18] has no identifier). The three full-text sources (C-001 to C-003) were downloaded again from arXiv in Phase 7 and every quotation and attributed value in the review was found in them (Fig. 3 caption and text of C-001; abstract, 22 um sample, r_s = 3.0 at 30 K, 14.7 meV and 4 ns delay in C-002; 100 ps to several hundreds of ps, 60 K and 30 K thermalization, 1 us lifetime and the description of the earlier study in C-003). No source was misattributed, nonexistent or misdescribed. Seven sources could not be confirmed for what the review attaches to them; none of these carries a Contradicted verdict or a Critical severity.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Norris and Bajaj, PRB 26, 6706 | abstract | could not open beyond the abstract; no density in it | none | kept as unverified; C-04 rests on the paper's omission of the extrapolation, not on this source |
| C-006 | Shaklee and Nahory, PRL 24, 942 | abstract | the 14.7 meV is not in the abstract | none | unverified; the same value is stated in the full text of C-002, so E-01 is unaffected |
| C-007 | Madelung et al., Landolt-Bornstein 41A1beta | none | could not open (handbook, no chapter or page) | none | unverified; A-07 stays Cannot Evaluate |
| C-009 | Rogers et al., PRA 1, 1577 | abstract | no Mott density for silicon in the abstract | none | unverified; as C-005 |
| C-013 | Moriyasu et al., Opt. Commun. 554, 130139 | metadata | could not open; record carries an erratum, content not opened | none | unverified; D-07 does not rest on it |
| C-014 | Li et al., Opt. Commun. 285, 4102 | metadata | could not open | none | unverified; as C-013 |
| C-016 | Kira and Koch, Prog. Quantum Electron. 30, 155 | abstract | the statement the paper attaches to it is not in the abstract | none | unverified; the verdict on D-05 does not rest on it |

Valid: C-001, C-002, C-003, C-004, C-008, C-010, C-011, C-012, C-015 (9 sources). C-004 is confirmed at abstract level for what the review says of it; the paper's "at least 50 ps" is not in the abstract and the review does not assert it.

Phase 3 to 6 had listed only five sources; Phase 7 added C-006 to C-016, the other outside sources the review names (the abstracts of C-004, C-005, C-006, C-008 to C-012, C-015 and C-016 were read through the OpenAlex record, the publisher pages being closed to the request).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01 | 170 K | 170.6 K | 14.7 meV / 0.08617 meV per K | yes |
| A-03 | 2 x 1.55 eV below 3.43 eV | 3.10 eV | 2 x 1.55 | yes |
| C-03 | photon fluence 5.0e13 cm^-2 | 4.99e13 | 12.4e-6 J / (1.55 x 1.602e-19 J) | yes |
| C-03 | surface density 2.8 to 3.4e16 cm^-3 | 2.8 to 3.3e16 | 4.99e13 x 0.67 x (850 to 1000 cm^-1); R and alpha are recollection (the sites with silicon optical constants were not reachable) | yes, inputs unverified |
| C-03 | 3.2e17 at 120 uJ/cm2 | 3.19e17 | 120/12.4 x 3.3e16 | yes |
| C-04, C-05 | 13 times | 13.3 | 4.4e17 / 3.3e16 | yes |
| C-04, ref_17 | Mott density at r_s = 3.0 of 0.8 to 1.4e17 cm^-3 | 0.7 to 1.4e17 | 3 / (4 pi x 27 x a_B^3), a_B 5 and 4 nm | corrected to 0.7 to 1.4e17 (3 to 6 times below 4.4e17) |
| B-05 | local slopes 2.7 and 3.1 | 2.73 and 3.1 to 3.2 | ln(0.65/0.08) / ln(0.97/0.45); ln(0.65/0.20) / ln(0.97/0.67) | yes within reading |
| B-05 | factor 2.2 in I_f, 1.5 in field | 2.16, 1.47 | 0.97/0.45; its square root | yes |
| B-04 | factor 9 in I_f | 8.9 | 0.98/0.11 | yes |
| 00_extraction | (E/65)^2 = 0.115, 0.26, 0.46, 0.69, 0.88, 1.0 | same | 22, 33, 44, 54, 61 and 65 kV/cm | yes |
| B-01, B-02 | (3f)_P centre +11, +7, 0, -5 ps; separation 8 ps | +11.5, +6, 0, -6 ps; about 8 ps | vector trace of Fig. 1a, 1 ps envelope, tick calibration 6.5 units per ps | yes within the stated +-1 to 2 ps |
| B-08 | amplitude "comparable to the 0 ps trace" | about 0.55 of it, 2.7 times the no-pump level | envelope peak 1.09 against 1.9 and 0.4 | corrected in the B-08 block |
| D-04, I-3 | (3f)_E "appears by about 30 ps" | a fixed burst is seen from 37.4 ps; trailing bursts at 20.0, 25.3 and 30.7 ps (about +20, +14, +10 ps) still move with the pump | envelopes of the vector traces | corrected in the B-01, D-02, D-04 blocks and in I-3 |
| C-05 | sheet conductance 8e-3 S, field in layer 0.6 and 0.15, factors 20 and 1e5 | with mobilities 1400 (electron) and 450 (hole) cm2/Vs: about 1e-2 S, 0.55 and 0.12, factors 36 and 4e5; the stated values follow from the mobility sum of 1400 that Phase 3 used | sigma = n e mu (about 10 S/cm); Sigma = sigma x 10 um; E_layer/E_0 = 4.4/(4.4 + 377 Sigma); sixth power | conclusion unchanged; both sets given in the block |
| C-05 | plasma frequency 0.9 to 1.2 THz at 3.3e16 | 0.93 to 1.22 THz | omega_p^2 = n e^2 / (eps_0 eps m*) with m* 0.26 m0 (electrons) and 0.26 plus 0.37 m0 (pairs), eps 11.7 | yes |
| D-01, E-01 | equilibrium bound fraction "about 10%" | 0.2 to 5% (about 1%) | Saha: n_e n_h / n_x = N_c N_v / (g_x N_x) exp(-E_b / kT); DOS masses 1.06 and 0.59 m0, exciton mass 1.0 m0, g_x 1 to 24, n = 3.3e16 cm^-3 | no: the figure was about 10 times too high at the top of the range and up to 50 times at the bottom; corrected (see 6, row 1) |

## 3. Quotations

All 30 claim texts were compared with the paper by `build_claims.py --paper`: 27 exact and 3 found only when numbers and symbols are ignored (B-01, C-01, D-01). Those three were checked by hand against the PDF: they differ only in the spacing of "(3f)P", "(3f)E", "I_op" and "uJ/cm2" and are verbatim. Locations were checked on the rendered pages: the "nearly perturbative cubic power-law" sentence is on p. 3; the maximum at 12.4 uJ/cm2, the density estimate, the Mott paragraph and "nonperturbative power-law" in the Conclusion are on p. 4; "featuring a Mott crossover behavior" is the first line of p. 5 (the registry gives the Conclusion without a page for it, which is correct). The quotations from the paper in the blocks and the quotations from C-001 to C-003 were matched against the text. The passages added in Phase 7 ("we drive the nonthermal many-body system even further away from thermal equilibrium", p. 1; "far from thermal equilibrium", p. 4) are verbatim. The figure readings behind C-01, B-04, B-05 and C-02 were re-read from the 300 dpi crops of Figs. 2b, 3b and 4 and agree within the stated uncertainty (maximum at 12 +-1 uJ/cm2, 0.36 at 38, 0.05 at 75, plasma about 0.2 at 100; 69.4 ps curve maximum 0.18 at 7.5 to 12 uJ/cm2).

## 4. Consistency

`claims.json` was built from the registry and the blocks with `build_claims.py --write`; the verdict, severity, confidence and tier of all 30 claims then agree with Appendix A of the synthesis (checked line by line) and with the group summaries. Differences found and fixed: the Group E summary and Appendix A after the change to E-01; B-06 and D-07 listed as blocked by B-04 and B-08, which are Supported (a claim is blocked only by a claim that fails), so those lines were removed and the dependencies stay in the registry.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-07 (Contradicted, Major) | "Nearly perturbative" on p. 3 refers to 2.9 against 3, and "nonperturbative" in the abstract refers to the non-integer power law as the group used it in [22] | yes, in B-07: nothing else in the paper is called nonperturbative, and by [22] (Fig. 3 caption, read in full) I_f^3 is the perturbative law | none. Severity re-rated on the rubric: Major stands, because the abstract and the Conclusion state it as a result and so the paper's conclusions go on to ignore the p. 3 statement; it is not Critical because a narrower form (a near-cubic nonlinear response, B-05) stands | p. 3, "a nearly perturbative cubic power-law dependence", against Abstract 3 and the Conclusion |
| C-05 (headline, Partially Supported, Major) | The plasma emission keeps rising to 150 uJ/cm2 and the 16.0 ps curve of Fig. 4 rises where the 69.4 ps curve falls, so screening of the drive cannot explain the fall; the maximum is also a Mott crossover as in [17] | partly; the added reply was missing | answered with reasoning: a response linear in the drive and generated at the instant the pump arrives, as (3f)_P, saturates in a screened layer and is not suppressed by the layer it creates, while the drive-locked signal is generated afterwards in the screened layer. Text added to the block and logged below. Severity kept: the nonmonotonic dependence is shown (narrower form stands) and its assignment to Mott dissociation is not | Fig. 3b and Fig. 4; p. 4 |
| D-01 (headline, Partially Supported, Major) | Four features together (timing, spectrum, field law, density law) distinguish the component from the plasma, and the same set identified excitons in [22] | yes, in the block (each feature is produced by a long-lived carrier population too; no exciton-specific measurement) | none; the bound-fraction estimate in the block was corrected from 10% to about 1% and the alternative kept as a minor one | Figs. 1a, 2b, 3b, 4; p. 2 |
| D-02 (headline, Partially Supported, Major) | "Picosecond" means that the component shows once t_pd exceeds about 30 ps, much sooner than the hundreds of ps of [15], [16] | yes (no formation curve, the 30 ps drive pulse limits resolution, signal persists to 309.5 ps and is present at -357.5 ps) | none; onset corrected from "about 30 ps" to a fixed burst seen from 37.4 ps | Fig. 1a; p. 3 |
| D-03 (headline, Partially Supported, Major) | The paper uses "nonthermal" for a photoexcited, strongly driven system far from equilibrium, which is shown | no; the block had read the word only in the distribution sense | answered with evidence: the paper's own usage (p. 1, p. 4) now stated in the block. In that sense it is established; the title and abstract use it for the excitonic state, which needs D-01. Verdict and severity unchanged (the headline rule gives Major when a narrower form stands) | p. 1 "we drive the nonthermal many-body system even further away from thermal equilibrium"; p. 4 "far from thermal equilibrium" |
| D-04 (headline, Partially Supported, Major) | No time constant is claimed; "characteristic" means distinct from the plasma, as Figs. 1a and 4 show | yes (qualitative delay dependence is the narrower form that stands) | none | Fig. 1a, Fig. 4 |
| D-05 (Unsupported, Major) | Room temperature should make formation faster, so 30 ps against 50 ps or more is consistent with the paper's reading, and [27] gives the theory | yes, in the block: a temperature difference of this size cannot be compared with a delay at which a signal appears; [27] was not opened (C-016) | none. Re-rated on the rubric alone and kept at Major: no abstract or conclusion sentence rests on it, but it is the paper's only comparison behind "formation ... on the picosecond time scale" (D-02) and "sensitively track" (E-03), so a conclusion of the discussion must be weakened | p. 3 |
| E-03 (Unsupported, Major) | The 8 ps separation in Fig. 1a shows picosecond time resolution | yes (the separation holds only for t_pd of 37.4 ps and later, the drive lasts about 30 ps, no time constant is extracted, and it rests on D-01) | none | Fig. 1a, Fig. 1b |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The equilibrium bound fraction at 300 K and 3.3e16 cm^-3 was given as "about 10%" (Phase 3, recollection). Recomputed with the Saha equation it is 0.2 to 5% (about 1%). Phase 3 rated E-01 Partially Supported only because the paper did not quantify a fraction it does not claim is zero | E-01 changed to Supported, severity none, confidence Medium (the claim is the standard comparison of 14.7 meV, 170 K, with the thermal energy; the 14.7 meV is stated in the full text of C-002); the D-01 alternative restated at about 1% | 03_scrutiny/group_D.md, 03_scrutiny/group_E.md, 06_synthesis.md (Appendix A, section 4) | E-01 | yes: Partially Supported, Minor to Supported, none |
| 2 | B-06 and D-07 listed a Supported claim (B-04, B-08) under blocked-by | lines removed | 03_scrutiny/group_B.md, 03_scrutiny/group_D.md | B-06, D-07 | no |
| 3 | Onset of the drive-locked burst read as "about 30 ps" and "absent at 20 ps"; the trailing bursts of the 20.0, 25.3 and 30.7 ps traces in Fig. 1a also move with the pump | readings stated in the blocks and in I-3: fixed burst from 37.4 ps; centres at 37.4 ps corrected to -6 and +2 ps | 03_scrutiny/group_B.md (B-01, B-02), group_D.md (D-02, D-04), 06_synthesis.md (I-3) | B-01, B-02, D-02, D-04 | no |
| 4 | B-08: amplitude at -357.5 ps "comparable to the 0 ps trace" | about half of it, 2.7 times the no-pump level | 03_scrutiny/group_B.md | B-08 | no |
| 5 | C-05: mobilities (sum 1400 cm2/Vs), sheet conductance 8e-3 S | 1400 plus 450 cm2/Vs, about 1e-2 S; field in the layer 0.55 and 0.12; both sets given; the sixth-power factors 20 to 35 and 1e5 to 4e5; synthesis I-2 stated as 40 to 45% and 85 to 88% | 03_scrutiny/group_C.md, 06_synthesis.md | C-05 | no |
| 6 | C-05: reply from the saturating plasma curve and from Fig. 4 was not answered | added to the Alternatives of the block (as reasoning, not a measurement) | 03_scrutiny/group_C.md | C-05 | no |
| 7 | Mott density at r_s = 3.0 given as 0.8 to 1.4e17 cm^-3 and a "rise by 3 to 5" | 0.7 to 1.4e17 cm^-3 and 3 to 6 | 03_scrutiny/group_C.md, 04_references/ref_17.md | C-04, C-05 | no |
| 8 | D-03: the block read "nonthermal" in one sense only | the paper's own sense added | 03_scrutiny/group_D.md | D-03 | no |
| 9 | [14], [30], [32], [24] to [26], [29] and [27] were "not opened"; they were read at abstract level in Phase 7; the other outside sources the review names had no entry | citations C-006 to C-016 added; A-02 and C-04 blocks, synthesis section 6, Appendix B and Appendix C updated | 03_scrutiny/group_A.md, group_C.md, 06_synthesis.md, citations.json | A-02, C-04 | no |
| 10 | Header of the synthesis called the verification a draft | set to partial, done by a separate agent | 06_synthesis.md, run.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was found), no remaining "about 10%" bound fraction, no "0.8 to 1.4e17", and no remaining "not opened" for a source that Phase 7 read.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 and C-009 ([31], [32]), the room-temperature Mott density behind C-04 (the verdict rests on the paper's omission of the extrapolation); C-006 ([14]), the 14.7 meV value behind E-01 (confirmed instead in the full text of C-002); C-007 ([18]), the non-parabolicity statement behind A-07 and D-06 (A-07 is Cannot Evaluate); C-013 and C-014 ([19], [20]), the slow photocarrier dynamics behind D-07; C-016 ([27]), the formation order cited in D-05. No Contradicted verdict or Critical severity rests on an unverified source.

Verdicts after the pass: 11 Supported, 10 Partially Supported, 7 Unsupported, 1 Contradicted, 1 Cannot Evaluate. Severities: 11 none, 10 Minor, 8 Major, 1 Cosmetic, 0 Critical.
