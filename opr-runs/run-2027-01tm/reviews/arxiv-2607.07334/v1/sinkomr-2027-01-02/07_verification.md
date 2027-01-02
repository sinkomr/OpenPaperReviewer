# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by `verify_citations.py`; source texts read from the copies downloaded for this run)

## 1. Sources

No source was found in error and none could not be opened. C-001 to C-013 (13 sources) pass the record lookup, and each recorded quotation was found in the copy read (C-008 by hand, ligatures defeating the plain match). One description of C-007 was wrong and is corrected below (the source does state a temperature). The synthesis also notes the year of the paper's Ref. 48 from its DOI record (rechecked: 2026); that is a record check, not a source the review relies on.

Valid: C-001 to C-013 (13 sources).

Own checks of what the findings rest on:

- **Shared Hall traces (B-06, I-3).** Vector paths of p. 3 of the paper and p. 2 of C-007, extracted with `pdftocairo -svg`. With axes set from tick labels, each paired trace has a linear-fit slope of 0.996 to 0.999 and an rms residual of 0.06 to 0.09 mΩ. Detrended noise: r = 0.99 for the four pairs, at most 0.31 for the other twelve. Field range ±0.418 T in both. Confirmed.
- **Lead assignment (C-03, B-09).** Fig. 1b: current between a top lead and the second bottom lead; voltage between the first and third bottom leads. Confirmed.
- **Reciprocity (B-05, B-07, C-07).** C-001 states that interchanging current and voltage leads at fixed Bz equals reversing the field, between time-reversed states. Confirmed; a caveat on symmetric field-odd terms was added.
- **Field parity (A-04, E-02).** C-006 applies its test to V2ω(B) − V2ω(0): odd for the nonlinear Hall effect, even for thermoelectric voltage.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 exponent | 1.24 | 1.24 to 1.25 | log-log fit of Fig. 3 vector paths, 0.05 to 0.5 mA | yes |
| D-02 point values at 0.49 mA | 0.240, 0.221 µV | 0.248, 0.224 µV | vector paths, axes from tick labels | replaced |
| D-05 ratio | 11 | 10.8 | 0.248 / 0.023 | yes |
| D-03 exponent | 1.8 | 1.73 to 1.80 | fit of Fig. 4a | yes |
| E-02 field dependence | about 1%, nearly even | 1.4%; odd part about ±0.01 µV | range 4.732 to 4.799 µV; up(B) ∓ down(−B) | no, corrected |
| D-08 branch separation | 0.05 µV | 0.065 µV | maximum difference of the two paths | no, corrected |
| B-01 ordinary Hall voltage | 0.4 to 0.8 nV | 0.5 to 1 nV | 0.025 to 0.05 µΩ·cm at 0.4 T / 1 µm × 2 µA, slopes read from C-002 | order agrees, corrected |
| B-06 scale | 1.97 to 2.00 nV/mΩ | 2.00 | tick calibration of both figures | yes |
| B-09 | 0.5 µΩ·cm | 0.5 | 10 nV / 2 µA × 1 µm | yes |
| A-05 | 2 pW | 2 pW | (2 µA)² × 0.5 Ω | yes |
| D-04 | 1.3×10⁻⁷ W | 1.25×10⁻⁷ W | (0.5 mA)² × 0.5 Ω | yes |
| D-10 | factor 19 | 18.8 | 4.675 / 0.248 | yes |

## 3. Quotations

The 36 claim texts were matched against the paper's text. Those the plain match missed (symbols, ligatures, line and column breaks) were matched again on letters only; B-06, D-09 and D-10 were then checked by eye. All are verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks with `build_claims.py --write`; the synthesis table was updated to match for D-02 and B-06. The registry entry B-06 listed Ref. 58 as cited for that claim; the sentence carries no citation, and the entry was corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-07 | Offered as an interpretation; bulk spin splitting gives a direction-dependent sign | partly | answered with evidence (symmetric-term caveat added); stays Critical | — |
| E-02 | Au reference shows no signal, so the dipole comes with spin injection | partly | answered in block; wording on parity corrected; stays Critical | — |
| A-04 | Layout follows Ref. 27; Au reference and V2ω_xx are small | partly | answered with evidence; stays Major | — |
| B-01 | Signal is field-odd, hysteretic and absent with Au | yes | none | — |
| B-05 | Two configurations with opposite slopes are plotted | yes | none | — |
| B-06 | The lead pattern has four-fold layout, so 90° is possible and the preprint's 20° may be wrong | no | verdict kept (outside source inconsistent); confidence High to Medium; severity stays Major, since angle and temperature of headline data need to be established | — |
| B-07 | The statement is about a properly rotated Hall measurement | yes | none (caveat added) | — |
| C-03 | Probe separation is 20 to 80 µm | yes | none; Fig. 1b shows the probes beside a current lead | — |
| C-04 | Au reference shows no AHE | yes | none | — |
| C-05 | Surface states are established by ARPES (Refs. 43, 44) | yes | none | — |
| D-01 | Au reference and small V2ω_xx | yes | none | — |
| D-02 | The law is claimed for high excitation, shown linear in I² in the inset | partly | verdict lowered, Contradicted to Partially Supported; severity stays Major | Fig. 3 inset and caption; Sec. III ("high ac excitations"). At high current the data are linear in I², so a quadratic term is present there; the offset means V ∝ I² itself is not shown |
| D-06 | Large Ni-Au contrast in both harmonics | yes | none | — |
| E-03 | Bulk-boundary correspondence supplies the dipole | yes | none | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review said the preprint gives no temperature for the shared traces; its Fig. 2 caption gives 1.2 K (this paper: 30 mK) | Stated both temperatures | group_B, synthesis, ref_58, 05, citations | B-06, B-01 | no (confidence lowered, see defence pass) |
| 2 | V2ω(B) described as nearly even and not reversing | Mostly even, with an odd part of about 0.2% of the signal; no change of sign | group_A, group_E, synthesis, ref_27, 05 | A-04, E-02 | no |
| 3 | D-02 judged without the high-current restriction | Lowered; defence stated | group_D, synthesis | D-02 | yes |
| 4 | Overlay figure had a horizontal offset from the review's own axis calibration | Redrawn with tick calibration; the traces coincide | figures/fig2_overlay.png, synthesis | B-06 | no |
| 5 | Hall-part argument did not mention a possible symmetric field-odd term | Caveat added, marked as this review's note | group_B, group_C, synthesis | B-05, B-07, C-07 | no |
| 6 | Figure readings and ordinary-Hall estimate slightly off | Updated (section 2) | 00, group_B, group_D, synthesis | B-01, D-02, D-05, D-08, D-09 | no |
| 7 | Remarks not needed for the finding (whether the paper says the traces appeared before; overlap of author lists) | Removed; the review states only what the two documents show | group_B, ref_58 | B-06 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The Ni saturation field (C-06) and the symmetric-term caveat (B-05, B-07, C-07) are this review's own recollection or argument and are marked as such.
