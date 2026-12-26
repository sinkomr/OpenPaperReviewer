# Verification log

Done in a fresh context: yes (a separate agent with the phase files, paper and sources, not the reasoning behind the review)
Web access: yes (the record lookup was run online; quotations were compared with the source copies downloaded earlier in this run)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-019 | Zheng et al., Mater. Today 51, 586 (2021), ref. [31] | metadata | could not open | — | kept as unverified; no verdict rests on it |
| C-020 | Ivanova et al., ref. [24] | metadata | could not open | — | entry added (it was cited in A-05 without one); only its title is relied on |
| C-021 | Doi and Tazuke, ref. [11] | metadata | could not open | — | kept as unverified; G-05 stays Cannot Evaluate |
| C-022 | Shen et al., ref. [7] | metadata | could not open | — | entry added; only its title is relied on |
| C-023 | Shee et al., ref. [52] | metadata | could not open | — | entry added; only the journal/DOI mismatch is stated |

Valid: C-001 to C-018 (18 sources). The record lookup on the 20 entries then carrying a DOI (before C-020, C-022 and C-023 were added from the paper's DOI list) gave 20 matches. Quotations for C-001, C-002, C-003, C-004, C-005, C-007, C-012 and C-008 were compared with the downloaded copies; the abstract-only quotations (C-009 to C-011, C-013 to C-018) were taken as recorded in Phase 4.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, χab and χc | ab ≈ 3 or more times c at 2 K | yes | Fig. 2a,b: 0.85–1.0 against 0.2–0.3; pixel readings at 31.5 K: 0.24 and 0.22; at 50 K: 0.093 and 0.094 | yes at 2 K; the near-equality above Tf was missing and is now stated |
| B-02, demagnetization | 4πχ/V_mol below 0.1 | 0.03 (c) to 0.12 (ab) | 4π × 1.0 / 104 cm³/mol | corrected to "about 0.1 or less" |
| E-02, σxx and σA | 147 and 0.012 Ω⁻¹ cm⁻¹ | 147; 0.012 | 1/6.8×10⁻³; 0.55×10⁻⁶/(6.8×10⁻³)² | yes |
| E-02, ratio to Cu1−xZnxCr2Se4 | 40–80 times | about 40–80 | 0.4/0.01 to 0.8/0.01 (Fig. 4c) | yes |
| C-07, attempt frequency | 3.6×10²⁰ Hz | 3.5×10²⁰ | ln f0 = 6.80 + 1182 K × 0.03427 K⁻¹ = 47.3 | yes |
| C-01, AC maxima and minima | 31.0, 28.3, 28.7, 29.0 K; 31.4–35.4 K | same | vector paths of Fig. 2d,e | yes |
| D-07, temperature spacing | 13–17 K | 13–15 K | points at 2, 15, 30, 45, 60 K | corrected |
| A-02, c | 12.07 Å | 12.07 Å | (008) at 61.4°: 8 × 1.54056/(2 sin 30.7°) | yes |
| C-05, Mydosh parameter | 0.056 | 0.056 | 0.88/(28.30 × 0.556) | yes |
| D-02, Eq. (1) | 7.16, 7.56, 7.53; offset about 0.10 | 7.163, 7.564, 7.531; 0.096, 0.093, 0.093 | direct evaluation at 2, 10, 30 K | yes |
| F-04, host γ per Nb3S6 | about 55 | 55.2 | 3 × 18.4 | yes |

## 3. Quotations

All 49 claim texts were matched against the paper's text by `build_claims.py`: 35 exact, 9 as words only (A-01, A-03, A-04, A-05, B-04, C-04, C-05, F-03, G-02; numbers agree on reading), 5 not found (C-08, E-02, E-04, E-06, G-05), where equations or superscripts interrupt the extracted lines; all five were checked by eye against the text and are verbatim.

## 4. Consistency

`claims.json` was built from the registry and the blocks; the script reports no problems. The synthesis table was edited to match the changed blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | A cusp and downturn of χ only along c is how moments ordering or freezing along c show up; a larger perpendicular susceptibility is then expected, and above Tf the two directions are nearly equal | no | verdict lowered (Contradicted to Partially Supported), severity Critical to Major, confidence High to Medium | p. 3 and Fig. 2b: χc turns down at Tf while Fig. 2a has no feature there. The c-axis anomaly stands; "easy axis" still needs qualification because of the 2 K response |
| F-02 | The anomaly is "small" and sits on a broad field-sensitive excess that glassy spins could give; the figure is not inconsistent with a glass | partly | verdict lowered (Contradicted to Unsupported); severity unchanged | Fig. 4d: excess of the 0 T over the 5 T curve from about 20 K, besides the shoulder near 31 K. The data do not exclude a glass, but do not evidence one |
| C-03, C-04 | DC cusp, irreversibility in both directions (large for H ∥ ab) and frequency-dependent AC response together indicate a glass; the Conclusion says "suggests" | partly | answered with evidence (the H ∥ ab splitting opens well below Tf; added to I-1) | — ; the Abstract says "confirm" |
| E-02 | The figure's region is labelled side jump and the point lies in it | yes | none | — |
| E-03 | The two-temperature scaling removes skew scattering and the regime plot removes intrinsic | yes | none | — |
| A-06 | EPMA and ICP-MS were done | yes | none | — |
| B-05 | The splitting is large for H ∥ ab | no | answered with evidence | — |
| C-01 | The χ″ extremum shifts clearly and monotonically | yes | none | — |
| C-07 | The barrier is only a phenomenological parameter | yes | none | — |
| D-03, D-06 | The fits describe the data well | yes | none | — |
| D-07 | The A2 curve for H ∥ c changes shape near Tf | yes | none | — |
| D-10, D-12 | These are interpretations in the discussion, not measurements | yes | none (D-10 no longer blocked by B-02) | — |
| D-11 | The statement is hedged ("likely") and anisotropy is visible in the DC data | no | severity lowered to Minor | p. 6 ("likely uniaxial") and Fig. 2a,b; no Abstract sentence builds on it |
| E-01, E-06 | The 2 K nonlinearity is plain and the 45 K inset is linear | yes | none | — |
| E-05 | The fit may use field-dependent data | yes | none | — |
| F-04 | 77.65 is large beside simple metals, and the sentence says only "moderately heavy" | partly | answered with evidence (per-atom value added); severity lowered to Minor | Abstract and Conclusion (pp. 1, 6) do not use the heavy-mass reading; every conclusion stands without it |
| G-01, G-03 | The phenomena are observed; anisotropy and coercivity are shown | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 judged Contradicted on the larger in-plane response, without weighing that the c-axis downturn is what c-axis moments give | rewritten; synthesis summary, main problems, next steps and tables updated | group_B, 05, 06, claims.json | B-02, D-10, D-11 | yes |
| 2 | F-02 judged Contradicted although the data do not exclude a glass; anomaly described only as a localized step | rewritten, broad excess added | group_F, 05, 06, claims.json | F-02 | yes |
| 3 | H ∥ ab ZFC/FC splitting omitted from the glass discussion | added | group_B, 06 | B-05, C-03 | no |
| 4 | D-11 and F-04 severities too high | lowered to Minor | group_D, group_F, 06, claims.json | D-11, F-04 | severity only |
| 5 | Wording: sixtyfold peak growth lacked its baseline; "background-dominated" overstated; "13–17 K"; demagnetization bound; GdPtBi omitted from the neighbouring series | corrected | group_C, group_B, group_D, group_E, 06 | C-03, D-07, B-02, E-02 | no |
| 6 | Refs. [24], [7], [52] cited without table entries; C-002 quotation did not state the dirty-regime law it is used for | entries added; quotation replaced from the same copy | citations.json, 06, ref_24, group_A | A-05, E-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-019 (ref. [31] has a title unrelated to its sentence), C-020 (ref. [24] concerns cobalt complexes by its title; A-05), C-021 (ref. [11] reports spin-glass phases by its title; G-05), C-022 (title of ref. [7]), C-023 (journal/DOI mismatch of ref. [52]). No Critical finding or Contradicted verdict rests on them.
