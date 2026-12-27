# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error. Could not open (beyond the record):

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | [35] Reiter 1976 | metadata | could not open | none | kept, marked unverified; rests under D-02 (Supported) |
| C-008 | [36] Lemmens et al. 2003 | metadata | could not open | none | kept, marked unverified; D-02 |
| C-009 | [37] Wulferding et al. 2020 | metadata | could not open | none | kept, marked unverified; D-05 (Minor) |
| C-010 | [38] Wulferding et al. 2025 | metadata | could not open | none | kept, marked unverified; D-05 |
| C-011 | [22] Xiao et al. 2022 | metadata | could not open | none | entry added in this phase; no verdict rests on it |

Valid: C-001 to C-006 (6 sources). `verify_citations.py`: 11 of 11 records match (titles of C-002, C-005 and C-011 are not comparable from the reference text given; the records agree on author and year). The recorded quotations of C-001 to C-006 were found in the opened texts. For C-002 the bound-state reading was also checked: the source says its F modes extrapolate to 1–1.2 THz at zero field and matches this to 4–5 meV bound states. Its ESR range stops at 900 GHz.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1: line pairs in Fig. 10 | about 1 meV apart | 0.90–1.02 meV | log axis: E = 10^((x − x1)/dec); peaks 8.44/9.46, 14.05/15.06, 22.05/22.98, 31.38/32.39, 49.12/50.06, 55.95/56.85, 63.73/64.65 meV | yes |
| D-04: arrow and weak line | 5.0 and 3.9 meV | 4.95 and 3.9 meV | same axis | yes |
| D-09: 7 T below 0 T near 5 meV | about 0.012 vs 0.03 | 0.008 vs 0.016 | pixel heights in Fig. 11(c) | no; corrected (factor about 2 stands) |
| D-09: near 11–12 and 17 meV | 0.011/0.022, 0.008/0.015 | 0.011/0.020, 0.008/0.014 | same | yes |
| D-09: phonon ratio 7 T / 0 T | 0.6–0.7 | 0.58, 0.66, 0.64, 0.69 | 8.4, 10.6, 14.1, 49.5 meV | yes (about) |
| D-09: continuum ratio | mostly below phonons | 0.47 (mean 4.2–10.9 meV), 0.54 (smooth regions 11–19.5 meV) | mean of 7 T over mean of 0 T | yes; 7 T exceeds 0 T near 7.3 meV (0.030 vs 0.026), added |
| A-03: slope | 2.4 × 10⁻³ | 2.4 × 10⁻³ (line), 2.3 × 10⁻³ (1.45 K curve, 20–45 T) | (0.608 − 0.501)/45; (0.602 − 0.544)/25 | yes |
| C-04: triangle energy at 10.8 T | 2.4 meV | 2.39 meV | marker position on the Fig. 7(a) axis; Fig. 8(c) agrees | yes |
| C-07: change by 5 T | ≤ 0.3 meV for a, c* | ≤ 0.35 meV; 0.6–0.7 meV for b | Figs. 4(b), 5(b), 7(b), 8 | corrected to 0.35 |

## 3. Quotations

All 34 claim texts were matched against `paper_plain.txt`: 33 exact (after correcting one); 1 not matched by the script (A-01: it has ellipses and a line-break hyphen in "field-induced"), checked by hand and verbatim. C-07 had "tri-angle" where the paper has "triangle"; corrected. The wording of D-04, D-09, E-01 and C-07 was also read in context.

## 4. Consistency

E-01 listed C-03 as blocked-by, although E-01 does not fail only because C-03 does; the line was removed (C-03 stays under depends-on). `claims.json` was rebuilt from the registry and blocks. The synthesis table was updated for D-01, D-04 and D-09.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Major) | The claim is about evolution; loss of the sharp mode at T_N and persisting broad weight show in Fig. 10 whatever the energy offset. | partly | kept Major (headline claim; its temperature part rests on this figure alone); confidence High → Medium, since an expert could rate the correction Minor | none: no passage mentions the doubling or gives other temperature data for the Raman lines |
| D-04 (was Major) | The claim is only that the sharp excitation disappears above T_N; no energy or line shape is claimed. | no | severity lowered to Minor | p. 9 and Fig. 10: both copies are gone above T_N, so the statement does not depend on the energy calibration; Fig. 3 shows the THz mode near 3.9 meV also gone at 10 K. "Abruptly" stays unshown (verdict unchanged) |
| D-09 (was Major) | "Enhanced" means relative to the sharp magnetic peaks; and nothing else depends on it. | no | severity lowered to Minor; confidence High → Medium; verdict stays Contradicted | Abstract and Sec. IV speak of fewer, broad excitations and a reorganization, not of an enhanced continuum; with "enhanced" removed, both stand as written |
| E-01 (Major) | p. 7: the square and triangle assignments are consistent with their crossing without repulsion; labels follow neutron work. | yes (E-01, C-02, C-03) | none | — |

Contradicted verdicts: A-03 holds (black is the 1.45 K curve; the dM/dB panel is noisy and does not give 3.3 × 10⁻³ either). C-04 holds. C-07 holds: by 5 T the three branches fall 0.6–0.7 meV for B ∥ b, against 0.35 meV or less for a and c* (Figs. 4(b), 5(b), 8(a)(b)); the β branches that soften strongly above the flop are not among the three named. D-09 holds as above.

On the Fig. 10 doubling: confirmed independently from the embedded image. The offset is constant in energy across a logarithmic axis, so it is not a drawing or resampling effect. A real splitting of every phonon is implausible and absent from Figs. 9 and 11. A spectrometer or laser ghost would be another instrumental cause; it was added to D-01. The channel-offset cause remains an inference.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 rated Major | Minor | group_D, synthesis, claims.json | D-04 | no |
| 2 | D-09 rated Major, High | Minor, Medium | group_D, synthesis, claims.json | D-09 | no |
| 3 | D-01 confidence High; cause stated as fact in title and summary | Medium; described as doubled lines, cause as inference, ghost added | group_D, synthesis, 05 unchanged | D-01 | no |
| 4 | D-09 value near 5 meV wrong; exception near 7.3 meV omitted | corrected | group_D, synthesis | D-09 | no |
| 5 | C-07: "p. 6 says so itself" overstated (p. 6 says the cross mode softens nonlinearly) | reworded, with values | group_C, synthesis | C-07 | no |
| 6 | C-07 claim text "tri-angle" | "triangle" | registry, group_C, claims.json | C-07 | no |
| 7 | E-01 blocked-by | removed | group_E, claims.json | E-01 | no |
| 8 | [22] had no citation entry | C-011 added | citations.json, synthesis | E-02 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [35], [36] (the rule tying the quasi-elastic maximum to the chain axis, D-02); [37], [38] (temperature behaviour expected of spinons, D-05, and benchmark for P-12); [22] (not read; E-02 is judged against [23] only). No Major finding and no Contradicted verdict rests on them.
