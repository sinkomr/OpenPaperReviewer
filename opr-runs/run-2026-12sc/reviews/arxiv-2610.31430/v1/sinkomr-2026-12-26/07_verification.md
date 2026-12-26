# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Utschick, PhD thesis (ref. [46]) | none | could not open | none | stays unverified; D-04 stays Cannot Evaluate |

Valid: C-001 to C-011 (11 sources). C-001 to C-006 were reopened as the downloaded arXiv texts and their quotations found; C-008 to C-011 abstracts were read in this phase from OpenAlex records; C-007's recorded quotation was found in its arXiv text. Record lookup: C-001, C-002 and C-007 differ only in year (arXiv against journal); C-012 has no identifier.

The sources are valid for their quotations. Where the review attached more to C-001, C-002 and C-003 than they say, see corrections 1 to 4. The benchmark sources inside the core checklist cards are not cited by the review for any statement and have no entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02, I-1: ωL/c, L = 0.2 m, 5 kHz | 2.1e-5; cube 9e-15 | 2.09e-5; 9.2e-15 | 2π·5000·0.2/3e8 | yes |
| A-01: (ωL/c)^2 at 1, 5, 20 kHz | 1.8e-11, 4.4e-10, 7.0e-9 | same | as above | yes |
| A-02, A-04, I-2: v/(2L); v/(πd) | 12 kHz; 16 kHz | 12.5; 15.9 kHz | 5000/0.4; 5000/(π·0.1) | yes |
| I-2: [36] mode scaled to a 0.3 m magnet (added in Phase 7) | about 6 kHz | 5.6-6 kHz | 1.4 kHz × (1.2 to 1.3 m)/0.3 m | yes |
| E-04: SQUID floor at ε = 200ħ, 5 kHz | 4.9e-20; factor 14 | 4.86e-20; 14.1 | sqrt(200) × 3.44e-21 | yes |
| E-04, C-05 note: thermal ASD at Q = 5e5 | 1.2e-20 | 1.20e-20 | 2.68e-21 × sqrt(20) | yes |
| E-02: 5 kHz minima, ripple, Zn | −33.33, +34.18 Hz; 1.092; 0.529 Ω | same | reran the reviewer's fit script (four fitted parameters) | yes |
| E-03: Table III sums | 4.36, 3.45; ratio 1.26 | 4.36, 3.45; 1.264 | quadrature of Table III | yes |
| C-02: Q from Fig. 3 readings | 4.9e5, 4.8e5 | 4.87e5, 4.79e5 | πf0·t/ln(V0/V1), from the recorded readings | yes |
| C-03: loaded Q | 2.66e5 | 2.66e5 | 1/(1/5e5 + 1/5.7e5) | yes |
| F-02 | 1e-25 | 1e-25 | 1e-4 × 1e-12 × 1e-9 | yes |

Figure 4 was viewed once: about 1e-20 at 1-2 kHz, a few 1e-21 above several kHz, as E-04 states.

## 3. Quotations

All 32 claim texts were matched by `build_claims.py` (25 exact, 2 as words only, 5 not found). A-03, B-01, D-05, D-06 and E-01 were then found verbatim after removing hyphenation and line breaks; B-02 is split by a page break. F-01 is split by a column and equation break and was checked by eye in the extracted text. Pages were checked: A-04 and A-05 are on p. 3, not p. 4 (corrected). The paper phrases quoted in the synthesis were found. The source quotations in I-1 and in the D-05 note are verbatim.

## 4. Consistency

No difference remains between the scrutiny blocks, the synthesis table and `claims.json`, which was rebuilt from the blocks after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Magnet and pickup are distinct bodies with resonances outside the band, so a mixed rigid/free case gives order h; the coupling is stated as assumed | partly | verdict lowered (Contradicted to Unsupported); Critical kept | Sec. II p. 3 and Sec. III p. 3 answer "contradicted": the nulls in [23] and [36] apply to limits the paper does not commit to. It does not establish the coefficient, and bodies of this size have modes inside the band, so Critical stands |
| A-01 | The sentence claims proportionality only | no | verdict lowered to Supported | Abstract and Eq. (15): linearity in B0 and h holds in every limit; the size is Eq. (10), judged in A-02 |
| A-03 | A loop near a deforming magnet reads O(hB0) flux | yes, for other geometries | none (Major) | — |
| A-04 | It is stated as an assumption | yes: it is a premise with no design behind it | none (Major) | — |
| A-05 | The sentence is about readout enhancement of whatever field is induced; the channel is called assumed | partly | verdict lowered to Unsupported; severity lowered to Major | Sec. III p. 3 ("assumed signal channel") and Sec. VII. The cited works do not say it, which is absence of support, not contradiction; A-02 already carries the Critical point |
| A-06 | The comparison is with parametric R, L, C modulation, and the channel is called assumed | no | severity lowered to Minor | Sec. III pp. 3-4: the preceding sentences and "assumed signal channel"; magnet deformation also enters as external flux |
| C-05 | The paper says this coil cannot detect the signal and Q at 14 T is a future target | partly | severity lowered to Minor | Sec. IV p. 7; Abstract; Sec. VII: no conclusion uses the prototype as proof of at-field performance |
| D-02 | Stated as a future development target | no | severity lowered to Minor | Abstract; Sec. VII: the sensitivity is conditional on it |
| D-03 | Hedged ("not necessarily expected") | no | severity lowered to Minor | Sec. IV p. 9; Sec. VII keeps high-field Q to be validated |
| D-05 | Projections do not rely on feedback cooling | no | severity lowered to Minor | Sec. VII: "Further cooling alone provides only modest improvement"; verdict unchanged |
| D-06 | Operation of the detector at that temperature is said not to be established | no | severity lowered to Minor | Sec. V.B p. 12; headline values are at 10 mK and E-03 holds without the cold cases |
| E-04 | The claim is explicitly conditional and the numbers follow from the model | partly | verdict lowered to Partially Supported; severity lowered to Major | Abstract ("Under the assumed flux coupling"), Sec. V opening, Sec. VII. The conditional circuit projection stands; it is not a sensitivity of the described detector |
| F-05 | The outlook is "Subject to these developments" | no | severity lowered to Minor | Sec. VII, including validation of the flux response |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The coupling analysis said rigid magnet with free pickup was the one route to an order-h signal; it omitted free magnet with rigid pickup | Added the mirrored case (+h_zz/2) | 03 group A, 06 | A-02 | with 2 |
| 2 | [36]'s null (f ≫ fmin, freely falling loop) was presented as applying to the proposed arrangement, and its order-one gain elsewhere was omitted; the summary said the cited sources give no or cancelled signal without naming the limits | Limits stated; verdict Unsupported; summary and plain-language text rewritten | 03 group A, 04 ref_36, 06 | A-02, A-05 | yes: A-02, A-05 |
| 3 | A-05 and ref_36 called the sources contradictory to the sentence; they are silent on pickup Q | "Does not support" | 03 group A, 04 ref_36, 06 §6 | A-05 | yes |
| 4 | [29]'s cancellation was quoted without saying its magnet is a toroid | Added | 03 group A, 06 | A-02 | no |
| 5 | A-01 judged the coefficient, which the claim does not state | Supported | 03 group A, 06 | A-01 | yes |
| 6 | E-04 was judged without the condition the sentence states | Partially Supported, Major | 03 group E, 06 | E-04 | yes |
| 7 | Severities of A-06, C-05, D-02, D-03, D-05, D-06, F-05 did not meet the Major test | Minor; synthesis sections rebuilt | 03 groups A, C, D, F; 06 | listed | no |
| 8 | A-04 and A-05 located on p. 4 | p. 3 | 00, 01, 02, 03 group A, 04 ref_23 and ref_36, 06 | A-04, A-05 | no |
| 9 | Bc2 = 13 T given without saying it is the source's value for a sputtered film | Qualified | 03 group D, 05, 06 | D-03 | no |
| 10 | "at least a factor 14" for the re-optimized SQUID floor | Exact scaling, factor 14 | 03 group E | E-04 | no |
| 11 | B-03 invoked ref. [25] without opening it, for a point that is algebraic | Removed | 03 group B | B-03 | no |

Final sweep: no source was marked as an error. The phase files were searched for the withdrawn readings ("Contradicts" for [36], the Critical ratings of A-05 and E-04, p. 4 for A-04 and A-05); none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (thesis, ref. [46]); only D-04, which is Cannot Evaluate. Not sources but recalled values, marked as unchecked where used: the critical fields of lead and of bulk NbTi wire.
