# Verification log

Done in a fresh context: yes
Web access: yes (record lookups for C-001 to C-008; source texts read from copies downloaded earlier in this run)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Erratum to Ref. [25] | none | could not open | — | keep as unverified; no verdict of Contradicted rests on it |
| C-007 | Vilminot et al. 2006 | none | could not open | — | keep as unverified; A-05 stays Cannot Evaluate |
| C-008 | Journal version of the paper | metadata | could not open | — | keep as unverified; cited only to say it exists |

Valid: C-001, C-002, C-003 (quotations and the statements attached to them checked in the source text), C-004, C-005 (recorded quotation matches the statement) (5 sources). The record lookup matched all 8 entries (titles of C-006 to C-008 compared by hand).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-07, F(0k0) in P2'1/a | parallel to b for k odd | same | four positions of a general site with moments (mx,my,mz), (−mx,−my,−mz), (−mx,my,−mz), (mx,−my,mz): sum = (0, 4i·my·sin 2πky, 0), parallel to Q | yes |
| D-03, F(200) | only m_b | same | same four moments: (0, 4i·my·sin 4πx, 0), perpendicular to Q = 2a* | yes |
| D-07, Fig. 7c | 15 markers; (010), (030) small | 15; about 200-250 of 8000 | colour matched to the colour bar; marker diameter 54 px against 72 for (110); 7 markers smaller | yes, now quantified |
| C-04 | 0.18 uB/f.u., 0.046 uB/Cu at 14 T | same | 0.0073 × 140000 / 5585 = 0.183; /4 = 0.046; Ref. [27] Fig. 5c shows about 0.046 per Cu | yes |
| C-04, Ref. [25] Fig. 2a | per-f.u. susceptibility | 0.0078 cm3/mol | 0.14e-3 uB × 5585 / 100 Oe | yes |
| A-03 | 1.63 meV; 8.5-9.4 T | same | 2.03 × 0.05788 × 13.9 = 1.633; 1.0/0.1175 = 8.5; 1.1/0.1175 = 9.4 | yes |
| A-03, Fig. 1c | peak near 1.5 meV | intensity saturated about 1.1-1.6 meV | read again at 300 dpi | wording corrected |
| E-01, Fig. 9 | 0.018, 0.055, 0.027, 0.065 T; ratios 3.1, 2.4 | 0.019, 0.056, 0.027, 0.065; ratios 3.0, 2.4 | height-weighted centroids of the traces; 315.1/149.65 = 2.11 | yes |
| D-02 | 0.56, 0.54 | same | (32−18)/(43−18); (140−127)/(151−127) | yes |
| D-04 | 118 cps | same | 2360/20 | yes |
| F-04 | 6.7 | same | 10/1.5 | yes |
| C-06, Figs. 4, 5 | 1.6 K cross 5.8 T vs about 5.2 T; 1 T gap near 5 K | same | read again from both figures | yes |

## 3. Quotations

All 42 claim texts were matched against `paper_raw.txt`: 41 exact. E-03 was not matched because a page break and Fig. 9 split the sentence; checked by hand (end of p. 8 and start of p. 9), verbatim. Paper wording quoted in F-01 was checked by hand in Sec. IV.

## 4. Consistency

`claims.json` was built from the registry and the blocks with `build_claims.py --write`; the synthesis table was updated to the same values. No remaining difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | Brochantite is not uniaxial, so Hb need not equal Δ/gμB; the spin-flop reading is tentative | partly | severity lowered (Major to Minor) | Sec. IV, "It cannot be an ordinary spin-flop transition"; Abstract, "might be": correcting the gap leaves the tentative conclusion standing |
| C-06 | Specific heat and low-temperature M(H) fix the boundaries; the lines are guides | partly | severity kept; confidence High to Medium, a judgement experts may weigh differently | — |
| D-05 | A collinear P-1 model, allowing tilts, was tried and was worse; (200) requires m_b | no, the review said no tilted model was stated | answered with evidence (block and synthesis now report the P-1 test, unquantified); severity kept | — |
| D-06 | Pz data in the supplement show no c component; no transition for H∥c | partly | severity lowered (Major to Minor): what is missing from the main text is an upper limit | Sec. III B (Pz data, SM) and Sec. III A (no H∥c anomaly to 24.1 T): the claim is not shown wrong, only not judged here |
| D-07 | The R factors are in the SM; (010), (030) are weak residuals | partly | verdict changed to Cannot Evaluate; Major kept, since Fig. 7c still needs errors | Sec. III C, "More details on the refinement and its results are provided in the SM" |
| D-10 | All solutions with similar R share the feature; neither is claimed unique | partly | verdict changed to Cannot Evaluate; Major kept, it rests on D-07 | Sec. III C (solution set and SM) |
| E-01 | Splitting far outgrows bulk M/H, so local correlations develop; field-induced shifts are how they show | no | verdict raised to Supported: the claim is hedged and does not say the field is spontaneous | Sec. III D, spectrum unchanged above 20 K and evolving below, Fig. 9a,b |
| E-03 | The spectrum is far richer than six lines | no | answered with evidence (both structures allow the same 12; more maxima are seen) | — |
| E-06 | A spin-flopped state would have small a projection | yes | none | — |
| F-01 | The claim is only "might be", and the step shape is spin-flop-like | partly | verdict raised to Supported | Sec. IV, "the magnetization also shows a spin-flop-like shape with a smooth transition at Hb"; Fig. 1d |
| F-02 | Weakest coupling along a gives quasi-2D bc correlations | no, the review had omitted this argument | answered with evidence; verdict and severity kept (couplings unfitted, no spatial measurement) | — |
| F-04 | With Jb and Ja the range is roughly right; the conclusion does not depend on it | partly | verdict changed to Partially Supported; severity lowered (Major to Minor) | Sec. I, "three to one hundred", and Sec. IV, "about an order of magnitude smaller": the need for further couplings stands (F-03) |
| F-05 | These are approximate scales from bandwidths | yes | none | — |
| F-08 | M(a) exceeds M(c) to 30 T, unlike a spin flop; g is isotropic | no, the review had omitted this argument | answered with evidence; verdict and severity kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-08 read "finite magnetization" as a spontaneous zero-field moment; the context supports a field-induced one | Unsupported (Minor) to Supported; wording note kept | group_C, 05, 06 | C-08 | yes |
| 2 | E-01: field scaling presented as against the attribution; comparison with bulk M/H missing | reasoning rewritten | group_E, 06, citations | E-01 | yes |
| 3 | E-04 relied on E-01 for "quasi-static" | noted as untested | group_E, 06 | E-04 | no |
| 4 | D-05, D-10 and 05 asked for a tilted collinear model that the P-1 refinement already covers | corrected: tested, R factors not given | group_D, 05, 06 | D-05, D-10 | no |
| 5 | D-07 verdict did not follow the supplement rule | Cannot Evaluate, forbidden-reflection concern kept | group_D, 06 | D-07, D-10 | yes |
| 6 | D-06 severity | Major to Minor | group_D, 06 | D-06 | no |
| 7 | "1.5 meV is where the intensity peaks" read too precisely | intensity saturated about 1.1-1.6 meV | group_A, 00, 06 | A-03 | no |
| 8 | A-03 severity | Major to Minor | group_A, 06 | A-03 | no |
| 9 | F-01 | Supported | group_F, 06 | F-01 | yes |
| 10 | F-02 omitted the paper's hierarchy argument and said its scales make chains, not bc planes, the relevant unit | argument stated and answered | group_F, 06 | F-02 | no |
| 11 | F-04 labelled Contradicted although its main content holds | Partially Supported, Minor | group_F, 06 | F-04 | yes |
| 12 | F-08 omitted the M(a) > M(c) argument | added and answered | group_F, 06 | F-08 | no |
| 13 | E-03 missed that the paper counts two classes, then three, and that more than 12 maxima are visible | added | group_E | E-03 | no |
| 14 | C-04 missed that Ref. [25] is itself inconsistent by a factor of 4 | added; confidence High | group_C, 04, citations | C-04 | no |

Final sweep: no source was marked as an error. The phase files were searched for the superseded statements above; the Phase 5 line "No verdict changed" records Phase 5 only.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (erratum; A-03 and F-05 are held at Medium confidence for it), C-007 (A-05, Cannot Evaluate), C-008 (the note that a journal version exists). No verdict of Contradicted and no Critical severity rests on any of them.

After verification: 18 Supported, 12 Partially Supported, 4 Unsupported, 1 Contradicted, 7 Cannot Evaluate; no Critical, 9 Major, 15 Minor.
