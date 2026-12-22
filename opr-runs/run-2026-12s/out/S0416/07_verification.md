# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Bardeen, Cooper and Schrieffer (1957) | abstract | error | unsupported | removed; the 1.43 ratio is now cited to C-021 |
| C-014 | Vaitheeswaran et al. (2002) | metadata | could not open | — | stays unverified; only a flagged remark in E-01 |
| C-015 | Veyssie et al. (1965) | metadata | could not open | — | stays unverified; E-01 is Cannot Evaluate |
| C-016 | Young and Ziegler (1952) | metadata | could not open | — | stays unverified; reference triage only |
| C-017 | Young, MS thesis (1950) | none | could not open | — | stays unverified; noted in E-05 |

Valid: C-001 to C-011, C-013, C-018 to C-021 (16 sources). C-020 and C-021 were added in this phase. Recorded quotations were matched against the opened text or the OpenAlex abstract; C-003 differs only by LaTeX degree markup, and the URL of C-011 was changed to the record that holds its quotation.

Record lookup: C-002 authors filled from Crossref; C-001 differs only in year (arXiv 2004, journal 2005); C-007 failed once (HTTP 429) and matched on retry. The NIST scattering-length pages could not be reached, so those values stay marked as recalled.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-09, printed formula | 1.51 T, 5.94 K | 1.514 T, 5.944 K | own least-squares fit; points re-digitized from the Fig. 5b crop | yes |
| C-09, parabola | 1.154 T, 5.717 K | 1.154 T, 5.717 K | same points | yes |
| C-10, reassigned fields | about 1.6 T | 1.61 T | fields 0 and 0.1 T for the two lowest points | yes |
| C-03, excess entropy | about +10.6 | +11.0 (from 2.6 K) | own digitization of Fig. 4b, integral of (C/T − fit) dT | yes |
| C-03, normal entropy at 5.95 K | 43 | 43.3 | 3.86×5.95 + 0.29×5.95³/3 | yes |
| C-03, average C/T needed below the data | below about 1 | about 0.4 | (normal entropy at 2.64 K, 12.0, − 11.0)/2.64 | yes |
| C-03, Debye temperature | 235 K, "two atoms" | 235 K for 1.94 atoms; 238 K for 2 | (12π⁴nR/5β)^(1/3) | label corrected |
| C-04, jump ratio | 0.84 | 0.83 | 3.2/3.86 | yes |
| C-12, dBc/dT and Bc(0) | 0.013 T/K, 0.04 T | 0.0134 T/K, 0.039 T | Rutgers: (μ0 × 3.2e-3/22.4e-6)^0.5; × 5.8/2 | yes |
| A-05, (111) weight | 0.34 against 67.9 fm² | 0.34, 67.9 | (8.24 − 0.943×9.36)², 8.24²; scattering lengths recalled | yes |
| B-05 | a/√2 = 3.753 Å | 3.754 Å | 5.308/√2 | yes |

Fig. 4a, 4c and 5a readings were checked by eye on the crops and agree with the review.

## 3. Quotations

All 39 claim texts were matched against `paper.txt`: 38 exact, C-04 as words only (symbols in "Cp(T)/T versus T²"; checked by hand), none missing. The paper statements used in the Major findings (sample cutting, Tc for "this sample", the small-jump caveat, the FCC La range) were checked in the text.

## 4. Consistency

`claims.json` was built from the blocks. After the changes below, the synthesis table was updated to match for C-02, C-09 and D-02. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | The claim is sufficiency at 0 K, and Sec. IV says the stoichiometric instability holds at zero temperature | yes: one configuration, x = 0.037, settings absent | none; Major | — |
| C-02 | Fig. 5 is another piece ("for this sample"); a Tc distribution is stated; Figs. 4a–c agree near 5.9–6 K | partly | answered in the block; Major kept (headline claim holds only in narrower form; Abstract and Sec. V ignore the spread); confidence High to Medium | — |
| C-03 | The fit only parameterizes the data above Tc, the usual practice | yes: entropy balance fails | none | — |
| C-04 | The paper itself says the jump is small and may reflect degradation (Sec. III, IV) | yes: title, Abstract and Sec. V still state bulk | none | — |
| C-05 | The claim is limited to "the ZFC data" | yes: shielding is not a volume fraction | none | — |
| C-09 | A typographical slip in the formula; the curve and numbers agree and the contrast with La stands | yes | severity Major to Minor | Fig. 5b and Sec. III, IV: the order-of-magnitude excess over bulk FCC La holds at 1.15 or 1.51 T |
| D-02 | The paper already says the Tc values nearly coincide and uses other tests against FCC La | no | severity Major to Minor; confidence High to Medium; C-020 added; verdict unchanged | Sec. IV ("nearly identical"; Hc2) and Sec. III (neutrons): the conclusions do not rest on the range |
| D-03 | Neutrons show no FCC La and Hc2 is about ten times bulk | yes: applies to the powder and to bulk clean La | none; Major (the inclusion argument is recalled theory, confidence Medium) | — |
| E-04 | The measured pieces were cut from the melts (Sec. II.B); three probes agree | partly | wording corrected; Major kept | — |
| E-05 | No earlier bulk report exists and the data show SC | yes: follows E-04 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-09 rated Major although correcting it leaves conclusions standing | Minor; moved to minor points; removed from the synthesis summary | group_C, synthesis, claims.json | C-09 | no |
| 2 | D-02 rated Major, confidence High | Minor, Medium; C-020 added | group_D, synthesis, checklist, claims.json, citations | D-02 | no |
| 3 | C-02 confidence High for a judgement call | Medium; authors' reply addressed | group_C, synthesis, claims.json | C-02 | no |
| 4 | 1.43 cited to an abstract that does not state it | C-021 used | group_C, methods, checklist, synthesis, citations | C-04 | no |
| 5 | "not said to be the refined material" omitted that pieces were cut from the melts | Sec. II.B noted | group_E, synthesis | E-04 | no |
| 6 | E-04 listed as blocked by C-04 although other reasons also apply | field removed | group_E, claims.json | E-04 | no |
| 7 | Debye temperature atom count mislabelled | 1.94 atoms | group_C | C-03 | no |
| 8 | C-002 without authors; C-011 URL | filled; changed | citations, synthesis | — | no |
| 9 | FCC La critical-field comparison had no opened number | 550 Oe/K slope from C-020 added | group_D | D-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (a search-summary mention of an earlier 0.75 K, E-01), C-015 (the 1965 report, E-01), C-016 (reference triage), C-017 (the 1950 thesis, E-05). Recalled statements without a source: neutron scattering lengths (A-05), critical fields of small or dirty inclusions (D-03), LO–TO screening in metals (B-03). No Contradicted verdict and no Critical rating rests on any of these.
