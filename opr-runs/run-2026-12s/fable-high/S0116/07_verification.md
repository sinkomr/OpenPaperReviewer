# Verification log

Done in a fresh context: yes (a separate agent that had the phase files but not the reasoning that produced them)
Web access: yes (api.crossref.org, arxiv.org, export.arxiv.org and www.nature.com were reachable; the ACS, AIP and MDPI publisher sites were not)

Mechanical checks, run first: `verify_citations.py` on `citations.json` gave 10 matches of 10 (first author, year and title agree; for C-009 and C-010 the title match failed only on the subscripts of MnSb2Te4 and was compared by hand; C-008 carries a correction notice, doi:10.1116/6.0000822, already recorded in its note). `build_claims.py --paper … --write` gave 0 problems and 10 warnings: 36 claim texts exact, 8 matched as words only, 2 not found (section 3).

## 1. Sources

All ten citation ids used in phases 1 to 6 (C-001 to C-010) have an entry in `citations.json`; a search of the phase files for DOIs and arXiv identifiers found no outside source without one.

How each was checked in this phase. C-001 and C-002 were re-opened at www.nature.com (main article text). C-003, C-005 and C-006 were downloaded again from arxiv.org (v2, v1, v1) and converted to text. C-004, C-007 and C-008 were re-opened as Crossref records with their abstracts. For C-009 and C-010 the Crossref records were re-opened; neither carries an abstract and the publisher's site was not reachable. The local raw copies were used once only, to confirm that one C-006 quotation missed by the text match differed only in line-break hyphens ("momentumand", "outof-equilibrium"); the fresh download shows the same passage.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Deng et al., Nat. Commun. 13 (2022) | full_text | error | other | Patched in place. The review described the Te–H signature as "an added Te 3d component 1 eV above the main line". The main text says "the spectral shapes of Te 3d peaks are quantifiably modified" and "The upshift Δ = 1 eV in binding energy due to [Te–H]− moiety"; it does not say that a separate component appears, and its figure was not viewed. The review now uses the source's words. The argument survives: Fig. 5b shows less weight on the high-binding-energy side after hydrogenation, the opposite sense to an upshift. E-05 and E-06 keep their verdicts. |
| C-006 | Boschini, Zonno, Damascelli, arXiv:2309.03935 | full_text | error | unsupported | Patched in place. Under D-01 the sentence "Transient amplitudes depend on the excitation density" was attributed to this source; it shows fluence dependences in several examples, but no passage stating this in general was located. The sentence is now given as the review's own reasoning, and checklist item P-24 was reworded the same way. D-01 does not lean on it: its basis is Fig. 3c, d of the paper. Under D-03 the step from "maps the population dynamics" to "not a measure of the density of states" is now marked as the review's inference. |
| C-009 | Xi et al., J. Phys. Chem. Lett. 13, 10897 (2022) | metadata | could not open | none | Stays unverified. C-02 stays Cannot Evaluate. |
| C-010 | Hu et al., ACS Nano 18, 738 (2024) | metadata | could not open | none | Stays unverified. No verdict rests on it. |

Valid: C-001, C-003, C-004, C-005, C-007, C-008 (6 sources). For C-001, C-003 and C-005 every quotation the review takes from them was found in the freshly opened text (7, 7 and 2 quotations; also the values 0.5 M, 120 nm and 40.898 Å of C-001 and the universal-curve coefficients 143 and 0.054 of C-005). For C-004, C-007 and C-008 the recorded quotation is in the Crossref abstract. One attribution was made more exact without any error in a source: "for a period of minutes to hours" is the wording of C-001 alone; C-002 describes its exposures differently and calls "(≥24 h) exposure times" long. The A-05 block, Topic 1 of the methods file and issue I-1 now say so.

## 2. Numbers

Every derived number behind a Critical or Major finding, and five others (B-06, C-03, C-05, E-04, E-10).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-08, I-4: share of the Sb signal in the second component | 38 % | 37.9 % | 0.61 / (1 + 0.61) | yes |
| E-08, I-4: largest share of Sb atoms on Mn sites | 19 %, ratio 0.24 | 19.3 %, 0.240 | 0.40 / 2.07; 0.193 / (1 − 0.193) | yes |
| E-08: excess of the component over that limit | 2.5 times | 2.55 | 0.61 / 0.240 | yes |
| E-08: Sb per Mn site the component would need | 0.78 | 0.784 | 0.379 × 2.07 | yes |
| E-08: consistency of the 40 % limit with the stated composition (added in this phase) | not stated | Mn 0.93, Sb 2.07 | with x = 0.40 of Mn sites holding Sb and y of Sb sites holding Mn: (1 − x) + 2y = 0.93 gives y = 0.165; then x + 2(1 − y) = 2.07 | supports the review's use of 0.40 for this crystal |
| E-08: depth weight of the Mn plane at 850 eV and at 95 eV | 0.94; 0.76 | 0.935; 0.756 | 1 / cosh(3.6 / 9.7); 1 / cosh(3.6 / 4.6) | yes |
| E-08, I-4: expected second component in Sb 4d | 0.49 | 0.493 | 0.61 / 0.935 × 0.756 | yes |
| E-07, I-4: main-line doublet ratio; extra intensity in the 3d5/2 window | 1.54; about a quarter | 1.540; 0.23 | 479 / 311; (0.79 − 0.61) / 0.79 | yes |
| E-05: mean free path for Te 4d at 95 eV | about 0.45 nm | 0.448 nm | 143 / 55² + 0.054 √55 | yes |
| D-01, I-3: E2 ratio in Fig. 4c | 0.6 | 0.62 | 28 / 45 | yes |
| D-01, D-04, I-3: E2 window against EF window in Fig. 3c, d | 0.62 before, 0.64 after | 0.615; 0.636 | 40 / 65; 21 / 33 | yes |
| D-01, I-3: both windows halve | 65 to 33 %, 40 to 21 % | 0.51; 0.53 | 33 / 65; 21 / 40 | yes |
| D-02, I-3: AFM gain at E2 | 2.5 (Fig. 4d); 3.0 (Fig. 3g, h) | 2.50; 3.05 | 150 / 60; 128 / 42 | yes |
| D-02, D-04: AFM E2 signal relative to the EF signal | about 2.5 | 2.55 | (128 / 68) / (42 / 57) | yes |
| B-03, I-2: enlargement of the difference trace in Fig. 1g | about three times | 3.0 | −0.6 / (1.1 − 1.3) | yes |
| B-11: V2 to V1 ratio, FM | 0.49 against 0.43 | 0.488; 0.432 | 1.0 / 2.05; 0.8 / 1.85 | yes |
| A-05, Topic 1 (new wording of this phase) | two to four times 24 hours | 1.9; 3.9 | 46 / 24; 93 / 24 | yes |
| B-06 (other) | 14, 28, 42 meV | 13.6, 27.6, 42.3 meV | 200 meV × [1 − (1 − δ)^(2/3)], δ = 0.1, 0.2, 0.3 | yes |
| C-03 (other) | 0.067 eV | 0.067 eV | 0.554 − 0.487 | yes |
| C-05 (other) | +0.25 ± 0.12 ps; +0.70 ± 0.21 ps | 0.25 ± 0.117; 0.70 ± 0.206 | 2.6 − 2.35, √(0.06² + 0.1²); 3.10 − 2.4, √(0.2² + 0.05²) | yes |
| E-04 (other) | 0.40 to 0.65 | 0.397; 0.655 | 225 / 567; 228 / 348 | yes |
| E-10 (other) | 0.46 nm, 0.97 nm; 1.36 nm; about 16 Å | 0.462, 0.969; 1.363; 15.7 Å | 143 / E² + 0.054 √E at 62 and 321 eV; 40.898 / 3 Å; ln 6 / (1/4.6 − 1/9.7) | yes |

Values read off figures that Critical or Major findings rest on were read again on fresh crops (page 6 at 600 and 400 dpi, page 5 at 400 dpi, page 3 at 500 dpi).

| Figure | Review's reading | Reading in this phase | Agrees? |
|---|---|---|---|
| Fig. 5c, Sb 3d (E-07, E-08, E-09) | 2′/1′ = 0.61; 2/1 = 0.79; 1/1′ = 1.54; hydrogenated 2′ about 0.08 | 0.61 (208/340 px); 0.78 (403/516); 1.52; about 0.085 | yes |
| Fig. 5b, Te 3d5/2 width (E-05) | 1.30 and 0.84 eV | about 1.3 and 0.9 eV | yes |
| Fig. 5a, Mn 2p3/2 (E-03) | maxima 641.0 and 640.2 eV; height ratio about 0.6 | about 641 and 640 eV; about 0.66 | yes, within the stated ± 0.3 eV and ± 10 px |
| Fig. 4c (D-01) | E2: 45 ± 5 and 28 ± 6 %; equal E1 peaks | about 47 and 30 %; E1 about 45 % in both | yes |
| Fig. 4d (D-02) | E2: 60 ± 8 and 150 ± 10 % | about 55 to 70 and 150 to 160 % | yes |
| Fig. 3c, d (D-01) | EF window 65 and 33 %; E2 window 40 and 21 % | 65 and 33 to 34 %; 39 to 40 and 20 % | yes |
| Fig. 3g, h (D-02) | E2 window 42 and 128 %; EF window 57 and 68 % | 40 and 128 %; 57 and about 65 % | yes |
| Fig. 3 labels (C-06, used in I-1) | E2 − E1 falls by 20 to 30 meV | 0.55 to 0.53 eV (FM); 0.49 to 0.46 eV (AFM) | yes |
| Fig. 1g (B-03) | 1.1 against 1.3 at −8.5 eV; trace about −0.6 | 1.13 against 1.32; trace about −0.6 | yes |
| Fig. 4a, b (B-11) | FM 2.05/1.85 at V1, 1.0/0.8 at V2; AFM 0.75/1.05 at −2.5 eV, 1.2/1.0 at V1 | FM 2.05/1.85, 1.0/0.83; AFM 0.78/1.1, 1.2/1.02 | yes |

No number was changed.

## 3. Quotations

Claim texts. All 46 were matched mechanically against `paper_plain.txt`. The ten that did not match exactly were all compared by hand with the paper's text and are verbatim; the differences are superscripts, subscripts and hyphens at line breaks in the extraction.

- Critical or Major: B-03 ("H+ ," and "EB =8.5 eV"), B-11 ("EF ,"), D-04 ("stoichiometrydependent" at a line break; abstract).
- Others: A-02 ("ptype" at a line break), B-01, B-06, B-08, C-01, E-04 ("2/2′ "), F-04 ("VMn and VSb ").

Other quotations. All 238 quoted strings of twelve characters or more in the phase files were matched against the paper's text and the opened sources after removing spaces and hyphens. Fifteen did not match: twelve were text lying between two quotations or titles carrying subscripts, one was a proposed rewording ("first ARPES study", A-06, not a quotation), one a symbol ("0.1°" for the paper's "0.1o"), and one was not verbatim:

- E-04 block: "without any shift" for the paper's "without undergoing any shift" (Sec. III, p. 5). Corrected.

The quotations from the paper in the blocks and issues of every Critical and Major finding were also read against the paper by hand and are verbatim and correctly located.

One statement about the paper was more definite than the paper: section 1 of the synthesis said the pump fluence was one "that the Methods say differed between as-grown and hydrogenated runs". The Methods say that two fluences were used and that "For the case of hydrogenated samples, the lowest fluence was used"; they do not say which fluence the as-grown data shown had. Corrected to "may have differed". The scrutiny blocks and issue I-3 already had the careful wording.

## 4. Consistency

After the rebuild, `build_claims.py` reports no difference between the blocks and `claims.json`. A comparison by program of the 46 rows of Appendix A with `claims.json` found no difference in tier, verdict, severity or confidence, once A-05 was changed in both (section 6). Counts agree: 10 Supported, 19 Partially Supported, 16 Unsupported, 0 Contradicted, 1 Cannot Evaluate; 2 Critical, 17 Major, 17 Minor. The 19 Critical or Major claims each appear in exactly one issue heading of section 3 (I-1: 4, I-2: 5, I-3: 4, I-4: 6). The five headline claims follow the headline rule: F-01 and F-02 Unsupported and Critical; B-03, D-04 and E-01 Partially Supported and Major.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 (Critical) | The same protocol on crystals of the same composition is shown to load hydrogen in ref. [18], whose XPS and DFT place it at Mn and Te; here the Mn 2p line moves by 0.8 eV while Te and Sb lines do not, and the valence band changes are not a rigid shift. Three techniques agree. | yes, in the F-01 block and I-1: uptake is not measured in these crystals, each line is one as-grown against one immersed measurement with no control, and the plausibility from ref. [18] is recorded without changing the verdict | none. Re-rated: no statement about a binding site survives in narrower form, since neither hydrogen nor a site is measured; the narrower statements that do stand are those of B-03, D-04 and E-01 | — |
| F-02 (Critical) | Ref. [18] reports the reduced hole density, which is compensation of acceptors; the Sb 3d antisite component weakens on hydrogenation; no band shift need be visible at this resolution. | yes in part: the block answers with the unestablished assignment and the conflict with the pinning argument | answered with evidence: the component is assigned to SbMn, and the paper's own list of acceptor-like defects (VMn, VSb, MnSb; Sec. III, p. 4) does not contain SbMn, so the one spectral feature offered does not concern the defects named in the claim. Added to the F-02 block and to I-1. Verdict and severity unchanged | — |
| A-05 (Major) | The step did follow the protocol: ref. [26] itself reports exposures of 24 hours or more and bulk diffusion, and in MST the process is self-limiting [18], so a long immersion saturates the crystal. | no: the block said the immersions were "far longer" than a protocol of "minutes to hours" | answered with evidence and confidence lowered from High to Medium. C-002 does describe "long (≥24 h) exposure times"; the block now says so and compares 46 and 93 hours with those 24 hours. What stands is read from the paper: no measurement shows hydrogen in the measured crystals, at an interior cleave plane. Whether the regime differs enough to matter is a judgement experts may weigh differently, which is the rubric's test for Medium. Severity re-rated Major: the headline claims need this evidence | — |
| B-03 (Major) | The curves coincide at three separate energies, so the difference is a real change of shape, and Fig. 4a shows the same sign in a second data set. | yes: the block grants the change of shape and names it as the narrower statement; "transfer" and its cause are what is not shown | none | — |
| B-04 (Major) | The areas were integrated and sum to zero. | yes: no values or uncertainties are given, and the unstated normalization could impose the result | none. Re-rated Major: "transfer" and "redistributing" in the headline claims rest on conservation | — |
| B-05 (Major) | The sentence only says "suggests", and an energy-selective, non-rigid change points to an orbital-selective local effect. | yes: a momentum-averaged spectrum has no real-space information, and its premises B-03 and B-04 are not established | none | — |
| B-09 (Major) | The changes sit at 0.5 eV and 6 to 9 eV, where the resonant spectra show Mn 3d weight, and the atomic-like 3.2 eV band is untouched, as the text says. | yes: the changed regions cover most of the valence band, the paper itself gives Te 5p as dominant at the band maximum (p. 4), and no resonant data exist for the hydrogenated sample | none | — |
| B-11 (Major) | Fig. 4a, b plainly show more intensity at V1 and V2 in both samples. | yes: true for FM if matched at −3 eV; in the AFM panel the sign depends on the matching point; the change of shape is granted | none. Re-rated Major: "the addition of states … irrespectively of the magnetic ground state" (p. 4) has to be narrowed to a change of shape | — |
| D-01 (Major) | In Fig. 4c the E1 peaks coincide, so the halving at E2 is relative to E1 and specific to the conduction band; the as-grown data may have been taken at the same low fluence. | yes: points (2) and (4) of the block. In Fig. 3c, d the signal at EF halves with the signal at E2 (checked: 65 to 33 %, 40 to 20 %), which holds whatever the fluence was, and equal E1 peaks in Fig. 4c cannot follow from Fig. 3 without a rescaling the paper does not state | none to verdict or severity. Summary reworded from "not a conduction-band effect" to "not specific to the conduction band", which is what the evidence shows | — |
| D-02 (Major) | The threefold gain is exactly what Fig. 4d and Fig. 3g, h show, also relative to the signal at EF. | yes: the block grants it as a real feature of the two data sets; what is open is the cause (fluence, I0 above EF, one pair, different noise) | none. Re-rated Major and not Minor: the "opposing trends" of the conclusions need the missing repeat and a stated fluence before they stand | — |
| D-03 (Major) | More intensity at the conduction-band minimum means more states there, as in the valence band. | yes: the signal is a population at one delay divided by I0; in the FM pair the signal at EF changes by the same factor | none to verdict. The step from the C-006 quotation to the density of states is now marked as the review's inference | — |
| D-04 (Major) | The two compositions respond with opposite sign under the same procedure, and saturation makes the dose equal. | yes: opposite response granted; saturation is assumed by the paper (p. 4), immersion times differ, fluence is not given per panel | none | — |
| E-01 (Major) | An element-specific 0.8 eV shift of Mn 2p with unchanged Te and Sb positions is direct evidence of a changed chemical environment, and UHV cleaving excludes contamination. | yes: the differences are granted as the narrower statement; hydrogen is not detected, there is one spectrum per condition, no survey or O 1s spectrum, and the as-grown spectrum has extra high-binding-energy weight on all three lines | none | — |
| E-03 (Major) | A shift to lower binding energy is the standard sign of more electron density, and E-02 is Supported. | yes: the line loses its high-energy side instead of moving rigidly, the paper itself says it has two components, and no fit is shown | none to verdict. The block now states its own assumption that the reduced-valence component is the lower-energy one | — |
| E-05 (Major) | Two inequivalent Te sites exist, and the broad as-grown line shows them. | yes: no decomposition is shown, and Te 4d, which sees both sites, has the same shape in both samples | none | — |
| E-06 (Major) | Ref. [26] shows hydrogen at Te with a changed Te 3d line, as here. | yes: the change in ref. [26] is an upshift in binding energy; Fig. 5b shows less high-binding-energy weight after hydrogenation | none to verdict; the description of the source's signature was corrected (section 1) and the opposite sense still holds | — |
| E-08 (Major) | The assignment is only "tentatively" made, and a limitation the paper states is at most Minor. | no: the block noted the word but not the rubric's rule | answered with evidence: the rule's exception applies, because the conclusions (p. 6) say "we showed that hydrogen interacts with the acceptor-like defects" and cite the core-level spectra as evidence, without the caveat. Added to the block. The size test was recomputed and the 40 % limit checked against the stated composition (section 2). Severity stays Major | — |
| E-09 (Major) | The component clearly weakens without shifting, and the sentence only says "suggesting". | yes: the observation is granted as the narrower statement; its identity (E-08) and the role of hydrogen are not established | none | — |
| F-03 (Major) | H+ needs a negatively charged site; that is electrostatics. | yes: the regular Te anions are such sites, the paper says so itself on p. 4 ("preferably stabilizes near the highly electronegative Te sites"), and ref. [26] reports "an H–Te(Se) moiety within vdW gaps" (quotation confirmed) | none | — |

No verdict and no severity was lowered. One confidence was lowered (A-05).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The Te–H signature of ref. [26] was described as an added Te 3d component 1 eV above the main line; the source's text says the line shape is modified with an upshift of 1 eV in binding energy | Reworded to the source's terms; C-002 set to corrected (other); a limit added to Appendix C that the source's figure was not viewed | `03_scrutiny/group_E.md` (E-01, E-05, E-06), `03_scrutiny/group_F.md` (F-01), `06_synthesis.md` (I-4, Appendix B, Appendix C), `04_references/ref_26.md`, `citations.json` | E-01, E-05, E-06, F-01 | no |
| 2 | "Transient amplitudes depend on the excitation density" attributed to C-006 without a passage that says it; "not a measure of the density of unoccupied states" read as if from the source | Both marked as the review's reasoning; C-006 set to corrected (unsupported) | `03_scrutiny/group_D.md` (D-01, D-03), `01_checklist_and_references.md` (P-24), `06_synthesis.md` (Appendix B), `citations.json` | D-01, D-03 | no |
| 3 | A-05: "minutes to hours" attributed to both protocol papers, and the immersions called "far longer" than anything the sources describe; ref. [26] reports exposures of 24 hours or more | Attribution split; comparison made with the 24 hours of ref. [26]; summary reworded; confidence High to Medium | `03_scrutiny/group_A.md` (A-05), `06_synthesis.md` (I-1, section 7, Appendix A), `05_methods.md` (Topic 1), `claims.json` (rebuilt) | A-05 | no (confidence High to Medium) |
| 4 | D-01 summary said "it is not a conduction-band effect", stronger than the evidence | "the change is not specific to the conduction band" | `03_scrutiny/group_D.md`, `claims.json` (rebuilt) | D-01 | no |
| 5 | Synthesis section 1 said the Methods state that the fluence differed between as-grown and hydrogenated runs | "may have differed", with what the Methods do say | `06_synthesis.md` | D-01, D-04 (wording only) | no |
| 6 | E-04 block misquoted the paper ("without any shift") | "without undergoing any shift" | `03_scrutiny/group_E.md` | E-04 | no |
| 7 | F-02 and E-08 did not answer two replies open to the authors (section 5) | One sentence added to each block and to I-1 | `03_scrutiny/group_F.md`, `03_scrutiny/group_E.md`, `06_synthesis.md` | F-02, E-08 | no |
| 8 | E-03 used an assumption without stating it | Assumption stated | `03_scrutiny/group_E.md` | E-03 | no |
| 9 | Run record: `review.finished` carried the start date | Set to 2026-12-21, read from the system clock (`date -u +%F`) at the end of this phase; the Review line of the synthesis header now gives both dates | `run.json`, `06_synthesis.md` | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-002 and C-006 stay in use for the statements their text supports; the phrases "added component", "added weight", "Transient amplitudes depend", "far longer" and "without any shift" no longer occur in any phase file.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-009, Xi et al., J. Phys. Chem. Lett. 13, 10897 (2022), the paper's ref. [35]: bibliographic record only. C-02 (the paper's gap values are consistent with this work) rests on it and is Cannot Evaluate for that reason.
- C-010, Hu et al., ACS Nano 18, 738 (2024), the paper's ref. [11]: bibliographic record only. No verdict rests on it; A-03 is supported by C-003.

Read as abstracts only: C-004 (F-04 stays at Low confidence for that reason), C-007 and C-008 (cited only for the existence of stated good practice).

Not checked, and why:

- The Supplementary Information of refs. [18] and [26] and the figures of ref. [26] were not opened; the Te–H signature is therefore given in the words of the main text of ref. [26].
- The statement that the O 1s line lies in the Sb 3d5/2 window remains the reviewer's recollection, as Appendix C says; no Critical or Major verdict rests on it, since E-08 uses the 3d3/2 window.
- Values read off figures were confirmed by eye on fresh crops, to the uncertainties the review states; no digitization was done.
- Claim texts and quotations in blocks of Minor findings were checked mechanically only, apart from the ten claim texts listed in section 3.
