# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened among those a finding rests on. Records: `verify_citations.py` on `citations.json` gave 12 matches; notices: a correction on [24] (C-001, not fetched) and an addendum on the FAIR paper (C-010). Quotations of C-001, C-002, C-003, C-004, C-006 and C-008 were matched against the downloaded copies. C-004 was re-read for velocities (F-03), C-002 for its three velocities, C-006 searched for "twist" (no occurrence). Abstract-only quotations (C-005, C-007, C-011) rest on the Phase 4 and Phase 1 record and were not fetched again. No Major finding or Contradicted verdict now rests on an outside source.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | JCGM 100:2008 | none | could not open (not attempted again) | — | stays unverified |
| C-010 | Wilkinson et al. 2016 | metadata | could not open (record only) | — | stays unverified |
| C-012 | Ruello and Gusev 2015 | metadata | could not open (record only) | — | stays unverified |

Valid: C-001 to C-008, C-011 (9 sources).

## 2. Numbers

Fig. 5(b,c) coordinates were taken from the vector paths of the paper's PDF, and Fig. S2 curves were sampled from its raster image. Eq. (S47) was re-coded independently and checked against eqs. (S9)-(S12), (S31)-(S39) and (S45).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Methods, E-02: re-implementation reproduces Fig. 5(c) | yes | yes | one scale; rms 0.06, largest deviation 0.15 on the figure's axis | yes |
| E-02: data and model at +1 GHz | 31, 15 | 30.9, 15.1 | figure paths | yes |
| E-02: second maximum | 23 at 2.7; 15 at 2.4 | 22.8; 14.9 | figure paths | yes |
| E-02: dip | 3 and 7.5 | 3.1 and 7.3 | figure paths | model value corrected |
| E-04: cross-section fit | 27 MHz (19-41); 43 worse | 28 MHz (19-44) linear; 48 MHz (29-62) logarithmic | least squares, free scale; ranges within 10 % of best rms; 43 is within 9 % and 1 % | no: the preference for a lower value depends on the weighting |
| E-05: "free phase" 216 degrees, 29 MHz | launch-phase test | wrong test | it rotated V itself. A launch phase phi enters as cP = 1 - v r (1 + exp(i phi)); best 36 MHz at 65 degrees | no |
| E-04 (new): optical reading of gM/gP | — | 22 to 90 MHz | signal times (r(B)/r0)^2 with constant r0 = 10, 16.8, 23.3; linear and log residuals | new |
| D-07: window ratio | 34 (tau 1 ns), 23 (1.1) | 33.8, 23.3; 53 (0.9), 91 (0.8) | integral of exp(-t/tau) over the windows | yes, but sensitive to tau |
| E-08 | 2.8 | 28.07/10.0 = 2.8 | Fig. S2(d) | yes |
| F-03 | about 0.6 km/s | 1.1 x 70/132 = 0.58 | C-004 | yes |
| F-02 | 0.38 GHz | 4 x 583 m/s / 1 um / 2 pi = 0.37 GHz | — | yes |
| F-04 | factor about 4 | (0.74-0.06)/4 = 0.17; /0.043 = 4.0 | eqs. (S10), (S11) | yes |
| E-06: polariton shift | 4.4 meV vs 4.6 meV | 4.40; 0.441 h / 400 fs = 4.56 meV | — | yes |
| F-01 | cooperativity 0.16; 1.2 % | 0.164; 1.22 % | — | yes |
| F-07 | 4.5 quanta | 4.48 | 16.8 GHz, 4 K | yes |
| D-06 | 0.76 GHz | 0.76 GHz | 1 ns decay, 1.8 ns window | yes |

## 3. Quotations

All 37 claim texts were compared mechanically: 35 exact, 1 as words only (E-07), 1 not found (C-05). Both were checked by hand: C-05 differs only by the line-break hyphen in "breathingtype", and E-07 only in symbol spacing. "Excellent fit", "accurately reproduces all main features" and "several kilometers per second" are verbatim.

## 4. Consistency

`build_claims.py --write` was run after the changes: 0 problems. Synthesis table and headline assessments were updated to match the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 (Major) | All main features are present, and V was fitted to the whole map, not this cut | partly | none; severity kept | — (p. 8 itself quotes about 30 at +1 GHz, where the simulation gives 15) |
| E-04 (Major) | The paper's model and value are compatible with the cross-section | no | 27 MHz preference withdrawn; finding rests on missing uncertainty and on the gM/gP optical ambiguity | — |
| E-07 (Major) | The paper calls the ratio a result inferred from simulations | partly | none; the conclusion says "quantify ... directly from the measured dynamics", which must be weakened | — |
| E-05 (Major) | The sign is stated for gP, gM > 0, which is a choice of operator phase; a launch phase cannot reverse it | no, the review's objection was wrong | verdict raised to Supported | p. 7 ("V < 0 (for gP, gM > 0)"), SI II.B, eqs. (S33)-(S35), (S45): with equal drive strengths the cross term is proportional to 1 + exp(i phi); refits keep the sign |
| E-06 (Major) | The peak and dip follow the magnon branches; the magnon signal in the same optics has no maximum at the crossing | largely conceded by the review | verdict raised to Supported; missing reflectivity is a note | Figs. 4(b,d), 5(b,c): a smooth optical factor with V = 0 gives no resonance |
| E-08 (Contradicted) | "A factor of two" is loose rounding | yes | none; Cosmetic | — |
| F-04 (Contradicted) | rates could be defined as half widths | yes: eqs. (S10)-(S11) use gamma/2 | none | — |
| E-01 (was Contradicted) | eqs. (S9)-(S12), "these equations of motion", carry momentum-dependent rates | no | Contradicted to Partially Supported | SI eqs. (S9)-(S12); narrower statement holds, the evaluated formula does not use them |
| D-07 (was Contradicted) | The fitted widths imply tau below 1 ns, and Fig. S3 shows a long-lived line | partly | Contradicted to Partially Supported | Figs. S2(b), S3, 4(d) |
| F-03 (was Contradicted) | [57] has 2.5 km/s at 332 nm and quotes 3 km/s | partly | Contradicted to Partially Supported | p. 8 cites [57]; velocities of this size exist there for thicker crystals only |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Launch phase was said to reshape the asymmetry like a sign change; the test rotated V instead | Removed; correct test run | group_E, synthesis, methods | E-05 | Partially Supported / Major to Supported |
| 2 | Sign of V called unfixed because gM, gP signs are unmeasured | Removed: they are a phase choice, stated by the paper | group_E, synthesis | E-05 | (with 1) |
| 3 | Optical alternative held against attribution to coupling | Kept only for the size of V | group_E, synthesis | E-06 | Partially Supported / Major to Supported |
| 4 | "Fit prefers 27 MHz" | Replaced by the range of refits | group_E, synthesis | E-04 | no (Major kept) |
| 5 | D-07 judged on the 1 ns value alone | Sensitivity to tau added | group_D, synthesis | D-07 | Contradicted to Partially Supported |
| 6 | E-01 judged on the evaluated formula alone | General equations credited | group_E, synthesis | E-01 | Contradicted to Partially Supported |
| 7 | F-03 omitted that [57] reaches several km/s in thick crystals | Added | group_F, ref_57, synthesis, citations | F-03 | Contradicted to Partially Supported |
| 8 | Figure drawn from hand-digitised points and the 27 MHz curve | Redrawn from figure coordinates: data, the paper's simulation, difference | figures, synthesis | E-02 | no |
| 9 | Main problem I-3 | Removed; a short note in section 4 | synthesis | E-05 | (with 1) |
| 10 | Unregistered: "below 6 at -1 GHz" (plot shows 7); eq. (S45) drops a small cross term of eq. (S39) | Noted | synthesis, methods (equation number) | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none is).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (checklist and methods benchmarks on uncertainty and processing), C-010 (data and code availability benchmark), C-012 (checklist item P-21). No verdict or severity rests on them alone.
