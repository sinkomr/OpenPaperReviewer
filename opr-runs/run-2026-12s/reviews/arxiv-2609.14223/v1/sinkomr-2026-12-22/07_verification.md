# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Freude and Haase 1993 (ref. 47) | metadata | could not open | none | stays unverified; C-05 stays Cannot Evaluate |
| C-010 | Fukushima and Roeder (ref. 46) | metadata | could not open | none | stays unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-011, C-012, C-014 (11 sources).

C-001 to C-008 and C-011: each recorded quotation was matched against the downloaded PDF, and the passages behind the review's statements were read (C-001 Fig. 1c and discussion; C-007 abstract; C-005 abstract; C-011 off-resonance passage; C-003 trigonal-distortion passage; C-004 NMR-spectrum and outlook passages; C-006 and C-008 results; C-002 temperature-dependence passage). C-012 and C-014 were confirmed on the arXiv abstract. The record lookup reported year or first-author differences for eight entries; these are preprint against journal records. The published author order of C-001 (Cong first) was checked by DOI record.

The checklist cited two wrong ids (C-012 for nutation, C-008 for field-induced multipoles) and one with no entry (C-013). These were labelling errors in the review's own table, not source errors (section 6).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-08, I-1 first-order std | 0.77 nu_Q; nu_Q ≲ 26 kHz | 0.775; 25.8 kHz | weights I(I+1)−m(m−1); sqrt(3.0 × 1/5); 20/0.775 | yes, only if satellites are observed |
| B-08 second-order branch (added here) | about 0.7 MHz | 0.71 MHz | nu2 = −(15/16)(nu_Q²/nu0)(1−µ²)(9µ²−1); std 0.906 nu_Q²/nu0; nu0 = 22.77 MHz; sigma = 20 kHz | new |
| Topic 2 hyperfine coupling | −1.1 T/µB | −1.12 | ΔK = −0.142%; Δchi = 1/690 − 1/1345 = 7.1e−4; (ΔK/Δchi) × 5585 G | yes |
| B-08 field spread | 7 mT, 0.006 µB | 6.98 mT, 0.0062 | 20 kHz / 2.8646 MHz/T; /1.12 | yes |
| Topic 2 moment scale | 0.2 µB → 640 kHz | 642 kHz | 1.12 × 0.2 × 2.8646 MHz | yes |
| E-02, E-07, I-2 field-induced size | about 2% | 2.3% | mu_B × 7.95 T = 0.46 meV; /20 meV (order of magnitude, unit matrix elements) | yes |
| E-02, E-07 symmetry | T1g × A2g = T2g | same | axial H is T1g, JxJyJz is A2g; both time-odd, product time-even | yes |
| C-04 coil Q | H1 up to about 2 times | 1.9 | skin effect: H1 ∝ rho^−1/4; rho(75 K)/rho(5 K) ≈ 12 for assumed RRR 100 | yes, as a speculative upper size |
| C-03 offset | delta ≈ 2.8 gamma B1 | 2.83 | sqrt(1 + x²) = 3 | yes |
| D-05, Topic 5 recovery | beta ≈ 0.87 | 0.86–0.89 | analytic I = 7/2 central-transition recovery (1/84, 3/44, 75/364, 1225/1716; rates 1, 6, 15, 28), stretched fit; depends on delays sampled | yes |
| D-04 gap | 20–22 meV | 19.6, 22.5, 21.3 | 30, 35, 40 K against 50 K, constant 0.068 subtracted | yes |
| A-03 | mu_eff about 7% low | 7.3% | 1 − sqrt(0.86) | yes |
| A-05 | 1.654; 1346 | 1.654; 1345.8 | sqrt(8C); 460.4/C | yes |
| B-09 | 0.36 MHz | 0.35 MHz (11 T), 0.31 MHz (7 T) | 23Na widths × 0.254 | rounded; 7 T, 5 K value added |
| Fig. 2 readings (B-05) | 4–5 kHz at 20–35 K | 3.8–4.5 kHz; 2.5 at 5 K | figure re-read | corrected |
| Fig. 2b readings (B-07, B-08) | 6 to 20–22 kHz | same | figure re-read | yes |
| Fig. 3 maxima (C-02, I-1) | 4.5, 4.0, 2.4, 1.5; offsets −0.5 to −2 | same | figure re-read | yes |

## 3. Quotations

All 48 claim texts were matched against the paper's text: 44 exact, 1 as words only (C-06) and 3 not found (A-04, A-08, B-05). The four were checked by hand and are verbatim apart from line-break hyphenation and a page break. Short quotations inside Critical and Major blocks were checked against the text and found as quoted.

## 4. Consistency

`claims.json` was built from the registry and blocks. No verdict, severity or confidence differs between blocks, synthesis table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | A threefold shift is large, nutation is a standard probe, and the line broadens too | partly | answered with evidence: no alternative is shown to give the whole factor; conditional nu_Q bound stated; verdict and Critical kept | — |
| E-01 | Width, skew, Knight shift and beta all change near 50 K without using nutation | yes | none; these are compatible with magnetic effects. Wrong remark about the paper corrected | — |
| E-02 | A field-induced quadrupole of about 2% is too small to explain the shift | no | answered: no nu_Q is measured, so the needed size is unknown | — |
| E-04 | A field-induced quadrupole is still a subdominant quadrupolar part | yes (E-04) | none; it would not be a second primary order or intrinsic to zero field | — |
| E-05 | The compound is stoichiometric with no intended doping | yes | none; one sample, secondary phase and suspected antisites remain | — |
| B-06 | Ref. 21 simulations link skew to shift anisotropy plus distortions | yes | none | — |
| B-08 | Muon data and nutation together support both contributions | yes | second-order branch added | — |
| C-01 | The sentence says only "consistent with" | yes | none; there is no like-for-like paramagnetic point | — |
| C-03 | Fields much weaker than H1 do not change nutation | yes (strongest reading) | none; H1 is not given | — |
| D-06 | The sentence says "probably" | yes | none; no measurement links beta to distortion | — |
| E-03 | The abstract claims support, not proof | yes | wording of literature attribution corrected | — |
| E-06 | Conventional means single-order cubic models | yes | none | — |
| E-07 | "By itself" is true at zero field | yes | none; the data are at 7.95 T | — |
| E-09 | Na and Ca share a site | yes | none; the predicted effect comes from Na impurities | — |
| E-12 | A sharp onset indicates a cooperative transition | yes | none; a magnetic transition does the same | — |
| E-14 | Ref. 28 allows local distortions | yes | none | — |
| E-15 | Widths and T1 are new constraints regardless | yes | none | — |

No severity or verdict was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | nu_Q ≲ 26 kHz was used without its condition in C-04 and the synthesis | condition and second-order branch stated | group_B, group_C, 05, 06 | B-08, C-04 | no |
| 2 | E-01 said the paper does not discuss the doped onset difference; p.4 does | sentence corrected | group_E | E-01 | no |
| 3 | E-03 cited Thompson et al. for an octupolar proposal; they report long-range magnetic order | cites C-002, C-008; C-006 described as it is | group_E | E-03 | no |
| 4 | B-09 omitted the 5 K, 7 T width in the source | added | group_B | B-09 | no |
| 5 | Mode–mean separation and 50 K mean misread slightly | values corrected | group_B | B-04, B-05 | no |
| 6 | Field-induced size not tied to the unknown nu_Q | sentence added | group_E, 06 | E-02 | no |
| 7 | E-13 did not mention what the source does say about a higher onset | added | group_E | E-13 | no |
| 8 | Synthesis grouped the boundary result with coexisting states | reworded | 06 | E-06 | no |
| 9 | "All measurements are at 7.95 T" | "All NMR" | group_E | E-02 | no |
| 10 | Wrong or missing citation ids in the checklist | fixed | 01 | — | no |
| 11 | C-008 quotation did not cover the no-moment statement; C-012 URL was a search query | replaced | citations.json | B-10, F-02 | no |

Final sweep: no source is marked as an error. A search of the phase files found no remaining C-013 reference outside this log.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (the I = 5/2 nutation trend, C-05; its mention in C-04) and C-010 (mention in C-04). No Critical or Major finding rests on them. Also unverified by any source: RF enhancement in magnetic solids (C-03) and the coil-resistivity assumption (C-04).
