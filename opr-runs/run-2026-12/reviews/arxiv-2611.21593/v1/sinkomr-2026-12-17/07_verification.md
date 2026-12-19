# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the review's outputs but not the reasoning behind them; the paper figures were re-read from new 300 to 600 dpi renders)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source was an error and none failed to open. All 16 records match their reference text (`scripts/verify_citations.py` on `citations.json`: 16 matches; the one mismatch of an earlier draft of the table, C-014, was my own reference text carrying the commented paper's year, and was rewritten). Four findings from reading sources in full, none an error:

- C-010 ([35], Liu et al.) was read at abstract level in Phase 4. Its full text says that "only minor stray field penetrates the NWs" and that the stray fields seen by scanning SQUID "are negligible". The review's own statement about [35] (stray fields exist and are ejected along the wire) is right, but the source gives no support for a sizeable stray-field contribution to a phase shift. Decision: F-04 keeps its verdict (Supported, as a hedged possibility the paper itself leaves untested; a Matters Arising, C-014, argues stray fields from etch-damaged EuS may matter in related devices) and its Check and Summary now say what [35] does and does not show.
- C-011 ([48], Davydova et al.) was "could not access" in Phase 4. Its full text derives a diode effect from finite Cooper-pair momentum produced by Meissner screening currents in an applied in-plane field: an orbital mechanism, not a stray-field effect, and not a phi_0 shift. Status now confirmed (supports in part); same decision for F-04.
- C-009 ([20], Strambini et al.): the Phase 4 abstract was truncated. The full abstract also reports "a continuous tuning of phi_0" by an in-plane field in an InAs nanowire hybrid without EuS. The novelty in F-01 was already scoped to the EuS hybrid wires, so F-01 is unchanged; its Literature line now says so.
- C-015 (Abay et al.) and C-016 (Escribano et al. 2019) were "unverified" benchmarks in Phases 1 and 5. Both were opened (arXiv:1311.1745, arXiv:1904.10289). C-015 reports subgap steps in InAs-wire junctions that are not MAR; C-016 solves Schrodinger-Poisson in the Thomas-Fermi approximation. No verdict rests on either.

Valid: C-001 to C-016 (16 sources). C-008, C-009, C-012, C-013 and C-014 were read at abstract level only and are marked so in `citations.json` and Appendix B; each is used for a context statement and none carries a verdict of Contradicted or a severity of Critical. Published journal versions were not opened for the arXiv-read sources.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | loop area 4.5 um^2 from 460 uT | 4.50 um^2 | h/2e = 2.068e-15 Wb; / 4.6e-4 T = 4.50e-12 m^2 | yes |
| B-02 | lobe period 0.48 +- 0.03 mT | 0.47 to 0.49 mT | Fig. 2(a) at 400 dpi: maxima at -0.29, 0.18, 0.66 mT | yes |
| B-03 | lobe shift 0.16 mT, "0.2 period" | 0.33 period (about 0.7 pi) | 0.16 / 0.48 = 0.33 | no, corrected to one third of a period; verdict unaffected |
| A-04 | n = 2 peak 110 uV, n = 5 peak 45 uV; ratio to Al gap 0.48 and 0.60 | 110 uV; 44 uV; 0.478; 0.60 | V_n = 2 Delta/(e n); 110/230; 1.76 k_B (1.2 K) = 182 ueV, 110/182 | yes |
| D-01 | eta = -21%; offset effect about 3 points | -20.6%; 3.1 points | (5.2 - 7.9)/13.1; 2 x 0.2 / 13.1 | yes |
| C-02 | dphi_0 = 2.15, 2.05, 1.59, 1.14, 0.71, 0.52 pi; drop 1.6 pi; factor 4 | 2.155 (10 V), 0.52 (-7 V) re-read at 300 dpi; 1.63 pi; 4.1 | 2.155 - 0.52; 2.155 / 0.52 | yes |
| C-03 | Fig. 2(c) excursion 2.5 to 2.6 pi against Fig. 3(a) 2.15 pi | blue 2.62 pi (1.12 and -1.50), red 2.45 pi | scale 233 px per pi in a 300 dpi crop; markers at -40 and +40 mT | yes |
| C-04 | rise 0.2 pi, 3 to 4 times the error bars | 0.21 pi; 3.5 | 2.34 - 2.13; / 0.06 | yes |
| B-04, 05 Topic 2 | tilt of 0.33 degree gives the whole 2 pi over 80 mT | 0.33 degree; 0.0758 pi/mT per degree | sin(theta) x 80 mT = 0.46 mT; 2 pi x sin(1 deg) / 0.46 mT = 0.238 rad/mT per degree | yes |
| B-04, 05 Topic 2 | plateau slope below 0.001 pi/mT, tilt below 0.02 degree | left 0.0016 pi/mT (0.02 degree); right drift 0.006 pi/mT (0.08 degree) | slopes read from Fig. 2(c); divided by 0.0758 pi/mT per degree | partly: reading corrected, bound now 0.02 to 0.08 degree, still far below 0.33 degree |
| B-04 | EuS stray flux about 0.05 Phi_0 at most | 0.054 Phi_0 | M_s = 4 x 7 mu_B / (5.96 A)^3 = 1.2e6 A/m; q = 1.2e6 x 2e-16 m^2 = 2.5e-10 A m; B = 1e-7 x q / (1 um)^2 = 25 uT; x 4.5 um^2 / 2.07e-15 Wb | yes (an order-of-magnitude estimate, as labelled) |
| E-04 (ii) | alpha 7.1 to 10.3: factor 1.45; steps 1.2 each; dphi_0 factors 4.1 and 1.1 | 1.45; 1.20 and 1.21; 4.1; 1.10 | 10.3/7.1; 8.5/7.1; 10.3/8.5; 2.155/0.52; 2.34/2.13 | yes |
| E-04 (v), I-1 | |phi_0| about 4e-3 pi at alpha = 10, so 0.025 rad against 6.8 rad, factor 250 | 3.2e-3 pi; 0.020 rad; factor 340 | Fig. 7(c) W = 100 nm curve read at 600 dpi (calibrated on 0.12 pi at alpha = 25 and 3.7e-4 at 5); 2 x 3.2e-3 pi; 2.155 pi = 6.77 rad | partly: reading corrected to 3e-3 pi and "about 300"; the finding (about two orders of magnitude) is unchanged |
| E-04 (v) | change of |phi_0| between alpha = 7.1 and 10.3 about 3 | 3.5 (1.0e-3 to 3.5e-3) | same curve | yes |
| Fig. 7(c) | 4e-4 at alpha = 5; 0.12 at 25 | 3.7e-4; 0.124 | same curve | yes |

## 3. Quotations

All 37 claim texts were matched mechanically against `paper.txt` (`scripts/build_claims.py --paper`): 37 exact, 0 as words only, 0 not found. Locations were checked by hand against the PDF pages for a sample covering every group (A-04, A-05, B-04, B-05, B-08, C-02, C-04, D-01, D-02, E-02, E-03, E-05, E-06, E-07, E-08, F-03, F-04). Other quoted phrases of the paper in the scrutiny files and the synthesis were searched for in the text and found verbatim ("not intended to match experiment quantitatively", "Here, we focus on alpha", "opposite to the measured trend in dphi_0", "corrected for geometric cross-talk arising from an approximately 1 degree out-of-plane misalignment", "see text for details", "following the procedure described in Ref. [44]", "a qualitative explanation"). Source quotations in `citations.json` (16) were each found in the opened source by a normalised mechanical match. No mislocated quotation was found.

Figure readings that the verdicts lean on were repeated from fresh renders: Fig. 2(c) (excursion 2.45 to 2.62 pi), Fig. 3(a) (2.155 pi at 10 V, 0.52 pi at -7 V; I_SW colour scales 2 to 6 nA and 10 to 40 nA against 3 to 12.5 nA in Fig. 2(a,b)), Fig. 2(a,b) lobe positions, Fig. 1(b,c) step positions (about -24 mT in (b); about +17 mT, and fainter near -42 mT, in (c); A-03 text adjusted), Fig. 7(c), SM Fig. S2 (device 2 values and the opposite plunger-gate trend). All agree with the review within its stated reading uncertainty, except the points in section 2.

## 4. Consistency

No claim differed in verdict, severity, confidence or tier between its scrutiny block, the Appendix A table of `06_synthesis.md` and `claims.json` (compared mechanically, 37 of 37; `build_claims.py` reports 0 problems and 0 warnings). `claims.json` was built from the registry and the blocks. Counts: 27 Supported, 9 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate; severities 7 Minor, 3 Major, 0 Critical, 0 Cosmetic, 27 none.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 (Major) | The body text already hedges ("The contrasting responses ... suggest that the anomalous phase depends not only on carrier density, but also on the spatial distribution", p. 3); the two gate geometries act with different sign and size in device 1, the simulation reproduces both signs, and the width dependence of the toy model (Fig. 7(c)) shows sensitivity to transverse confinement; device 2's different plunger trend is explained by shell orientation (SM p. 2). | yes, in C-05, E-05, E-07 and I-1: the hedge is in the body only, while the abstract, the introduction and the conclusion state "revealing its sensitivity to the transverse electronic structure" without it; the width trend is mixed with the lead-mode count (SM p. 5: the second subband lies below mu_S only for W = 80 and 100 nm); the orientation argument is not computed for device 2 (C-08) | none; Major kept: the headline sentence is narrowed to "suggests" (a weaker, hedged form, which survives), by the rubric's Major test | not a lowering |
| E-04 (Major) | The abstract says "suggesting", not "demonstrating"; the paper states that the simulated voltage scales are not quantitative (p. 4) and discloses that the simulated exchange field falls with V_BG "opposite to the measured trend" while alpha rises, "supporting its central role" (SM p. 5); the toy model is offered only as complementary. | yes, in E-04 and I-1, which also give what the replies do not cover: the toy-model magnitude is about 300 times below the measured excursion, the needed y exchange component is neither supplied by the axial field ([14], C-002) nor estimated, device 2 is not simulated, and alpha is not measured. The disclosed h_ex mismatch is a point for the review, which cites it (SM p. 5) | none; Major kept: "follows ... suggesting its central role" survives only as "has the same sign trend in one device", a narrowing of a headline claim | not a lowering |
| F-02 (Major) | "Programmable" is shown by Fig. 5 and "tunable" by Fig. 3; the dphi_0 excursion between saturated states is the available programmable range, so gating it gates the bias; the paper claims a platform, not a finished device. | yes, in F-02, B-09 and I-2: gate dependence is measured between saturated +-40 mT states, not on the programmed zero-field offset (Fig. 5 is at one gate setting); the programmed difference (about 0.4 pi) is half the zero-field branch separation of Fig. 2(c) (about 0.8 pi); device 2 has about half the excursion, two-point gate data without error bars and the opposite plunger trend; no retention or cycling | none; Major kept: the platform sentence must be narrowed, by the rubric's Major test | not a lowering |

The non-headline Minor findings (B-01, B-09, C-01, C-03, C-07, C-08, E-01) were also re-rated on the rubric's tests; each is a caveat or a missing item after which every conclusion stands, or a limitation the paper itself states (C-08: the paper calls it "a qualitative explanation"), so Minor stands. The Supported verdicts on the headline claims B-04, B-05, B-06 and C-02 were re-examined against the missing controls (tilt calibration, nonmagnetic control, harmonics). The reply that the large gate dependence cannot come from an ungated artefact (tilt, magnet remanence) is in B-06; the residual tilt is bounded by the plateaus (corrected above) to 0.02 to 0.08 degree against 0.33 degree for the whole excursion; the harmonic bias of the first-harmonic fit is unquantified and recorded as a caveat. No change.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-03 gave the lobe shift as "0.2 period"; 0.16 mT over a 0.48 mT period is one third | "about one third of a period, i.e. about 0.7 pi" | `03_scrutiny/group_B.md` | B-03 | no |
| 2 | Fig. 7(c) W = 100 nm curve read as 4e-3 pi at alpha = 10 (factor 250); a 600 dpi read gives 3.2e-3 pi (factor about 340) | "about 3e-3 pi", "about 300" | `00_extraction.md`, `03_scrutiny/group_E.md`, `05_methods.md`, `06_synthesis.md` | E-04, E-05, I-1 | no |
| 3 | Plateau slope of Fig. 2(c) given as below 0.001 pi/mT (tilt below 0.02 degree); re-read: about 0.0016 pi/mT on the left and a rise of about 0.006 pi/mT in the blue branch above 50 mT | bound stated as about 0.02 degree (left) to 0.08 degree (right); synthesis says below about 0.1 degree | `03_scrutiny/group_B.md`, `05_methods.md`, `06_synthesis.md` | B-04, B-06, B-07 | no |
| 4 | A-03 step positions described as "near -40 mT and +10 mT" and "up to 15 mT" from +-25 mT | re-read: -24 mT in (b), +17 mT and faint -42 mT in (c); "up to about 10 mT" | `03_scrutiny/group_A.md` | A-03 | no |
| 5 | [35] and [48] were judged from abstracts; the full texts qualify what they give F-04 | Check and Summary of F-04 rewritten; addenda to `ref_35.md`, `ref_48.md`; synthesis section 6 and Appendix C updated | `03_scrutiny/group_F.md`, `04_references/ref_35.md`, `04_references/ref_48.md`, `06_synthesis.md` | F-04 | no (Supported, Medium kept: a hedged possibility, untested in the paper) |
| 6 | [20] abstract was truncated in Phase 4 | addendum to `ref_20.md`; F-01 Literature line updated | `04_references/ref_20.md`, `03_scrutiny/group_F.md` | F-01 | no |
| 7 | C-011, C-015, C-016 listed as unverified although they can be opened | opened; statuses confirmed; Phase 1 and 5 mentions updated | `06_synthesis.md`, `05_methods.md`, `01_checklist_and_references.md` | none | no |
| 8 | Synthesis header and appendices still described Phase 7 as pending and verification as partial | Citation verification line set to `all`; Phase 7 sentence and Appendix B and C updated | `06_synthesis.md` | none | no |
| 9 | `run.json` lacked the finish date, the verification fields and the Phase 7 model entry | completed | `run.json` | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (there was none), no remaining "unverified" or "not opened" source in a statement that a verdict relies on, and no remaining "0.2 period", "4e-3" or "250" for the quantities corrected above (E-04 keeps a note of the earlier 4e-3 reading).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Five sources (C-008, C-009, C-012, C-013, C-014) were read at abstract level only and are so marked; they support context statements (E-04, F-01, F-02, F-03, B-09 literature lines), and no Contradicted verdict or Critical severity depends on them.
