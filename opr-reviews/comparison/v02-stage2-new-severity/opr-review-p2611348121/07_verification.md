# Verification log

Done in a fresh context: yes (a separate agent that had the skill's phase files and the review's files 00 to 06, not the reasoning behind them)
Web access: yes

## 1. Sources

No source has the result error or could not open. Every source cited in phases 1 to 6 has an entry in `citations.json` (C-001 to C-011). The review's Appendix B listed [10], [11] and [13] together as C-009; Phase 7 split them into C-009, C-010 and C-011 so that each record has its own status, and updated the two references to C-009 in group C and the synthesis table.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | [10] Varley et al. 2023 | metadata | could not open beyond the record (text not read) | none | status unverified; the title-based remark in C-02 and C-05 stays marked as unverified; no verdict rests on it |
| C-010 | [11] Hua et al. 2005 | metadata | as above | none | as above |
| C-011 | [13] Simoen et al. 2006 | metadata | as above | none | as above |

Valid: C-001 (full text, arXiv:2401.14541v2, including the Supplemental Material), C-002 (full text), C-003 (full text), C-004 (full text), C-005 (abstract), C-006 (abstract), C-007 (abstract), C-008 (abstract) (8 sources). Records checked with `verify_citations.py`: 10 match; C-003 differs only in year (arXiv 2025, journal 2026), which is the preprint and publication years, not an error.

Points checked against the sources by reading them in this phase:
- [15] Table I: the five lever arms and 95% bounds equal the paper's p. 3 values once the asymmetric notation is converted (P -5.6 [-6.0, -5.0]; T2 1.33 [1.15, 1.60]; T1 0.24 [-0.36, 1.09]; S -0.03 [-0.46, 0.72]; SS2 0.005 [-0.047, 0.053]). "approximately 200 µV", the "relatively poor goodness of fit", chi-squared with df = 12 and t_c = 1.30 [0.00, 2.90] are all in [15]. The value alpha_P = 0.053 eV/V is not in the text or supplement of [15] (the supplement describes the fit that yields it), as the review says.
- [18]: mean 0.54 eÅ (polycrystalline) and 0.96 eÅ (amorphous); 10% of a-AlOx above 8.6 D (1.8 eÅ); the review's figures are right. [18] also cites calculated dipoles of about 2 to 6.5 D, all far below 14 to 19 D (3 to 4 eÅ).
- [3]: the sentence quoted in G-03 is verbatim.
- [14]: capacitive-coupling triangulation of a donor, with 68% and 95% regions (figure caption); G-04 stands.
- [16], [2], [9], [17] abstracts: consistent with the statements attached to them.
- Crossref titles of [10], [11], [13] match the review's description of them as semiconductor-side noise or defect papers; this is a title-level remark only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Phase 5 Topic 3, B-01 | 10.6 µeV | 10.6 µeV | 200 µV x 0.053 eV/V = 0.0106 meV | yes |
| F-01 | 12 | 12 | 2.4 mV / 0.2 mV | yes |
| F-01 | 250 | 250 | 50 000 µV / 200 µV | yes |
| E-01 | 26% | 26.5% | 1 - 0.95^6 = 1 - 0.735 | yes |
| A-04, Phase 5 Topic 7 | 8.6 D = 1.8 eÅ | 1.79 eÅ | 8.6 x 0.2082 | yes (the abstract of [18] gives it) |
| A-04 | 3, 4, 10 eÅ = 14, 19, 48 D | 14.4, 19.2, 48.0 D | eÅ / 0.2082 | yes |
| C-03 | extents 1, 31, 4 nm; 2, 32, 5 grid values | same | -156 - (-157); 261 - 230; 10 - 6 | yes |
| C-02, C-05 | window 190 x 140 nm; 5 nm and 6 nm from interface and gate plane | same | (-10) - (-200); 300 - 160; 15 - 10; 6 - 0 | yes |
| D-04 | 1.1, 4.7, 5.7 x 10^6 | same within the stated plot reading | read from Fig. 4(d) | yes |
| Fig. 5 reading | 2420 to 2460, 2600 to 3100, 10 000 to 50 000 µV | same | read from Fig. 5 | yes |

Figure readings checked on rendered pages: Fig. 8 rows (all values in the review's Phase 0 list and in C-06, C-08), Fig. 4(d), Fig. 5, Fig. 6, and the positions of the yellow crosses in Fig. 7. One reading was wrong in its use, not in its value (see section 6, item 1).

## 3. Quotations

All 35 claim texts were matched against `paper.txt` with `build_claims.py --paper`: 32 exact, 2 with numbers or symbols ignored (B-04, G-07), 1 not found (B-03). The three were checked by hand against the rendered pages: B-04 is verbatim (the symbols defeat the plain match); G-07 is verbatim and split by the page break between pages 4 and 5; B-03 is verbatim apart from the numbers, which the registry replaces with an ellipsis (the line breaks and the sub- and superscripted bounds defeat the match). Quotations from [15] (the 200 µV sentence), [3] (G-03) and [18] were matched against the source text. No misquotation and no mislocation found.

## 4. Consistency

Verdict, severity, confidence and tier of all 35 claims were compared between the scrutiny blocks, the Appendix A table of `06_synthesis.md` and `claims.json` (built with `build_claims.py --write`): no difference. The headline table (section 9 of the synthesis) agrees with the blocks. The group summaries' counts agree with the blocks.

## 5. Defence pass

Re-rated on the rubric's tests as if the rating were not given. A lowering would have needed a passage of the paper that answers the objection; none was found, so no severity or verdict was lowered. Passages that only restate the limitation (the Conclusion's "further validation"; "may not physically correspond to a single charge moving", p. 2) were not counted as answers.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Fig. 1 and Fig. 2(d) show the stack and gate layout; layer thicknesses match the real device; the settings were "chosen for consistency with experiment" (p. 2) | yes, in the block (consistency is not a comparison of a simulated and a measured quantity) | none | none: the quoted sentence states a choice and shows no comparison |
| A-04 | The displacement is only "a proxy" for the dipole, and the point-charge picture "may not physically correspond to a single charge moving" (p. 2), so 1 to 10 eÅ is an effective range | yes, in the block (Alternatives) | none | none: the sentence concedes the proxy status but gives no measured distribution reaching 3 to 4 eÅ; [18] shows none |
| A-05 | App. B: mesh refinement changes the sensor chemical potential by 3% and the excluded potential by 0.1%; App. C: splines on a fine grid | yes | none | none: the test is in a plane 1 nm above the well, not in the oxide where the result lies |
| B-01 | alpha_P was measured in the experiment and is a standard calibration (p. 3) | yes | none | none |
| B-02 | 200 µV is the measured value from [15] and the charge-trap exclusion has a factor-12 margin (App. A) | yes (the corrected block now states exactly what the shift does) | none | none: App. A tests the charge-trap alternative, not the uncertainty of the shift used in the match |
| B-04 | The bounds are the published 95% bounds of [15] (p. 3) | yes | none | none: the bounds do not contain the temperature-model and tuning systematics, and [15]'s own main-text fit used lever arms outside two of them |
| C-01 | Five synthetic TLFs recovered with the truth inside (Fig. 7, four cases marked); the Conclusion asks for further validation | yes | none | none: Fig. 7 and App. D use the generating simulator, no mismatch, no noise; the Conclusion restates the limitation |
| C-02 | Fig. 2(b),(c): the lever arms alone put the TLF in the oxide and top of the spacer, and all six together at 6 to 10 nm | yes | none | none: the figures show the model's output; they do not test model error, interface or gate-edge sites (excluded by construction, p. 2) |
| C-03 | The region is stated with its grid, and every observable is tested against its 95% interval (p. 3) | yes | none | none: p. 3 gives the rule and no confidence level for the intersection |
| C-04 | Fig. 8 shows only vertical 3 and 4 eÅ remain after all six constraints | yes (the block grants this as the narrower statement) | none | none |
| C-05 | Fig. 2(c): the cluster is 5 nm from the oxide/cap interface and inside the 15 nm oxide | yes | none | none: the search skips interfaces, so the figure cannot discriminate hosts |
| C-08 | Fig. 8: adding S and SS2 removes 5 to 9 eÅ, so each lever arm adds information | yes | none | Fig. 8 answers "do they add constraints", not "are they independent"; the claim's wording is "independent", which the one-fit origin in [15] contradicts |
| D-01 | Five hand-picked synthetic cases at different positions, orientations and dipoles (Figs. 3, 7) | yes | none | none |
| D-05 | The paper itself says localization is more effective for vertical TLFs (p. 4, Conclusion) | yes | none | none: that states the limitation the review relies on |
| E-01 | The rule is deterministic and stated; five of the six intervals are published 95% bounds | yes | none | none |
| E-02 | Literally, each dataset was tested at its 95% bound | yes (the block says exactly that and that the joint level is unstated; C-03 holds the consequence) | none | none |
| E-03 | App. B lists the main uncertain inputs (permittivity, electron count, mesh) | yes | none | none: Fig. 6 is one linecut through the sensing dot; geometry, tuning and alpha_P are not varied |
| G-06 | Synthetic cases across orientations and a real case in the oxide (Figs. 2, 3, 7) | yes | none | none: horizontal cases are poorly localized (Fig. 7a, c, d) and interfaces are not searched |
| G-07 | The inputs are a sensor shift and lever arms from time-domain reflectometry of a Coulomb-blockade sensor, a standard setup (Intro p. 2) | yes | none | none: [15] calls TLF-temperature measurement a challenge and needs one TLF with measurable gate-dependent switching |

Minor findings re-rated too. A-02 stays Minor: the electron-count sensitivity (16 and 20) is in App. B (p. 7) and Fig. 6, which answers the objection about the sensor count; what is not given (gate voltages, the matching criterion) is captured by A-01. D-03, D-04 and G-08 stay Minor: no headline claim or substantial conclusion depends on them (the vertical orientation in C-04 comes from Fig. 8, not from D-04, and G-08 is an outlook sentence). Verdict and severity counts after this pass are unchanged.

Not changed, noted for the record: B-01's verdict (Partially Supported, Low confidence) rests on the value not being in [15]; Cannot Evaluate would also be defensible, since the value cannot be judged from the sources opened. Left as the author set it because the method of calibration is in [15] and the value is consistent with the 10 µeV amplitude scale there.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 and synthesis section 3.3 said the sensor shift removes "the 6 eÅ solution and horizontal orientations" from the detuning-only result. Fig. 8 (row "P, T2, T1, S and SS2") already shows only vertical configurations at 3, 4 and 6 eÅ; the shift removes 6 eÅ only (and, Fig. 2(b) against 2(c), narrows the region to z = 6 to 10 nm) | Text corrected in both places; the dependence of the headline results on the shift stands | `03_scrutiny/group_B.md`, `06_synthesis.md` | B-02 | no |
| 2 | B-02 Alternatives stated that a 10% to 30% different amplitude "would change which dipoles pass", which nothing in the paper or [15] shows | Reworded to what [15] says (amplitude depends on measurement settings) and to "could change whether the 6 eÅ solution passes" | `03_scrutiny/group_B.md` | B-02 | no |
| 3 | B-04 omitted that [15]'s main text fixed the lever arms in its full rate-model fit at (P, S, SS, T1, T2) = (-5.4, 1.2, 0, -0.8, 1.5) µeV/mV, two of which (S, T1) lie outside the intervals the paper uses | Added to B-04's Literature line, checked against [15] | `03_scrutiny/group_B.md` | B-04 | no |
| 4 | [10], [11], [13] shared one citation id | Split into C-009, C-010, C-011; references updated | `03_scrutiny/group_C.md`, `06_synthesis.md` | C-02, C-05 (no verdict change) | no |
| 5 | Draft statements that Phase 7 was pending: citation status "to be set in Phase 7", "provisional", Appendix C last bullet | Replaced with the Phase 7 results; model row names the Phase 7 agent | `06_synthesis.md` | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none is marked as an error). The corrected "Fig. 8 removes horizontal solutions" statement no longer appears in any file.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [10] (C-009), [11] (C-010), [13] (C-011), read as records only. The remark in C-02 and C-05 that their titles point to semiconductor-side defects rests on them. No verdict or severity depends on it; no Contradicted verdict and no Critical severity exists in the review.

Verdicts after this pass: 12 Supported, 23 Partially Supported, none other. Severities: 19 Major, 4 Minor, 12 none (Supported). All 7 headline claims are Partially Supported at Major.
