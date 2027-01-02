# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and outputs, not the reasoning that produced them)
Web access: yes

## 1. Sources

Records were looked up with `verify_citations.py`: 6 match, 1 has no identifier (the textbook). C-001 and C-002 were reopened from the copies read in Phase 4 and their quotations and values (1.32, 3.09, 4.42 MPa; 2.71 kPa/°C, SE 0.74, in shear modulus; 30-60% silica in the base) confirmed.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Huang et al. 2017, ref [12] | metadata | could not open | — | kept as unverified; the DiVA portal is not allowed by the network settings; F-03 stays Cannot Evaluate |
| C-004 | Majhi et al. 2026, ref [40] | metadata | could not open | — | publisher HTTP 503 again; a different 2023 preprint found by search was not used; A-02 stays Cannot Evaluate |
| C-005 | Rubinstein and Colby 2003, ref [47] | none | could not open | — | search logged; no verdict rests on it |
| C-007 | Correction to ref [25] | metadata | could not open | — | added to the table (it was cited without an entry); statement limited to the Crossref record |

C-006 (McKenna, ref [48]), recorded as unreadable in Phase 4, was opened in this phase as the IOP accepted manuscript. It takes the energetic contribution as negligible for the ideal network and reports about 0.13-0.23 for natural rubber; it does not show temperature independence for filled networks.

Valid: C-001, C-002, C-006 (3 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04 | 3.8 nm pure | 3.76 nm | 0.164 × √(6.8 × 1.03e6 × 6.022e23 / 1.079e26 / 74.15) | yes |
| C-04 | length 0.29 nm, ρ 1.05 reproduces Fig. 3b | 6.72 (pure), 4.97 nm (6.54%) | same formula | yes |
| D-06 | 1/q* = 2.70 nm; ratio π | 8.4 / 2.70 = 3.11 | Fig. 4c, 4d read at 350 dpi | yes |
| F-04 | repeat units 8.4 nm^-3 | 8.37 | 1.03e6 × 6.022e23 / 74.15 | yes |
| F-04, F-07 | ζphase 24.6 (SiO2 0.2%) | 24.6 | (0.157 − 0.998 × 0.108) / 0.002; Fig. 6 reads 25 | yes |
| F-06 | ±4.5 nm^-3 at 0.2% | 4.5 | 0.009 / 0.002 | yes |
| F-07 | "more than tenfold" | silica 19 (25/1.3) or 6 (8.3/1.3); titania 5 (10/1.9) | Fig. 6 | no: corrected |
| E-06 | 59% entropic at 6.54% | 59.5% | 2.29 / 3.85 | yes |
| E-05 | EU/E 0.21, 0.28, 0.41; TiO2 0.26 | same; pure 0.25 | Fig. 5c / Fig. 1c, 2b | yes; pure value added |
| B-06 | about 8 kPa/°C in E | 8.13 | 3 × 2.71 | yes |
| B-07, E-02 | pure ES/E 0.75 | 0.75 | 300 × 4.47 / 1790 | yes |
| A-03 | 7.01% at 15 wt% SiO2; 6.54% with 1.05, 2.65 | 7.01; 6.54 | φ = (w/ρs)/(w/ρs + (1−w)/ρP) | yes |
| F-01 | 142 and 23 nm | 142, 22.7 | Eq. 8 | yes |
| E-01 | slopes 9 and 15 MPa nm^3 (SiO2) | 9.0, 14.4 | ΔE/Δζe | yes |

Figure values behind Major findings (Figs. 3, 4, 5, 6) were checked on page renders at 350 dpi.

## 3. Quotations

All 40 claim texts were compared with the paper's text: 22 matched exactly, 6 as words only and 12 not by the script. The 18 inexact ones were compared by hand or by longest-match alignment; differences were symbols, line-break hyphens and a page break (D-05), except D-06, which dropped the word "the" and was corrected. Eq. 9 was located on p. 6 in places; it is on p. 5.

## 4. Consistency

`build_claims.py` reported no disagreement between blocks and registry. `claims.json` was rebuilt from them, and the synthesis appendix was brought to the same severities.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 | E rises linearly as rubber theory expects, with 10 min equilibration at each hold | partly; equilibration is thermal, not a reversibility test | none | — |
| B-07 | Eq. 4 is standard thermodynamics | yes | none | — |
| C-04 | every conclusion about mesh size concerns its decrease and plateau, which a constant factor leaves unchanged | no | severity lowered Major to Minor | Conclusions, p. 7 ("decrease of the network mesh size towards a plateau"); Eq. 7, p. 4: the length is a common prefactor |
| C-05 | the claim concerns ζe and ξe, which do overlap | yes; the interphase origin remains untested | none | — |
| D-03 | the transition is seen in both fillers | yes; titania data not shown and particle signal dominates | none | — |
| D-05 | the filled peaks lie above the pure one | yes | none | — |
| D-06 | a text slip: the figure uses π/q* consistently | no | severity lowered Major to Minor | Fig. 4d and Conclusions, p. 7: the trend does not depend on the constant |
| D-07 | an explanatory aside about an offset | no | severity lowered Major to Minor | Results, p. 5, the next sentence, and Conclusions, p. 7: the confirmation claimed is of the trend |
| D-08 | the trend, not the absolute scale, is claimed | yes; four points, none in the steep range | none | — |
| E-06 | the body and abstract say only that enthalpic parts grow | no | severity lowered Major to Minor | Results, p. 5 ("enthalpy-reinforced mechanical response at high loading"); Abstract: the narrower statement is already the paper's |
| F-04 | ζphase absorbs the interphase-to-core volume factor (pp. 5-6) | yes; the Conclusions drop the caveat | answered with evidence | — |
| F-05 | the two series agree over the common range | yes, narrowed | wording corrected | — |
| F-06 | three of the four large-separation points agree within bars | no | answered with evidence; verdict kept | — |
| F-07 | silica falls from 25 to 1.3 | yes; titania falls only about fivefold | narrower statement corrected | — |
| F-08, F-09 | stated as indications consistent with the trend | yes | none | — |
| F-10 | a first-order model, so described | yes; no tested prediction | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E(T) was called a heating run; the paper gives no temperature order | order and specimen reuse stated as not reported | group_B, group_E, 06 | B-06, B-07, E-02 | no |
| 2 | Severity Major where every conclusion stands | Minor; moved to section 4 of the synthesis and Major issues renumbered | group_C, D, E; 06 | C-04, D-06, D-07, E-06 | no (severity only) |
| 3 | "Falls more than tenfold" not true of titania | about fivefold in titania, 6 to 20-fold in silica | group_F, 06 | F-07 | no |
| 4 | Collapse said to fail at large separation; plateau reply not addressed | "not shown"; reply answered | group_F, 06 | F-05, F-06 | no |
| 5 | Pure-PDMS enthalpic share not mentioned | added | group_E, 06 | E-05 | no |
| 6 | [48] recorded as unreadable | read; reference file and table updated | ref_48, citations, 06 | none | no |
| 7 | Correction notice to [25] cited without a table entry | C-007 added | citations, 06 | none | no |
| 8 | D-06 quotation not verbatim; Eq. 9 page | corrected | registry, group_D, group_F | D-06, F-04, F-10 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [12] (C-003): the 80-100 nm interphase size (F-03, Cannot Evaluate). [40] (C-004): dispersion by EDS (A-02, Cannot Evaluate). [47] (C-005): no verdict rests on it. Correction to [25] (C-007): only the existence of the notice. No Critical or Major finding and no Contradicted verdict rests on an unverified source.
