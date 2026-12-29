# Verification log

Done in a fresh context: yes
Web access: yes

Outside sources were checked against the copies downloaded earlier in this run; record lookups (`verify_citations.py`) were run again in this phase.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | — | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009, C-010 (9 sources). Quotations for C-001 to C-007 and C-009 were matched mechanically against the local text; C-010 (abstract) was confirmed by record lookup only in this phase. The record lookup reported one mismatch, the year of C-002 (preprint 2024, journal 2026); a note was added. Ref. [30] Fig. 2c (inset, two maxima at 17.5 T) and Ref. [28] Fig. 2(b) (dashed crossover line) were looked at directly. One statement attached to C-002 in A-06 was narrower in the source than the review had it (correction 3). Refs. [38] and [39] are mentioned in E-06 only by what their titles say.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-08, I-3 | gzµB/kB = 5.13 K/T; two-level maximum 2.1 K/T | 5.125; 2.14 | 7.63 × 0.67171; 0.417 × 5.125 | yes |
| A-08, I-3 | points move at about 1 K/T | 1.0-1.1 | (3.9 − 0.78)/3; (2.93 − 1.02)/1.7 | yes |
| B-02, I-2 | lines 0.2-0.4 T apart, 1-2 %; tilt 8-11° | 8.3°, 11.5° | arccos(19.0/19.2), arccos(19.4/19.8) | yes |
| B-02 | µ0Msat = 0.27 T | 0.278 T | µ0 × 3.815 µB / 159.8 Å³ (a = 5.50 Å, c ≈ 18.4 Å) | yes |
| A-07, methods | Figs. 2(b) and 3 differ by up to 0.45 K | 0.45 K | at 2.6 T: 3.7 − 3.25 | yes |
| E-05 | Jxy 33 % larger than fitted | 1.33 | 0.1/0.075 | yes |
| E-04 | h = 2.50 is 16.4 T | 16.42 T | 2.50 × 2.90/(7.63 × 0.057884) | yes |
| F-01 | Jxy/kB = 2.5 K | 2.52 K | 0.217/0.086173 | yes |
| A-09 | ratio 1.8 | 1.80 | 0.309 meV / 0.172 meV | yes |
| E-06 | contrast in Fig. 5(g) exceeds lighting and is at least that of (f) | yes | bond pixels matched to the colour bar; in (e), where all bonds should be equal, horizontal reads 0.003-0.006 darker than diagonal, against a difference of about 0.03-0.04 in (g) | yes |

## 3. Quotations

All 38 claim texts were matched mechanically. B-03 was not verbatim ("in our data" for "in our heat capacity data") and was corrected. A-02, A-09 and B-04 are not found by the script; by hand they are verbatim (A-09 is split by a page break and a figure caption). The matches "as words only" differ by symbols and line breaks; those of Critical and Major claims (A-11, F-01) were compared by hand.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; verdicts, severities and confidences agree with Appendix A (checked by the validator).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-06 | The phase is called potential/putative; the supplement holds convergence checks; rotation symmetry may stay broken inside up-up-down; 3D shading exaggerates colours | partly | answered with evidence (colour-bar reading, coexistence and hedge added); kept Critical, Medium | — (the Introduction, p. 4, states it as established; Fig. 1(c) and Sec. II E give no rotation breaking in up-up-down) |
| E-07 | "Remnant" is meant loosely: oriented domain walls of the melting state break rotation | yes, in Group E | none | — |
| F-01 | The energy scale and the discrete symmetry make it the natural candidate | yes | none | — |
| B-02 | Ref. [30], another group and sample, also sees a split anomaly; the calculation shows two features | partly | answered with evidence (Ref. [30] added as support for an intrinsic origin); kept Major | — |
| F-03 | The sentence says "crossover regimes", which weak features suffice for | yes | none | — |
| F-04 | Zero-field two-step ordering plus the Potts line is a hierarchy | yes | none | — |
| A-07 | With only C3 left to break, a washed-out crossover is expected; the hump is continuous from zero field | yes | none | — |
| A-08 | Flipping an up spin in up-up-down costs the Zeeman energy | partly | answered with evidence (two-level estimate added); kept Major | — |
| A-11 | Ref. [28] is cited, and this paper adds the polarity reading and reaches 3 T | yes | none (position of the two lines at 1 T and 2 T added) | — |
| A-06 | A boundary of this symmetry should continue to low field; no conclusion elsewhere uses the meeting point | no | severity lowered Major to Minor | Abstract and Secs. III-IV do not use the point; the λ-peak boundary from 1.4 T (Sec. II A, Fig. 2(b)) stands, and the link to zero field rests on the heat-capacity points |
| E-01 | Independent thermodynamic-limit iPEPS [25] gives Ψ; the W = 6 result is explained; the supplement being unavailable is a limit of the review | partly | severity lowered Major to Minor | Sec. II E, pp. 12-13: the result rests also on Ref. [25], checked (C-003), so only the wording "establish" and the DMRG result of [23] remain |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-03 claim text not verbatim | "heat capacity" restored | 02, group_B, claims.json | B-03 | no |
| 2 | E-06 argument did not use the figure's colour bar, meet the coexistence reply or the paper's hedged wording | added; summary line and figure (colour bar) updated | group_E, synthesis, figures/fig5fg.png, claims.json | E-06 | no |
| 3 | Ref. [30] said to put an end of the Potts line; it reports an apparent termination that may reflect vanishing entropy | reworded | group_A, synthesis | A-06 | severity Major to Minor, confidence High to Medium |
| 4 | E-01 rated Major | lowered; issue I-4 removed, point moved to Minor | group_E, synthesis, claims.json | E-01 | severity only |
| 5 | B-02 did not weigh Ref. [30] as support | added | group_B, synthesis | B-02 | no |
| 6 | A-08 and A-11 lacked the strongest counter-comparison | two-level estimate and line positions added | group_A, synthesis | A-08, A-11 | no |
| 7 | "et al. et al.", "Refs. [25] supports", reference note on A-06 | fixed; C-002 year noted | synthesis, ref_28, citations.json | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All were read as preprints or accepted manuscripts (C-010 as an abstract); the supplement was not available.
