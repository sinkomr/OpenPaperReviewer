# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source is an error. Could not open (or record only): C-004, C-006, C-007, C-008, C-009.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Evans et al. 1987 | metadata | could not open | | kept as unverified; no verdict rests on it |
| C-006 | Matsuo et al. 2007 | metadata | could not open | | B-07 and E-03 stay Cannot Evaluate |
| C-007 | Paul et al. 2025 (Adv. Energy Mater.) | metadata | could not open | | B-13 stays Cannot Evaluate |
| C-008 | Stejskal and Tanner 1965 | metadata | could not open | | method reference only |
| C-009 | Henkelman et al. 2000 | metadata | could not open | | method reference only |

Valid: C-001, C-002, C-003, C-005 (4 sources). `verify_citations.py`: 9 of 9 records match. Supporting quotations for C-001, C-002 and C-005 were matched in the copies Phase 4 read; C-003 was reopened on PMC (tetragonal I-4 at room temperature, F-43m above 411.1 K). The statements attached to C-001 (0.1 V, tLi+ 0.15, barriers 0.97 and 0.63 eV, perfect linear Li+ channel, 1.6 V peak, no good high-temperature single-crystal data, 8.85e-5 S/cm, same Ea across compositions, endotherm and exotherm wording) were found in its accepted manuscript.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Fig. S3 readings (I0, Is) | 1.13/0.33, 1.51/0.44, 2.52/0.93 µA | same | read at 600 dpi | yes |
| Fig. S3 Rs at 65 °C | 80-83 kΩ | arc meets the axis at about 84 kΩ (diameter about 80) | tick positions in the inset | no; now 80-84 |
| Other arc readings | 38-41, 92-95, 27-30, 11-13, 42-44.5 kΩ | consistent | diameter to intercept | yes |
| t+ table, 50/60/100 mV | as tabulated | same except 65 °C at 50 mV: 0.09-0.21 | Eq. 3 over the reading ranges | after correction |
| Voltage that reproduces the reported values | near 50 mV | 49-57 mV; about 53 mV for all three | solve Eq. 3 for ΔV | yes |
| 85 °C with a 4 µA initial current | not stated | 0.07-0.13 | ΔV 53 mV, I0 = ΔV/13 kΩ, R0 11-12 kΩ, Rs 42-43 kΩ | added as about 0.15 or less |
| B-01 | text values ten times Fig. 3a | 4.3e-4, 9.8e-4 S/cm | 10^-3.37, 10^-3.01 | yes |
| B-02 | step 1.6; extrapolated 3 | 1.57; 3.1 | Arrhenius lines of Fig. 3a | yes |
| D-03 | t+ about 0.42 | 0.42 | 1/(1+exp(0.01/0.0309)) | yes |
| D-06 | 70-90 % | 68-91 % | fD/(fD+1-f) | yes |
| D-08 | 0.68 eV/f.u., 30 % lower | 0.678; 31 % | 43.4/64; against 0.98 | yes |
| B-14 | 27 % and 70 % | 27 % and 70 % | 41, 30, 12.5 kΩ | yes |
| D-02 | cell about 7 % larger | 7 % | volume per formula unit | yes |

Figure readings behind Major and Contradicted findings were looked at again: Fig. 2d (high-temperature reflections at 333 K and above, not at 313 or 298 K: confirmed), Fig. 3a, 3c, Fig. S2a, Fig. S4, Fig. S5 (no panel d: confirmed).

## 3. Quotations

`build_claims.py`: 43 claim texts exact, 3 as words only (B-06, D-01, D-03), 1 not found (A-05). All four were checked by hand and are verbatim; the differences are line breaks, hyphenation and symbols.

## 4. Consistency

The generators reproduced the scrutiny files, registry and synthesis before editing. After the edits, blocks, synthesis table and `claims.json` were rebuilt from one claim list.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-10 | One voltage near 53 mV reproduces all three values and matches the initial currents at 25 and 65 °C; 0.1 V need not apply | partly | kept Critical; the 0.1 V comparison withdrawn as an alternative result and the answer added | — |
| B-12 | Li stripping appears only above the transition (Fig. S4) and the boundary model gives tLi+ 0.55 | yes | kept Critical; reply added to the block. Neither measures a change in fraction | — |
| C-01 | The values are PFG measurements and the conclusions do not rest on them | yes | none: an abstract claim with no data or temperature holds in no narrower form | — |
| A-03 | The channel exists but conducts poorly, as Fig. 1g's caption says | yes | none; the sentence denies a well-defined channel | — |
| A-04 | Rows along a are blocked, and the earlier study has a second, mixed Li/I row | yes | none | — |
| B-02 | The doped sample shows 3.5e-4 against 5e-5 | yes | none; the abstract does not say the sample was doped and quenched | — |
| B-04 | The jump follows the transition on heating and cooling (Fig. 3a, Fig. S2a) | no | verdict lowered from Unsupported to Partially Supported; Major kept | Fig. 3a and Fig. S2a show the link to the transition; the Li-Li distance mechanism remains untested |
| B-08 | DSC shows suppression (Fig. S2b) and a plateau (Fig. 3c) | yes | none | — |
| B-09 | Sec. 2.3 states the roughly 2 h limit and "pathway" is forward-looking | yes | none; the conclusion omits the limit | — |
| B-15 | Stripping appears only in the high-temperature trace | yes | none | — |
| C-04 | T2 alone shows the jump-rate change | yes | none; the concentration half needs the missing Fig. S5d | — |
| C-07 | Narrow-line T2 changes sharply | yes | none | — |
| D-03 | "Higher cation transference" is a comparison with the low-temperature phase, which the barriers support | partly | verdict and severity kept (NMR gives no transference and the distance cause is not isolated); confidence lowered to Medium | — |
| D-06 | The conclusion is framed as a simulation result and the SI states that no high-temperature grain was run | yes | none; Sec. 2.7 applies it to both phases | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Rs at 65 °C read low | 80-84 kΩ; t+ 0.09-0.21 | 03, 06 | B-10, B-11 | no |
| 2 | 0.1 V of the earlier study offered as a plausible alternative, although the initial currents do not fit it | Said so; added the current ratio and the 4 µA case | 03, 06 | B-10 | no |
| 3 | Attribution of the jump rated Unsupported | Partially Supported | 02, 03, 06, claims.json | B-04 | yes |
| 4 | D-03 confidence High on a judgement experts might weigh differently | Medium; comparative reading acknowledged | 03, 06, claims.json | D-03 | no |
| 5 | A-06 said the 32° reflection is weak or absent in the low-temperature simulation; it is present there | Reworded as an intensity difference | 03, 05, 06 | A-06 | no |
| 6 | D-06 said no line-shape fit is shown; Fig. S5b shows a simulation | Reworded: no component fractions given | 03 | D-06 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (standard practice for the polarisation method), C-006 (LiBH4 comparisons, B-07 and E-03), C-007 (B-13), C-008 and C-009 (method references). No Critical severity or Contradicted verdict rests on any of them.

Still uncertain: Fig. S3 is low resolution and the polarisation voltage is unknown, so every recalculated t+ is conditional.
