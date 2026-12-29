# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the review folder, the paper and the opened source copies, not the reasoning that wrote the review)
Web access: yes (publisher PDF of C-004 refused with HTTP 403; HAL copy of C-008 was already blocked in Phase 4; neither was worked around)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source is in error or unopened. Valid: C-001 to C-010 (10 sources). The record lookup matched all 10 identifiers. Full-text copies held from Phase 4 (C-002, C-005, C-006, C-007, C-009, C-010) were searched for the quoted statements. The abstracts of C-001, C-003, C-004 and C-008 were fetched again from OpenAlex and contain the quotations. These four were read as abstracts only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, I-1: predicted lattice/dimer | about 2.1 | 2.08; 1.39 with the S6.2 profile | 0.5/0.24; 1/0.72 | yes; second figure added |
| E-01: lattice/single node | 4 | 4.2 | 1/0.24 | yes |
| E-01, I-1: measured ratios | 18, 410; 7 with 1.24e5 | 17.6, 410, 6.8 | 3.2e5/1.82e4; 3.2e5/780 | yes |
| E-01: Fig. 4b ratios | 3, 5 | 3.2, 5.0 | 10^(4.6−4.1); 10^(6.2−5.5) | yes |
| E-01, A-02: couplings, R* | 4.482, 4.727 nF; 407 Ω | 4.482, 4.727, 407.2 | input admittance with the stated parts | yes |
| A-04, B-01: node weights | 17: −0.278+4.19i; 32: +0.80; dimer 0.5−1.88i | same | 32-node and 2-node Laplacians rebuilt and diagonalised | yes |
| B-01, I-4: profile ratios | 0.72, 1.03, 1.37, 1.71; threshold 0.52 | same; 0.52 | rms of weight × amplitude; 0.803x = √(0.25 − 0.278²) | yes, for independent noise (wording repaired) |
| B-04: reactive ratios | 2.2, 2.4 | 2.23, 2.43 | 4.19/1.88; rms of imaginary weights | yes, at the simulation points |
| C-02, I-5: conductances | loss 5.70, gain 3.56, net 1.07 mS | same | 1/270 + 2; 1/180 − 2; (5.70 − 3.56)/2; r/X² = 0.012/2.41² = 2.07 mS | yes |
| C-02: no eigenvalue within 2 mS | min 2.5 mS at 4.18 nF | 2.54 mS | frequency scan 196–200.5 kHz | yes |
| D-01, I-3: width | 0.62 Hz; one point above half power | 0.620 Hz; drawn curve 0.618 Hz at peak/√2 | 198550/3.2e5; red curve pixels | yes |
| D-01, I-3: refits | "1.5 to 4e5; single-pole amplitude line does not fit" | wrong | grid fits of 41 digitised points: single-pole \|Z\| line has the lower residual (linear 8.6e12 vs 1.5e13; relative 1.25 vs 2.48) and its width runs to the search floor | **no**, repaired |
| D-02, D-03 | 88, 780 | 87.96, 780 | 200009/2274; 199775/256 | yes |
| C-04: shunt reactance | 27 kΩ (30 pF); factor 37–100 | 26.8 kΩ; 37 | 1/(2π·198e3·30e-12); upper figure needs the cable, which is ungrounded in this setup | yes; wording narrowed |
| B-02: Fig. S6b | 0.068, 0.018 V²; ratio 3.8 | about 0.068, 0.017 | page render | yes |

## 3. Quotations

All 31 claim texts were matched against the plain-text extraction: 30 exact, 1 (C-04) as words only, because the extraction breaks the fraction Va/Vb over two lines; checked by hand against Methods, Eq. (18). Before the match, flattened superscripts in six claim texts ("105" for 10⁵, "102 to 103" for 10² to 10³) and a lost fraction bar in C-04 were restored. Quoted strings in the scrutiny blocks were matched too; the only ones absent from the paper are from the C-001 abstract (checked against OpenAlex) or are sentence openings in the coverage table.

## 4. Consistency

`claims.json` was built by `build_claims.py` from the registry and the blocks. The synthesis table was updated for F-02 (verdict) and E-05 (confidence). Verdicts: 9 Supported, 11 Partially Supported, 9 Unsupported, 1 Contradicted, 1 Cannot Evaluate. Severities: 3 Critical, 10 Major, 9 Minor, 9 none.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | Analytics and a gapless-lattice simulation (S6.2) identify the gap; measured lattice beats measured dimer | yes; the model part is credited in B-03 and A-04 | none | — |
| E-04 (Critical) | Allan deviations (Ext. Data Fig. 1) and jitter-free reconstructed peaks (S3.4) | partly | answered with evidence: 21 points 50 Hz apart cannot resolve 0.6 Hz; amplitude records are not linewidth | — |
| E-05 (Critical) | Q rose from 88 to 3.2e5 at room temperature with noise present; S1 says gain alone gives only 782 | partly | answered with evidence: the paper's dimer, without a gap, already gives about 200 times the passive value. Kept. A reader could instead rate a circuit-only narrower form Partially Supported, so confidence High → Medium | — |
| B-01 (Major) | The simulations state a local disorder model; S6.2 discloses node 32 | yes | none; the abstract ignores the restriction | — |
| B-02 (Major) | S4.2 explains S6b by the stiff source; S6a peaks at node 17 | yes | none; S6a omits node 32 | — |
| B-04 (Major) | S11.5 states neighbour and reactive terms | yes | none; the abstract claims the effect without them | — |
| C-02 (Major) | Methods: the 270 Ω of the models corresponds to 180 Ω in LTspice with parasitics; gain excess is intentional | no | answered with evidence: covers gain nodes only; Methods' own inequality puts the parasitic on loss nodes too | — |
| D-01 (Major) | Methods says \|Z\| was fitted; the curve's half-power width is 0.62 Hz; noise is acknowledged | no | block and I-3 repaired; verdict and severity kept (value still undetermined) | — |
| D-05 (Major) | Eq. (7) predicts dimer broadening; S2 shows distorted peaks and says 750 Hz is not a linewidth | partly | answered with evidence (no time record; size not predicted) | — |
| E-02 (Major) | Methods calls them pseudo-spectra in arbitrary units | yes | none; main text still cites them as showing the EPc transition | — |
| F-01 (Major) | Claim says "to our knowledge"; Q of order 1e5 would still lead the values compared | yes | none; headline claim narrowed, confidence already Low | — |
| F-04 (Major) | Outlook says GHz "remains to be demonstrated"; "in principle" elsewhere | partly | hedge added to I-7; kept, as the abstract says the mechanism applies to all four platforms | — |
| F-05 (Major) | Parts are lossy and at room temperature; no cryogenics | yes | none | — |

No severity changed. No passage of the paper was found that removes a finding.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said a single-pole amplitude line does not fit and refits give 1.5–4e5; in fact it fits better and leaves the width unbounded below | Restated: the sweep bounds the width (under about 1 Hz if the high point is real) and does not measure it; the drawn curve reproduces 3.2e5 and is the \|Z\| fit Methods states | 03 D, 05, 06 | D-01, D-04, F-01 | no |
| 2 | F-02 judged Unsupported from an abstract that mentions "performance bounds" not given in it | Cannot Evaluate (rules, 8: unreachable source); severity Minor, confidence Low kept | 03 F, 04 ref_40, 06 | F-02 | yes |
| 3 | "Uniform gain noise" could be read as a common change of all gains, for which the two circuits are equal | "Independent gain noise of equal size on all gain nodes" | 03 B, 05, 06 | B-01, B-04 | no |
| 4 | Predicted advantage gave only 2.1, not the 1.4 implied by the paper's own simulation | Added | 03 E, 05, 06 | E-01 | no |
| 5 | Paper's own replies not shown (S3.4, S4.2, S6.2, LTspice statement, Outlook hedge, S2) | Added where relevant | 03 B, C, D, E; 06 | B-01, C-02, D-05, E-04, F-04 | no |
| 6 | E-05 confidence High for a judgement experts could weigh differently | Medium | 03 E, 06 | E-05 | no |
| 7 | C-04 applied cable capacitance from the grounded setup; C-03 said the operating point was not given although S4.1 gives the frequency | Narrowed wording | 03 C | C-03, C-04 | no |
| 8 | F-05 reasoning appealed to recalled knowledge of regenerative circuits | Replaced by the paper's own statement (p.2) | 03 F | F-05 | no |
| 9 | Claim texts had flattened superscripts and a lost fraction bar | Restored | 02, 03 | C-04, D-01, D-03, D-04, D-06, F-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was) and no remaining copy of the replaced refit statement.

## 7. Outcome

Citation verification: all. Every outside source the review relies on was opened and confirmed for what the review attributes to it; C-001, C-003, C-004 and C-008 as abstracts only.
Sources still unverified and the statements that rest on them: none. Not established for lack of full text: whether [40] states the 10² to 10³ limit (F-02), and whether [99] and [100] say active elements dominate (F-03).

Not checked: the published versions of sources read as preprints; most of the paper's reference list; the notice on [52] recorded in Phase 1; values digitised from figures are approximate, and the refit depends on them.
