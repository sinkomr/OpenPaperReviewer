# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 (use for C-01 only) | Dwivedi et al., Chemical interactions in active droplets, arXiv:2404.13740 | full_text | error | misattributed | The 40-fold viscosity of glycerol solution is not in it. Re-attributed to C-011 (arXiv:2401.11154). C-009 keeps its other uses. Year added to the reference after the record lookup flagged it. |
| C-010 | Peng and Brady, Phys. Rev. Fluids 5, 073102 (2020) | metadata | could not open | | Stays unverified. A copy located at par.nsf.gov was refused by the session proxy (HTTP 403) and was not retried. No finding rests on it. |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (other uses), C-011 (entered in this phase) (10 sources).

Record lookup (`verify_citations.py`): 10 match; C-009 differed in year only, now added.

For C-001 to C-006 and C-008, C-009 and C-011 the recorded quotation was matched mechanically against the copies of the sources. C-007 has no local copy and its recorded quotation was not re-matched; no Major finding or Contradicted verdict rests on it. C-001 was read in full again for D-07. C-002 (wake imaging, channel geometry, pusher model) and C-003 (local shear rate, density matching, shear window) were checked by targeted passages.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, flow at droplet centre over vf | 0.45 (50 µm) to 0.99 (125 µm) | 0.45, 0.57, 0.68, 0.79, 0.90, 0.99 | square-duct series, H = 500 µm, height a/2, mid-width | yes |
| Topic 2, centreline value | 2.10 vf | 2.096 vf | same series | yes |
| C-06, vf, vf/H, vf/a at 30 µL/h | 33 µm/s; 0.067 s⁻¹; 0.27–0.67 s⁻¹ | 33.3; 0.067; 0.27–0.67 | Q/(500 µm)² | yes |
| C-06, wall gradient | 4 to 7 vf/H | about 5 to 10 vf/H | numerical derivative of the series along a wall | no, corrected |
| C-10, 1.5 wt%, 10–20 µL/h: A_up; all-angle and upstream-only mean | 0.47–0.58; −0.07 to 0.12; 0.74–0.82 | 0.46–0.59; −0.09 to 0.13; 0.75–0.83 | new colour digitization of Fig. 5(b) | yes, within 0.01–0.02; block updated |
| C-05, B-01, B-02, 6 wt% upstream fractions | as in the blocks | within 0.03, except 80–95 µm at 10 µL/h: 0.32, stated 0.26 | new digitization of Fig. 5(a) | B-01 and B-02 now say about 0.3 |
| C-07, Pr of 1.5 wt% points in Fig. 7 | 80–105 | about 130–160 | at 600 dpi the minor ticks above the break lie 24, 52, 81, 116, 154, 200, 256, 327 px below 500; a log scale with the lower segment's 601 px per decade and ticks every 44.4 from 100 to 500 gives 24, 51, 81, 115, 153, 199, 254, 325; the symbols then fall at 130–160, as Fig. 9 labels | no, corrected. The claimed mismatch with Fig. 9 was a reading error |
| A-03, Table I speed of 13.7 µm/s | at 112 µm | at 118 µm | column order of Table I, checked with Lp/τr = 13701/1000 | no, corrected |
| A-06, persistence times and Pr medians | 21 of 22 over 120 s; 12 over 600 s; medians 1.9 and 125 | same | from Table I | yes |
| B-05, B-06, Fig. 4(b) | downstream to about 214–337 s and 663 s, then upstream | same | page image: 95 µm turns in 214–337 s; 84 µm goes downstream to 663 s and upstream in 672–909 s | yes |
| D-07, reading of ref. [31] | pushers swing about the centreline; pullers settle there or tumble near a wall | same | full text of arXiv:1201.0629, text around Fig. 4 and conclusion | yes |

## 3. Quotations

`build_claims.py` compared all 51 claim texts with the paper's text: 46 exact, 1 (B-10) as words only, 4 not found (B-09, C-06, C-07, C-11). The five were compared by hand with the text and pages: they are verbatim; the misses come from a page break, a line-end hyphen, a displayed fraction and symbols. C-07 abbreviates the formula with "...".

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after the corrections. The synthesis appendix, main-problem list and source table were updated to match. The Group C verdict counts were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | Sec. IV itself asks for persistence to be tuned independently of speed and for the roles of size and chemistry to be studied | partly | answered: added to the block. Severity kept, because the same section still names Pr "the key parameter" | — |
| C-08 | The diagram is a summary of the observed outcomes | yes | none | — |
| E-03 | "We attribute" is an interpretation, and Fig. 4 shows slower turning at higher Pr | yes (E-02, E-03) | none: no timescale is compared with a transition | — |
| B-05, B-06 | Sec. III.B says the dependence may come from finite observation time | yes | none: abstract and conclusion drop the caveat. Velocity direction is not orientation, but the Fig. 4 caption calls these reorientation events | — |
| B-11 | The bimodality only illustrates what the trajectories show | yes | none: the text says the histograms confirm the dependence | — |
| D-07 | Sec. III.F cites [24, 31] that the centreline is unstable for pushers | partly | answered with evidence: the same source gives pushers a stable swing about the centreline; C-002 models a swinging pusher | — |
| D-09 | The text says "supports the hypothesis", not that it proves it | yes | none: the sign of β is not established | — |
| E-01 | The weather-vane is offered as a physical picture | yes | none: it is the paper's stated mechanism and is untested | — |
| C-06 | λ, γ̇ and vf are defined openly and λ orders flow strength in one channel | no | verdict lowered (Unsupported to Partially Supported); severity lowered (Major to Minor) | Sec. III.D, definitions of γ̇ = vf/a, vf = Q/A and λ. A speed-ratio diagram was built and every outcome read from it stands; only the name "shear rate" needs correcting |
| C-07 | The Pr values agree with Fig. 9; the caption calls the lines guidelines; Fig. 6(c) gives Pr for glycerol | no | severity lowered (Major to Minor) | Fig. 9 panel labels (Pr 130–160), Fig. 7 caption and Fig. 6(c). The outcome pattern also shows in Figs. 5 and 8, so conclusions stand once the assignment rule is stated |
| C-10 | η is meant with ⟨cos φ⟩up, the alignment of upstream motion; then 0.5 is right | no | verdict lowered (Contradicted to Partially Supported); severity lowered (Major to Minor) | Sec. III.E: "degree of alignment achieved" and "high-Pr droplets exhibit a larger ⟨cos φ⟩up". With that average η stays near 0 at low Pr and the ranking holds; the definition and the Pr ≈ 2 points need correcting |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 40-fold viscosity attributed to C-009 | cites C-011 | group_C, synthesis, citations.json | C-01 | no |
| 2 | 1.5 wt% Pr in Fig. 7 read as 80–105 and reported as inconsistent with Fig. 9 | about 130–160; mismatch removed; glycerol Pr in Fig. 6(c) acknowledged | group_C, synthesis, 00_extraction | C-07 | severity Major to Minor |
| 3 | C-10 did not test the upstream-only reading that the paper's text indicates | rewritten | group_C, synthesis | C-10 | Contradicted, Major to Partially Supported, Minor |
| 4 | C-06 rated Unsupported, Major although the narrower map holds | re-rated | group_C, synthesis | C-06 | Unsupported, Major to Partially Supported, Minor |
| 5 | Table I speed located at 112 µm | 118 µm | group_A | A-03 | no |
| 6 | Wall gradient 4–7 vf/H | 5–10 vf/H | group_C | C-06 | no |
| 7 | D-07 did not say the paper is right about the unstable centreline, or which droplets the β = −0.77 came from | both stated; Dey et al. added as support | group_D, synthesis, citations.json | D-07 | no |
| 8 | 80–95 µm fraction at 10 µL/h given as 0.26 | about 0.3 | group_B | B-01, B-02 | no |
| 9 | Synthesis main problems, fix list and limits still carried the old findings | two Major items moved to minor points; remaining ones renumbered | synthesis | C-06, C-07, C-10 | — |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (Peng and Brady 2020), mentioned as related theory not read (reference triage; E-05 limit). No verdict rests on it.
