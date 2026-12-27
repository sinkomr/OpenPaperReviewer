# Verification log

Done in a fresh context: yes
Web access: yes

Phase 7 was done by an agent that had the phase files, the paper and the downloaded sources, and not the reasoning that produced the review. Figure readings were re-taken from the PDF at 300 to 600 dpi (Fig. 2b–d, Fig. 3 right panels, Fig. 4, SI Figs 7–8).

## 1. Sources

Every outside source cited anywhere in phases 1 to 6 was collected (five in the draft, one added here). The review's own record check of the paper's reference list (23 identifier lookups: 21 match, ref. 16 and ref. 34 explained) was repeated with `verify_citations.py` and gave the same result; those are checks of the paper's list, and only ref. 28 is something the review itself reports on, so only it has an entry (C-006).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Ma et al., Nature 565, 337 (2019) | full text (arXiv v1) | error in how the review used it; the source and record are valid | unsupported (attribution wider than the source) | The review said the paper "sets the standard for the I², 2ω and field-parity checks" and cited it for the usual order of checks (current, parity, temperature, frequency). The paper reports the I² law, the 2ω frequency and a temperature dependence, at zero field, with no field-parity or frequency sweeps. Statements narrowed in 01 (P-26 row, relevant-work list) and in D-14; status set to corrected. No verdict depended on it. |
| C-006 | Szymanski et al., Nature 624, 86 (2023) | abstract (publisher page) and Crossref record | missing from the draft table | not applicable | Added as confirmed: the review reports (01, 06) that ref. 28's record carries a later correction notice and a different title. The page shows "Author Correction to this article was published on 19 January 2026"; the title reads "inorganic materials". |

Valid and confirmed: C-001, C-002, C-003, C-005, C-006 (5 sources). Corrected: C-004. Not valid: none. Could not open: none.

Details of the checks on the sources that Critical, Major or numerical statements lean on:

- C-001 (Arnold et al.): record matches (Crossref). Opened as arXiv v2 with its SI. Confirmed: "an almost constant strong positive magnetoresistance of MR = 1.8×10^4 % at 9 T" for B ⊥ I up to 25 K, "about 100 % at 9 T and room temperature"; "can be affected by an inhomogeneous current distribution"; the abstract's "recently identified WSM TaP" supports C-09. The quotation in citations.json omits the superscript reference number that follows "TaP" in the abstract.
- C-002 (Guin et al.): record matches. Opened on the publisher page. The ~6.0 µV/K at room temperature and "approximately seven times larger than any anomalous Nernst thermopower value ever reported for a conventional ferromagnet" are verbatim (the equation in the abstract is shown as rendered text). The source is bulk single crystals; the review says so.
- C-003 (Han et al.): record matches (published 2020, arXiv 2019). Opened as arXiv with SI. "We successfully obtained centimeter-sized single crystals of TaP using the vapor transport method." and "thinning-down process" are verbatim; growth with I2 in 14 days confirmed.
- C-005 (Boiko et al.): record matches. Quotation verbatim (abstract). Used only as context for E-01, E-03, E-04.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06 threshold | 3.126 µΩ | 3.126 | 3 × 1.04200 | yes |
| B-06 | ΔY/u about 3.99 | 3.990 | 4.15734 / 1.04200 | yes |
| B-06 | gate range about 2.2 to 4.0 µΩ at ±1 s.d. | 2.22 to 4.03 | relative uncertainty 1/√(2·6) = 0.289; 3.126 × (1 ∓ 0.289) | yes; 4.157 is above the upper end |
| B-08 | SNR 6.81 | 6.808 | √(5.9593² + 60.4140²) = 60.707; √(6.9917² + 5.5346²) = 8.917; 60.707 / 8.917 | yes |
| B-04 | 10 nV, ratio about 10^-6 | 10 nV; 1.0×10^-6 | 100 µA × 0.100 mΩ = 10 nV; 10 nV / 10 mV | yes |
| B-05 | −50 nV → −0.5 mΩ, about five times 0.1 mΩ; 10 nV / 1 V = 10^-8 | 0.5 mΩ; 5.0; 1×10^-8 | 50 nV / 100 µA; 0.5 / 0.1 | yes |
| B-07 | Y/I at 100 K about four times the zero-field resistance | 3.5 (3.4 to 3.9 with ±1 µΩ) | Fig. 2b mean 54 to 58.5 µΩ; Fig. 3 zero-field 15.5 µΩ at 100 K (re-read at 400 dpi) | no: "four times" rounded up; changed to "about 3.5 times" in 00, 03, 05, 06 |
| B-07 | Y/I differs by about 7 % | 7.1 % | 4.157 / 58.5 | yes |
| B-09 | noise 7.0 µΩ at 0.5 mA → about 3.5 µΩ at 1 mA | 3.5 | 7.0 × 0.5 | yes |
| B-10 | 30 windows | 30 (18 at 1 s, 12 at 3 s) | 2×3×3 + 2×2×3 | yes. Fig. 2d re-read: all 18 circles (1 s) are above 5 µΩ (5.8 to 15.7); the squares (3 s, at 160 and 323 s) lie both below (about 3 to 4.8) and above 5 µΩ (two near 8.2) |
| B-11 | ratio 1/√3 = 0.58; Fig. 2d ratios 0.4 to 0.9 | 0.577; 0.4 to 0.9 | 1/√3; 3 to 4 µΩ against 6 to 9 µΩ at 323 s span, 8.2 against 9 µΩ at 160 s | yes |
| C-01 | MR factor 145 to 420; 1.5 to 4×10^4 % | 145; 420; 1.45 to 4.2×10^4 % | 0.29 / 0.002; 0.42 / 0.001 (zero-field 1 to 2 µΩ, re-read) | yes |
| C-01 | 300 K ratio about 2.5 (150 %) | 2.5 to 2.65 | 0.25 to 0.265 / 0.100 | yes |
| C-01 | longitudinal odd part −0.065 mΩ; asymmetry 45 % | −0.0625; 44.8 % | (0.295 − 0.42)/2; 0.42 / 0.29 − 1 | yes |
| C-02 | transverse odd +6.0, even −6.2 mΩ; even part about 17 times the longitudinal 0.355 | +5.95; −6.25; 17.6 | (−0.3 + 12.2)/2; (−0.3 − 12.2)/2; 6.25 / 0.355 | yes (re-read: −12.2 at −9 T, about −0.3 at +9 T) |
| D-02 | slopes differ by 8 % | 7.9 % | 686.97 / 636.55 | yes |
| D-05 | Re V_xx changes 3.3 %; square 6.7 % | 3.28 % (A4); M4 reading gives 3.0 ± 0.3 %; square 6.7 % | 5 / 164.2; 1.0328² | partly: the text paired 3.3 % with the M4 readings, which give 3.0 %; rewritten to give both |
| D-08 | condition number about 4.7×10^4 against 48,000 | 4.66×10^4 (15 equally spaced points, 3.28 % span); 4.8×10^4 for 20 points | numpy, basis [1, g, g²] | yes (the point spacing is an assumption; the number is "about") |
| D-09 | ΔT_z = 3×10^-4 K | 3.2×10^-4 K | V t / (S w) = 0.64e-6 × 30e-9 / (6e-6 × 1e-5) | yes |
| D-09 | Joule power 165 µW; flux 3×10^5 W/m²; ΔT about 1 mK | 165 µW; 3.3×10^5; 0.99 mK | 165 Ω × (1 mA)²; /5e-10 m²; × 30 nm / 10 W/(m K) | yes (assumed w, area, κ; stated) |
| D-11 | 0.21 T and 0.75 T | 0.214; 0.75 | 18/84; 18/24 | yes |
| E-06 | 333 files | 333 | 119 + 97 + 59 + 56 + 2 (Fig. 7a re-read) | yes |
| E-08 | total about 2.82 billion; shares 97.46, 2.29, 0.25 % | 2.8248 B; 97.46; 2.29; 0.248 % | 2.753 + 0.06478 + 0.00700; Fig. 8a bars sum 2824.5 M | yes (the text's 2.75 billion equals the cached count alone; the review's correction is right) |
| E-08 | campaign shares 100.0 % | 100.0 | 72.4 + 18.2 + 9.4 | yes |
| B-12 / C-08 readings | Fig. 2b means 54, 58.5, 54 µΩ; Fig. 2c means about 60; Fig. 3 R(T) 0.0015 to 0.002 mΩ below 20 K, 0.0155 at 100 K, 0.099 at 300 K | re-read at 400 to 600 dpi | | yes |

## 3. Quotations

- All 53 claim texts were compared with the paper by `build_claims.py` and the flagged ones by hand. 48 are exact; the five flagged (C-08, D-05, D-02, E-04, E-05) differ only by a superscript reference number (C-08), a page break with the page footer inside the sentence (D-05, D-02), or a line-break hyphen ("open-ended", "agent-guided"; E-04, E-05). Their page locations were checked against the per-page text of the PDF; all agree. Corrections to locations: the Fig. 4 caption is on p. 8 (D-09), SI Fig. 7 is on SI p. 16 (E-06) and SI Fig. 8 on SI p. 17 (E-08); the "Adaptive data acquisition" sentence is on pp. 7–8, not p. 8.
- Every other double-quoted passage in files 00 to 06 was matched against the paper text mechanically; the unmatched ones were checked by hand (figure text read off the image: "0.5–1 mA, independent test", "−1 T drift check: NONPASS", "Other checks: thermal subtraction not validated", the D3 axis label, the agent quotations in Fig. 3, the Fig. 2 panel boxes).
- Not verbatim, corrected: the review put "was not identified" in quotation marks as the SI's wording about the overload cause (02, B-04 block). The SI says the retest "did not identify whether the original cause was an inappropriate range, pickup, contact behavior or another transient" (SI p. 8) and "establishing recovery but not the physical overload cause" (SI Table 2, p. 9). Quoted correctly now; the synthesis paraphrase was reworded. Also corrected: "structured decision summary" in 00 (the paper has "summaries"); "learned from manuals" in the A-04 summary (the paper has "learned from instrument manuals").
- Source quotations (citations.json and 04_references) were matched against the opened texts. All are verbatim apart from rendering of superscripts and equations (C-001, C-002) noted above.
- The SI page numbers used in the review (SI pp. 2, 5–10, 13, 16 and Table 2 on p. 9) were checked against the page footers and agree.

## 4. Consistency

`build_claims.py --write` rebuilt `claims.json` from the registry and the scrutiny blocks. It reported 0 problems. Verdict, tier, severity and confidence of all 53 claims agree between the blocks, `claims.json` and Appendix A of the synthesis (checked by a script that parsed the table). The block summaries' counts (28 Supported, 18 Partially Supported, 5 Unsupported, 2 Cannot Evaluate; 1 Critical, 3 Major, 20 Minor, 1 Cosmetic, 28 none) and the ten headline claims agree with Section 9. Differences between the earlier `claims.json` and the rebuilt one are only the corrected texts listed in section 6.

## 5. Defence pass

Severity was re-rated on the rubric's tests alone, without looking at the given rating, for each Critical and Major finding.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | "Generalizable" means the architecture ran unchanged on two material classes (a non-magnetic bulk semimetal and a magnetic film) and three kinds of task, and the SI itself states the retrieval limits openly, so the limitation is stated and the rating should be Minor. | Partly: the block cited the SI audit but did not meet the reply | Answered with evidence; block extended (Alternatives) and synthesis wording changed. Verdict and severity kept: Unsupported, Critical | SI Sec. 6, p. 13: the two cases "cannot be presented as material-held-out tests of generalization"; SI 7.1, p. 16: the corpus audit "does not substitute for a prospective held-out benchmark". The stated limit confirms the objection rather than answering it, and the abstract (p. 1) states the conclusion without it, so the rule on stated limitations does not apply. The Discussion (p. 7) itself says only "Across the topological materials TaP and Co2 MnGa, QUANTA performs adaptive transport characterization". No other passage claims or tests generalization; nothing in the paper shows a narrower form of "generalizable" (cross-material transfer) because same-material precedents are in the corpus. |
| B-11 (Major) | Fig. 2d shows the 3-s windows reaching the 5 µΩ target (several lie below it) and the 1-s windows never do; the caption says QUANTA "retains the longer measurement condition". That is a speed-against-quality choice. | Yes, in the block (within-window u below 5 µΩ at 3 s, but total uncertainty needs the repeatability term). Fig. 2d's own box and the caption were not cited | Answered; block extended with the Fig. 2d box and caption; summary reworded (the main text does not literally say a setting was qualified). Unsupported, Major kept | Fig. 2d panel box: "faster timing not qualified", "30/30 windows inconclusive"; SI p. 8: "All windows remained inconclusive under the full acceptance rules"; SI Table 2, p. 9: "neither a timing setting nor a net time saving was qualified". Severity: the sentence is the main-text basis of the "evaluates trade-offs" clause of headline B-12; if the finding is right that clause must be narrowed, and B-12 survives in the narrowed form, which is Major. The limit is stated in the figure and SI, but the main text and Introduction go on without it, so the Minor rule does not apply. |
| B-12 (Major, headline, Partially Supported) | Fig. 2 and SI Table 2 state each limit ("0.5 mA equivalence unproven", "faster timing not qualified", "establishing recovery but not the physical overload cause"); the claim is about what the agent does, and each activity is shown. | Partly: the block said the SI states the limits; the stated-limitation rule was not applied explicitly | Answered; block extended. Kept | The Introduction (p. 2) and main text (pp. 3–4: "confirmed successful recovery", "supports a reliable resistance estimate", "sufficiently long for reliable statistics") state the capabilities without the limits; the current gate acts on Y/I (axis label of Fig. 2b; SI Table 2 "in Y /I") although the Fig. 2 caption speaks of "the resistance inferred at 3 mA". The headline holds only in the narrower form given in the block, so Major (rubric: headline Partially Supported is Major). |
| C-08 (Major, headline, Partially Supported) | Fig. 3 is an illustration; its caption says the curves are raw and that checked boxes are agent-selected actions, and Methods p. 9 says field-symmetry and offset analysis are "follow-up analyses rather than completed processing of these curves". | Partly: Methods p. 9 was cited, the caption and the reply were not | Answered; block extended. Kept | Fig. 3 caption (p. 6): "without transverse anti-symmetrization or longitudinal symmetrization"; Methods p. 9. The text on p. 4 nevertheless says "The resulting analysis then guides the next experiment" and "Using the refined data, the agent summarizes", although no analysis output or refined data appear anywhere, so the paper's conclusions go on as though the limit did not exist. The survey (steps 1–2) is shown; steps 3–6 are shown as quotations. |

Result: no verdict, severity or confidence changed in the defence pass.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "was not identified" put in quotation marks as SI wording (not in the paper); synthesis paraphrase stated the overload cause as settled | Verbatim SI quotations; synthesis states the conditional ("if the channel is the one plotted in Fig. 3") as the block does | 02, 03_scrutiny/group_B.md, 06 | B-04, B-12 | no |
| 2 | Ma et al. (C-004) credited with the standard for field-parity and frequency checks and the "usual order of checks" | Attribution narrowed to I² and 2ω (and temperature dependence); the rest marked as the reviewer's judgement; C-004 status corrected, error "unsupported" | 01, group_D.md (D-03/D-14 literature lines), 06 (Appendix B and Sec. 6), citations.json | D-14 | no |
| 3 | Ref. 28 correction notice was stated in 01 and 06 without a citations entry | C-006 added (abstract level, confirmed) and listed in Sec. 6 and Appendix B of the synthesis | citations.json, 06 | none | no |
| 4 | B-10: the synthesis said that only the 18 windows at 1 s fail the within-window target; Fig. 2d shows two 3-s windows at about 8 µΩ also above 5 µΩ | Sentence and block corrected | 06, group_B.md | B-10 | no |
| 5 | "Y/I about four times the zero-field resistance at 100 K"; the readings give 3.5 | "about 3.5 times" | 00, 05, 06, group_B.md | B-07, B-09, B-12 | no |
| 6 | D-05 paired "3.3 %" with M4 readings that give 3.0 ± 0.3 % | Both stated: 3.28 % (A4) and 3.0 ± 0.3 % (M4 reading) | group_D.md | D-05 | no |
| 7 | B-11 summary said the main text "says the opposite" of the SI | Reworded to the actual contrast; Fig. 2d's box and caption added as evidence | group_B.md, 06, claims.json | B-11 | no |
| 8 | Synthesis I-1 called a description of what was done "the narrower statement that stands" for "generalizable" | Reworded: a demonstration, not generalization, and not read as transfer | 06 | E-01 | no |
| 9 | Wrong or missing locations: Fig. 4 caption p. 8; SI Fig. 7 on p. 16; SI Fig. 8 on p. 17; "Adaptive data acquisition" on pp. 7–8 | Locations corrected | 02, claims.json | D-09, E-06, E-08 | no |
| 10 | Truncated quotations ("structured decision summary"; "learned from manuals") | Verbatim wording | 00, group_A.md, claims.json | A-04 | no |
| 11 | Reply to the authors' strongest objections missing from the blocks | "Reply considered" sentences added to E-01, B-12 and C-08 | group_E.md, group_B.md, group_C.md | E-01, B-12, C-08 | no |

Final sweep: after corrections, a search of every phase file (00 to 06), `claims.json` and `citations.json` for the replaced wordings ("was not identified", "sets the standard", "usual order of checks", "four times", "only the 18", "structured decision summary") found no remaining use of them, and every use of C-004 now states only what the source supports. No source is marked removed.

## 7. Outcome

Citation verification: all. Every outside source the review relies on (C-001 to C-006) was opened (five at full text, one at abstract level) and is confirmed or corrected.
Sources still unverified and the statements that rest on them: none. Refs 14, 15, 17, 20, 22, 23, 24 and 26 of the paper were not opened, and refs 4, 11, 12, 18, 23, 24, 26 and 30 to 33 were not record-checked; the review does not rely on them for any finding, and the synthesis says so.
Limits of this check: the Joule-heating estimate (D-09) rests on assumed device dimensions and was recomputed, not tested; values read off the figures carry the reading uncertainties given in the phase files; the sample and decision records were not available.
