# Verification log

Done in a fresh context: no. The environment offered no sub-agent tool, so the whole method, Phase 7 included, ran in one agent (as SKILL.md allows). To compensate, the checks below were done by scripts against the paper text and the downloaded sources where possible, not from memory.
Web access: yes

## 1. Sources

No source has result error or could not open. `citations.json` holds all nine (C-001 to C-009); `scripts/verify_citations.py` reported 9 matches (author, year and, where the reference text gave one, title; for C-009 the title in the record contains markup and was compared by hand: "Nernst effect in high-Tc superconductors", agrees).

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources). C-004, C-005 and C-006 were opened as abstract pages only (full text not accessible) and are used only for what the abstracts say; their statements in the review are limited accordingly (the citation verdict for [34] is "Could not access" for the paper's use, and the review says so).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Group A (A-12, A-13), B-02, throughout | RQ = h/4e^2 = 6453 Ohm | 6453.2 Ohm | 6.62607e-34 / (4 x (1.602177e-19)^2) | yes |
| B-02, B-03 | 3980 Ohm = 0.617 RQ | 0.6167 | 3980 / 6453.2 | yes |
| C-08 | 0.62 RQ = 4001 Ohm | 4001 Ohm | 0.62 x 6453.2 | yes |
| A-12, A-13, C-03, Summary | 6.8 kOhm = 1.05 RQ | 1.054 | 6800 / 6453.2 | yes |
| C-03 | 1.7 Rc = 6.8 kOhm | 6.77 kOhm | 1.7 x 3980 | yes |
| A-02 | Tc 1.2 K vs T_BKT 1.05 K differ by 14% | 1.143 | 1.2 / 1.05 | yes |
| C-01 | 85 nA is 47% above 58 nA | 1.466 | 85 / 58 | yes |
| B-01 | arrows 7-10% above Bc = 0.345 T | 1.072 and 1.101 | 0.37/0.345 and 0.38/0.345 | yes (arrow positions read from a 300 dpi render, +/-0.01 T) |
| C-02 | about 4.5 pW at 30 nA, R about 5 kOhm | 4.5e-12 W | (30e-9)^2 x 5e3 | yes |
| C-02, C-09, Summary | about 160 pW at 200 nA, R = 4 kOhm | 1.6e-10 W | (200e-9)^2 x 4e3 | yes |
| B-06 | weak-localisation field 0.2 mT to 16 mT for L_phi 1 to 0.1 micrometre | 0.16 mT; 16.5 mT | hbar / (4 e L^2), hbar = 1.0546e-34 | yes |
| C-07 | weak-coupling Pauli estimate about 2.2 T for Tc 1.2 K | 2.23 T | 1.86 T/K x 1.2 K | yes (textbook Clogston-Chandrasekhar factor, not from a source opened in this run; stated as a "weak-coupling estimate") |
| B-11, C-003 | quantum-percolation zν = 7/3 = 2.33 | 2.333 | 7/3 | yes |
| A-05, B-08 | T* feature of "a few per cent" (3.95 vs 4.2 kOhm) | 6% | (4.2 - 3.95) / 3.95 | yes (values read from Fig. 3e inset) |
| A-06 | 4 kOhm plateau is of order (h/e^2)/6 | 4.30 kOhm | 25813 / 6 | yes |

## 3. Quotations

Every claim text in `02_claims_registry.md` (48) and `claims.json` was compared by script with the PDF text (whitespace, hyphens and math italics normalised): 46 matched in the default extraction; D-02 and D-03 are broken by inline formulas in the default extraction and matched in the `pdftotext -raw` extraction of page 8. All quotations of the paper and of the sources in the scrutiny, reference, methods and synthesis files were then compared by script with the paper and with the downloaded source texts. The script found these non-verbatim quotations, now corrected: the Fig. 1 caption phrase on T* (A-05/A-06 text), the C-008 exponent phrase ("ranging from zν = 0.6 to 2.4"), the quotation of the paper's "structurally granular" and "fermionic conduction" phrases, the Hall quotation in ref_62, and "a distinct microscopic mechanism" in the synthesis. Quotations from the abstract pages of C-004, C-005 and C-006 were checked against the page text retrieved in this run. Locations (section, page, figure) were re-checked against the PDF for each headline claim.

## 4. Consistency

A script compared verdict, severity, confidence and blocked-by for all 48 claims between the scrutiny blocks, the Appendix A table of `06_synthesis.md` and `claims.json`: no difference. The headline-assessment table in Section 9 of the synthesis was checked by hand against `claims.json`: consistent (not established = Unsupported; established in part = Partially Supported; not evaluated = Cannot Evaluate). Verdict counts: 15 Supported, 13 Partially Supported, 13 Unsupported, 0 Contradicted, 7 Cannot Evaluate. Headline flags: three registry entries (A-07, B-10, E-02) were changed from headline "yes" to "no" in Phase 3 because they restate or elaborate a headline claim, not because of their verdicts; the registry and `claims.json` agree.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| A-06 (Critical) | Three observations give one 6 K scale (zero-field T*, ln T to about 6 K at 1 T, end of the large-bias plateau at 6 K); the text says "suggests", and the cuprate analogy is standard | yes: the three are the same resistance feature (A-06, B-08, C-09), and the abstract and Sec. II.A state the pairing scale outright ("establishes") | none; verdict kept (basis: Sec. II.A p. 4, C-009) |
| A-04, A-07 | The paper hedges ("can be attributed to", "density-wave-like") | yes, partly: A-04 notes the hedge, and the claim as quoted still asserts "develops into a density wave state" | none; severity Major kept |
| B-03 | Rc is stated to be not strictly universal; universality is shown in the SM | yes: Partially Supported, with the SM listed as missing (B-12, B-13, C-06) | none |
| B-07, C-02, E-06 | [67] is cited for a qualitative mechanism; the zero-bias anomaly correlates with Tc and Ic versus D (Note 5), which heating would not | yes for [67] (C-002 read in full). For Note 5: not supplied (C-04, Cannot Evaluate); heating also tracks the zero-bias resistance, which depends on D | none; noted that a D-dependence is not excluded by heating |
| B-10 | zν = 2.3 agrees with 7/3, a published quantum-percolation value, and with the strong-disorder branch of [68] | yes: B-10 and B-11 grant the numerical agreement and explain why it does not fix the mechanism (C-003 criteria, C-008 range) | none |
| B-14 | Several independent signatures together point to bosons | yes: each is shown to have an ordinary alternative (B-14, B-04, B-06, B-07) | none |
| C-03 | The saturation versus temperature is shown in SM Note 6 | yes: Partially Supported, Note 6 not supplied | none |
| C-07 | The in-plane field also acts on phase via Zeeman-induced pair-breaking competition | yes: the text itself calls the Zeeman route a pair-breaking route; the claim also depends on C-06 | none |
| C-09 (Critical) | Heating cannot give a plateau independent of T and B up to 6 K, and the superconductor at 200 nA is far above Ic | yes: heating above T* would give a T-independent plateau at the normal-state value; both branches reach the normal state (C-09 text) | none; verdict kept |
| D-01, D-03, D-05 | The model and the puddle picture are phenomenological and detailed in the SM | yes: D-03 and D-06 are Cannot Evaluate; D-01 notes the absence of a spatial probe (C-001) | none |
| E-03 (Critical) | The abstract describes a scenario supported by many probes; "establish" is a rhetorical flourish | yes: the review separates the established phenomenology from the organising-principle claim and quotes the abstract's wording | none; verdict kept |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-14 paraphrase of C-008 did not match the source | corrected to what the source says | 03_scrutiny/group_B.md | B-14 | no |
| 2 | Several quotations were not verbatim (see Section 3) | made verbatim or unquoted | group_A, group_B, group_D, group_E, ref_62, ref_67, ref_72, 06_synthesis | A-05, A-06, B-10, D-01, D-03, E-01 | no |
| 3 | Unsupported assertion that a 6 K pairing scale should respond to a 1 T field like a 1 K scale | removed | group_A.md | A-06 | no |
| 4 | Numbers recalled from memory in E-04 removed; B-04 and C-04 wording corrected; weak-localisation field range in B-06 corrected | removed or recomputed (0.2-16 mT) | group_E, group_C, group_B | E-04, C-07, B-06 | no |
| 5 | Gloss on [69] ("conserved-charge problem") not in the source | removed | group_B.md | B-10 | no |
| 6 | Blocks over the word budget (A-13, C-02) | shortened | group_A, group_C | A-13, C-02 | no |
| 7 | Pauli-limit parenthetical in C-07 mis-punctuated | fixed | group_C.md | C-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none were marked), and no remaining non-verbatim quotation flagged by the script other than the two-column-layout cases for [68] and [72] sources, which were checked by hand against the PDF text.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none unverified; [69], [62] and [34] are read as abstracts only (statements limited to the abstracts), and the review's list of unopened paper references ([63], [59], [61], [54], [55], [66], [71], [17], [48]-[51]) is in Appendix C of the synthesis.
