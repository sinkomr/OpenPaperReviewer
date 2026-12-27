# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources).

Record lookup: first run 7 matches, 2 year mismatches (C-001: journal year against arXiv year; C-008: no year in the reference), 1 failed (C-005, HTTP 429). The years were added to the two reference texts; C-005 matched on a second run. C-001, C-002 and C-008 quotations were compared with the saved full texts (two are split by two-column layout and were compared by eye); C-002 values were read again from its Fig. 7. Abstracts of C-003, C-004, C-005, C-006 and C-007 were opened again. The C-004 abstract does not say that P21/n to I2/m may be continuous; the review's wording was patched (correction 7). C-009 and C-010 were not reopened; their recorded quotations support the statements attached to them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, D-03: RT distances | Co-O 2.019, 2.021, 2.112; Nb-O 1.996, 2.028, 2.049 Å | same | Table I coordinates, P21/n symmetry operations, Co at 2c, Nb at 2d | yes |
| D-03: RT Δ | 4.5e-4, 1.2e-4 | 4.46e-4, 1.17e-4 | Eq. 3 on the above | yes |
| D-02, D-04: I2/m at 900 °C | Co-O 1.995×4, 2.038×2; Nb-O 2.123×4, 1.990×2; apical angle 176° | same; 176.4°; in-plane angle 156.5° | Table I, I2/m operations; the four in-plane bonds come out equal by site symmetry | yes |
| D-04: largest difference from Figs. 10, 11 | 0.08 Å, 10° | 0.12 Å (Nb-O2: 2.123 against 2.007), 10° (apical) | as above | no, corrected |
| D-02: P21/n splitting at 900 °C | 0.07-0.13 Å | Co 0.071, Nb 0.126 Å | Fig. 10 read at 300 dpi | yes |
| D-02: hierarchy at 25 °C | 0.09 Å (Co), 0.05 Å (Nb) | 0.091, 0.053 | Table I | yes |
| I-1: metric at 300 °C | a = b = 5.661, c/√2 = 5.659 Å, β = 89.95° | same | Fig. 9: c ≈ 8.003, 8.003/1.4142 = 5.659 | yes |
| I-1: mean distances at RT | 2.05, 2.02 Å | 2.051, 2.024 | Table I | yes |
| C-01: overlap height ratio 300/25 °C | 1.21, 1.13, 1.09 | 1.08-1.25 (Gaussian or Lorentzian, 0.07-0.11°); 56.4° group 1.28-1.52 | Kα1+Kα2, four or seven reflections, equal structure factors; observed about 1.16 (Fig. 8) and 1.31 (Fig. 4) | yes; 56.4° estimate added |
| C-02: reflections near 56.4° | seven within 0.16° (25 °C), 0.22° (900 °C) | 7; 0.161°, 0.225° | Table I cells | yes |
| C-09: V(298 K), V(1173 K) | 254.35, 261.77 Å³ | same | V0 + K0 U, N = 10 | yes |
| C-12: positions at 900 °C | 31.30-31.41° | 31.303-31.407° | Table I cell, Kα1 | yes |

## 3. Quotations

All 41 claim texts were matched against the paper's text by script: 41 exact. Quotations in the blocks of Critical and Major findings ("would be desirable for a more precise determination", "measurements at higher temperatures are required to establish its nature unambiguously") are verbatim.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis appendix was updated for the five changed rows; no other difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | These are the refined values; the trend is smooth and the RT values follow from Table I | yes, D-01 and I-1 | none (Major) | — |
| D-02 | P21/n above T_PT is used deliberately (p. 11); below T_PT it is the true group, so the 900 °C test does not transfer | partly | answered with evidence: the crossover is at a cubic metric, less favourable than the 900 °C cell (D-02); Critical kept | — |
| D-03 | The paper says neutrons would be desirable (p. 11); Δ follows from Eq. 3 | yes; the caveat is not carried into abstract or conclusion | none (Critical) | — |
| D-04 | P21/n was kept above T_PT for comparability; the transition does not rest on the bond steps | partly | severity lowered Major to Minor; verdict kept | Sec. III B 2, Figs. 5 and 7, and Sec. V: the transition rests on extinctions, and no abstract or conclusion statement uses the steps |
| D-05 | Stretching frequencies depend on bond lengths, and the turnover is observed | yes | none (Major): the conclusion states the link and it depends on D-02 | — |
| E-01 | No reflection is lost and the frequencies turn over, so the anomaly is isostructural | yes, narrower form stated | none (Major) | — |
| E-04 | The paper only claims to separate symmetry change from distortion, and notes neutrons would help | yes | none (Major): Sec. V also claims quantitative distortion analysis | — |
| E-06 | 300 °C comes from XRD, within the Raman 350 ± 50 °C | yes | none (Major) | — |
| B-03 | The wording is only "suggesting", and XRD shows the symmetry increase | partly | severity lowered Major to Minor | Sec. III B 2, Figs. 5 and 7: extinctions establish the higher symmetry without this statement |
| B-05 | The sentence also rests on XRD suppression, and P13 and the background change at 800 °C | partly | verdict Unsupported to Partially Supported (the XRD half holds); Major kept, since the conclusion ignores the Results section's own caveat | Figs. 5 and 7 (XRD half) |
| B-06 | I4/m and R-3c are also excluded by XRD | partly | severity lowered Major to Minor; verdict kept | Sec. III B 2, Fig. 6(a-d): the I2/m assignment survives on the XRD comparison |
| C-01 | a = b is itself an increase in (metric) structural symmetry, which is what "and/or structural symmetry" says | no | verdict Unsupported to Partially Supported; severity Major to Minor | Fig. 9(a) and p. 11: the a-b crossover, and Fig. 2(b-d): the frequency turnover, carry T_OD without the intensity maximum |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Difference between P21/n and I2/m values given as up to 0.08 Å | 0.12 Å; added that I2/m shows no Co-O3 step | group_D, synthesis | D-04 | no |
| 2 | Least-squares errors said to exclude parameter correlation | They describe the minimum found and do not cover false minima or model error | group_D, synthesis | D-01, D-03 | no |
| 3 | D-01 summary referred to "the same group's" measurements | "earlier published measurements on this compound" | group_D | D-01 | no |
| 4 | Defence pass: B-05, C-01 | As in section 5 | group_B, group_C, synthesis | B-05, C-01 | yes |
| 5 | Defence pass: B-03, B-06, C-01, D-04 severities | Lowered to Minor; synthesis main problems renumbered (I-1 to I-4) and the items moved to section 4 | group_B, group_C, group_D, synthesis | B-03, B-06, C-01, D-04 | no (C-01 as above) |
| 6 | F-02 summary said 1170 °C agrees with the source, which gives only "no transformation up to 1400 K" | Summary reworded | group_F, citations note | F-02 | no |
| 7 | Continuity of P21/n to I2/m attributed to C-004, whose abstract does not say it | Marked as reviewer knowledge | group_C, group_E, synthesis limits | C-03, E-02 | no |
| 8 | Verification line was partial although every source in the table was opened and confirmed | all | synthesis, run.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several sources were read as abstracts only (see Appendix B). The 1.93 Å threshold the paper attributes to [46] was not found in the abstract read (F-01, Cannot Evaluate).
