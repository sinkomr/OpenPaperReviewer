# Verification log

Done in a fresh context: yes (a separate agent that did not write the review)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Heine et al., Nanomaterials 11, 675 (2021) | full_text | error: authors missing from the reference; weak supporting quotation | misattributed | authors added, quotation replaced; statement unchanged |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-009 (7 sources). The year of C-007 was added, a completion rather than an error. The record lookup gives 8 matches out of 8 after these changes.

How they were checked: C-001, C-005, C-006 and C-007 against the arXiv copies downloaded in the run (quotations located in the text; C-007 states a(SrTiO3) = 3.905 Å and the bulk YBCO a and b). C-002, C-003, C-004 and C-009 against abstracts re-read through OpenAlex in this phase; their full texts were not opened. Gross [51] is 1997 on the record, listed as 2002 in the paper. A review error outside the table was found: the paper cites [22] (Müller and Burkard) with [23] for BNT-YBCO lattice matching (p. 3), not for SrTiO3 being a quantum paraelectric, which cites [19-21].

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02 | ≈6.7 Ω; 0.27 mV at 40 µA | 6.7 Ω; 0.27 mV | 0.5 mV / 75 µA; 40 µA × 6.7 Ω | yes |
| C-02 | 19 mΩ; ratio about 350 | 18.8 mΩ; 356 | 1.5 µV / 80 µA; 6.7 / 0.0188 | yes |
| C-01 | hundreds of times 185 µΩ·cm | 540 | 100 mΩ·cm / 185 µΩ·cm | yes |
| C-05 | 0.26 G; 3.7 mT | 0.26 G; 3.7 mT | 2.07e-15 / 8.0e-11; 2.07e-15 / 5.6e-13 | yes |
| C-07 | 10⁻⁴⁰; 10⁻¹²⁶ | 1.6×10⁻⁴⁰; 10⁻¹²⁶ | exp(-2κd), 2κd = 91.6 and 290 | yes |
| D-02 | 101, 45, 32 GHz | 101, 45, 32 GHz | (1/2π)√(2eJd/ħε0εr), J = 5.85e6 A/m², d = 40 nm | yes |
| D-05, F-01 | 3.1 mV; Δ = 3.1 meV | 3.10 mV; 3.10 meV | h × 1.5 THz / 2e; hf/2 | yes |
| F-02 | 0.71, 0.58, 0.33; Eq. 13: 0.51, 0.16 | same; 0.52, 0.16 | Table 2 ratios; tanh(1.74√(Tc−T)/T) as printed on p. 28 | yes |
| G-01 | 9 and 27 meV; 0.34 | 9.1 and 27 meV; 0.34 | 3.5 kBT; 2.6 meV / (kB × 90 K) | yes |
| E-03 | Ic = 10⁴ P/εr µA | same | 10⁴ × 9 / 200 = 450 | yes |
| A-04 | 117 nm; ≈15 nm | 117 nm; 14.7 nm | 100 × 1.172 nm; 0.154 / 0.0105 (Cu Kα assumed) | yes |

Figure readings rechecked on the embedded images, enlarged where needed: Figs. 1c, 1e (scale bar ≈102 px, dark layer ≈104 px at twofold), 3a, 4a, 4b, 4c, 4f, 5 (zero current up to the first rise), 6b, 7, and the SI images on pp. 49, 50, 52-55. All readings behind Critical findings hold.

## 3. Quotations

All 44 claim texts were matched against the paper's text: 41 exact, 1 as words only (A-01), 2 not found by the script (B-02, B-05). B-02 was located by hand at p. 12 (split at a line-end hyphen) and B-05 in the abstract (split across the page 1 footnote). Both are verbatim.

## 4. Consistency

The synthesis headline table gave B-05 as "contradicted" while its block and Appendix A said Unsupported; the table now says not established. `claims.json` was built from the blocks and Appendix A matches it.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | SI Fig. S5 shows a sharp transition near 90 K | partly | answered with evidence: standalone sample, not the device layers | — |
| C-02 | SI V(I) on p. 53 shows a plateau | yes | none | — |
| C-04 | the figure does show a Fraunhofer shape; misalignment could modulate Ic | partly | answered: peak heights and SI map disagree; confidence stays Medium | — |
| C-07, C-08 | resonant tunnelling through local polar states | partly | answered: direct-tunnelling assumption stated; C-004 scope narrowed to SNS junctions | — |
| D-01, D-04 | Fig. 5 is interpreted as quasi-resonant locking; duty cycle is assumed | partly | answered: assumption stated, amplifier inferred from 1.3 mJ pulses (p. 44) | — |
| B-05 | values are given in text and Fig. 3 | yes | none | — |
| F-03 | σ1 does fall with temperature | yes | assumption stated | — |
| G-01 | the spectra are SIS-like (p. 31), where sharp edges can survive | no | answered: tungsten tip and Eq. 15 imply a normal electrode; caveat added; other grounds remain | — |
| H-02 | only "promising" is claimed | yes | none | — |
| A-02 | the text only "suggests" oriented growth | no | verdict lowered to Unsupported; severity kept, since the abstract states epitaxy without the hedge | p. 8, "suggests" |
| D-03 | Ic did not increase, and "slight suppression" is mentioned | no | verdict lowered to Partially Supported; severity lowered to Minor | Sec. 2.6, p. 25: the text reports no increase and a suppression; the 1.5 THz maximum is unaffected |
| G-03 | worded "likely", an offered explanation | no | severity lowered to Minor | Sec. 2.10, p. 33, "likely induces"; the conclusion (p. 34) does not restate charge accumulation, and the gap claim is judged under G-01 |
| G-04 | THz-on curves are narrower, which may mean a smaller gap | no | verdict lowered to Unsupported; severity kept | SI p. 55: narrower curves, but no gap edge from which a gap could be read |
| C-03 | p. 26 acknowledges a slight rise at 10-30 K | no | answered: the factor-two Ic difference and missing plateau remain | — |
| A-03 | a zero or height offset shifts XRD peaks | yes | none | — |
| A-07 | map panels could be mislabelled | yes | none | — |
| A-09 | the scale bar could be wrong | yes | none | — |
| A-10 | the SI states more than ten devices within ±10% | yes: no data shown | none | — |
| B-02 | STO appears only as a substrate reference | yes: a reference that fails bears on the fixture | none | — |
| B-03 | the peak agrees with Figs. 3b and 4f | yes: no method or temperature given | none | — |
| B-04 | the values may be from other loops | yes | none | — |
| C-05 | an arithmetic slip that leaves the pattern intact | yes: in-plane period and data still disagree; C-04 judged separately | none | — |
| C-06 | the map is illustrative of Fig. 4c | yes | none | — |
| D-02 | "close to" is loose wording | yes: the estimate is at least ten times lower | none | — |
| D-06 | the paper calls them Shapiro-like, not Shapiro steps (p. 26) | yes: no zero-voltage current remains | none | — |
| E-01 | the model is qualitative | yes: the claim is of predictive power | none | — |
| E-02 | Table S1 lists ranges consistent with literature | yes | none | — |
| E-03 | the caption may refer to another equation | yes | none | — |
| E-04 | Eq. 11 may be shorthand | yes: e × 5 mV cannot give 0.5 eV | none | — |
| F-01 | d-wave absorption need not show a sharp threshold | yes: the claim asserts one tied to pair breaking | none | — |
| F-02 | an unstated procedure was used | yes | none | — |
| F-05 | the hedged "potentially" follows | yes: no fit values | none | — |
| G-02 | agreement is visible in Fig. 7 | yes: finite gap at Tc | none | — |

All other Critical and Major findings were re-rated on the rubric's tests with no change.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [22] described as cited for SrTiO3 being a quantum paraelectric, and judged to support it | it is cited for BNT-YBCO lattice matching; citation verdict now Does not support | ref_22, 01, 02, group_B, 06, citations.json | B-02 | no |
| 2 | B-02 High confidence on an abstract-only source | Medium | group_B, 06 | B-02 | no (confidence) |
| 3 | A-02 and A-04 judged Contradicted on a basis that shows only absence of support | Unsupported | group_A, 06 | A-02, A-04 | yes |
| 4 | D-03 judged Contradicted although its literal statement holds | Partially Supported, Minor | group_D, 06 | D-03 | yes |
| 5 | G-04 judged Contradicted although the curves narrow under THz | Unsupported | group_G, 06 | G-04 | yes |
| 6 | G-03 Major for a hedged explanation | Minor | group_G, 06 | G-03 | severity |
| 7 | B-05 "contradicted" in the headline table | not established | 06 | B-05 | no (table error) |
| 8 | Physics statements lacked their assumptions (field geometry, transparency, duty cycle, two-fluid, thermal broadening) | assumptions stated | group_C, D, F, G, 05, 06 | C-04, C-07, D-01, F-03, G-01 | no |
| 9 | Delin and Kleinsasser scope stated as thick-barrier devices | SNS devices with metal or oxide-metal interlayers | group_C, 06 | C-07, C-08 | no |
| 10 | C-006 authors missing; C-007 year missing | added | citations.json, 06 | C-01 | no |
| 11 | Fig. 4b caption said the image was cropped; it is the unchanged embedded image | caption corrected | 06 | — | no |
| 12 | [12] citation verdict Contradicts, from an abstract only | Does not support | ref_12 | — | no |

Final sweep: no source is marked removed or unverified; the earlier description of [22] no longer appears in any phase file.

## 7. Outcome

Citation verification: all (every outside source the review relies on was opened; C-002, C-003, C-004 and C-009 as abstracts only).
Sources still unverified and the statements that rest on them: none in the citations table. The Josephson plasma, thermal-broadening, two-fluid and Shapiro statements rest on textbook relations for which no source was opened; most of the paper's own references were not opened.
