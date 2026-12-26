# Verification log

Done in a fresh context: yes
Web access: yes (some publisher pages are refused by the session's network settings or a bot check; no other route was tried)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Chapman and Hutchinson 1967 (ref. [10]) | metadata | could not open | — | stays unverified; only its record (page 443) is used |
| C-008 | Aspnes and Studna 1983 | metadata | could not open | — | stays unverified; named as a benchmark, no finding rests on it |
| C-009 | Lee and Ramdas 1984 (ref. [37]) | metadata | could not open | — | stays unverified; DOI added after a Crossref lookup; D-05 does not rest on it |
| C-010 | Dong et al. 2021 (ref. [42]) | metadata | could not open | — | stays unverified; D-06 does not rest on it |
| C-011 | Yu et al. 2002 (ref. [36]) | metadata | could not open | — | stays unverified; record only |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-012 (7 sources). Their supporting quotations were found in the downloaded copies. C-004, C-006 and C-012 were read as abstracts, C-001, C-002, C-003 and C-005 as arXiv versions.

Record lookup: all 12 records match after the fixes to C-009 (identifier added) and C-012 (journal DOI in place of the preprint id, which gave a year mismatch). The record lookup for C-002 failed once on a rate limit and matched on retry.

Table 2 of the arXiv version of [35] was read again: E0 = 1.426 eV (LT-GaAs film) and 1.386 eV (x = 0.06 film), with "a substantial red shift of 40 meV". Scarpulla et al. give both ~110 meV and ~400 meV.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05 absorption | α ≈ 4e4 cm^-1 | 3.55e4 cm^-1 | k = 1/(2×4) = 0.125; λ = 1239.84/2.8 = 443 nm; α = 4πk/λ | yes (order) |
| D-05 cross section | near 2e-17 cm^2 | 2.3e-17 cm^2 | 3.55e4/1.55e21 | yes |
| D-05, lower ε2 by 3 | α > 1e4 cm^-1 | 1.2e4 cm^-1 | 3.55e4/3 | yes |
| D-05 size of the maximum | about one unit of <ε2> | 0.5–1 above the following dip | Fig. 1(d): maximum ≈ 9.6, dip ≈ 9.2 (as-grown); 9.0 and 8.4 (annealed) | yes (order) |
| B-10, D-05 Mn density | 2.22e22 Ga sites, 1.55e21 Mn cm^-3 | 2.220e22; 1.554e21 | 4/(5.648 Å)^3; ×0.07 | yes |
| B-09 film absorption | 3–9 % per pass | 3.0–8.6 % | 1 − exp(−α × 30 nm), α = 1e4, 3e4 cm^-1 | yes |
| B-09 E0 spread | within 0.035 eV | 0.034 eV | 1.500 − 1.466 | yes |
| B-13 plotted points | 1.406, 1.435 eV | ≈1.405, 1.435 eV | Fig. 2(a) at 300 dpi | yes |
| B-13 rise with 1.386 eV | about 0.1 eV | 0.104 eV | 1.490 − 1.386 | yes |
| B-17 annealed width difference | 0.19 ± 0.31 eV | 0.189 ± 0.306 eV | 0.531 − 0.342; (0.3² + 0.06²)^½ | yes |
| C-02 deep maximum shift | 0.16–0.2 eV | 0.16 (a), 0.23 (b) eV | digitized C and D: −7.05/−7.21; −7.04/−7.27 | yes, range widened to 0.16–0.23 |
| C-02 near-E_F edge | 0.06–0.1 eV | 0.05–0.10 eV | half and three-quarter height, C and D | yes |
| B-06 reference uncertainty | about 0.02 eV | about 0.008 eV | ((0.4×0.02)² + (0.6×0.003)²)^½ | no, corrected |
| C-05 intensity at E_F | panel (b) does not give C the highest | C reads highest in both, overlapping A | pixel digitization of Fig. 4(a,b) | no, corrected |

Fig. 2(c) against Table II (B-15), Fig. 2(b) positions against Table I (B-14) and Fig. 4(c) positions were also looked at again and agree with the review.

## 3. Quotations

All 40 claim texts were matched against the paper's text: 35 exact, 1 as words only (C-08), 4 not found (B-16, B-17, D-05, D-06). The four were compared by hand with a second text extraction: each differs only by hyphens lost at line breaks, and all are verbatim. The other short quotations from the paper in the Critical and Major blocks were found where stated.

## 4. Consistency

Before the corrections, `build_claims.py` found no difference between blocks, registry and `claims.json`. `claims.json` was rebuilt from the blocks after them, and the synthesis tables were edited to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 | Fig. 5 shows d states in the impurity band (blue, panel c), so a d-level to gap-level transition is "dd-like"; the peak is absent in Mn-free layers | partly | answered with evidence; wording on Fig. 5 and on selection rules corrected. The Mn-free layers have y ≤ 0.15, so they do not control for y = 0.31. Stays Critical | — |
| D-06 | Optics, photoemission and prior theory and transport all point the same way | yes, in I-2 | none; "consistent with" is not the claimed demonstration. Stays Critical | — |
| A-04 | A deeper acceptor mixes less with the valence band, which is the hybridization meant | yes, in I-3 | none | — |
| B-01 | The caption calls the curves pseudo dielectric functions and Methods says effective; the Mn-free references share the substrate | no | severity lowered Major → Minor | Fig. 1 caption (p. 5); Sec. III (p. 3). The conclusions that compare samples (B-11, B-12) survive; effects of stack optics on the 2.8 eV maximum stay in B-16 and D-05 |
| B-09 | The text calls constant E0 "consistent with" pinning and says HARPES alone is not conclusive (pp. 6, 11) | yes | none; p. 11 still says SE "demonstrate"s pinning | — |
| B-13 | The stated near-constancy of E0 is for 0.11 < y < 0.31 and uses this work's own values | no | severity lowered Major → Minor | Sec. I (p. 2), "changing by less than 0.2 eV for 0.11 < y < 0.31"; Table II. The two imported points enter none of these values; the plot and the values taken from [35] need correcting |
| B-16 | The maximum is plain in Fig. 1(d) and survives annealing | yes, in the block | none; "high P concentrations" is still one composition | — |
| B-17 | The distinct maximum is visibly absent at y = 0.11 | yes, in the block | none | — |
| C-02 | Samples C and D differ only in y; the deep maximum moves about 0.2 eV, as it does between the Mn-free layers A and B; Fig. 4(c) shows the same slope with and without Mn | partly | concern withdrawn: verdict Partially Supported → Supported, severity Major → none, with the caveats kept | Sec. IV.B (p. 9); Fig. 4(a–c) (p. 10). The claim is the direction of the shift, which appears in deep and near-E_F features; C-01 had been rated Supported on evidence of the same quality |
| D-01 | The deeper acceptor in (Ga,Mn)P is established and cited (refs. [10], [11]) | yes, in the block | none; the abstract presents it as demonstrated here | — |
| D-02 | P changes spectra and band positions at fixed nominal Mn | yes | none; no p–d quantity is measured | — |
| D-03 | The text words the assignment as "likely" and the references lack the shoulder | yes | none; the abstract's final conclusion builds on the assignment | — |
| D-04 | p. 7 offers level occupancy; p. 11 links a nearby acceptor level to valence-band character | yes (B-18) | none; neither derives the annealing response | — |
| E-01 | p. 12 acknowledges earlier use of the alloy as a platform | yes | none; "tuning impurity-state hybridization" rests on D-06 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-01 rated Major for a wording the paper itself qualifies | Severity Minor; moved to minor points | group_B, 06_synthesis | B-01 | no (severity) |
| 2 | B-13 rated Major though no stated conclusion uses the imported points | Severity Minor; issue moved to minor points; note that the plotted order is opposite to the red shift in [35] | group_B, ref_35, 06_synthesis | B-13 | no (severity) |
| 3 | C-02 narrower than the evidence warrants | Supported, caveats kept; old issue I-9 removed; tables, counts and summary updated | group_C, 05_methods, 06_synthesis | C-02 | yes |
| 4 | Mn2+ d–d lines called "spin- and parity-forbidden"; tetrahedral sites lack inversion | "Spin-forbidden, weakly allowed through p–d mixing" (still from recollection) | group_D, 01_checklist, 06_synthesis | D-05 | no |
| 5 | Fig. 5 transition called charge-transfer and not d–d without noting the caption's d states | Reworded: it differs from the intra-shell excitation of the II-VI analogy | group_D, 06_synthesis | D-05 | no |
| 6 | Reference E1 maxima given as 2.85–3.0 eV | About 2.9–3.2 eV | group_B | B-16 | no |
| 7 | B-06 interpolation uncertainty | About 0.008 eV | group_B | B-06 | no |
| 8 | C-05 readings at E_F | Rewritten: C and A overlap within line width | group_C | C-05 | no |
| 9 | C-01 omitted one exception near E_F (0.1 Å^-1, half height) | Noted | group_C | C-01 | no |
| 10 | Stone et al. composition range given as y < 0.04 | y < 0.03 | ref_uncited-stone | — | no |
| 11 | Lee and Ramdas without identifier; Edmonds identifier gave a year mismatch | DOIs added | citations.json, 01_checklist, ref_37, 06_synthesis | D-05, A-02 | no |

The synthesis issues were renumbered I-1 to I-8, and `claims.json` was rebuilt.

Final sweep: no source was found in error, so there is no erroneous use to remove.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-007 (ref. [10]): the 0.11 eV value is checked through Scarpulla et al. instead; only the page correction rests on its record.
- C-008: benchmark named in checklist item P-15 and methods Topic 1; marked there as not opened.
- C-009 (ref. [37]): what the II-VI analogy shows is unknown to this review.
- C-010 (ref. [42]): that it addresses localization is inferred from its title only.
- C-011 (ref. [36]): record only.
- Not sources, but recollection: the weakness of Mn2+ d–d absorption (D-05) and the usual name of the GaAs X-point level near 7 eV (C-06).
