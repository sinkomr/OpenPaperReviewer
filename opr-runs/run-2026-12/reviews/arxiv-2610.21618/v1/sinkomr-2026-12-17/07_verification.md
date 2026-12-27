# Verification log

Done in a fresh context: yes (a separate agent that had the skill files, the paper and the review files, but not the reasoning behind the review).
Web access: yes (arXiv pages and PDFs, Crossref records, Nature Communications PDF; DataCite and the NIMS repository were not reachable).

## 1. Sources

No source was found to be misattributed, unsupported or nonexistent. The sources below could not be opened beyond their record; each statement that rests on one stays marked as unverified in the synthesis.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Lany and Zunger, J. Appl. Phys. 100, 113725 (2006) (ref. [10]) | metadata | could not open | n/a | stays unverified; H-03's "common to many thin film heterojunctions" rests on it |
| C-008 | Fujimura et al., Nano Energy 99, 107385 (2022) (ref. [22]) | metadata | could not open | n/a | stays unverified; fabrication, piezopotential and ITO statements (A-01, F-03, F-05) rest on it |
| C-009 | Janotti and Van de Walle, Phys. Rev. B 76, 165202 (2007) (ref. [31]) | metadata | could not open | n/a | stays unverified; the (2+/0) level and "previously observed" (E-01) |
| C-010 | Kozuka, optical constants of MgxZn1-xO, doi:10.48505/nims.5313 (ref. [24]) | none | could not open (DataCite DOI, not in Crossref, hosts unreachable) | n/a | stays unverified; D-01 to D-05 rest on the paper's own transfer-matrix result, which was not recomputed |
| C-011 | Waser and Aono, Nat. Mater. 6, 833 (2007) (ref. [4]) | metadata | could not open | n/a | stays unverified; named in the review only as the usual ionic-migration mechanism (E-02) |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). Each was re-opened in this phase and the supporting quotation found in the text: C-001 (arXiv cond-mat/0503018v1 full text: the abstract sentence quoted; the VO optical thresholds 2.83 and 2.4 eV, line "epsilon_o(0/+;e) = +2.83 eV" and "epsilon_o(+/2+;e) about +2.4 eV"; the (2+/0) literature spread from within 0.5 eV of the VBM to about EV + 2.7 eV), C-002 (full text: "the photon energy threshold for PPC practically equals the band gap energy"), C-003 (full text: Se gap 1.95 +/- 0.04 eV, Hall carrier density 2.8e12 cm-3, mobility 0.46 cm2 V-1 s-1, cliff-like offset 0.42 eV), C-004 (full text: balance of up and down changes within 5 % for a 0.3 % error penalty; about 600 states as a lower estimate), C-005 and C-006 (Crossref abstracts: the descriptions in H-01 and ref_20 and ref_21 agree). C-001 is a preprint, as the review states; the review marks C-002 as evidence about itself only and does not use it for [10]. `verify_citations.py` on `citations.json`: 10 records match their reference text and none carries a correction or retraction notice; C-010 is not found in the registry (a DataCite DOI).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04 | 3.1e14 at 365 nm = 0.17 mW cm-2; 1.5e15 at 455 nm = 0.66 | 0.169; 0.655 | flux x photon energy (3.397, 2.725 eV) x 1.602e-19 | yes |
| A-04 | equal flux 3.2e14 is 3 % above the 365 nm maximum; 5.61 is 8.5 times 0.66 | 3.2 %; 8.5 | 3.2/3.1; 5.61/0.66 | yes |
| A-06 | EQE 14.6 % | 14.6 % | 600e-9 / (3.2e14 x 0.08 x 1.602e-19) | yes |
| A-06, E-11 | EQE about 3 % at 1.5e15 | 3.2 % | 620e-9 / (1.5e15 x 0.08 x 1.602e-19) | yes |
| B-04 | 1.5e15/3.2e14 = 4.7 | 4.69 | | yes |
| B-08 | 15.5, 6.2, 9.6, 19.4 levels (printed 15, 6, 9, 19) | 15.5, 6.2, 9.6, 19.4 | excursion/(2 sigma) + 1 | yes |
| B-10 | 68 nJ, 56 nJ, 0.53 uJ | 68, 55.9, 528 nJ | irradiance x 0.08 cm2 x pulse length | yes |
| D-03 | 0.60 and 0.59 within 50 nm | 0.603 and 0.595 | 0.68(1-exp(-50/23)); 0.60(1-exp(-50/10.5)) | yes |
| D-04 | 21 to 27 % and 13 % within 5 nm | 20.8 to 27.3 % and 13.3 % | 0.55 to 0.72 x (1-exp(-5/10.5)); 0.68(1-exp(-5/23)) | yes |
| E-11 | diffusion length 3.4 nm | 3.45 nm | sqrt(0.46 x 0.02585 x 1e-11 s) cm | yes |
| B-02 (Fig. 1b) | +37 % and -21 % read from the plot | +36.7 % and -21.3 % | 820/600; 480/610, re-read at 300 dpi | yes |
| E-03 (Fig. 5b) | minimum 0.79, so 21 % below the start, not the 38 % printed | 21 % | 1 - 0.79, re-read at 300 dpi | yes (the printed 38 % remains unexplained) |
| C-03 | loss under 1450 nm "two to six times faster" | first-order rates 0.009, 0.006 per min (dark) against 0.020, 0.041 per min (1450 nm): 2 to 7; absolute points per min 1.7 and 1.0 (dark), 2.0, 1.9 and 1.2 (1450 nm): about 2 against the preceding 30 min of dark rest | ln(174/208)/20, ln(144/174)/30, ln(66/144)/40, ln(29/66)/20; (144-66)/40 | partly: the factor is about 2 in absolute terms; wording corrected (see 6) |
| F-01 | deficit of 0.4 to 0.7 uS recovered in 0.7 to 1.5 s | deficit 0.2 to 0.7 uS recovered in 0.9 to 1.3 s | change 0.4 to 1.3 uS x 0.5 to 0.6 not retained; divided by rates 0.17 and 0.77 uS/s | corrected wording (see 6); consistent with 0.6 to 1.4 s |
| F-03 | 27.5/12.5 = 2.2; irreversible 24 % | 2.2; 23.6 % | (27.5-21)/27.5 | yes |
| F-01 | speed-up 3.5 to 8 | 5/1.4 = 3.6; 5/0.6 = 8.3 | | yes |
| B-08 | two Gaussians 2 sigma apart overlap by about 16 % at the midpoint | 15.9 % | tail beyond 1 sigma | yes |
| Fig. S2 readings (B-03, B-08, G-05) | 455 nm train starts at about 1650 to 1750 nA, 365 nm at about 650 nA, both end at 1150 to 1190 nA | pulse 1: 1750 nA, pulse 2: 1660, pulse 3: about 1520 (455 nm); pulse 1: 650 nA (365 nm); ends about 1150 to 1190 | re-read at 300 dpi | yes, with the precision added in 6 |
| A-02 (Fig. S3) | samples of one pulse differ by a factor up to 1.6 | about 570 to 950 nA (1.67) in the 365 nm run | re-read at 300 dpi | yes |
| C-02 (Fig. 3a) | +32 % and +44 % at 530 and 505 nm in the 0.5 V series; +208 % at 365 nm (1.0 V) | read the same | re-read at 300 dpi | yes |

## 3. Quotations

All 58 claim texts were matched against `paper.txt` by `build_claims.py` (58 exact, none missing). In addition every quoted string of 20 characters or more in files 00 to 06 was matched mechanically against the paper text (264 strings; the 60 unmatched strings were checked by hand: most were fragments cut by the pairing of quotation marks, or quotations from outside sources, which were compared with the sources in step 1). Six real mismatches were found and corrected: the quotation in 00_extraction (H8) read "indicate" where the abstract has "indicates"; B-07 quoted "photons per pulse" where the paper has "photon delivered per pulse"; E-10 quoted a paraphrase "consistency with the direction observed" in place of "the direction that we observed"; the synthesis quoted "is a direct consequence of its defect origin" (the paper has "it is rather a direct consequence of its defect origin"), "deduction independent of the defect identification" (a paraphrase of "deduced ... independently of the defect identification") and "up to 19 levels per branch" (the paper has "up to 19 distinguishable levels per branch"). Locations of quotations were spot-checked against the page numbers given and agree.

## 4. Consistency

`claims.json` was rebuilt from the registry and the scrutiny blocks with `build_claims.py --write` after the corrections. Verdict, severity and confidence of the 58 claims are the same in the blocks, in the synthesis table (Appendix A) and in `claims.json`; the one difference found, H-02, arose from the severity change in section 6 and was corrected in the block and the table together. Counts after the pass: 29 Supported, 23 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate; severities 20 Minor, 8 Major, 1 Cosmetic, 0 Critical.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 (headline, Major) | "Alone" contrasts optical control with electrical polarity (Introduction, Sec. 3.1, p. 4: "through the spectrum of only the optical stimulus"); the 455 nm sign change between batches is the batch-dependent crossover (p. 6), i.e. still photon energy against a threshold; the "together" of the Conclusions is about the mechanism | yes: the block lists the 455 nm flip, dose dependence, unstated train order and the paper's own "together", and the narrower form that stands | none | the narrower form (opposite signs at 365 and 455 nm in one device) stands, so Major under the rubric for a headline claim |
| C-04 (headline, Major) | The sentence is about light soaking, which the paper measures as dark current (Sec. 3.2, p. 5: "the change of the dark current of a batch B device"; the caption of Fig. 3), the cumulative order and the lack of independence are stated (p. 5), and that the zero-bias photocurrent was measured only at 455 nm in batch B is stated (p. 6) | yes: the block quotes all three statements and still finds that the abstract sentence reads as the basis for the sign of the weight; the narrowed form (dark current in one device, cumulative exposures) is given | none | a headline claim judged Partially Supported is Major by the rubric rule; the claim survives in the narrowed form |
| C-06 (headline, Major) | The paper itself says the defect origin is a hypothesis (p. 8) and that the crossover is not fully controlled (Sec. 4) | yes: the block cites both and notes that the abstract and the text still state the cause as a conclusion | none | the batches do differ in the 455 nm sign; the attribution is the part that falls |
| D-05 (Major) | The argument is only against the absorption-profile alternative; history is acknowledged (p. 5: "the history of the device and the wavelength are not independent") | yes: the block states what the argument excludes and what it does not | none: the stated limitation covers history, not the unstated dose per exposure, and the text goes on to say the photon energy "must decide the sign" | Sec. 3.2, p. 7; the conclusion of the paper (p. 15) says "together" |
| E-02 (Major) | The paper adds that the identification is "still just a hypothesis" (p. 8) and relies on the SCAPS simulation as a second line | yes: the block says the sign assignment is carried by SCAPS, not by a measurement | none: the "hypothesis" sentence concerns the vacancy identification, not the sign and location of the charge, which the text says can be deduced | Sec. 3.2, p. 7 and p. 8 |
| E-10 (Major) | The text hedges ("is consistent with") and the model is a check, not a proof | yes: the block records that the model reproduces the ratios and does not show that the charge is what changed | none: the sentence "The two wavelengths therefore drive the interface charge in opposite directions" is stated as a conclusion | Sec. 3.2, p. 8 |
| E-13 (headline, Major) | The text says "consistent with" and "still just a hypothesis" (pp. 7 to 8), and Sec. 4 says a quantitative test is future work | yes: the block cites these and notes that the abstract and Conclusions state the attribution | none | narrowed form stands (field- and light-erasable stored state), so Major |
| G-05 (Major) | The normalisation to each branch's own window is the NeuroSim convention (S6), the updates are open loop and the 10 ms case is declared an indication (Sec. 4, p. 14) | yes: the block cites all three; the stated caution is about the 10 ms case, and the 5 ms numbers in the abstract do not carry it | none | the simulation survives as a simulation under stated assumptions |
| H-02 (Major in the draft) | The sentence names the device type (Sec. 2, p. 2: "Two fabrication batches with the same stack"); the reset and flexible operation are marked "in addition" (Sec. 3.3, p. 14); the mechanical limit is in the text (p. 11: "its reduction cannot be distinguished from the irreversible degradation") | no: the draft treated batch and read mode as defects of the combination without answering this | severity lowered, Major to Minor | Sec. 2, p. 2; Sec. 3.3, pp. 11 and 14: the core of the quoted claim (zero-bias reading and wavelength-selective bidirectional plasticity in a solid-state junction) is shown in batch A (B-02) and is limited by B-03, which is rated Major on its own; what remains is a correction of the table cells (MM, read mode, batch), after which every conclusion stands as written. Verdict stays Partially Supported |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Six quotations not verbatim (section 3) | Replaced by the paper's words | 00_extraction.md, 03_scrutiny/group_B.md, group_E.md, 06_synthesis.md | B-07, E-10, E-13 (text), synthesis | no |
| 2 | C-03 said the 1450 nm loss rate was "several times larger"; in absolute points per minute it is about twice the preceding dark rate (the two to six times holds only for first-order rates) | The block and the synthesis now give both; the verdict (Supported, Medium) stands because the loss continues to 6 % below the initial value, which an unassisted relaxation toward the initial level would not be expected to pass (the drift of the series is about 20 %) | 03_scrutiny/group_C.md, 06_synthesis.md | C-03 | no |
| 3 | F-01 rough check used a deficit of 0.4 to 0.7 uS | Corrected to 0.2 to 0.7 uS and 0.9 to 1.3 s; still consistent | 03_scrutiny/group_F.md | F-01 | no |
| 4 | The Fig. S2 start levels of 1650 to 1750 nA are the excluded pulses 1 and 2; pulse 3 is at about 1520 nA; the S2 trains use 10 ms pulses, Fig. 2b,d use 25 to 45 ms, so the comparison of start levels is partly confounded by pulse length | Precision and the confound added; the convergence of both S2 trains to 1150 to 1190 nA, which the argument mainly rests on, is unaffected; "2.6 times" became "2.4 to 2.8 times" | 03_scrutiny/group_B.md (B-03, B-08), 06_synthesis.md (I-1, I-4) | B-03, B-08, G-05 | no |
| 5 | H-02 rated Major without answering the authors' reply (section 5) | Severity lowered to Minor; I-5 moved from section 3.2 to the minor points; Appendix A, section 8 and the summary sentence changed | 03_scrutiny/group_H.md, 06_synthesis.md | H-02 | no (severity Major to Minor) |
| 6 | Synthesis said Phase 7 was pending and C-002 and C-009 were listed without year or title | Status, Appendix B and Appendix C updated; `citations.json` written | 06_synthesis.md, citations.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (there were none), and no statement presents C-007 to C-011 as checked.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (ref. [10]) for H-03's "common to many thin film heterojunctions" and the interface-and-bulk attribution of light soaking; C-008 (ref. [22]) for the fabrication details, the piezopotential and the ITO cracking (A-01, F-03, F-05); C-009 (ref. [31]) for the (2+/0) level and "previously observed" (E-01); C-010 (ref. [24]) for the optical constants behind D-01 to D-05; C-011 (ref. [4]) for the ionic-migration alternative named in E-02. No Contradicted verdict and no Critical severity rests on an unverified source.
