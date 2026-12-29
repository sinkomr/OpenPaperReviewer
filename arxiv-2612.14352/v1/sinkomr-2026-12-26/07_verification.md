# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Dou et al., Nat. Mater. (2021), ref. 23 | abstract | could not open | — | kept as unverified; no verdict rests on it |
| C-002 (as cited in 05_methods, Topic 3) | Pan et al. 2024 | full_text | error | unsupported (sweep directions and atmosphere attributed to it) | patched: only the three-device comparison is attributed |
| C-001 (as cited in 05_methods, Topic 4) | Sporrer et al. 2023 | full_text | error | unsupported (a sensitivity-test standard attributed to it) | patched: only its HSE06 settings and spin state are attributed |
| C-004 (as cited in 05_methods, Topic 1) | Day et al. 2019 | full_text | error | unsupported (per-crystal dimensions with spread stated as its standard) | patched: cited as a single-crystal benchmark only |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009 (8 sources; the three patched attributions above are now valid as written). Record lookup on `citations.json`: 9 of 9 match. Rerun on the paper's reference list: 35 match, ref. 35 returns a preprint record, ref. 34 carries the correction stated in the review.

Passages read again in this phase: C-001 (ligand, net, stacking, HSE06 gaps, 0.10 S/cm pellet), C-002 (about 10^3 S/cm along [001], non-van der Waals, three devices), C-003 (1580 and 2500 S/cm, record statement), C-004 (1.5 and 0.5 S/cm, 150 S/cm), C-006 and C-008 (values). C-005 and C-009 are abstract-level; their recorded quotations were not reopened and no Critical or Major finding rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 | t_h 39 → 169 meV, t_e 65 → 44 meV | same (Fig. 1a) | 169/39 = 4.3; 44/65 = 0.68 | yes |
| I-1 | three orders of magnitude | 3.0–3.5 | 105/0.10 = 1050; 295/0.10 = 2950 | yes, if both values hold |
| E-02 | 66 devices, 105–295, median about 185 | same (Fig. 4c) | 8+10+10+10+8+10+10 = 66; 33 points lie below 185 | yes |
| E-08 | per-batch range | corrected | minima about 105–122, maxima about 237–295 | no, fixed |
| E-02 | A ≈ 0.11–0.33 µm² | 0.11–0.33 | A = L/(Rσ), L = 4 µm, R = 1.22 kΩ, σ = 3×10^4 to 1×10^4 S/m | yes |
| E-05 | 4 % fall over 34 K | 4.3 % | (115 − 110)/115; 300 − 266 | yes |
| E-07 | about 25 meV | 25.1 meV | k ln(82.8/51)/(1/150 − 1/200) | yes |
| B-01 | gaps 8.15 and 7.28 | same | 0.93 + 7.22; 0.30 + 6.98 | yes |

## 3. Quotations

All 31 claim texts were matched by script against the raw text extraction: 28 exact, 1 as words only, 2 not found. The two not found (A-02, E-05) and the words-only one (C-07) were checked by hand and are verbatim; the differences are line-break hyphens and an accent. Source quotations were spot-checked as in section 1.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` (rebuilt from the registry and blocks). No verdict, severity or confidence was changed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | The framework is hole-conducting, so the fourfold rise in t_h is what matters; the text says extension "can" enhance coupling | no | reply added and answered: the paper states no carrier type or dimer geometry; Major kept | — |
| D-02 | The claim is limited to "the ideal crystal" as computed | yes, in the strongest reading | none: no functional is stated, an HSE06 study of the same framework finds a gap, and the abstract says "intrinsic" | — |
| E-02 | Dimensions are in Table S3 and Figs. S18–S20 | partly | reply added; verdict stays Cannot Evaluate, a limit of the material available | — |
| E-03 | Rods show stacking order along c (pp. 3–4; Fig. S4) | partly | answered: the main text does not relate c to the rod's long axis; synthesis now says this is not an error found | — |
| E-05 | "Metallic-like" is hedged, and further traces may be in the SI | partly | SI caveat added; Major kept because the abstract and Conclusion say "intrinsic" and only one trace can be checked | — |
| E-09 | The abstract defines 2D c-MOFs as van der Waals materials, which excludes Cu3BHT | partly | answered: the phrase (Abstract, p. 1) describes the class without stating a restriction, and ref. 28 quotes up to 10^3 S/cm for 2D c-MOFs; Major kept, flagged as a judgement | — |
| F-01, F-03 | The design rationale follows organic electronics (p. 2) and the DFT and transport agree | yes | none: no matched framework is measured or computed in the periodic calculation | — |

Verdicts Supported for E-10 and F-02 assume the current direction that E-03 could not evaluate. F-02's block already said so; E-10's block and headline assessment now say so.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Three standard-practice statements attributed more to C-001, C-002 and C-004 than they were checked to say | attributions narrowed | 05_methods.md | D-02, E-02, E-05 | no |
| 2 | Per-batch range of Fig. 4c misstated | minima and maxima restated | group_E.md | E-08 | no |
| 3 | Replies available to the authors were missing | added | group_B.md, group_E.md, 06_synthesis.md | B-03, E-02, E-03, E-05, E-09 | no |
| 4 | "Not established (cannot be evaluated)" overstated E-02 and E-03 | "cannot be evaluated without the SI" | 06_synthesis.md | E-02, E-03 | no |
| 5 | Conditions missing from statements (pellet value; current direction; "if both values are right"; kind of the higher-conductivity material) | added | group_E.md, group_F.md, 06_synthesis.md | E-10, F-01 | no |
| 6 | C-001 quotation did not show the values it is cited for | replaced with the conductivity sentence of the version read | citations.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (ref. 23, abstract only). It is listed in the basis of A-02 and in its reference note; A-02 rests on C-001 and C-009.
