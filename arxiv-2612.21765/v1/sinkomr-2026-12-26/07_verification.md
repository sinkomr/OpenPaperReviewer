# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning behind them)
Web access: yes

## 1. Sources

Record lookup on `citations.json` (Crossref, arXiv): 10 matches; 5 mismatches that were only a missing year in the reference text (C-006, C-007, C-009, C-010, C-011), now added. No entry was misattributed. C-008's journal reference was confirmed by a DOI lookup (10.1103/PhysRevB.84.214414). Quotations were compared with the copies read in Phase 4.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Ivek et al., Nanomaterials 15, 784 | full_text | error: review gave "nanocrystalline, 30 nm crystallites" and left out the source's few-µm grain size | other | A-04 text and synthesis now give both; verdict stands |
| C-003 | Kim et al., PRL 88, 167204 | full_text | error: review left out that the gap recovers a BCS form at x = 0.60 and 0.67 | other | D-05, D-07, synthesis and ref_43 corrected; D-07 re-judged |
| C-004 | Pissas et al., PRB 107, 035110 | metadata | could not open | — | stays unverified; synthesis marks the C-10 remark |

Valid: C-001, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015 (12 sources). C-013 was re-read: it reports a density of states that vanishes toward E_F (soft gap) with a modified hopping law, and the review's wording was made to say that.

The record check of the paper's own 45 DOI references (Phase 1) was not repeated.

## 2. Numbers

The digitisation and re-fit scripts were re-run; a sensitivity test was added.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-2, D-05 | Δ = 390 K over 170–300 K | 390 K (150–300: 408; 200–300: 382) | linear fit of ln ρ against 1/T | yes |
| I-2 | 2Δ of 1200–1500 K, 35–100 K | 1190–1502 K | 2T ln(ρ_act/1.45e-3 Ω cm) | yes |
| I-2, D-03 | factor 3 in ρ0 moves 2Δ by 180 K at 80 K | 176 K | 2 × 80 × ln 3 | yes |
| D-03, D-05 (new) | excess 30, 320, 710 K at 150, 123, 80–100 K | 29, 324, 712–721 K | total 2Δ minus 780 K | added |
| D-03 (new) | excess-gap form rms 0.049 (35–110 K), 0.17 (20–123 K); paper form 0.056, 0.086 | as stated | least squares in ln ρ, exponent 1/4 | added |
| D-02, I-3 | rms 0.016–0.029 for four exponents | 0.0164, 0.0176, 0.0202, 0.0293 | 20.5–28 K fits | yes |
| C-03, I-7 | 42, 76, 75, 92 % | 41.6, 76.5, 75.2, 92.2 % | (M_sat + 7x)/(3 + x) | yes |
| C-08 | about 0.0008 (log10), 0.0003 (ln) | 8 × 10⁻⁴, 3.4 × 10⁻⁴ | marker positions re-read: 137.65, 137.75, 137.81 K | yes |
| D-06 | ratios 6.9–7.7 | 6.94, 7.14, 7.07, 7.15, 7.22, 7.67 | Table S7 | yes |
| I-6 | cooling and warming peak heights differ almost threefold | 1.85/0.65 = 2.8 | Fig. 5(d) | yes |
| D-04 | points at 21–28 K lie 50–200 K below the fits | scattered; some near the fit, some about 100 K below | Fig. 6(b) | no; corrected |

## 3. Quotations

All 39 claim texts were matched against `plain.txt`: 33 exact, 1 as words only (D-06), 5 not found (A-03, C-02, C-05, D-03, D-04). Those six were checked by hand: each is in the paper at the stated place, split by hyphenation, a page break or a figure caption.

## 4. Consistency

Before this phase's changes no difference was noted between blocks, synthesis table and `claims.json`. After them `claims.json` was rebuilt from the registry and blocks, and both synthesis appendices were regenerated from the two JSON files.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 (was Critical) | Activation above T_CO is a separate background; the excess over it is the gap, and it switches on at the transition | no | verdict Unsupported → Partially Supported; severity lowered to Major; confidence Medium | Fig. 2 top inset (p. 2): d ln ρ/d(1/T) rises sharply at the transition; the excess over the 170–300 K law vanishes near 150 K. Additional activation at the transition survives; size and identity do not |
| E-01 (was Critical) | The activation energy jumps at the ordering transition, so tying the activated channel to that order is natural | no | verdict Unsupported → Partially Supported; severity lowered to Major | Fig. 2 top inset and Fig. 6(b): the extra activation is tied to the transition. Charge-order identity and the whole-channel assignment remain unshown (B-02) |
| E-02 | Best fit is 3D VRH, and the field dependence of T0 shows spin disorder | partly | answered with evidence; confidence Medium | — |
| E-03 | A disordered doped insulator with an ordering gap is Mott-Anderson by construction; the paper says "point strongly" and calls for local probes | partly | answered with evidence; severity kept (localized states at E_F not shown); confidence Medium | — |
| F-03 | The abstract's ranking is the authors' judgement; the conclusion says "one of the strongest" | yes, I-1 | none | — |
| D-02 | The claim says only that α = 1/4 fitted best, and the review's own re-fit agrees | no | verdict Unsupported → Partially Supported; severity kept (3D VRH not identified) | — |
| D-03 | Fig. S6 shows the shape even without the second channel; another construction also gives it | partly | answered with evidence (excess-gap test added) | — |
| D-07 (was Minor) | The claim cites only the size of the ratio, which the source reports | no | verdict Partially Supported → Supported | p. 5 and C-003: ratio as large as 30 at x ≈ 0.5 |
| D-04 (was Contradicted, Minor) | Fig. 6(b) does show points down to about 21 K | no | verdict → Partially Supported; severity kept Minor | — |
| D-01 | Two channels are needed to keep a mean-field shape, which theory expects | yes | none | — |
| D-08 | Field lowers low-T resistivity whatever the fit | yes | none | — |
| A-04 | Micrometre grains; the claim is hedged "if present" | yes (C-002 wording corrected) | none | — |
| B-02 | Derivative peak with hysteresis is the accepted CO fingerprint | yes | none | — |
| B-07, B-08 | No constant law can span 20–300 K; theory expects Arrhenius behaviour from a gap | yes | none | — |
| C-03 | The paper calls the estimate crude; antiparallel Gd gives an implausible 92 % at x = 0.20 | partly | answered: fraction undetermined, 92 % not offered as an estimate. Severity kept because later conclusions use the value | — |
| C-05 | AFM order is expected at this doping | partly | answered in I-5; verdict kept (not shown by these data) | — |
| C-07, C-09 | Peak, frequency shift and third harmonic are the usual glass signs | yes | none | — |
| E-04 | Percolation is argued in Ref. [30] | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 took no account of the excess over the high-T law | Re-judged; test added | group_D, synthesis | D-05 | yes |
| 2 | E-01 judged with no narrower form | Re-judged | group_E, synthesis | E-01, E-03 (blocked-by now E-02) | yes (E-01) |
| 3 | D-02 judged Unsupported although its ranking reproduces | Re-judged | group_D | D-02 | yes |
| 4 | D-04 misread the low-T points | Text and verdict corrected | group_D, synthesis | D-04 | yes |
| 5 | C-003 half-reported | BCS recovery added | group_D, ref_43, synthesis, citations | D-05, D-07 | yes (D-07) |
| 6 | C-002 half-reported | Grain size added | group_A, synthesis, citations | A-04 | no |
| 7 | C-013 wording implied no states near E_F | Says density vanishes toward E_F with a modified hopping law | group_E, synthesis | E-02 | no |
| 8 | Unverified C-004 not marked in synthesis | Marked | synthesis | C-10 | no |
| 9 | Issue headings and headline table followed old severities | I-1 and I-2 rebuilt; D-05 and E-01 now "established in part" | synthesis | E-02, E-03, F-03, D-05, D-03, E-01 | — |
| 10 | Year missing in five preprint references | Added | citations, synthesis | — | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the two half-reported statements. No source is marked nonexistent or removed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (the remark under C-10 that the cited neutron study covers other compositions). Of the paper's own references, [36] could not be read and [37], [44]–[48] were not opened; no verdict rests on their content. Also not verified: the preprint versions read in place of published ones, and the digitised-curve analysis against raw data, which were not available.
