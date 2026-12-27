# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened.

Valid: C-001 to C-013 (13 sources). All 13 records matched (C-009, C-011 and C-013 after a retry following HTTP 429). Supporting quotations were found in the text of C-001, C-002, C-003, C-004, C-008, C-011 and C-012 (copies downloaded earlier in this run, re-opened here) and in the abstracts, re-fetched, of C-005, C-006, C-007, C-009, C-010 and C-013. Behind Major findings: C-002 (231 MW m⁻² K⁻¹, ±20%), C-003 (244; (001) Ga2O3, 3C-SiC, 1000 °C anneal), C-001 (162.1 and its comparison table), C-004 (κ[100] = 11), C-012 (penetration depth formula) say what is attached to them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06, C-08: digitized overlaps | 63.2→69.6; 70.9→74.3; 41.7→56.4 | 62.9→69.2; 70.3→73.6; 41.7→56.3 | own 600 dpi digitization, Σ min of area-normalized curves (text: 62.6→68.6, 70.1→73.2, 41.7→56.0) | yes |
| C-08, I-3: common bulk references | 41.7→45.7; 51.3→56.4 | 41.7→45.5; 51.3→56.3 | A references, then Si-A references, for both interfaces | yes |
| C-06: interface/Ga2O3 at fixed reference | −0.3 to +0.2 | −0.9 to −0.3 | 62.9→62.0; 69.5→69.2 | yes in substance; range widened |
| C-06, C-08: robustness to energy offset (new) | — | 3-way rise 2.7-5.0; interface/Ga2O3 −7.5 to +0.8 | Si-A set shifted up 1-4 meV | supports the finding |
| C-08: bulk Ga2O3/SiC overlap | 47.6 vs 61.1 | 47.8 vs 61.2 | as above | yes |
| C-06: bulk Ga2O3 peaks | 31, 28.5 meV | 30.8, 28.3 meV | curve maxima | yes |
| C-12: 0-20 meV integrals | 92, 95 | 98.0, 100.3 | trapezoid on Fig. 3f | yes (equal) |
| C-11: 20-40, 40-60 meV | 115/74, 59/27 | 118/76, 59/31 | same | yes |
| C-14: total conductance | 266, 202; ratio 1.31 | 280, 223; ratio 1.25 | 0-120 meV; the earlier total for GaOSiC-A left out weight above 60 meV | no; corrected |
| C-14: calculated/measured | 1.6, 2.4 | 1.7, 2.6, only if W on the axis means MW | 280/165; 223/86 | no; corrected, assumption stated |
| D-02: ITC from TBR | 165 | 165.0 | 1000/6.061 | yes |
| D-02: Ga2O3 equivalent thickness | ≈67 nm | 66.7 nm | 6.06e-9 × 11 | yes |
| D-02: penetration depth | ≈1.0 µm | 1.03 µm | sqrt(11/(π × 1e6 × 3.3e6)); heat capacity recalled | yes |
| D-04: ratio and spread | 1.92; ±0.5 | 1.92; ±0.54 | 165/86; 1.92 × sqrt(2) × 0.2 | yes |
| D-06 | 1.8% | 1.8% | 165/162.1 | yes |
| A-07 (random) | 5.4 | 5.45 | 2.86e-3/5.25e-4 | yes |
| E-01 (random) | 468→415 K | 468→415 K | 293.15 + 175; 293.15 + 122 (Fig. 4d re-viewed) | yes |

Fig. 4b was re-viewed: near 2 ns the data lie toward the −20% curve, as D-02 and D-03 state. No thinning or Ga2O3 thickness appears anywhere in the paper's text.

## 3. Quotations

All 46 claim texts were matched by `build_claims.py`: 45 exact, 1 as words only (C-08, split by a page number in the text extraction; checked by hand, verbatim), none missing. The quotations "among the highest" and "markedly enhanced" were checked in Secs. 2.4 and 2.3.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. Appendix A of the synthesis was updated for C-11, C-12 and C-14. No other difference found by the validator.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | The simulated spectral conductance has a peak near 28 meV | no; block said the simulation had no counterpart | text corrected; verdict and severity kept, since a conductance peak does not show the measured EELS weight is interfacial | — |
| C-06 | Each sample's own bulk reference cancels session offsets and thickness effects | partly | answered with evidence (alignment test); kept | — |
| C-08 | Same | partly | answered with evidence; kept | — |
| C-12 | The gain that matters is at the 28 and 55 meV modes; low energies are a side remark | no | severity lowered, Major to Minor | Sec. 3 rests bridging on the modes near 28 and 55 meV; Fig. 3f gain at 20-60 meV exceeds the total calculated gain. Removing the low-energy sentence leaves every conclusion standing. |
| C-13 | Fig. 3f shows added peaks and Fig. 3c,d a 55 meV mode | yes | none | — |
| C-14 | The 20-60 meV contributions do account for the calculated gain; no quantitative match with TDTR is claimed | partly | severity lowered, Major to Minor | Fig. 3f (20-60 meV gain larger than total gain); Sec. 3 draws its conductance values from TDTR, not MD. A caveat leaves the conclusions standing. |
| D-01 | Three or more spots, multilayer fit (Sec. 4.5); 86 is near the literature 105 (Sec. 2.4) | yes: inputs, spread and trace are still absent | none | — |
| D-02 | ±20% curves show sensitivity (Fig. 4b) | yes, D-03 | none | — |
| D-04 | Same instrument and model, so errors cancel | yes: cancellation needs equal Ga2O3 thickness, not stated | none | — |
| D-05 | Structure differences are what the Si layer produces; thickness limit is acknowledged (Sec. 2.4) | yes | none | — |
| D-06 | Sec. 2.4 limits it to "among the highest" in peer-reviewed work | yes: abstract and conclusion drop the limit | none | — |
| E-03 | A simulation is the usual first evidence of device benefit | yes: it inherits D-02 and unstated properties | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | GaOSiC-A calculated total omitted weight above 60 meV | 280/223, ratio 1.25 | group_C, 05, 06 | C-14 | no |
| 2 | Absolute calculated/measured ratios assumed MW although the axis prints W, without saying so | assumption stated; 1.7 and 2.6 | group_C, 05, 06 | C-14 | no |
| 3 | 28 meV said to have no counterpart in simulation | Fig. 3f peak added | group_C, 06 | C-04 | no |
| 4 | Fixed-reference range for interface/Ga2O3 too narrow; offset reply unanswered | range updated; alignment test added | group_C, 06 | C-06, C-08 | no |
| 5 | Severity higher than the rubric's test supports | Major to Minor | group_C, 05, 06, claims.json | C-12, C-14 | no |
| 6 | Confidence High although the wording can be read as "distinct peaks" | Medium | group_C, 06, claims.json | C-11 | no |
| 7 | C-013 (abstract only) co-cited for sensitivity and uncertainty practice | cited for the multilayer model only | 05 | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none; all 13 listed sources are confirmed. The level refers to sources only. Separately, some reference values are recalled, with no source opened, and remain unverified: Ga2O3 heat capacity (TDTR penetration depth, D-02, I-1), Si plasmon energies and epitaxy activation energy (B-06), Grüneisen range (C-03), atomic densities (group B), aluminium peak positions (A-05). None carries a Contradicted verdict; the heat-capacity estimate supports, but is not the sole basis of, a Major finding. SI [5] and [6] were read as abstracts only (A-10).
