# Verification log

Done in a fresh context: yes (a separate agent with the phase files, rules, rubric and the review's files, but not the reasoning behind them)
Web access: yes (Crossref, arXiv, nature.com and Semantic Scholar reachable; IEEE, APS, IOP, AIP and Elsevier pages returned 403 or were blocked)

Note on paths: the paper and its renders were found under `/root/opr-work/S0035/` (the task named `/home/user/opr-work/S0035/`, which does not exist). The contents are those described (paper.txt, f1-04 ... f4-10, c1d-04, c1f-04, c1g-04, c2deg-06, c2cc-06, refs/); nothing else outside the run folder and skill folder was read.

## 1. Sources

`citations.json` was written in this phase (the review had none). Ten sources, C-001 to C-010, were collected from the scrutiny files, `01_checklist_and_references.md`, `04_references/` and the synthesis. The paper's other 39 references were record-checked in Phase 1 for the reference list; the review attaches no statement to them, so they are not review citations and have no entries (the findings about refs. 10 and 39–45 are about the paper's reference list, not about outside sources).

`verify_citations.py` on `citations.json`: 10 matches, 0 mismatches or not found (first author, year and title agree for all ten). Ridley's Crossref record was fetched at a second attempt (the first returned 429).

Access reached by my own checks:
- C-001 (Verma et al.): full text re-opened (the saved nature.com page of the open-access article). Confirmed: M = I_DS/I_sat, "range 6–16", "considerably higher than for silicon ... confirming more efficient avalanche multiplication in MoS2", defect-assisted ionization, Fowler–Nordheim injection, V_Cr falling with slew rate. The review's alignment (same law; MoS2 FET, gate-controlled, I_sat baseline; n of 6–16 against the paper's 32) is correct. One omission, repaired: the source itself reads a higher n as more efficient multiplication (see section 5, C-03).
- C-003 (Vandoolaeghe et al., arXiv v3): full text re-opened; the quotation (0.1–0.2 eV offset) is in it; no thyristor or injection content. Review's "supports in part" stands.
- C-004 (Rosati et al., arXiv v1 preprint): full text re-opened; a search finds no "impact ioniz", "avalanche", "breakdown", "multiplication" or "screening". The review's note that the word "confinement" occurs only in "excitation confinement of 50 [nm]" is slightly incomplete ("bound excitons confined to few tens of nanometers" also occurs); it does not change the result. Published Nano Lett. version not read; recorded as such.
- C-002, C-005 to C-010: only the Crossref record could be reached; the publisher pages (IEEE, APS, IOP, AIP, Elsevier) are blocked and Semantic Scholar has no abstracts for them. They stay `metadata`, `unverified`.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Baliga, IEEE TED 28, 257 (1981), ref. 38 | metadata | could not open | n/a | stays unverified; C-11 is judged on the paper's own Fig. 3c, no verdict rests on it |
| C-005 | Miller, Phys. Rev. 99, 1234 (1955) | metadata | could not open | n/a | stays unverified; the "n about 2–6" benchmark is recall and is worded so in the blocks |
| C-006 | Moll et al., Proc. IRE 44, 1174 (1956) | metadata | could not open | n/a | stays unverified (B-03, C-10, F-02 use it as standard background only) |
| C-007 | Ridley, Proc. Phys. Soc. 82, 954 (1963) | metadata | could not open | n/a | stays unverified (B-03, D-03) |
| C-008 | Sze and Gibbons, Appl. Phys. Lett. 8, 111 (1966) | metadata | could not open | n/a | stays unverified (C-01, C-07; the "+1.5 %/K is steeper than silicon" remark in C-07 is recall) |
| C-009 | Melitz et al., Surf. Sci. Rep. 66, 1 (2011) | metadata | could not open | n/a | stays unverified (C-05) |
| C-010 | Lampert, Phys. Rev. 103, 1648 (1956) | metadata | could not open | n/a | stays unverified (C-11) |

Valid (opened, supports the statement the review attaches to it): C-001, C-003, C-004 (3 sources). No source was found to be misattributed, unsupported, nonexistent or otherwise in error. No Critical severity exists, and neither Contradicted verdict (D-08, F-06) rests on an outside source: both rest on locations in the paper (p. 7 text against the Fig. 2f inset and caption; Fig. 4a caption against Methods p. 12). The diffraction-limit remark in F-06 is standard optics, marked as such in the block.

## 2. Numbers

Values read from the images by me, within the stated uncertainty (about ±2–3 V or ±5 %): Fig. 1d peak at 183 V, 16 µA, ON branch 5 V (dashed line at x ≈ 5 V; axis 2.3 px/V); Fig. 1f ln V_AK 2.845 to 3.18, line fitted from (2.845, −3.3) to (2.935, −0.4); Fig. 1g breakovers 29, 39, 54, 62, 67, 72 V; Fig. 2d V_BO median 68 (box 60–76, whiskers 45–86), V_H median 23 (17–28), ΔV median 46 (19–66); Fig. 2e medians 27, 22, 17, 12 (the CG = 2 V whisker reaches 60 V); Fig. 2f inset ΔV 25, 19, 12, 9, 5.5 V for dI/dt 1e-3 to 1e-1 µA/s; Fig. 2g medians 55, 41, 32, 25, 18; Fig. 2h I_L = 5 nA, I_H = 3.2 nA, V_BO ≈ 5 V, V_H ≈ 1.6 V; Fig. 4c medians 70, 54, 32, 17 V; Fig. 4b dark breakover about 36 V; Fig. 4d ON-state voltage 30–37 V dark, 5–10 V at 70 µW. All agree with the review.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, I-1: field in the oxide | 6.4 MV/cm if substrate grounded | 6.42 MV/cm | 183 V / 285e-7 cm = 6.42e6 V/cm | yes |
| B-01: 183 V against the distribution | 2.1× largest, 2.7× median | 2.13×, 2.69× | 183/86 = 2.128; 183/68 = 2.691 (86/183 = 47 %; 68/183 = 37 %) | yes |
| B-04: ΔV | 175 V is 2.7× the largest in Fig. 2d | 2.65× (and 3.9× the median) | 175/66 = 2.65; 178/46 = 3.87 | yes (the review states only the largest) |
| B-04: ΔV from Fig. 1d | 178 ± 4 V | 178 V | 183 − 5 | yes |
| B-01, B-06: power at breakover | about 3 mW | 2.93 mW | 16 µA × 183 V | yes |
| B-06: Fig. 1g OFF power | about 0.16 µW | 0.160 µW | 5.5 nA × 29 V | yes |
| C-02: slope of Fig. 1f | about 32 | 32.2 (33 from pixel readout) | (−0.4 − (−3.3)) / 0.09 = 32.2 | yes |
| C-02: fit window | 17–19 V, 9 % range | 17.2–18.8 V, 9.4 % | exp(2.845) = 17.2; exp(2.935) = 18.8; (18.8−17.2)/17.2 | yes |
| C-02: plotted span | 17–24 V | 17.2–24.0 V | exp(2.845), exp(3.18) | yes |
| C-02: V_B from the fit | 19 V | 19.07 V | exp(2.845 + 3.3/32) | yes |
| C-02: M over the window | about 1.04 to 3 | 1.04 to 3.03 | M = 1/(1 − e^y), y = −3.3 and −0.4 | yes |
| C-02: Fig. 1d is off the axis | ln 183 = 5.2 | 5.21 | ln 183 | yes |
| C-02: against the source | 32 is twice the largest in ref. 36 | 2.0 | 32/16 | yes |
| C-04: mean field | 1.8 MV/cm for 183 V; 0.7 (0.45–0.86) for typical | 1.83; 0.68 (0.45–0.86) | V / 1e-4 cm | yes |
| C-04: zero-bias-width scaling | about 50 µm at 183 V | 51 µm | 1 µm × sqrt(183 V / 0.07 V) (assumes 1 µm is the zero-bias width and a simple abrupt junction) | yes (illustration only, as stated) |
| C-01, C-06: temperature coefficient (Fig. 1g) | +0.43 V/K, about +1.5 %/K | 0.434 V/K; 1.50 %/K | (72 − 29)/(120 − 21); /29 V | yes (an average over a non-linear rise) |
| E-02: thermal carriers 21 to 160 °C | 4×10^3 to 1×10^4 | 3.7×10^3 (Eg 1.3 eV) to 1.3×10^4 (1.5 eV) | exp[Eg/(2k)·(1/294 K − 1/433 K)] | yes |
| E-01, E-03: V_BO loss | about 80 % | 81 % | (57 − 11)/57 | yes |
| E-01: room-temperature CG = 2 V | 27 V (Fig. 2e) against 57 V (Fig. 3e), about 2× | 2.1× | 57/27 | yes (note: Fig. 2e's CG = 2 V whisker reaches 60 V, so the tails overlap; medians differ) |
| F-01: Fig. 4c reductions | 23, 54, 76 % | 22.9, 54.3, 75.7 % | (70 − 54)/70 etc. | yes |
| D-06: dI/dt settings | 10 µA/s at dt = 0.01 s; 99 s for 1e-3 µA/s | 9.9 µA/s; 99 s | 0.099 µA / 0.01 s; 0.099 / 1e-3 | yes |

Every number a Major finding rests on agrees. The review's reading uncertainty (±2–3 V, ±5 %) is adequate; I found no value off by more than that.

## 3. Quotations

Mechanical match (`build_claims.py --paper`): 51 claim texts, 48 exact, 1 as words only, 2 not found. By hand: C-02 ("impact-\nionization index of n = 32": the hyphen is the compound's own, text verbatim, p. 1); C-08 ("reverse-\nbiased junction J2", Fig. 1e caption, p. 4, verbatim); D-05 (the sentence runs across the page break between p. 7 and the next lines, with the page number "7" between its halves; words verbatim, location p. 7). All three are verbatim and correctly located. Locations of E-03 (Conclusion, p. 11), D-03 (p. 7), B-01 (Abstract; Fig. 1d; p. 4) were checked against the page layout.

I also extracted every other double-quoted string in the scrutiny blocks and the registry and searched them in a normalised paper text (line breaks and hyphen splits removed). Of 12 strings not matched, 10 are artefacts of pairing apostrophes or quote marks in the review's prose or are the review's own words (not quotations from the paper). Two were scare quotes presented as if from the paper and were fixed: E-03 `"Operates up to 160 °C"` (now the fragment "continues to operate ... up to 160 °C" of the verbatim claim, with "thermal resilience" and "electrical robustness" in the paper's words), and a registry triage note `"reduced screening/quantum confinement"` (now plain wording). No claim text was altered and no quotation was found to be misquoted or mislocated.

Paper facts the review relies on that I re-read: "(maximum)" p. 4, "representative" p. 3 and "typical" in the Fig. 1d caption; "A lower dI/dt minimizes voltage drop" p. 7 against the Fig. 2f caption ("with increasing dt, ΔV increases") and inset; Fig. 4a caption "spot size 0.1µm" against Methods "spot size ~ 1µm and step size ~ 0.1µm" (and the Fig. 1e caption "0.1 µm step size"); the Fig. 1f caption "for Fig. d"; the p. 5 "(Fig. 2c)" cross-reference. All as the review states.

## 4. Consistency

Compared the verdict, severity, confidence and tier of every claim among the scrutiny blocks (via `build_claims.py`), the synthesis Appendix A (all 51 rows parsed and compared with `claims.json`) and the headline table in section 9 (11 headline rows equal the 11 headline claims in `claims.json`). Before this phase's corrections there were no differences. After the two severity changes below, Appendix A, the blocks and `claims.json` agree (0 differences in 51 rows). The group summary lines in the scrutiny files give verdict counts only and are unaffected. `build_claims.py` reports 0 problems (3 warnings, all dealt with in section 3).

## 5. Defence pass

Re-rating uses the rubric's tests alone. "Narrower form stands" means the Major test (survives in changed form) is met.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | The paper discloses "(maximum)" on p. 4 and shows the whole distribution in Fig. 2d, so nothing is hidden; a limitation the paper states is at most Minor | yes (distribution compared) but the disclosure and the competing words were not weighed | answered with evidence; Major stands. Block now cites "representative" (p. 3), "typical" (Fig. 1d caption) against "(maximum)" | Conclusion p. 10–11 "Such 2D LHS-based thyristors show VBO=183V and ΔV=175V" carries the single value to the class, so the stated-limitation rule does not apply; Abstract gives no qualifier |
| B-04 | Same as B-01; ΔV is simply that device's value | yes, blocked by B-01 | none | as B-01 |
| B-03 | The statement is the textbook contrast between a rectifying single junction and a four-layer switch; a four-layer device needs no control to be a thyristor | partly (the block says the observation half stands and lists ordinary S-type alternatives) | none; Major stands | Abstract and p. 3 present the architecture as the cause ("this multijunction architecture exhibits"); without a single-junction or two-junction measurement or gain data, the cause is not shown, but the S-type switching itself stands (B-02), hence Partially Supported / Major |
| C-01 | Temperature coefficient, photocurrent map at J2, n fit, field and gate-tuning together point to avalanche at J2 | yes (credit given: excludes tunnelling; not isolated from injection, trapping, heating) | none; Major stands | p. 5 and Fig. 1e/1g; the map is at ≤ 3.5 V and the coefficient is from one device, so "triggered by avalanche" is not isolated; the narrower "impact-ionization-type" statement stands |
| C-02 | Fig. 1f is a fit to the paper's own data with the model of ref. 36; M is a ratio of current to a baseline, so n = 32 is "a recorded value" | yes (window, axis range against 183 V, undefined M, 2× the source) | none; Major stands | Fig. 1f caption "for Fig. d"; plotted V_AK 17–24 V against V_BO 183 V in Fig. 1d; slope reproduced (32.2) from the plotted points, which is why the claim is Partially Supported |
| C-03 | Ref. 36 itself reads n = 6–16 as "more efficient avalanche multiplication" than silicon, so n = 32 outperforms silicon by that convention | not fully: the block said "a larger n is not itself greater efficiency" and did not weigh that the source uses n that way | answered with evidence: block rewritten to credit the reply and say why it fails (it needs C-02 and an M defined as in ref. 36; the comparison and refs. 39–45 are absent). Verdict Unsupported and severity Major kept | p. 9 "A comparison ... shows excellent forward blocking voltage" has no table or figure in the PDF; Conclusion p. 10–11 "outperforms that of conventional semiconductors" is stated as a result and is a substantial conclusion |
| C-04 | V_BO/W is the usual estimate of a critical field and the paper says only "~1"; 0.7–1.8 MV/cm is "~1" in order of magnitude | yes | none; Major stands | Abstract "critical electric field of ~1 MV cm-1" and p. 5; 1.8 MV/cm for the quoted 183 V device, 0.45–0.86 for the distribution; width unshown (C-05); the mean field is not a critical field. The narrower "mean field of order 1 MV/cm" stands |
| C-05 | KPFM gives the junction width; a 1 µm width is plausible for a lateral junction | yes (no data; zero-bias width cannot hold at breakover bias) | none; Major stands | p. 3 and p. 5; no KPFM data; the number carries the headline field (C-04) |
| C-09 | The photocurrent map (Fig. 1e) and the temperature trend are the evidence; "exponential increase of IAK with photo-illumination" refers to the optical data of Fig. 4 | yes (no panel shows it; Fig. 4 shows V_BO, not current gain) | none; Major stands | p. 5 sentence "evidenced from the exponential increase of IAK with photo-illumination"; Fig. 4b shows the J2-illuminated sweeps at given powers but no I_AK against power below V_BO |
| D-03 | Fig. 2c is about V_H invariance, as its caption says; the gate is pulsed 4–6 ms, and the device stays ON in the window after removal | not fully: the caption's stated purpose was not weighed | answered with evidence: block now quotes the caption ("the holding voltage (VH) is invariant with CG voltage") and explains that it does not show gate-triggered latching because CG = 0 V (no pulse) also latches. Verdict and Major kept | Fig. 2c (CG = 0, 1, 2 V coincide; I re-read the 400 dpi crop: all three breakover at about 18 V, ON branch about 4 V) against Fig. 2a/2e (2 V lowers V_BO from about 68 to 27 V); the narrower "ON state persists above I_H" is shown (Fig. 2h, 2i) |
| F-02 | Light lowers V_BO monotonically (Fig. 4c) and the paper says the photocurrent triggers regeneration; avalanche is the first mechanism proved at J2 (Fig. 1) | yes (no gain, wavelength or heating control; the paper itself shows heating lowers V_BO at CG = 2 V) | none; Major stands | p. 9 text, Fig. 3e (temperature alone lowers V_BO), Conclusion p. 11 ("suppressing avalanche strength" against "enabling impact ionization at a smaller bias"); the measured effect (F-01) stands |
| G-01, G-02 | These are properties of thyristors in general, which the paper reports as design context | partly | none; Major stands | p. 2 "exhibits bistability and high current-handling capability, and provides intrinsic ESD protection within a 1.2nm channel" is stated as a result of this work; maximum current 100 µA (Fig. 1d) and no pulse test |
| G-04 | "Fast" refers to the immediate light response of a photoconductor; the paper says "offers" | partly | none; Major stands | p. 10 "establishes a reconfigurable platform for low-power and high-speed optoelectronic switching" and p. 11 "offers contactless, electrically isolated, fast switching" are stated as established; only quasi-static sweeps (Fig. 4b) |
| G-06 | Switching tuned by gate, heat and light, hysteresis and latching: this is canonical thyristor behaviour | yes | none; Major stands | Conclusion p. 10; the narrower "tunable S-type hysteretic switch" stands (Figs. 2a, 3e, 4c); gain, gate-turn-on and avalanche are not shown |
| B-06 | "Ultralow standby power" is listed among prospects the platform "enables" (Abstract last sentence), not as a measurement | the block treated it as a result | severity lowered Major → Minor | Abstract last sentence "enables a new route to nonlinear and bistable switching, latching, ultralow standby power, and adaptive logic": prospective wording; no measured conclusion rests on it; deleting or rewording it leaves every conclusion standing (rubric: Minor); consistent with B-05 |
| G-03 | "Opening the way for" and "viable platform" are outlook, which every paper is allowed | the block already said "a prospect" but rated Major | severity lowered Major → Minor | Abstract last sentence; Conclusion p. 11 "establish a viable platform for..."; outlook that leaves every measured conclusion standing; G-01, G-02, G-04 are kept Major because they state device properties as achieved |

Severity re-rating without the given ratings: B-01, B-03, B-04, C-01, C-02, C-03, C-04, C-05, C-09, D-03, F-02, G-01, G-02, G-04, G-06 each came out Major on the rubric's tests (a headline claim or substantial conclusion must be narrowed or given missing evidence, but survives); B-06 and G-03 came out Minor. No Critical severity: for no headline claim is there no narrower form that its evidence supports. I looked for a Critical (B-01, C-02, D-03) and found that a narrower statement stands for each, so the review's rating of Major is right. No verdict was changed. I also considered whether F-01 (Supported) hides a problem: Fig. 4c reproduces the 76 % at 70 µW and the abstract's "approximately 70%" has no power attached, which the block records; Supported stands (Medium).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review had no `citations.json`; 10 sources were used without an entry | Wrote `citations.json` (C-001 to C-010, access as reached: C-001, C-003, C-004 full text; the rest metadata, unverified), ran the record check | `citations.json` | all that cite them | no |
| 2 | B-06 rated Major for a prospect in the abstract's last sentence, inconsistent with B-05 (Minor) and with the rubric test | Severity Major → Minor, reason and passage added to the block | `03_scrutiny/group_B.md`, `06_synthesis.md` (Appendix A, I-6, section 4), `claims.json` | B-06 | no (severity only) |
| 3 | G-03 rated Major for outlook wording | Severity Major → Minor | `03_scrutiny/group_G.md`, `06_synthesis.md`, `claims.json` | G-03 | no (severity only) |
| 4 | Finding I-6 grouped B-06, G-01 to G-04 as Major | Rewritten as G-01, G-02, G-04 only; B-06 and G-03 moved to the Minor list in section 4; summary sentence narrowed to "application claims stated as achieved" | `06_synthesis.md` | B-06, G-01 to G-04 | no |
| 5 | B-01 quoted only "(maximum)" and omitted that the paper also calls the Fig. 1d curve "representative" (p. 3) and "typical" (caption), and did not say why the stated-limitation rule does not lower it | Added the three wordings and the reason to B-01, and the wording to I-1 | `03_scrutiny/group_B.md`, `06_synthesis.md` | B-01 | no |
| 6 | C-03 asserted "a larger n is not itself greater efficiency" without noting that the cited source (ref. 36) reads n that way | Block rewritten: credits the authors' reply from ref. 36, states why it fails here | `03_scrutiny/group_C.md` | C-03 | no |
| 7 | D-03 did not weigh the Fig. 2c caption's stated purpose (V_H invariant with CG) | Authors' reply and answer added to the block | `03_scrutiny/group_D.md` | D-03 | no |
| 8 | D-08 basis cited the inset only | Added the Fig. 2f caption ("with increasing dt, ΔV increases") to the basis | `03_scrutiny/group_D.md` | D-08 | no |
| 9 | Two scare-quoted phrases presented as if from the paper (E-03, a registry triage note) | Replaced by verbatim fragments or plain wording | `03_scrutiny/group_E.md`, `02_claims_registry.md` | E-03 (text only) | no |
| 10 | Appendix C did not state what Phase 7 verified | Added a bullet (C-001, C-003, C-004 re-opened; seven sources still metadata) | `06_synthesis.md` | none | no |
| 11 | `04_references/ref_37.md` says "confinement" occurs only in "excitation confinement"; "confined to few tens of nanometers" also occurs | Not edited (no effect on any verdict); recorded in section 1 | none | C-004 | no |

`claims.json` was rebuilt with `build_claims.py --write` after the block changes (51 claims; 21 Unsupported, 16 Partially Supported, 12 Supported, 2 Contradicted; 15 Major, 24 Minor, 12 none; 11 headline). The Phase 4 notes `04_references/ref_*.md` were not changed.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as an error). Unverified sources remain marked as unopened in the claim blocks that use them.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-002 (Baliga, ref. 38): the paper's attribution of a linear relation to space-charge-limited conduction (C-11, Minor); judged on the paper's Fig. 3c, not on this source.
- C-005 (Miller 1955): the benchmark range of n in Ge, Si, GaAs (C-02, recalled "a few units"); the verdict for C-02 rests on the paper's Fig. 1f and Fig. 1d and on ref. 36 (opened), not on C-005.
- C-006 (Moll et al.), C-007 (Ridley): the two-transistor picture and S-type alternatives (B-03, C-10, D-03, F-02); standard background, no verdict rests on them as a fact about the paper's data.
- C-008 (Sze and Gibbons): the standard temperature discriminator for avalanche and the "steeper than silicon" remark (C-01, C-07).
- C-009 (Melitz et al.): KPFM resolution limits (C-05); C-05's Unsupported verdict rests on the absence of KPFM data in the paper.
- C-010 (Lampert): the I ∝ V² form of trap-free SCLC (C-11, Minor).
No Contradicted verdict and no Critical severity rests on an unverified source.

Not fixable, left as recorded: the paper's supplementary files (named at p. 12, not supplied) could contain the data for A-02, A-03, A-05, A-06, A-07, C-05, D-09, F-05; the review states this in Appendix C. The review's figure reads rely on one reviewer's readings; I reproduced them independently from the same crops.

## 8. Correction of 2026-12-23

**What was wrong.** The review recorded that separate panels show separate data ("no duplication found", checklist item P-18) and judged D-01 and D-06 Supported. The ON-state curves of Figs. 2a, 2f and 3a in fact coincide. The review had also misread some ON-branch voltages: D-01 gave 14 and 10 V for the second and third branches of Fig. 2a (they are at 15.9 and 11.0 V at 0.20 µA), and D-06 gave about 2 V for the last branch of Fig. 2f (5.6 to 5.9 V).

**How it was found.** Three other reviews of this paper made with the same method (claude-opus-5-5 at high effort, claude-fable-5-2 at high effort and claude-opus-5-6 at medium effort) each reported the coincidence, and a blind grader (Astra 6.3 at high effort) that checked it against the paper confirmed it. It was then measured again for this correction, in an AI session separate from the one recorded in `run.json`. The `human_check` entry is unchanged.

**How it was measured.** Fig. 2a and 2f: colour-selected line centres in the image embedded in the PDF, each panel calibrated on its own axis ticks. Fig. 3a: the vector paths in the PDF, calibrated on the vector ticks. V in volts:

| Branch (2a; 2f; 3a) | 0.05 µA: 2a / 2f / 3a | 0.10 µA | 0.20 µA | 0.40 µA |
|---|---|---|---|---|
| 0 V; 1e-3 µA/s; RT | 21.19 / 21.25 / 21.22 | 19.82 / 19.81 / 19.82 | 19.35 / 19.29 / 19.28 | 19.11 / 19.15 / 19.12 |
| 2 V; 2e-3; 40 °C | 17.98 / 18.05 / 17.93 | 16.56 / 16.50 / 16.53 | 15.90 / 16.03 / 15.99 | 15.74 / 15.75 / 15.82 |
| 4 V; 1e-2; 60 °C | 13.44 / 13.44 / 13.41 | 11.70 / 11.75 / 11.67 | 11.01 / 11.08 / 11.06 | 10.85 / 10.86 / 10.83 |
| 6 V; 2e-2; 80 °C | 10.14 / 10.17 / 10.13 | 8.44 / 8.42 / 8.37 | 7.75 / 7.81 / 7.77 | 7.49 / 7.54 / 7.55 |
| 8 V; 1e-1; 100 °C | 8.19 / 8.11 / 8.13 | 6.37 / 6.36 / 6.38 | 5.76 / 5.89 / 5.77 | 5.50 / 5.63 / 5.54 |

Largest difference among the three at 13 currents from 0.05 to 0.48 µA: 0.18 V. At 0.04 µA, on the steep part of the knee, it is up to 0.44 V. The constant differences within Fig. 3a and the comparison with Fig. 3d are in E-01.

**What changed.**

| Item | Before | After |
|---|---|---|
| D-01 | Supported, no severity, Medium | Partially Supported, Major, High |
| D-06 | Supported, no severity, Medium | Partially Supported, Major, High |
| E-01 | Partially Supported, Minor | verdict unchanged; paragraph added |
| P-18, P-22 | complies | departs |
| Synthesis | six Major findings | I-7 added; summary, sections 2, 3, 8 and Appendices A and C edited |
| `run.json` | status active | status corrected |

Files changed: `03_scrutiny/group_D.md`, `03_scrutiny/group_E.md`, `05_methods.md`, `06_synthesis.md`, `07_verification.md`, `claims.json`, `run.json`. Counts are now 51 claims: 21 Unsupported, 18 Partially Supported, 10 Supported, 2 Contradicted; 17 Major, 24 Minor, 10 none. Sections 1 to 7 above describe the original review and are left as they were.

**What did not change.** The trends in V_BO, which have their own device statistics, and every other verdict. The correction makes no statement about how the coincidence arose.
