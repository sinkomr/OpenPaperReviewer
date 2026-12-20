# Verification log

Done in a fresh context: yes
Web access: yes

Scope of this pass. Read in full: `06_synthesis.md`, `citations.json`, `02_claims_registry.md`, and the scrutiny blocks of the twelve Critical or Major claims (C-02, C-03, C-05, C-06, C-08, C-09, D-05, E-01, E-02, E-03, E-05, F-01) with D-04, which D-05 is blocked by. Everything else was searched. Figures looked at again, as the image files of the arXiv source bundle: Fig. 4, Fig. 5, Fig. 2, Fig. 3, SM Figs. S5, S6, S8 and S9 (lower row enlarged to `verify/SI9_e.png` and `verify/SI9_f.png` in the work folder).

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | — | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources).

How each was checked in this phase:

- Records: `verify_citations.py citations.json` returned "8 matches" (first author and year agree for all eight; the three "title not found" notes are titles that Crossref stores with markup, compared by hand and found to agree).
- C-001 (full text, arXiv:1408.0379): the table's quotation is in the abstract; also found there are "Ms ≃ 820 emu.cm−3", "E = 243 × 10^10 dyn.cm−2 (≡ 243 GPa)", the film "mounted on curved Aluminum blocks of different radii", stresses up to 1.15 GPa, and "This positive value means that a uniaxial tensile stress along the x axis will make easier this axis". Each supports the statement attached to it in C-01, C-02, C-03, C-05, C-06 and C-07.
- C-003 (full text, arXiv:2005.04634): the quotation is in the text ("µCo and µFe were decreased for negative strains (see figure 6), so the total magnetic moment of the cell is reduced. On the contrary, the total magnetic moment slightly increases for the positive strains (see table 3)"), as is "The resulting smaller volume of the unit cell results in broader bands". The strains are uniform, −6 % to +6 %. Supports C-03 and C-04 as used.
- C-004 (abstract, OpenAlex record fetched again in this phase): the two quoted sentences are verbatim. The abstract concerns the anomalous Nernst effect and resistivity of Co/Pt multilayers; it does not mention Heusler alloys or a saturation magnetization. The publisher's page (onlinelibrary.wiley.com) is blocked by this run's network policy, so the access level stays `abstract`.
- C-005 (full text, npj Spintronics): the quotation is in the text; a search of the full text finds no occurrence of "Heusler", and "saturation magnetization" occurs once, in the definition of a symbol.
- C-006 (full text, arXiv:1101.4764): the quotation is in the text, for a 5 × 5 × 0.5 mm³ specimen on a diamagnetic substrate; it supports "several per cent" as used in C-02.
- C-007 (abstract, OpenAlex record fetched again): the quotation is verbatim; the abstract lists the magnitude of U, the initial occupations and the lattice geometry among the factors, for UO2, CoO, NiO and a CeO2 surface. The review says each time that this was established for oxides. No Critical or Contradicted finding rests on it.
- C-002 and C-008: not behind a Critical, Major or Contradicted finding. The recorded quotations were found in the local full text (C-002, which also takes its experimental Co2FeAl value from Gueye et al., its reference [67]) and in the abstract fetched again (C-008), and support the statements attached.

## 2. Numbers

Figure values were re-read from the image files before recomputing: Fig. 4(a) Ms = 10.2 (0 %), 10.2, 9.45, 8.0 (tension) and 10.05, 10.4, 11.65 (compression) × 10^5 A/m; Fig. 4(b) Ku = 0.88, 0.505, 0.96 × 10^6 J/m³ at 0, +0.25, −0.25 %; Fig. 4(c) points (6.5, 0.71), (26, 0.65), (54, 0.50); Fig. 5(b) 1.98 µB at 0 %, 3.14 to 3.15 µB under compression, 1.48 and 1.40 µB under tension; SM Fig. S5 Al 52.9, Fe 18.3, Co 28.8 at.%. All agree with the values the review used. Constants: µ0 = 4π × 10^-7 T m/A; µB = 9.274 × 10^-24 A m².

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-2: Ms changes | −21.6 %, +14.2 %, −7.4 %, +2.0 %, 0 %, −1.5 % | −21.57, +14.22, −7.35, +1.96, 0, −1.47 % | (8.0 − 10.2)/10.2; (11.65 − 10.2)/10.2; (9.45 − 10.2)/10.2; (10.4 − 10.2)/10.2; (10.2 − 10.2)/10.2; (10.05 − 10.2)/10.2 | yes |
| C-02: logarithmic slopes | −86, −57; calculation about 1.4 | −86.4, −56.8; 1.35 | −0.216/0.0025; 0.142/(−0.0025); ((1.48 − 1.40)/1.48)/0.04 | yes |
| C-02, E-01: moment per atom | 1.27 µB per atom; 2.69 µB per Co or Fe atom; 3.07 for the −0.25 % film | 1.266; 2.69; 3.07 | 5.69³/16 = 11.51 Å³; 10.2 × 10^5 × 11.51 × 10^-30/9.274 × 10^-24 = 1.266; 1.266/0.471 = 2.69; 11.65 × 10^5 gives 1.446/0.471 = 3.07 | yes |
| C-02, E-01: model moments per Co or Fe atom | 1.67 (Co2FeAl); at most 1.57 (Al2CoFe) | 1.67; 1.575 | 5/3; 3.15/2 | yes |
| C-02: mold radii | 5 to 42 mm | 5.0 to 41.7 mm | R = (t/ε − t)/2 with t = 25 µm: ε = 0.0025 gives 5.0 mm, ε = 0.0003 gives 41.7 mm | yes |
| C-03: Co2FeAl calculation | +0.4 % "under ten to twenty times the experimental strain" | +0.43 % at 20 times the largest experimental strain | (5.0215 − 5.000)/5.000; 5 %/0.25 % = 20 | no for the multiple; corrected (correction 2) |
| C-05, I-5: field implied by Ku | 1.73, 1.26, 1.65 T | 1.725, 1.262, 1.648 T | 2Ku/Ms: 2 × 0.88 × 10^6/10.2 × 10^5; 2 × 0.505 × 10^6/8.0 × 10^5; 2 × 0.96 × 10^6/11.65 × 10^5 | yes |
| C-05, I-5: demagnetising field and shape anisotropy | 1.28, 1.01, 1.46 T; 0.65, 0.40, 0.85 × 10^6 J/m³ | 1.282, 1.005, 1.464 T; 0.654, 0.402, 0.853 × 10^6 J/m³ | µ0Ms; µ0Ms²/2 | yes |
| C-05, I-5: in-plane anisotropy from MOKE | 4 × 10^3, 1.4 × 10^4, 2.3 × 10^4 J/m³; 20 to 200 times smaller | 4.1 × 10^3, 1.42 × 10^4, 2.32 × 10^4 J/m³; 216, 46 and 22 times | 0.5 × 0.008 T × 10.2 × 10^5; 0.5 × 0.030 × 9.45 × 10^5; 0.5 × 0.058 × 8.0 × 10^5; 0.88 × 10^6/4.1 × 10^3, 0.655 × 10^6/1.42 × 10^4, 0.505 × 10^6/2.32 × 10^4. Saturation fields re-read from Fig. 2(c) and SM Fig. S6(c, d): about 8 to 10, 30 and 50 to 58 mT | yes |
| C-06, I-5: stresses from the SM formula | 77, 309, 643 MPa; Δσ = 566 MPa | 77.1, 308.6, 642.9 MPa; 565.7 MPa | 234 GPa × ε/(1 − 0.3²) for ε = 0.0003, 0.0012, 0.0025 and 0.0022 | yes |
| C-06, I-5: λ from the plotted slope | −2.5 × 10^-4; 52 times the stated magnitude; stated value needs Δσ = 29 GPa | −2.47 × 10^-4; 51.6; 29.2 GPa | (2/3) × (−0.21 × 10^6)/(565.7 × 10^6); 2.47 × 10^-4/4.8 × 10^-6; 0.21 × 10^6/(1.5 × 4.8 × 10^-6) | yes |
| C-06: plotted stress axis | "not the SM-formula stresses in any decimal unit" | read in units of 10 MPa the points are 65, 260, 540 MPa, 16 % below 77, 309, 643 MPa; λ = −2.9 × 10^-4 on that reading | 54/64.3 = 0.84; (2/3) × (−0.21 × 10^6)/(475 × 10^6) | the statement was true but left the nearest reading unsaid; reworded (correction 3) |
| C-06, I-5: λ from the in-plane loops | +2 to +2.6 × 10^-5 | +2.0 to +2.7 × 10^-5 | 2ΔK/(3σ): 2 × 1.0 × 10^4/(3 × 309 × 10^6) = 2.2 × 10^-5; 2 × 1.9 × 10^4/(3 × 643 × 10^6) = 2.0 × 10^-5; 2 × 2.6 × 10^4/(3 × 643 × 10^6) = 2.7 × 10^-5 | yes |
| C-07: ratio to the cited value | 2.9 times | 2.92 | 14/4.8 | yes |
| D-04, D-05, I-4: Co + Fe sums of Table I | 3.53 to 3.64 (compression); 1.179 (0 %); 1.592, 1.885, 1.746, 1.654, 1.408 (tension) | 3.526 to 3.637; 1.179; 1.592, 1.885, 1.746, 1.654, 1.408 | 0.861 + 2.665 … 0.908 + 2.729; −0.708 + 1.887; −0.900 + 2.492; −0.601 + 2.486; −0.785 + 2.531; −0.911 + 2.565; −1.157 + 2.565 | yes |
| D-04, D-05: figure total minus Co + Fe | +0.80 at 0 %; −0.49 to −0.01 elsewhere; 0.4 to 0.5 under compression | +0.80; −0.50 to −0.01; 0.38 to 0.50 | 1.98 − 1.179; 3.14 − 3.637 = −0.50 … 1.40 − 1.408 = −0.01 | yes (rounding) |
| E-02, E-03, summary: model magnetization | 4.0 × 10^5 A/m; 6.3 × 10^5 A/m; film 2.6 times larger | 3.99 × 10^5; 6.34 × 10^5; 2.56 | 4 × 1.98 × 9.274 × 10^-24/(5.69 × 10^-10)³; same with 3.15; 10.2/3.99 | yes |
| E-02, E-03, summary: strain ratios | 4 to 170 times; 33 times | 4.0 to 167; 33.3 | 1/0.25; 5/0.03; 1/0.03 | yes |
| E-03: relative changes in Fig. 5(b) | +59 %, −25 % | +58.6 %, −25.3 % | 3.14/1.98 − 1; 1.48/1.98 − 1 | yes |
| A-02, E-01 (other): Co:Fe ratio and Co + Fe content | about 1.6:1; 47.1 at.% | 1.57; 47.1 | 28.8/18.3; 28.8 + 18.3 | yes |
| B-03 (other): remanence ratios | parallel 1.00 at 0 %, 0.86 at +0.12 %, 0.89 at +0.25 %; 0.22 at −0.03 % | 1.00, 0.86, 0.90; 0.22 | re-read from Fig. 3(a) | yes, within the reading error |

One observation that is not in the review and is not needed by it: a least-squares line through the three plotted points of Fig. 4(c) has slope −4.5 × 10^-3 in the plotted units; its magnitude, read as 10^6 J/m³ per GPa, is 4.5 × 10^-6. This is recorded as arithmetic only.

## 3. Quotations

All 37 claim texts were matched against `paper_flow.txt` by `build_claims.py`: 34 exact, 2 as words only, 1 not found.

- E-03 (Major; not found by the match): checked by hand. The paper prints "This be-" before Table I and "havior is consistent with the experiment [Fig. 4 (a)]" after it; the claim text is verbatim once the line break and the table are removed. Location p. 4 is correct.
- D-08 and E-08 (neither Critical nor Major; matched as words only): the differences are the spacing of subscripts ("Co2 FeAl", "L21"). Checked by hand all the same; both are verbatim.

Every other quotation of twelve characters or more in the synthesis, the six scrutiny files, `04_references/`, `05_methods.md`, `00_extraction.md` and `01_checklist_and_references.md` was matched mechanically against the paper text, the supplement source and the texts of the outside sources, ignoring spacing, line breaks and typography. All quotations were found. The strings not found were spans between two quotations, one formula written in plain notation, and two paraphrases that are not presented as quotations of the paper.

Locations of the claims behind Critical and Major findings were checked against the text: all correct.

## 4. Consistency

`claims.json` was rebuilt with `build_claims.py --write` after the corrections below. The 37 rows of Appendix A were compared by program with `claims.json`: no difference in tier, verdict, severity or confidence. The issue headings of section 3 name the twelve Critical or Major claims exactly once each. Counts in the synthesis (13 Supported, 13 Partially Supported, 8 Unsupported, 3 Contradicted, 0 Cannot Evaluate) agree with `claims.json`.

Two bookkeeping differences were found and fixed: `run.json` had `citation_verification` "partial" while the citations table makes it `all`; and C-007 and C-008 are named in the synthesis (Appendices B and C) but did not list `synthesis` under `used_for`.

## 5. Defence pass

Severities were re-rated on the rubric's tests. For the headline claims the rubric's rule fixes the severity once the verdict is fixed, so the question settled for each was whether the claim is headline and whether the verdict holds.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | The paper says on p. 4 that the models "do not represent the exact amorphous structure of the experimental films"; the claim is only that ordered cells capture the dominant local rearrangement, and in any alloy with 53 at.% Al, Al is the commonest neighbour. A stated limitation is at most Minor. | yes, in the E-01 block and I-1: the title, abstract and summary present the inverse-Heusler-like environment as a property of the films, so the caveat is not carried into the conclusions; without chemical order about half the neighbours of a Co or Fe atom are Co or Fe, against none in the cell; no local-structure measurement exists. | none. Headline: the phrase is in the title. Unsupported and headline gives Critical. | — |
| E-02 (Critical) | Calculations at 1 to 5 % strain are the usual way to obtain a signal above numerical noise; the sign of the calculated response matches the experiment, and the Co moment reversal is a concrete mechanism. | yes, in the E-02 and E-03 blocks: the calculated response is one step between two flat branches, so it cannot be scaled down to 0.25 %; the exchange and crystal-field splittings are given nowhere; the model's magnetization is 2.6 times below the film's; the link to the films is E-01. | none. Headline (abstract). The narrower statement the evidence gives, a candidate explanation in a model cell, is not a form of "originates from". | — |
| F-01 (Critical) | "Can alter" is a statement of possibility, and the calculation compares two compositions, Co2FeAl and Al2CoFe, which respond differently; that is compositional tuning shown at the level of the model. | no: the block addressed only the absence of a second film. | answered with evidence (correction 5): the two cells differ in chemical order as well as in composition, the result reaches the films only through E-01, the measured magnetoelastic coefficient is by the abstract's own word "conventional", and sublattice compensation in the films was never measured. Verdict and severity unchanged; headline (the abstract's closing sentence). | — |
| C-02 (Major) | The films were made under the same conditions; the change is systematic, growing with strain and opposite in sign for the two curvatures, which random film-to-film scatter would not give; the SM states that morphology is unaffected, "ensuring that the observed changes in magnetic properties originate from intrinsic strain effects". | yes, in the C-02 block (alternative 1) and A-03: the mold curvature is the same variable as the nominal strain, so a deposition-geometry effect would be equally systematic and equally signed; SM Table S1 assigns SEM and AFM to the bent films of Method 1, so no image, thickness or composition of the flattened SQUID films exists. | none. Headline; Partially Supported gives Major. | — |
| C-03 (Major) | Reference [24] and the paper's own Co2FeAl calculation both give the conventional sign, and the band picture is textbook. | yes, in the C-03 block: one calculation under uniform strain of 1 to 6 %; the other two references do not concern Heusler magnetization (checked again in step 2); no measurement is cited; the paper's own calculation gives +0.4 % at 5 %. | none, apart from the corrected multiple (correction 2). Headline: the title's "Unconventional" rests on it. | — |
| C-05 (Major) | Ku was extracted from the hard-axis saturation field with a standard formula, as stated; it is an effective anisotropy, and its change with strain still reflects the magnetoelastic contribution. | yes, in the C-05 block: the in-plane SQUID loops are square, so the hard axis is the film normal; Ku is 1.1 to 1.35 times µ0Ms²/2 and follows Ms; the in-plane loops give 4 × 10^3 to 2.3 × 10^4 J/m³, rising with strain, where Fig. 4(b) falls. Checked again on SM Fig. S8: the out-of-plane loops saturate at 8 to 17 on an axis labelled mT, which reproduces the plotted Ku only if the unit is 100 times larger. | none. Re-rated: Fig. 4(b) and the sentence on the strain dependence of Ku are a stated result that must be replaced, and C-06 falls with it; the headline claim C-01 is untouched. Major. | — |
| C-06 (Major) | The line falls because the film has an anisotropy at zero stress whose easy axis lies across the stress axis, so Ku = K0 − (3/2)λσ and a negative slope means a positive λ. | no: the block called the result negative without considering an offset. | answered with evidence (correction 3): on that reading λ = +2.5 to +2.9 × 10^-4, still 50 to 60 times the stated value, and the quantity fitted is the out-of-plane one (C-05). Verdict and severity unchanged. Re-rated: the paper's one quantitative magnetoelastic value must be re-derived and survives as "positive, of order 10^-5". Major. | — |
| C-08 (Major) | The MOKE sample was deposited flat and then fixed on molds of both curvatures, and measured "at both the flat as well as bend states" at one sample location; an easy axis that follows the sign of the strain on one film shows the change is not permanent, and the SM says the deformations are within the elastic limit. | in part: the synthesis (section 2) and `05_methods.md` accept that one film was taken through both signs, but the C-08 block did not say what that shows. | answered with evidence (correction 4): this is indirect evidence that the induced anisotropy is not permanent; the order of the states is not given, no loop after release is shown, and Ms was never measured on a bent film. Verdict (Partially Supported) and severity unchanged. Re-rated: the sentence is a conclusion in the paper's summary and must be narrowed to anisotropy and coercivity, without Ms and without a demonstrated return to the flat state. Major. | — |
| C-09 (Major) | The sentence only names what Fig. 4(a) shows, set against the conventional expectation; the calculation supports the role of Al. | yes, in the C-09 block: it needs C-02 and C-03 and a film of another composition, and the directly measured magnetoelastic quantity is conventional. | none. Re-rated: not registered as headline, but it is the "unconventional response in the Al-rich regime" of the abstract, which must be weakened; it survives as a difference between films. Major. | — |
| D-05 (Major) | Fig. 5(b) plots the total moment per formula unit, which includes Al and interstitial parts; Table I lists site-projected Co and Fe moments only, so the two need not sum alike, and the figure shows the inversion plainly. | yes, in the D-04 and D-05 blocks and I-4: the difference would have to be +0.80 µB at zero strain and −0.50 to −0.01 µB at every other strain (recomputed above); the zero-strain row lies off both branches; no energies are given. | none. Headline (abstract sentence 5; Fig. 5 caption). Partially Supported gives Major. | — |
| E-03 (Major) | "Consistent" claims qualitative agreement only, and that is what is shown. | yes, in the E-03 block: the agreement is in sign; a step with flat branches against a change that grows with strain; +59 % and −25 % at 1 % against +14 % and −22 % at 0.25 %; 4.0 against 10.2 × 10^5 A/m. The claim is blocked by C-02 and D-05, so it cannot be Supported. | none. Re-rated: the conclusion that the calculation accounts for the measurement must be weakened to agreement in sign. Major. | — |
| E-05 (Major) | "Sharpens" is meant relative to the compressive state, where the features are spread out; one figure at ±3 % can only illustrate. | yes for the comparison with zero strain, which is the reference the paper's text uses ("sharp d-derived features near the Fermi level … Compressive strain broadens these features … However, tensile strain sharpens"). Checked again on the enlarged panels: at 0 % a minority peak of about 9.5 states/eV sits at −0.1 eV; at +3 % the nearest peak is about 5.3 states/eV at −0.5 eV; at −3 % it is about 4.5 states/eV at +0.35 eV. The +3 % panel is not sharper near E_F than either. | none. Contradicted rests on SM Fig. S9(d–f), a location anyone can check. Re-rated: the electronic mechanism named in the abstract loses its evidence on the tensile side. Major. Confidence stays Medium: one tensile panel, smearing not stated. | — |

No verdict or severity was lowered, so no passage is logged for a lowering.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | `run.json` gave `citation_verification` as "partial"; all eight sources are confirmed at full-text or abstract level. | Set to `all`; `finished` set from `date -u +%F` (2026-12-20); `verification_context` confirmed as `separate`. | `run.json` | none | no |
| 2 | C-03 block: "+0.4 % under ten to twenty times the experimental strain". The +0.4 % is at 5 % strain, which is 20 times the largest experimental strain. | Reworded to "+0.4 % at twenty times the largest experimental strain". | `03_scrutiny/group_C.md` | C-03 | no |
| 3 | C-06 block: said the plotted points "are not the SM-formula stresses (77, 309, 643 MPa) in any decimal unit" without giving the nearest reading, and called λ negative without considering a zero-stress anisotropy. | Block now says that in units of 10 MPa the points lie 16 % below the SM-formula stresses and give λ ≈ −2.9 × 10^-4, and that an offset could account for the sign of the slope but not for its size. One clause added to I-5. | `03_scrutiny/group_C.md`, `06_synthesis.md` | C-06 | no |
| 4 | C-08 block did not address the evidence that the MOKE sample was taken through both signs of strain. | Added the SM passage and what it shows (indirect evidence that the anisotropy is not permanent; no order of states, no loop after release); "Strongest reading" and I-6 reworded to match. | `03_scrutiny/group_C.md`, `06_synthesis.md` | C-08 | no |
| 5 | F-01 block did not address the comparison of two compositions in the calculation. | Added one sentence to the block and one clause to I-1: the two cells differ in order as well as composition and reach the films only through E-01. | `03_scrutiny/group_F.md`, `06_synthesis.md` | F-01 | no |
| 6 | C-007 and C-008 are named in the synthesis but `used_for` lacked `synthesis`. | Added. | `citations.json` | none | no |

`claims.json` was rebuilt after corrections 2 to 5; no Summary line changed. The registry, `04_references/`, `05_methods.md` and `00_extraction.md` needed no change: the values checked there agree with the paper, the supplement and the sources.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Three sources are confirmed at abstract level only (C-004, C-007, C-008); the synthesis marks C-004 as "abstract only" where it is used and lists all three in Appendix C. No Contradicted verdict and no Critical severity rests on any of them: the three Contradicted verdicts (C-05, C-06, E-05) and the three Critical findings (E-01, E-02, F-01) have locations in the paper and its supplement as their basis.

Limits of this check. The outside sources read in full were read as the copies downloaded earlier in this run (arXiv versions of C-001, C-002, C-003 and C-006, and the publisher's PDF of C-005); the three abstracts were fetched again. Values read from figures carry the reading errors stated in the blocks. Three scrutiny blocks (C-05, C-06, D-04) are a few words over the rubric's 350-word guide for a block; they were left as they are.
