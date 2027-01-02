# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (11 sources).

Records: `verify_citations.py` reports 11 matches. Content: all were read as the arXiv copies already in the work folder, not as published versions. Quotations were matched mechanically: ten in full; C-005 in three of four segments, the fourth broken by a ligature in the text extraction and confirmed by eye. C-005 is also used for a contact-width statement (D-04), which its quotation does not cover; Supplementary Fig. 8 of the preprint supports it, and the citation note now says so.

## 2. Numbers

Network models were recomputed with an independently written solver (directed edge channels and floating probes), not from the paper's matrices.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-3: six-terminal, ν_TG = ±2 | 13/8 and 5/3 | 1.6250 and 1.6667 | interface probes on and off | yes |
| C-03: six-terminal, ν_TG = ±6 | 1.958 | 1.9583 | equilibration probes on four segments | yes |
| C-04, I-3: two-terminal, ν_TG = ±2 | 3/4 and 1 | 0.750 and 1.000 | interface probes on and off | yes |
| C-04: two-terminal, ν_TG = ±6 | 0.97 (paper) | 0.972 | as above | yes |
| D-03: Eq. (14), 12 contacts, adjacent | 23.7-25.8 kΩ | 23.66-25.81 kΩ | (1 - t/12) × 25.813; solver reproduces Eq. (14) | yes |
| D-03: t from 26.8 and 36 kΩ | -0.46; 0.59; 24.5 kΩ | -0.46; 0.592; 24.54 kΩ | 12(1 - 1.0382); (1.3946 - 1) × 3/2; (1 - 0.592/12) × 25.813 | yes |
| B-07, D-03: adjacent pair, unequal t_i | at most h/e² | at most 1.000 (6 and 12 contacts) | with V in [0,1], I = 1 + t_a(1 - u_a) ≥ 1, so R ≤ 1; also random search | yes, now proven, not only sampled |
| B-07: four-terminal range | 0 to about 0.75 R_Q | 0 to 0.750 R_Q; uniform t gives t/2 | search over six t_i, both chiralities | yes |
| A-06 | l_B = 18 nm at 2 T; 16 T; 48 T | 18.1 nm; 15.6 T; 48 T | 25.66/√2; (25.66/6.5)²; (25.66/3.7)² | yes |
| E-01 | about 416 000 sites | 415 700 | 1800 × 300 / (3√3/4) | yes |
| B-05 | 8% | 7.8% | 1/12.9 | yes |
| B-03 | about 6 µeV | 6.5 µeV | k_B × 0.075 K | yes |
| B-06 | +30 to +45%; +20 to +40% | +30 to +44%; +20 to +40% | 28-31 / 21.5; 15.5-18 / 12.9 | yes |

Figure readings behind Major findings were re-cropped at 600 dpi and agree: Fig. S2c (orange 28-31, cyan 15.5-18 kΩ), Fig. S3d (0.56-0.69 h/e² at ±2), Fig. 4d (27.5, 28.8, 35.5 kΩ), Fig. 3e (page image). Fig. S1 did not support the statement that BK47's contacts are as wide as BK82's (correction 3).

## 3. Quotations

All 41 claim texts were matched against the paper's text: 40 exactly. B-07 is split by a page break and a figure (SI, pp. 13-14) and is verbatim on a hand check. The quoted phrase from the Conclusion in F-02 is verbatim. The C-07 wording appears on p. 5; the Conclusion restates it in other words.

## 4. Consistency

`build_claims.py` built `claims.json` from the registry and blocks. No verdict, severity or confidence differed between blocks and the synthesis table before the corrections; the two changed values (C-04 confidence, D-03 verdict) were applied to both.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 | The sentence follows the Hall-bar counting, and 3/2 does reproduce in a second Hall bar; SI B and Fig. 4 report the departures. | yes: end-to-end reproduction is granted; the abstract's general wording ignores the departures | none (Major kept) | — |
| B-07 | Contacts with unequal hole transmission can leave the uniform-t range. | yes, now with a proof that an adjacent pair stays at or below h/e² | answered with evidence | — |
| C-02 | The claim is about ν_TG = ±2, where the trace is within about 2% of 1.62. | partly: the agreement at ±2 was not acknowledged | answered with evidence; Major kept because the agreement cannot test the model and there is no flat plateau | — |
| C-04 | "This controlled backscattering" refers to Fig. 3e, which agrees at ±2; SI C offers bulk leakage for the two-terminal device. | partly: the leakage is offered for asymmetry at ν_BG ≠ 0, not for the ν_BG = 0 shortfall | answered with evidence; confidence High to Medium because the scope of the sentence can be read either way | — |
| C-07 | Plateau counting and gate response together leave little room for another explanation. | yes: counting is granted; no non-local junction test and junction values miss | none | — |
| C-08 | Both devices show a step in the expected direction, and the ν_BG = ±2 traces match the chiral model. | yes: gate control is granted; one-channel selectivity is inferred | none | — |
| D-01 | Contact doping by metals is well known and Fig. 4d is electron-hole asymmetric. | yes: sign and size are not measured, and published Cr/Au contacts p-dope | none | — |
| D-03 | The model is offered only as a qualitative account, and the claim defines consistency by the direction of the two deviations. | no: the verdict had judged a quantitative fit | verdict lowered from Contradicted to Partially Supported; severity Major kept | p. 5, "This counterintuitive behavior can be understood qualitatively within a simple Landauer-Büttiker model", and the claim's own clause on p. 6. The directions do follow from the model; the size does not, which is the narrower statement |
| D-04 | BK47's contacts are narrower than BK82's, so its deviations fit the width trend. | no | answered with evidence: BK47's contacts are still much wider than BK41's, which deviates no more; spacer and contact number remain confounded | — |
| D-05 | Experiment, analytic model and simulation point the same way. | yes: one device, doping not measured, no zero-doping control | none | — |
| D-06 | Simulations show the width dependence, and the wide-contact devices quantize end to end. | yes: granted for the simulations | none | — |
| F-01 | End-to-end quantization and gate control are both shown. | yes | none | — |
| F-02 | p. 3: the gate stays non-superconducting and the phase works near 1 T, which is what compatibility needs. | yes: that is granted; proximity itself is untested and the Conclusion names contact doping as an obstacle | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 was judged against a quantitative standard the paper does not claim. | Partially Supported; qualitative framing stated. | group_D, synthesis | D-03 | yes |
| 2 | Bulk conduction was listed as able to lift the adjacent-contact resistance; in the model it can only lower it. The bound was described as numerical only. | Alternatives corrected; analytic bound given; cyan data noted as within the model's range. | group_B, group_D, synthesis (I-1, App. C), methods | B-07, D-03 | no |
| 3 | BK47's contacts were said to be as wide as BK82's; Fig. S1 gives about 1.0-1.1 against 1.3 µm. | Wording and D-04 summary corrected; the confound stands. | group_D, synthesis (I-2) | D-04 | no |
| 4 | Agreement of Fig. 3e at ν_TG = ±2 was understated; 1.52-1.65 was attributed to |ν_TG| near 2. | Values at ±2 stated; range assigned to the shaded window. | group_C, synthesis (I-3) | C-02, C-04 | no |
| 5 | C-04 confidence High although the sentence's scope is open to dispute. | Medium. | group_C, synthesis | C-04 | no |
| 6 | Figure caption said the curves are below 0.97 near ±10; at negative ν_TG they approach it. | Caption limited to +10. | synthesis | C-04 | no |
| 7 | `run.json` said partial while every listed source was opened. | Set to all. | run.json | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All were read as preprints; published versions may differ.
