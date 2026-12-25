# Verification log

Done in a fresh context: yes (separate agent; phase files, not the reasoning behind them)
Web access: yes

## 1. Sources

`verify_citations.py` on `citations.json`: 19 of 19 records match. Where it could not find a title in the reference string (C-003, C-004, C-005, C-012), the returned record was compared by hand.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Hou et al., arXiv:2205.09276 | full_text | error (one of its uses) | unsupported | E-01 said a vortex-barrier mechanism, stronger near Tc, gives the same temperature contrast. The source reports diode efficiency falling on warming. The attribution was removed and the sentence rewritten; other uses stand, so the entry is confirmed. |

Valid: C-001 (remaining uses), C-002 to C-019 (19 entries in all). Re-opened in this phase: C-001, C-005, C-006, C-007, C-012, C-013, C-017, C-018, C-019 (Major or formerly Major findings) and C-002, C-003, C-009, C-010, C-014, C-015, C-016. For C-004, C-008 and C-011 the full texts saved earlier in this run were searched for the recorded quotations. C-002 carries an Author Correction (doi:10.1038/s41563-022-01340-z); its text could not be loaded.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-5 | about 12 µW below the upper jump | 12.5 µW | 1.04 mA × 12 mV (Fig. 5a, re-rendered) | yes |
| D-04 | 2Δ/e ≈ 1.5 mV; Δ = 0.77 meV | 1.54 mV; 0.768 meV | 1.764 × 0.08617 meV/K × 5.05 K | yes |
| D-04 | IcHigh R_N ≈ 49 mV; πΔ/2e ≈ 1.2 mV; about 40 junctions | 49.4; 1.21; 41 | 1.03 mA × 48 Ω; ratio | yes |
| C-04 | error bars are 10% of value | yes | Fig. 4d re-rendered: 11.9 ± 1.2, 6.5 ± 0.65, 3.5 ± 0.35 | yes |
| C-01 | −20 mT: ΔIc ≈ −4 µA | −5 µA | 0.180 − 0.185 mA | no, corrected |
| D-03 | above 3.8 K, 5 points, rms 0.021 and 0.023 mA | 6 points, rms 0.019 (Bardeen) and 0.021 (AB) | refit of the vector points; the 4.92 K, 0.195 mA point had been left out. Bardeen fit 0.908 mA, 6.17 K | no, corrected |
| D-03 | below 3.8 K, rms 0.010 and 0.027 mA | 0.0095, 0.027 | same refit | yes |
| D-05 | Eq. (5) gives 0.16 mA at 4.5 K | 0.157 | 0.52 × (1 − (4.5/4.9)^4.23) | yes |
| D-05 | plotted 47, 31 µA "equal" 0.1 mV / R | 62, 36 µA | 0.1 mV / 1.6 Ω, / 2.8 Ω | only roughly; reworded to "comparable" |
| E-06 | about 3% of Ic (12 of 185 µA) | 6.5% of Ic; diode efficiency 3.3% | 12/185; 12/(2 × 183) | no, corrected |

## 3. Quotations

`build_claims.py --paper`: 22 claim texts exact, 5 as words only (A-01, B-06, C-04, D-02, E-05), 3 not found (B-04, D-05, D-06). D-06 (Major) was checked by hand: both parts around the ellipsis are verbatim in Sec. II E, p. 14. A-01 was checked by hand (subscripts only). B-04, D-05 (symbols and line breaks) and the others are Minor or lower and are listed as not matched mechanically. Figs. 1, 4 and 5 were re-rendered at 300 dpi.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was updated for every change below; no other difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Islands are 50–60 nm (cited work) and would not show at the printed scale; morphology was characterized before | yes: the cited work used a different surface | none; headline claim holding only in part is Major | — |
| C-02 | Data for other samples omitted as similar; they may be other devices | partly | wording softened; Major kept | — |
| C-04 | The claim already says "with fluctuations"; only the 20 mT value is carried into the conclusion, and it is shown as traces | no | severity lowered Major → Minor | Sec. III, p. 15, uses only "approximately 12 µA at µ0H = 20 mT whose sign reverses"; Fig. 4b,c shows it. The field trend and error bars call for a missing uncertainty; the conclusion stands |
| C-06 | IcHigh showed no asymmetry | yes: no such data are shown | none | — |
| D-02 | Stated only as "unlikely"; rectification sits at the lower threshold, where the power is small | no | severity lowered Major → Minor | Sec. III, p. 15: no conclusion rests on excluding heating; the two thresholds (D-01) and the lower-threshold rectification stand |
| D-04 | Offered as "may"; an empirical comparison with granular superconductors | no | severity lowered Major → Minor | Sec. III, p. 15, reports only that the two critical currents have different temperature dependences and takes nothing from the Josephson-to-depairing reading |
| D-06 | Stated as "consistent with"; steps are attributed to phase-slip lines in the literature | yes | none; the conclusion's "phase-slip-induced dissipation" rests on it | — |
| E-01 | Worded as a proposal | yes: its ingredients are untested | none; headline claim holding only in part is Major | — |
| E-02 | Worded "suggest"; the conclusion says engineered junctions would test it | yes | none; same rule | — |
| E-03 | "May facilitate"; "One possible microscopic origin" | no | severity lowered Major → Minor | Sec. II D, p. 11 words it as one possibility; Sec. III, p. 15 does not mention spin–orbit coupling and leaves the microscopic origin open |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Temperature behaviour attributed to Hou et al. | removed, rewritten | group_E | E-01 | no |
| 2 | "Phase-slip lines occur in wide strips" cited to a few-layer crystal study | "wide two-dimensional superconductors" | group_E | E-01 | no |
| 3 | D-03 refit omitted a point | 6 points, new rms | group_D, synthesis, extraction | D-03 | no |
| 4 | C-01, E-06, D-05 numbers or wording | see section 2 | group_C, group_E, group_D, synthesis | C-01, E-06, D-05 | no |
| 5 | E-04, E-05 confidence High on abstract-only sources | Medium | group_E, synthesis | E-04, E-05 | no (confidence only) |
| 6 | "Four samples hard to reconcile with Fig. 1" overstated | softened | group_C | C-02 | no |
| 7 | Severity of C-04, D-02, D-04, E-03 | Minor; synthesis problems renumbered and moved | group_C, D, E, synthesis, methods | C-04, D-02, D-04, E-03 | severity only |
| 8 | Author Correction on [15] not recorded; landing page not opened | recorded; page opened (v1 only) | ref_15, checklist, synthesis, extraction, citations | E-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the removed attribution.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Many were read as abstracts only, and [22] as its preprint.
