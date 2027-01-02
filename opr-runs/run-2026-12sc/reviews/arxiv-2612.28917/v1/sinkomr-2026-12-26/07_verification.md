# Verification log

Done in a fresh context: yes
Web access: yes (one repository host was refused by the session's network settings; no source depended on it)

## 1. Sources

No source was in error or could not be opened.

Valid: C-001 to C-011, C-013 to C-015 (14 sources; there is no C-012). `verify_citations.py` matched all 14 records. The two publisher corrections on C-006 were not read; no retraction was reported.

Opened in Phase 7: C-003, C-004, C-006 (author preprint) and C-001 (author preprint arXiv:1609.04848) fetched again; C-002 fetched again; C-001's published text read from the copy fetched earlier in this run (the host returned an error to Phase 7); C-005 full text read from the copy fetched in this run, with p3 rendered; C-007 to C-011 and C-013 to C-015 abstracts fetched from OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1: sign changes | −19° and −32°, ±2° | −19.0 ± 1.6°, −31.2 ± 1.8° | least squares a cos θ + b sin θ on points read again from Fig. 8 | yes |
| E-01: field scale | 0.099 T; 0.3 T; 0.2 T | same | 2/(30 × 0.6717); π × that; 4/(30 × 0.6717) | yes |
| B-09, I-2: flux scale | about 10 mT, ratio about 30 | 10.4 mT, 30 | 2.07×10⁻¹⁵/2×10⁻¹³; 0.31/0.0104 | yes |
| B-06: cos² prediction | 9.4, 2.5, 11.5 | same | 14 cos²(θ − 65°) at 100°, 0°, 90° | yes |
| F-02: channel estimates | 90, 210, 450 | 90, 215, 450 | 9 µA / (100, 41.9, 20.0 nA) | yes |
| C-02: one-resistor γ | 40 or 80 | 80 with the factor 2 | 2 × 0.04/(400 × 2.5×10⁻⁶) | yes |
| E-06: Eq. 27 | 124 | 123.5 | gμB αR τ²/(eħ εF W) | yes, but see correction 1 |
| E-07: 1D estimate | about 350 | 348 | fh (h/2e²)(h/e) ΓSO (L/vF) gμB/(εF² N² R0) | yes |
| Model, F-02 and I-4: channel numbers in simulations | 150–300 | 60–300 | Figs. 6, 24, 25, 26b | no, corrected |

Figure readings looked at again: Figs. 3a–c, 5, 6, 7a, 8, 15b, 16b, 17.

## 3. Quotations

All 38 claim texts were matched against the paper's text by `build_claims.py`: 35 exact. B-02 was checked by hand and is verbatim (the extraction joins "in-plane"). B-06 had lost the square in "cos(θ − θM)2", restored from the rendered page 8. E-07 carried an extraction artefact in its units, corrected.

## 4. Consistency

`claims.json` was built from the registry and blocks after all changes. The synthesis table was edited to match every changed verdict, severity and confidence.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 | The fitted phase is uncertain | yes: the data peak 25° from the spin axis | none | — |
| B-09 | "The effect" means the nonreciprocity, which is not smallest on the axis | no | answered with evidence (the sentence follows a remark on Ic decay); confidence lowered to Medium | — |
| C-01 | The agreement with the diode anisotropy, and a signal along the wire, argue against a thermal origin | no | answered with evidence in C-01 and I-3; verdict kept because current linearity is shown nowhere | — |
| C-02 | The circuit correction is mentioned and only an order of magnitude is claimed | no | severity lowered | p11 (W resistances taken into account) and p13 ("To conclude, …" order of magnitude): no headline claim rests on the size of γ |
| D-01 | θa = −25 ± 5° covers both | yes: separate curves and raw data differ by about 12° | none | — |
| D-02 | The claim says the same nanowire, and the segments are stated | no | verdict raised to Supported | p6–7 and p11 state which segment dominates each signal; the claim as written is true. The comparison stays judged in D-01 and F-01 |
| E-01 | Only qualitative agreement is claimed; the half-width of the simulation may differ | partly | answered with evidence (Fig. 6 half-width gives still less than 0.6 T) | — |
| E-05 | It is offered as a proposal needing experiments, and Fig. 6c shows its effect | no | verdict changed to Partially Supported, severity lowered | p10 ("we surmise"), App. B2 ("expected"), p14 ("We suggest … Further experiments are needed"): the conclusions do not treat the mechanism as established |
| F-01 | The abstract says only "suggests" | yes: the narrower statement is that reading; headline rule gives Major | none | — |
| F-02 | "Consistent with" is weak, and the appendix uses 60–90 channels | no | channel numbers corrected; verdict kept, as the field scale is not reproduced and N is not constrained | — |
| F-03 | It is only proposed | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Eq. 27 had not been compared with its source: Vaz et al. Eq. 12 has a factor 3π/2 that the paper omits, giving about 580 A⁻¹T⁻¹ | E-06 rewritten; C-005 read in full; synthesis no longer lists the estimate as reproduced | group_E, ref_3, synthesis | E-06 | Supported, no severity → Partially Supported, Minor |
| 2 | E-05 rated without the paper's own hedging | see section 5 | group_E, synthesis | E-05 | Unsupported, Major → Partially Supported, Minor |
| 3 | D-02 judged a comparison the claim does not make | see section 5 | group_D, methods, synthesis | D-02 | Partially Supported, Major → Supported |
| 4 | C-02 severity | see section 5 | group_C, synthesis | C-02 | severity Major → Minor |
| 5 | C-03 counted the zero-field offset only: the field-dependent even part is smaller than the odd part, as the sentence says | block rewritten | group_C, synthesis | C-03 | Contradicted → Partially Supported (Minor); confidence High → Medium |
| 6 | B-09 alternative reading not acknowledged; orbital-phase estimate lacked its own counter-argument | added | group_B, synthesis | B-09 | confidence High → Medium |
| 7 | Simulations said to use 150–300 channels; the appendix uses 60–300 | corrected | group_F, synthesis | F-02 | no |
| 8 | Thermal alternative stated without the problem that its simplest form vanishes along the wire | added | group_C, synthesis | C-01 | no |
| 9 | Fig. 6 half-width not used | added | group_E | E-01 | no |
| 10 | Claim texts B-06 and E-07 not verbatim | restored | registry, group_B, group_E | B-06, E-07 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-007 to C-011 and C-013 to C-015 were read as abstracts only; the spin-orbit rate the paper takes from C-007 is not in its abstract and remains unchecked.
