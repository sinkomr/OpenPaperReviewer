# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the paper and the sources, not the reasoning behind them)
Web access: yes

## 1. Sources

No source has the result error or could not open, with one exception of access: C-012 was not opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Schobinger-Papamantellos et al. 1997 (ref. [44]) | metadata | could not open | — | stays unverified; A-03 remains Cannot Evaluate |

Valid: C-001 to C-011 and C-013 (12 sources). `verify_citations.py` matched all 13 records. The quotations of C-001 to C-009 were matched mechanically against the text files read; those of C-010 and C-013 against the OpenAlex abstracts. C-011 was raised from abstract to full text (arXiv:1608.07401v2), which confirms that the material is honeycomb-based, not kagome. The printed DOI of ref. [38] returns no Crossref record.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, I-1 | r - (ρ - ρ0) ≈ 4 µΩ cm, about 100 times | 4.2 µΩ cm, 105 times | 3.72/0.47 - 3.68 = 4.23; 4.23 - 0.04 = 4.19 | yes |
| C-03 | κ_e = 4.6 W/(m K) at 8 K | 4.65 | 2.44e-8 × 8 / 4.2e-8 | yes |
| D-05 | Hall angles 0.17 and 0.04 | 0.17, 0.04 | 5/30; σxy = 5/(25 × 2.44e-8 × 8) = 1.0e6 against σxx 2.5e7 S/m | yes |
| C-09, C-11 | 20 K: κ_e 10.5, ratio 1.67, excess 7 W/(m K) | same | 2.44e-8 × 20 / 4.67e-8 = 10.45; 17.5/10.45 | yes |
| C-10 | exponent 1.8-2.2 | 1.8 (0.5-4 K), 2.1-2.4 (from 1.5-3 K to 4 K) | log-log slopes of ratio × L0 T/ρ | yes, given as 1.8-2.3 |
| B-07 | n = 1.5-2.4, T³ clearly worse in every range | no: n ≈ 3.0 over 3-8 K, 2.6-2.8 over 4-9 and 5-9 K | own digitization of Fig. 2f, fit of ρ0 + aT^n | no; every earlier range started at 1.5 K |

## 3. Quotations

All 46 claim texts were matched against the plain-text extraction: 43 exact, 1 as words only (C-10), 2 not found. B-02 (hyphenated caption line) and C-07 (sentence split by the Fig. 3 caption across pages) were read by hand and are verbatim. Other quotations in the prose were not checked one by one.

## 4. Consistency

`claims.json` was built from the registry and blocks with `build_claims.py`; the synthesis table was regenerated from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 | Same cryostat, in-situ calibration in T and H, smooth trend over many points; small-angle inelastic scattering can lower L/L0 | partly | answered with evidence: inelastic scattering weakens on cooling; Critical kept | — |
| E-01 | Near 8 K the heat far exceeds the electronic estimate, so neutral carriers do contribute; the paper says topological identification needs more work | no | verdict Unsupported to Partially Supported, Critical to Major | Fig. 3c and 4e at 8 K; Discussion p. 6. The narrower statement (some neutral carriage) survives; the Berry-curvature part does not |
| B-07 | "Approximate" T³ describes the data below the kink | no | verdict Contradicted to Partially Supported, Major to Minor | Fig. 2f, 3-8 K: T³ fits to about 0.003 µΩ cm; no headline claim rests on the exponent |
| C-10 | Only an "approximate" law, mentioned as empirical | no | severity Major to Minor (verdict kept) | Abstract and Discussion p. 6 rest the low-temperature case on the Lorenz ratio, not on κ ∝ T³ |
| C-09 | Electrons plus phonons give a ratio above one | no | severity Major to Minor (verdict kept) | Results p. 5, region IV; the conclusion about the carriers stands with a corrected number |
| E-04 | "Approximately follow" WF; phonons add | no | severity Major to Minor, confidence Medium | Results p. 5, region IV; no headline claim rests on unity there |
| C-11 | At high field the rise is weak; the excess need not be phonons | no | verdict Contradicted to Unsupported; Major kept | — |
| C-06 | A passing interpretation | no | severity Major to Minor | Abstract and Discussion p. 6 do not use the layer assignment |
| C-07 | "Modified" channels need not be neutral | partly: the next sentence says they are | claim text extended to include it; Major kept | — |
| E-05 | Both features are observed | partly | reasoning rewritten; Major kept | — |
| D-06 | Elastic electrons cannot give a negative ratio, and neutral carriers can | no | block rewritten to grant this; verdict and severity kept because σxy is not shown | — |
| C-03, E-03 | Ratios of 8.6 and 25 and their field dependence are far outside uncertainty | yes | none | — |
| C-04 | Tc is quoted as 8-10 K and the field dependence is magnetic | yes | none (summary now also gives the 9 K kink) | — |
| D-03, D-05, F-01 | Measured in one cryostat; a geometry factor cannot create the temperature dependence | yes: σxy absent, crystals differ | none | — |
| E-02 | Field dependence near Tc shows magnetic control | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "T³ clearly worse in every range" was an artefact of fit ranges | refitted and restated | group_B, synthesis | B-07, B-08, E-05 | B-07 yes |
| 2 | E-01 judged wholly unestablished although the review's own C-03 and C-11 imply non-electronic heat | narrowed form stated | group_E, synthesis | E-01 | yes |
| 3 | "Phonons negligible" called Contradicted although the excess is not shown to be phonons | Unsupported | group_C, synthesis | C-11 | yes |
| 4 | D-02 Contradicted on a loose phrase ("low temperatures") | Partially Supported, Cosmetic | group_D, synthesis | D-02 | yes |
| 5 | Severities above the rubric's tests | see defence pass | groups C, E | C-06, C-09, C-10, E-04 | no |
| 6 | D-06 listed multiband electrons as an alternative for a negative ratio in the elastic limit | removed | group_D | D-06 | no |
| 7 | C-07 omitted the sentence about charge-neutral carriers | added | registry, group_C | C-07 | no |
| 8 | Blocked-by listed where the claim also fails on its own | removed | groups B, C, D, E | B-08, C-06, C-07, D-06, E-01, E-05 | no |
| 9 | "Gapped-out antiferromagnet" misdescribed C-004; a typo | reworded | group_C | C-10 | no |
| 10 | C-011 access level | full text read | citations, ref_38, synthesis | E-06 | no |

Figure check: `figures/fig3c.png` is Fig. 3c of the paper, cropped; its caption and credit match.

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012, for the moment angles (A-03) and the note on site disorder (A-01). No Critical or Contradicted finding rests on it.
