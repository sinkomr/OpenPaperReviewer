# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper, and not the reasoning that produced the review)
Web access: yes (arxiv.org, export.arxiv.org, api.crossref.org, api.semanticscholar.org, www.nature.com; ieeexplore.ieee.org is not reachable from this environment)

## 1. Sources

Collected by searching every phase file for citation ids and for sources named without one. Nine outside sources are cited (C-001 to C-009); none is named without an id. The record lookup (`verify_citations.py`) returned nine matches.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Baliga, IEEE Trans. Electron Devices 28, 257 (1981) | metadata | could not open | — | stays unverified; E-04 and the synthesis already say it could not be read, and no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources).

What was opened in this phase, and what was found:

- C-001 (behind C-03, C-04, C-10): the article page at nature.com, full text. Found: "The calculated n value (range 6–16) is considerably higher than for silicon [30], confirming more efficient avalanche multiplication in MoS2, possibly due to the quantum confinement and reduced dielectric screening"; "Multiplication factor (M = IDS/Isat; Isat is the saturation current)"; the linear form ln(1-1/M) = n(ln V - ln VB); the caption "increase in VCr saturates with temperature"; "The VCr decreases ... due to the decreasing slew rate" (the opposite sign to the paper's Fig. 2g, as D-10 says); spatial electroluminescence. Each statement the review attaches to C-001 is supported.
- C-002 (behind B-05, C-09, G-01, G-02): the article page at nature.com; abstract and figure captions only. Found: the quotation in the table; "Electrical transport measurements revealed diode-like responses across the junctions"; captions giving photoluminescence maps "at 1.53 eV (MoSe2 domain) and 1.6 eV (WSe2 domain)". Access is abstract, as recorded.
- C-003 (behind B-05): the arXiv PDF, full text. Found after Eq. (8): "Unlike in 3D, WD has a linear dependence on both ∆V and ε and is inversely proportional to N." The equation is derived for a flake much thinner than the depletion width; the citations note now says so.
- C-004 (behind D-06, D-08, C-08, G-01, G-02): the article page at nature.com; abstract only. Found: "they can be switched between two different conductance states"; "the voltage-current characteristics of which are essentially the same as those of a conventional thyristor"; and the quotation in the table.
- C-005: the article page at nature.com, full text; the quotation is in the Discussion.
- C-006: the arXiv PDF, full text; the sentence around Eq. (6) and the rendered equation J = (9/8) µ ε V²/D³ were both checked.
- C-007: the arXiv record and the v3 PDF. The quotation is in the abstract; the word "thyristor" does not occur in the text; the title on the record differs from the one the paper prints.
- C-008: the arXiv v1 PDF (full text) and the Semantic Scholar record for the DOI. The recorded quotation ("In this theoretical work, ...") is the published abstract as that record holds it; the preprint's abstract has "In this work, ...". The words avalanche, impact ionization and multiplication do not occur in the preprint.
- C-009: Crossref record only. Crossref and Semantic Scholar hold no abstract for it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, I-5 | 1.8 MV/cm | 1.83 MV/cm | 183 V / (1 × 10^-4 cm) | yes |
| B-05, I-5 | about 110 µm (linear law) | 114 µm | 1 µm × 183 / 1.6 | yes |
| B-05, I-5 | about 11 µm (square-root law) | 10.7 µm | 1 µm × √(183 / 1.6) | yes |
| B-05, I-5 | about 0.12 MV/cm | 0.122 MV/cm | 183 V / (15 × 10^-4 cm) | yes |
| C-04, I-3 | M = 2.9 (n = 4), 1.04 (n = 32) at 0.9 VB | 2.91, 1.036 | 1 / (1 - 0.9^4) = 1 / 0.3439; 1 / (1 - 0.9^32) = 1 / 0.9657 | yes |
| C-03, I-3 | 17.2 to 18.7 V; plateau 20 to 24 V; ln 183 = 5.21 | 17.2, 18.7; 20.1, 24.0; 5.209 | e^2.845, e^2.93; e^3.00, e^3.18; ln 183 | yes |
| C-03 | slope 36 ± 5 | about 32 | read again from Fig. 1f: (-0.45 - (-3.3)) / (2.935 - 2.845) | yes, within the stated uncertainty |
| C-09, I-2 | about 3 V for two junctions | 3.13 V | 1.53 + 1.6 | yes |
| D-03, I-4 | branches at 0.45 µA: Fig. 2a 19.1, 15.8, 10.8, 7.5, 5.6 V; Fig. 2f 19.05, 15.7, 10.8, 7.4, 5.5 V; Fig. 3a 19.2, 15.9, 10.9, 7.6, 5.6 V | Fig. 2a 19.2, 15.8, 10.85, 7.5, 5.65; Fig. 2f 19.1, 15.75, 10.9, 7.5, 5.6; Fig. 3a 19.1, 15.8, 10.8, 7.5, 5.5 | measured again in this phase on the embedded images, axes calibrated on the printed ticks (9.82, 7.37 and 25.85 px per volt), centre of each coloured trace on the row of 0.45 µA | yes, within 0.1 V |
| D-03 | branches at 0.10 µA: Fig. 2a 19.8, 16.5, 11.7, 8.4, 6.4 V (and the two other panels within 0.1 V) | Fig. 2a 19.9, 16.55, 11.7, 8.45, 6.4; Fig. 2f 19.8, 16.5, 11.7, 8.4, 6.4; Fig. 3a 19.8, 16.5, 11.7, 8.4, 6.4 | as above, row of 0.10 µA; also checked at 0.40, 0.30, 0.20 and 0.06 µA, where the three panels agree within 0.1 V | yes |
| D-06, I-1 | Fig. 2c breakover 18.7, 18.0, 17.5 V; conducting branch 3.7 V; gate pulse 4 to 6 ms, window 6.2 to 7.8 ms | 18.9, 18.2, 17.6 V; 3.7 V; 4 to 6 ms, about 6.2 to 7.8 ms | read again on an enlarged crop, 21.7 px per volt | yes, within 0.2 V |
| D-09, I-1 | 50 V in Fig. 2i against 24.5 V in Fig. 2a | 50 V; 23.7 V | read again; the tip of the CG = 8 V trace in Fig. 2a | 0.8 V lower in Fig. 2a; no effect on the finding |
| D-11 | breakover minus branch voltage 38.5, 26.9, 22.5, 20.1, 16.5 V against 25, 19.5, 12, 9, 5.5 V in the inset | the arithmetic agrees (57.6 - 19.05 and so on); but read at the foot of the branch (0.028 µA: 25.7, 22.5, 20.2, 16.7, 15.1 V) the differences are 31.9, 20.1, 13.1, 10.8, 6.9 V | 57.6 - 25.7; 42.6 - 22.5; 33.3 - 20.2; 27.5 - 16.7; 22 - 15.1 | no: the "7 to 14 V" gap depends on where the on-state voltage is read; corrected (correction 2) |
| E-03, I-4 | Fig. 3d lies 6.7 to 9.3 V above Fig. 3a | at 0.45 µA the arithmetic agrees; at 0.028 µA the curves of Fig. 3a read 25.7, 22.5, 20.2, 16.7, 15.1, 13.6, 12.0, 10.4 V against 25.9, 22.6, 20.2, 16.9, 14.9, 13.8, 11.9, 10.5 V in Fig. 3d | each curve of Fig. 3a traced by colour on the 600 dpi image, row of 0.028 µA | no: the two panels agree within 0.2 V on that reading; corrected (correction 1) |
| D-12 (random) | C = 1.2 × 10^-4 F/m²; 9 × 10^12 Ω per square; "a thousand times faster" | 1.21 × 10^-4; 9.2 × 10^12; about 300 | 3.9 × 8.854 × 10^-12 / 285 × 10^-9; 0.01 / (1.21 × 10^-4 × (3 × 10^-6)²); 9 × 10^12 / 3 × 10^10 | no for the last: corrected to about three hundred (correction 3) |
| D-04 (random) | 1.26 µW and 0.74 µW | 1.24 to 1.26 µW; 0.735 µW | 53.8 V × 23 to 23.5 nA; 24.5 V × 30 nA | yes |
| C-07 (random) | factor 2.4; 0.42 V/K; 1.5% per kelvin | 2.45; 0.424; 1.46% | 71 / 29; (71 - 29) / 99; 0.424 / 29 | yes |
| F-01 (random) | 75% | 75% | 1 - 17.5 / 70 | yes |
| D-14 (random) | 68 - 23 = 45 against 46 | 45 | 68 - 23 | yes |

Figures looked at again in this phase: Fig. 1d, 1f, 2a, 2c, 2f and inset, 2h, 2i, 3a, 3d, 4b. Readings of mine that differ from the review's: the tip of the CG = 8 V trace in Fig. 2a (23.7 V against 24.5 V), and the two comparisons marked "no" above, which were differences of definition and not of reading.

## 3. Quotations

All 59 claim texts were matched against the paper's text by `build_claims.py`: 54 exact, 3 as words only, 2 not found. The five were checked by hand against the paper, including the three that belong to Major findings (C-04, C-08, D-09). All five are verbatim; the match fails on a page number that falls inside the sentence (C-04, C-08, D-09) or on a hyphen at a line break (A-07 "p-type", C-01 "reverse-biased", D-09 "(forward and then reverse)-sweep"). Locations are right.

Quotations from the paper inside the Critical and Major blocks and the synthesis were checked by search: "~183V (maximum)" (p. 4), "for Fig. d" (Fig. 1 caption), "via avalanche photomultiplication" (p. 9), "suppressing avalanche strength" (p. 11), "high current-handling capability" and "intrinsic ESD protection" (p. 2), "outperforms that of conventional semiconductors" (p. 11), "leading to smaller ΔV" (p. 7), "0.01s to 1s in steps of 0.5s" (Fig. 2 caption), "approximately 70%" (abstract). All verbatim. None was mislocated. Quotations in Minor blocks were not compared one by one beyond the claim texts.

## 4. Consistency

`claims.json` was built by the script from the registry and the blocks. Before the corrections the script's counts of verdicts and severities equalled those in the synthesis. After them, a comparison of all 59 entries with Appendix A of the synthesis (tier, verdict, severity, confidence) found no difference. The `used_for` lists in `citations.json` match the citation ids found in the scrutiny blocks. The counts in the synthesis and in the group summaries were updated with the corrections below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-06 (Critical) | After the gate pulse ends the device sits on the low-voltage branch at every current above the snapback current (Fig. 2c), which is what "remains ON after removing the CG" says. | yes, in D-06 and I-1: the trace with no gate pulse is the same, so the panel has no current at which the gate made the difference; under a current source each current has one voltage | none. Re-rated: a headline claim with no narrower form that the evidence supports (the S-shaped curve is B-01, not latching); Critical. The basis is Fig. 2c, which was read again | — |
| D-07 | The current at the foot of the conducting branch is the holding point of a current-forced curve, so IH = 3.2 nA is a proper reading; IL = 5 nA comes from the pulsed procedure. | in part | answered with evidence: the block now grants the reading of IH and says that 5 nA has no counterpart in the data shown and that Fig. 2c is another device. Verdict unchanged, because the claim is the inequality | — |
| D-08 | An S-shaped characteristic is bistable under a voltage source and a load, so the curves show bistability. | yes: this is the narrower form the block grants; states held at one bias and triggered switching are not shown | none. Headline claim standing in a narrower form: Major | — |
| D-09 | The log-scale inset of Fig. 2i shows two branches, a forward and a reverse sweep. | yes: the two branches are the blocking branch and the snapback of one S-shaped trace (the main panel shows the turn at 50 V); the block notes that a reverse sweep retracing the forward one would be hidden and would mean no hysteresis | none | — |
| G-01 | The structure is p-n-p-n and the gate on the inner p band lowers the breakover voltage at a constant trigger current, as in a thyristor. | yes: these are listed as what is established; latching, regeneration, the on-state and controls are what is missing | none. Headline claim standing in a narrower form: Major | — |
| G-02 | A single junction was measured and rectifies (p. 3), and reference 33 reports diode-like junctions. | in part: the block said no single-junction device is shown "under any conditions" with confidence High, while those data are in supplementary files that were not available | confidence lowered from High to Medium and the block amended. Verdict unchanged: as the text describes it the measurement is rectification, not a current-forced sweep into breakdown | — |
| C-08 | Any snapback needs positive feedback, so "a regenerative process" is shown by the curve itself. | in part | answered: the strongest reading now grants positive feedback of some kind; the paper's claim is regeneration between the inner layers (pp. 3 and 5), which the curve does not single out | — |
| C-09 | Several devices do conduct at 1.5 to 5 V (Fig. 1d, 1g, 2c, 2h, 2i). | yes: the block names them; the statistics at CG = 0 V are 17 to 28 V (Fig. 2d). The finding does not depend on the exact junction limit: at twice 3 V it is unchanged | none | — |
| C-10 | A positive temperature coefficient of the breakover voltage is the textbook signature of avalanche. | yes: granted as the part that stands (C-06, C-07) | none. Headline claim standing in a narrower form: Major | — |
| C-02 | The exponential rise is in the illuminated curves of Fig. 4. | yes, after looking: Fig. 4 has no plot of photocurrent against voltage or power, and no panel on a scale that would show an exponential | none | — |
| C-03 | The fit is for another device at CG = 0 V with breakover near 19 V (as in Fig. 2c), and the slope is 32 as printed. | yes: the block grants the slope; the caption ties the fit to Fig. 1d, and the abstract puts n = 32 beside the 175 V drop | none | — |
| C-04 | The comparison values are in the supplementary table that references 39 to 45 belong to. | yes: the block says the comparison is not shown. The verdict does not need it: the claim is blocked by C-03, and the exponent is not a measure of gain | none | — |
| B-05 | "~1 MV/cm" is an order-of-magnitude estimate, and 1.8 is of that order. | yes: the second point stands apart from the arithmetic; the width at zero bias is not the length over which 183 V falls [C-003], and the paper shows no profile under bias | none. A number stated in the abstract that does not follow: Major | — |
| D-03 | None found in the paper: no passage says that panels share devices or data, and Fig. 3a gives CG = +2 V for the branch that Fig. 2a gives to CG = 0 V. | yes | none. The branch readings were repeated independently and agree within 0.1 V at six currents | — |
| D-11 | ΔV in the inset is breakover minus the voltage at the foot of the branch, and on that definition the inset matches the main panel. | no | verdict changed from Unsupported to Partially Supported; the mismatch statement corrected. Severity stays Major: the holding-voltage part rests on branches shared with Fig. 2a and 3a | Fig. 2f itself: at 0.028 µA the branches read 25.7, 22.5, 20.2, 16.7 and 15.1 V, which gives ΔV within 0.6 to 1.8 V of the inset for four rates (6.9 V at the lowest). The statement that ΔV falls with sweep rate survives because the breakover voltage falls (Fig. 2g) |
| E-03 | The on-state voltage of Fig. 3d is read just after snapback, where the curves of Fig. 3a give the same values. | no | the first of the block's two objections withdrawn and the block rewritten. Verdict and severity unchanged: five of the eight branches still coincide with those labelled otherwise in Fig. 2a and 2f, and Fig. 3d coincides with the curves of Fig. 3a, so statistics separate from them are not evident | Fig. 3a at 0.028 µA: 25.7, 22.5, 20.2, 16.7, 15.1, 13.6, 12.0, 10.4 V, within 0.2 V of Fig. 3d |
| G-04 | One device carried 100 µA in a channel 1.2 nm thick and about 10 µm wide. | in part | answered: the block now gives the figure per width (about 10 µA per µm) and notes the paper neither states nor benchmarks it; no discharge test exists. Severity re-rated and kept at Major: the sentence on p. 2 states the capability as a result of the paper, and it would have to be given evidence it lacks. A rating of Minor was considered, since the abstract and the conclusion do not repeat it, and rejected because the statement is itself among the results the paper says it reports | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 3d was said to lie 7 to 9 V above the curves of Fig. 3a. That holds only at 0.45 µA; at 0.028 µA the two agree within 0.2 V | statement withdrawn; E-03 rewritten; I-4 and Methods Topic 3 reworded | `03_scrutiny/group_E.md`, `05_methods.md`, `06_synthesis.md`, `00_extraction.md` (note on Q-17) | E-03 | no (Partially Supported, Major, Medium) |
| 2 | The inset of Fig. 2f was said to lie 7 to 14 V below the curves. On the same reading it is within 2 V for four rates and 7 V at the lowest | D-11 rewritten; I-4 reworded | `03_scrutiny/group_D.md`, `06_synthesis.md` | D-11 | yes: Unsupported to Partially Supported; severity Major and confidence Medium unchanged |
| 3 | D-12: "a thousand times faster"; the block's own figures give 9 × 10^12 / 3 × 10^10 = 300 | "about three hundred times" | `03_scrutiny/group_D.md`, `05_methods.md`, `06_synthesis.md` | D-12 | no |
| 4 | G-02: confidence High although the single-junction data are in supplementary files that were not available | confidence Medium; sentence added | `03_scrutiny/group_G.md`, `06_synthesis.md` | G-02 | no (confidence only) |
| 5 | D-07: both marks in Fig. 2h treated alike, and the trace called an upward sweep although its direction is not marked | the block grants the reading of IH, says what is missing for IL, and says "trace" | `03_scrutiny/group_D.md` (D-06 and D-07 blocks), `06_synthesis.md` | D-07 | no |
| 6 | C-08: "non-regenerative avalanche snapback" | reworded: any snapback needs positive feedback; the paper's specific mechanism is what is not shown | `03_scrutiny/group_C.md` | C-08 | no |
| 7 | G-04: no figure per width | about 10 µA per µm added from the scale bar of Fig. 1d | `03_scrutiny/group_G.md` | G-04 | no |
| 8 | Counts and tables | Appendix A rows for D-11 and G-02, the counts line, the group D summary | `06_synthesis.md`, `03_scrutiny/group_D.md`, `claims.json` (rebuilt by the script) | D-11, G-02 | — |
| 9 | Citation notes | notes of C-003, C-007, C-008 and C-009 made exact about what was opened; no record, quotation or status changed | `citations.json`, `04_references/ref_37.md` | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as an error), and no remaining statement of the two withdrawn mismatches.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Baliga 1981, the paper's reference 38), record only. The one statement that names it is in E-04 and in the references section of the synthesis, where it is said that the reference could not be read; the verdict of E-04 rests on the paper's Fig. 3c and on C-006.

Final counts: 12 Supported, 15 Partially Supported, 22 Unsupported, 1 Contradicted, 9 Cannot Evaluate (59 claims); 1 Critical, 16 Major, 30 Minor, 12 with no severity.
