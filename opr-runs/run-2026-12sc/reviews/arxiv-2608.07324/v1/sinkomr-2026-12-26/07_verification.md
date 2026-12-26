# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review, not the reasoning that produced it; same model)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | arXiv:2508.19584, Table II | full_text | error | other (first author missing from the entry) | author added; status corrected |
| C-008 | Forero-Sandoval et al. 2021, Ref. [30] | none | could not open | | stays unverified; no finding rests on it |
| C-009 | Mints and Rakhmanov 1981, Ref. [3] | none | could not open | | stays unverified; no finding rests on it |
| C-010 | Publisher correction to Ref. [26] | none | could not open (record only) | | added as unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-006, C-007 (6 sources). Their quotations were matched against the copies on disk; C-002 matches apart from a page number inside the sentence. Ref. [15]'s Fig. 8 was re-read on a 300 dpi crop.

The paper's 45 references with DOIs were looked up again with the broken DOI of [26] repaired: 45 match. Two titles were not found in the reference string (the records for the DOIs of Refs. [17] and [34]; authors and year agree). The record of [26] carries a publisher correction, which Phase 1 had not reported.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 | −23.7 ± 0.9 mT/K | −23.7 ± 0.9 | linear fit, 33 points | yes |
| B-02, I-2 | 10 wt.%: +37 ± 3 (5.75–6.10 K); +4 ± 6 (band) | +36.5 ± 3.0; +4.2 ± 6.3 | linear fit | yes |
| B-02 | 25 wt.%: +5 ± 4 (band) | +6.2 ± 3.7 | one marker hidden at 5.70 K (about 48.2 mT, seen on a crop of Fig. 1) had been dropped | no, corrected |
| B-02, I-2 | 25 wt.%: +2 ± 3 (5.85–6.35 K) | +2.4 ± 3.0; +6.1 ± 3.2 (5.75–6.35 K); +9.7 ± 2.8 (5.65–6.35 K) | linear fit | yes; other windows added |
| B-03, B-05 | smoothed rises, 25 wt.% 6–14% | 7–13% (3, 5, 7 points: 13.0, 10.7, 7.4) | running mean with the added point | no, corrected |
| B-04 | +1.5 ± 1.1; −31 ± 5 | +1.5 ± 1.1; −30.7 ± 4.9 | linear fit | yes |
| B-06 | ratios 1.59–1.66 | 1.59, 1.66, 1.62 | mean 6.2–6.5 K over 32.5 mT | yes |
| B-06 (added) | about 1.3 against Fig. 8 of [15] | 52.9 / 39.5 = 1.34 | first-avalanche maximum-rate points 6.2–6.45 K read by eye | new |
| E-05 | about −11 mT/K in [15] | −11.5 (black), −11 (blue), +10.5 on the negative branch | end points of the fit lines | yes |
| E-03 | minimum 5.8 K, maximum 6.2–6.5 K, 1.5–9% | same | script, Hfing = 2.5–3 Had | yes; needs bracket 0.8, now said |
| E-04 | 125–500 W/(m²K) | 125–500 | n d jc E/(2T*): 50–80, 1e-4 m, 1.2e9, 1e-4–2.5e-4 V/m, 2.4 K | yes |
| D-03, D-04 | 1e4; 0.25 vol.%; 0.29 and 0.9 hc | 1.08e4; 0.25%; 0.29, 0.90 | gbr = 430·25e-12/1e-4; φκ/L/1.2e5 | yes |
| D-06 | 32 and 97 mJ/(mol K); 3e3 and 8–9e3 J/(m³K) | 32.4, 97.0; 2.7–3.0e3, 8.1–9.1e3 | βT³ and γT + βT³ at 6 K, 10.7–12 cm³ per mole of atoms | yes |
| D-01 | 2.4, 7.7, 23% | 2.4, 7.7, 22.6% | (1 + 2φ)/(1 − φ) | yes |
| E-02 | no interior maximum for h/hc ≤ 0.5 | same | scan script | yes |

## 3. Quotations

All 31 claim texts were matched against the plain-text extraction: 27 exact, 1 as words only (D-06, flattened superscripts), 3 not found (B-06, D-01, E-09). The four were checked by hand and differ only by line-break hyphenation or flattened exponents. The new quotations from Sec. III and the conclusion ("fall within this interval", "appears together with") are verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks, and the synthesis table rows were regenerated from it. No other differences were found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-08 (Critical) | control, Eq. (3) scan and braking argument leave only dynamic heat removal; the inference does not depend on how h is raised | partly | answered with evidence; adiabatic C(T) removed as an alternative, since the disk is the same in all series | — |
| D-03 | Sec. IV.A says the bridge density is unknown and asks what would be required | yes: the conclusion then calls it an estimate | none | — |
| A-03, B-02, B-03 | both rises exceed the 2–3 mT point scatter; two compositions | partly | answered with evidence; confidence High → Medium | — |
| C-03 | Sec. III gives both onsets and says they fall within the interval | no | verdict and severity kept (headline rule: the abstract's claim must be narrowed); confidence High → Medium | — |
| E-01 | the pure series, h/hc ≈ 0.01, measures Had for this disk and falls | no | verdict Unsupported → Partially Supported; severity Major → Minor; removed from Main problems | Sec. III (pure series falls); App. A (baselines matched to it). The exclusion of Eq. (3) structure uses the measured baseline, so it survives |
| E-03 | statement is about NbTi's dependences; (B1) reduces to Eq. (3), monotonic at h/hc ≈ 0.1; the counterexample assumes a falling Had | no | verdict Contradicted → Unsupported; confidence High → Medium; severity stays Major | App. B (first-order reduction), App. A (scan). The equations allow the shape but do not show it occurs |
| E-04 | slab forms, not (B1), apply; Ebg ≪ Ec excludes fingering | partly | verdict Unsupported → Partially Supported; severity stays Major | App. C, Eqs. (C1)–(C3): nucleation is not fingering. The uniform criterion and the role of h remain unshown |
| E-05 | the earlier pure series is also monotonic; silver lies above both | no | answered with evidence; kept Major | — |
| E-07 | T* is the same within scatter | yes | confidence High → Medium | — |
| E-09, F-01 | pure against filled layer on one disk | yes | none | — |
| F-03, F-04 | outlook statements | yes (no measured h) | none | — |

Also, though Minor: D-05 confidence High → Medium (the referent of "longer" could be read otherwise).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | hidden 25 wt.% marker missing from the digitized data | added; numbers updated | group_B, 00, data outside the repository | B-02, B-03, B-05 | no |
| 2 | 25 wt.% rise described only with a window excluding its low points | authors' own window added; wording adjusted | group_A, group_B, synthesis | A-03, B-02 | no |
| 3 | E-01 ignored the measured baseline; E-08 offered C(T) as an alternative for a same-disk comparison | see Defence pass | group_E, synthesis, 05 | E-01, E-08 | E-01 yes |
| 4 | E-03 stated as contradicted on illustrative parameters | restated | group_E, synthesis, 05, ref_7 | E-03 | yes |
| 5 | E-04 film formula applied without stating the authors' slab caveat; "below even the pure layer" too strong | restated | group_E, synthesis | E-04 | yes |
| 6 | factor 1.6 and the control contrast given without the earlier control | ratio about 1.3 added | group_B, group_E, synthesis | B-06, E-05 | no |
| 7 | "no notice" for the paper's references | correction notice on [26] reported | 01, synthesis, citations | none | no |
| 8 | C-005 entry without author | corrected | citations | D-06 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [30] (percolation threshold) and [3] (Mints–Rakhmanov framework), used only in the reference triage; the correction notice to [26], reported as existing and not read. No verdict rests on any of them.

Not verified: published versions of Refs. [7], [15], [28], [37]; the NbTi coefficients at their primary sources; Fig. 1 markers placed by eye; the literature search behind F-02.
