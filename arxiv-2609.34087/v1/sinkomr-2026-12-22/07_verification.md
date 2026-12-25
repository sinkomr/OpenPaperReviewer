# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error or could not be opened. Valid: C-001 to C-020 (20 sources).

Record lookup: 17 of 19 matched; the two mismatches are preprint/journal differences (C-003: arXiv 2008, journal 2009; C-017: the arXiv preprint carries a different title and links to the cited APL article, doi:10.1063/1.4866461). Supporting quotations were matched against the downloaded full texts (C-001, C-003 to C-007, C-017) or the publisher/OpenAlex abstracts (abstract-level sources). The quotations for C-001 (column layout had joined two fragments) and C-017 (too short to support the statement) were replaced with verbatim ones. C-020, the notice on ref. 1 recorded in Phase 1, was missing from the table and was added.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, I-1 | rms 5.6 with 21 nm projection, 27 without | 5.6, 26.9 | reran the fit; inputs checked against Fig. 6c. Without projection: 20, 15, 10 at σ = 4, 5, 6 nm | yes; dependence on probe width added |
| E-02, Topic 1 | projection 18-24 nm | 17.9-23.9 | 170 nm × tan 6-8° | yes |
| B-02, I-1 | residual up to 70 kV/cm at 30 nm and more into LSMO | about 30-60 kV/cm from 15 to 60 nm | Fig. 6a at 600 dpi | no; corrected |
| A-05 | dV/dI ≈ 1.4 MΩ; 1.3 V across Rs | 1.41 MΩ; 1.33 V | Fig. 2c at 600 dpi; 0.27 V/(6.0 × 3.2e-8 A) | yes |
| B-03 | EBIC fraction 0.15-0.3 from current division | at least about 0.5 | Fig. 2c gives r_j + Rs ≈ 2.9 MΩ at +1 V (slope 10.9 A cm⁻² V⁻¹); Rs ≤ 1.4 MΩ; fraction r_j/(r_j+Rs) | no; verdict revised |
| E-07 | 35 nm, 390 kV/cm, slope ratio 1.26 (2.0), rms 19-28 | 34.6, 392, 1.26 (2.04), 19.2-27.7 | reran; constants checked against C-001 | yes |
| E-01 | rms 12 (triangle) against 5.6 | 12.0, 5.6 | reran | yes |
| Sec. 2, D-01 | slope -0.94 ± 0.03; Vbi 0.67 ± 0.06 (fixed), 0.73 (free) | same | reran; inputs match Fig. 6b | yes |
| D-04 | intercept 31 ± 10 nm (5d), 47 ± 10 nm (5c peaks) | same | reran; inputs match Fig. 5c-d | yes |

## 3. Quotations

34 claim texts compared with the text extraction. The script matched 13; the other 21 fail because the extraction drops ligatures. A match ignoring the dropped letters left C-04, D-02, E-07 and F-01, checked by hand in the text: verbatim.

## 4. Consistency

No differences between the scrutiny blocks and the synthesis table before this phase; `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 (Critical) | The tilt need not incline the interface; the ideal model with probe convolution misses the LSMO signal; a zero-LSMO-field fit needs an implausibly high interface field (about 690 kV/cm) | partly | answered with evidence; reply and probe-width dependence added. Kept: the tilt axis is not stated, and the bias-dependent background is a second open explanation | — |
| E-03 | The dead layer is only offered as "may be" | yes | none | — |
| B-02 | Residual is "almost zero" (under 10% of the peak) | yes | kept; range corrected. The LSMO-side conclusion needs the control | — |
| B-03 | The reference rests on EBIC and CoMx saturation, stated as an assumption; shunting is too weak to remove the signal | no | verdict raised to Supported (was Partially Supported, Major) | Sec. 2.4a, p.9-10 (stated assumption); Fig. 3b/5a (saturation); Fig. 2c (bounds the current divider). The reference is near flat band |
| A-05 | Rs is a fit detail; the lamella rectifies and the field maps do not use it | no | severity Major to Minor; verdict unchanged | Sec. 2.1, p.6 and Fig. 2c (operational junction); Sec. 2.4c, p.12 (Rs neglected in reverse bias; Vbi from Fig. 6b). No conclusion depends on 3.4 MΩ |
| D-01 | Fig. 6b slope test validates the scale | yes | none; local profile still has no uncertainty | — |
| D-02 | The paper states the 10 nm probe and models it | yes | none; the title and p.4 still claim nanometre resolution, and the tilt is not modelled | — |
| E-04 | The paper says the solution may not be unique | partly | none; "reliably fitted" is still claimed without parameters or uncertainties | — |
| E-05 | Field-dependent permittivity departs from the textbook model | yes | none | — |
| E-07 | Sec. 2.4c proposes field-dependent εr | yes | none; the fit contains no εr | — |
| F-02 | One lamella suffices to show the method | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Current-divider estimate used n = 2.7 and Rs up to 3.4 MΩ, inconsistent with the slope of Fig. 2c | Bounded from the measured slope; finding I-5 removed | group_B, 05, 06 | B-03 | yes: Partially Supported/Major to Supported |
| 2 | A-05 rated Major although no conclusion rests on Rs | Minor; moved from main problems to minor points | group_A, 06 | A-05 | severity only |
| 3 | LSMO residual overstated | about 30-60 kV/cm | 00, group_B, 05, 06 | B-02, E-02 | no |
| 4 | Tilt-fit dependence on probe width understated | Added misfit at 4-6 nm and the required interface field | group_E, 05, 06 | E-02 | no |
| 5 | Two source quotations weak or joined; one source absent from table | Replaced; C-020 added | citations.json, 06 | none | no |
| 6 | Verification line said partial although every source was opened | all | 06, run.json | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified: none. Several were read as abstracts only (see `citations.json`).
