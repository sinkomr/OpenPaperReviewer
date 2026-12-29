# Verification log

Done in a fresh context: yes
Web access: yes

Sources were checked against the open copies already downloaded for this review; records were looked up with verify_citations.py.

## 1. Sources

No source is in error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-007 (7 sources); all 7 records match. All were read as arXiv versions. The recorded C-007 quotation did not support the statement in ref_20.md (pressure tunes nodal to nodeless) and was replaced by the abstract sentence that does. Ref. 51's pristine Tc of about 2.4 K was confirmed in its Fig. S4.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-08, T<0.9 Tc | 0.0488 vs 0.0549; 0.0090 vs 0.0131 | same | fit.py rerun, s+s vs s+d | yes |
| C-08, below 0.31 Tc | 0.0086 vs 0.0133; 0.0009 vs 0.0031 | same | rob.py | yes |
| C-08, small gap ≥0.6 kBTc | wins / ties (0.0135 vs 0.0131) | 0.0494 vs 0.0549; 0.0135 vs 0.0131 | rob.py | yes; below 0.31 Tc doped s+d is then better (0.0031 vs 0.0046) |
| I-1, all points | agree to 1-2% | within 2.2% | 0.3643 vs 0.3723 | reworded "about 2%" |
| C-08, entropy | 1.06; 1.01 | 1.057-1.069; 1.014-1.020 | ent.py, two low-T extrapolations | yes |
| C-02, λ0 | 351, 634 nm | 350.7, 634.6 | 425×√(4.83e4×1.513/1.0724e5); 680×√0.871 | yes |
| C-02, factor at 0.7 Tc | 0.75 | 0.747 | b=0.135, G(t)/G(0) | yes |
| D-06 | 5.19, 2.66, 2.65 | same | p. 6 | yes |
| D-04 | E/kBTc≈2000 | 1885 | 260/0.138 | yes |
| D-07 | γ_band 6.3; λ 1.4, 1.6 | 6.25; 1.37, 1.64 | 2.359×DOS | yes |
| D-10 | zone boundary 0.70-0.81 1/Å | 0.70, 0.81 | a_h=7.35/√2; 2π/(√3a_h), 4π/(3a_h) | yes, if the plot's 1/Å includes 2π |
| E-01 | about 0.3 eV above EF | −0.01+0.30=0.29 | p. 6, Fig. 6e | yes |
| B-04 (sample) | 3.96 T | 3.96 T | 4.8×0.904/1.096 | yes |
| B-05 (sample) | 0.79 | 0.78-0.79 | 4.8/6.1 | yes |
| B-06 (sample) | 3.14, 1.75 mT | 3.14, 1.75 | Φ0(ln κ+0.5)/4πλ² | yes |
| C-13 (sample) | −0.006±0.006, −0.013±0.004 | same | pp. 5 | yes |
| D-08 (sample) | about −70 meV | −69 | −369+300 | yes |

New tests of whether the s+s versus s+d comparison is fair (scripts appended to refit_gap_models.py.txt):

- **Bounds.** The review's s+s allows a small gap down to 0.3 kBTc and finds 0.4-0.5 kBTc with weight 0.1. The paper's Table 1 s+s Cp fit has two large gaps and w=0.5, and its plotted curve does not follow the low-T points.
- **Nesting in Table 1.** s+p Cp (>20) is worse than p (6.9, 16.0). This needs no refit.
- **Weighting.** With errors taken proportional to the value, s+s against s+d is 0.027 vs 0.049 (ScIr2) and 0.0046 vs 0.033 (doped), T<0.9 Tc. With square-root weights it is 0.036 vs 0.048 and 0.0064 vs 0.016.
- **The paper's own curves** against its points (T<0.9 Tc): s+d 0.066 and 0.017; s+s 0.088 and 0.063; p 0.071 and 0.038. The review's s+s gives 0.049 and 0.009. Below 0.31 Tc on ScIr2 the paper's s+d (0.0047) is better than the review's s+s (0.0086).
- **λ⁻² consistency.** Holding the small gap at its Cp value: SSE 0.133 vs 0.051 free (ScIr2), 0.065 vs 0.048 (doped). Holding every Cp parameter, s+s and s+d both fail (0.72-0.90).
- **Joint fits** (shared gaps and weight). Small gap ≥0.05 kBTc: s+s lower than s+d (cost 40 vs 48; 186 vs 282), with the small gap at 0.05-0.09. Small gap ≥0.6: s+d lower (48 vs 51; 282 vs 306).

The verdicts stand: s+d is not excluded, and is not required.

## 3. Quotations

All 43 claim texts were matched mechanically against paper.txt: 43 exact, after C-14 was re-quoted. Source quotations were located in the downloaded texts.

## 4. Consistency

claims.json was rebuilt from the registry and blocks: 0 problems. The synthesis table was updated for E-01 confidence. The headline list in 00_extraction.md used wrong claim ids (C-12, C-13, C-14 for C-06, C-07, C-12) and was corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | The supplement's Table S1 and structure solution exclude R-3m | partly: Medium confidence, supplement listed as missing | none | — |
| A-06 | If R32 holds, chirality follows | yes, blocked by A-04 | none | — |
| C-06 | Only s+d describes both µSR and Cp; a small s gap would show in λ⁻² | no | answered with joint and fixed-gap fits | — |
| C-07 | Cp at low T needs nodes | yes; extended with the above | wording on disorder softened | — |
| C-08 | Unweighted refit of digitised markers; the paper's fits use errors | partly | answered with weighting, own-curve and nesting checks | — |
| E-01 | 0.3 eV is "near"; Ref. 51 has the band moving toward EF (p. 7); "can be" is a hypothesis | no | answered; confidence High to Medium | p. 7 repeats Ref. 51 but does not answer the paper's own p. 6 result, so the verdict is kept |
| C-02 | Low-T flatness is unaffected and no headline rests on λ0 | partly | kept Major: ScIr2 gaps and d weight change materially | — |
| C-09 | "Same parameters" means same symbols; Tc differs between samples | partly | answered: differences remain in units of kBTc | — |
| C-11 | Same arc-melting route | yes (annealing, Tc) | none | — |
| C-14 | Sec. 2.5 says "chiral" p or s+p, which is right | no | claim re-quoted to the Sec. 2.3 sentence that drops "chiral"; verdict and severity unchanged | — |
| D-04 | 260 meV is read from the R32 bands | yes; strengthened (L is time-reversal invariant) | none | — |
| D-06 | The comparison is rhombohedral against cubic ScIr2 within the first dome | yes: DOS equals that of the higher-Tc sample | none | — |
| D-07 | Flat bands and enhanced γ imply correlations; λ≈1.4 is large for electron-phonon here | no | wording corrected: origin undetermined; verdict kept | — |
| D-09 | Symmetry tables guarantee the charges in R32 | yes, blocked by A-04 | none | — |
| D-10 | Arcs continue beyond the window | yes: not shown | stated 2π convention | — |
| E-04 | Offered only as a candidate needing further theory (p. 8) | partly: premises are stated as fact | none | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-08 rested on an unweighted refit alone | Added nesting violation, weighting check, and where s+d does better | group_C, synthesis, 05_methods, refit script | C-08 | no |
| 2 | Authors' main reply on λ⁻² was not addressed | Added fixed-gap and joint fits | group_C, synthesis, refit script | C-06 | no |
| 3 | C-14 quoted the one correctly worded sentence | Re-quoted | registry, group_C, claims.json | C-14 | no |
| 4 | "Strong scattering" and "electron-phonon alone" overstated | Softened | group_C, group_D, synthesis | C-07, D-07 | no |
| 5 | E-01 confidence too high; p. 7 passage not addressed | High to Medium; passage added | group_E, synthesis, claims.json | E-01 | no (confidence only) |
| 6 | D-04 missed the symmetry argument | Added, marked as textbook | group_D, synthesis | D-04 | no |
| 7 | C-02, C-09 did not answer the obvious reply | Added effect on gaps; comparison in kBTc | group_C, synthesis | C-02, C-09 | no |
| 8 | C-007 quotation did not match its use | Replaced | citations.json | — | no |
| 9 | Wrong headline ids in extraction | Corrected | 00_extraction | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among cited sources. Textbook statements not checked against a source (space-group relations, screw axes, Kramers degeneracy at L, the planar triplet state, sublinear γ(H) in multigap superconductors) are marked in the blocks or the limits.
