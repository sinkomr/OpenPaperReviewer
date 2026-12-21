# Verification log

Done in a fresh context: yes (a separate agent that had the skill folder, the paper and the review files, but not the reasoning that produced them)
Web access: yes (arXiv, Crossref, OpenAlex, nature.com and the arXiv copies of several sources were reachable; publisher hosts for AIP, APS and Wiley, and the repository hosts OSTI, Warwick, UNL and Wollongong, were not)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Lee et al., APL 107, 042906 (2015), paper ref. 42 | abstract | could not open (full text unreachable); the abstract does not contain the sound velocity of 5.88 nm/ps the paper cites it for | none (not an error of the review) | left `unverified`; C-04 stays Partially Supported (Minor) and is marked in the synthesis |
| C-011 | Ikeda et al., Nature 436, 1136 (2005), ref. 16 | metadata | could not open | none | B-02 reworded to attribute the content to the paper; entry added |
| C-012 | Pizzi et al., ACS Nano 15, 12509 (2021), ref. 43 | metadata | could not open | none | entry added (it was used in F-01 without an id) |
| C-013 | Itoh et al., PRL 135, 106504 (2025), ref. 30 | metadata | could not open | none | entry added; A-05 already says it was not read |
| C-014 | Wang et al., JPSJ 94, 094802 (2025), ref. 37 | metadata | could not open; an erratum exists | none | entry added; A-01 reworded to attribute the content to the paper |
| C-015 | Amano et al., Nat. Phys. 20, 1778 (2024), ref. 51 | metadata | could not open; a correction exists | none | entry added |
| C-016, C-017 | Sakagami et al. 2021 (ref. 35); Yu et al. 2023 (ref. 36) | metadata | could not open | none | entries added; A-01 reworded |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-009, C-010 (9 sources). Of these, C-001, C-002 and C-003 were re-opened in full in this phase and their quotations matched the text; C-007, C-008 and C-009 were upgraded from abstract or record level to full text of the arXiv preprints of the same works (their quoted values of 2.3 THz, about 32 cm^-1 and about 43 cm^-1 are confirmed); C-005, C-006 and C-010 remain at abstract level (OpenAlex record). The records of all 17 entries were checked with `scripts/verify_citations.py` (17 of 17 match first author, year and title; ref. 37 and ref. 51 carry a correction notice, ref. 37 an erratum).

No citation was found to be misattributed, unsupported or nonexistent. Two statements went beyond what had been opened: B-02 ("which ref. 16 established") and H-05 ("Refs. 9-15 concern strain-limited or phonon-driven responses"); both were reworded (corrections 4 and 5).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 | q(009) = 2.252 Å^-1 | 2.252 | 2π × 9 / 25.11 | yes |
| C-04 | 6.7 nm/ps; 13% above 5.88; 17.0 ps | 6.67; 13.4%; 17.0 | 100/15; (6.67 − 5.88)/5.88; 100/5.88 | yes |
| C-05 | Δc/c = 0.049%, Δc = 0.0123 Å | 0.0488%; 0.0123 Å | 1.1e-3 / 2.252; 25.11 × 4.88e-4 | yes |
| C-01 | band about 20% of the maximum | 18% | 0.2e-3 / 1.1e-3 | yes |
| E-01 | f = 1.397 THz; Q about 1.8; amplitude 18% after one period | 1.397; 1.81; 17.6% | 1/0.7159 ps; π × 1.397 × 0.4118; exp(−0.7159/0.4118) | yes |
| E-02 | 29 GHz; 48th harmonic | 29.4 GHz; 47.6 | 5.88 nm/ps / (2 × 100 nm); 1.397 / 0.0294 | yes |
| E-03 | 5.8 and about 14 standard errors; tan 26.6° = 0.5; 10 fs gives 5° | 5.78; 13.8; 0.500; 5.03° | 26.6/4.6; 63.4/4.6; tan(26.6°); 360 × 10/715.9 | yes |
| F-01 | 1.29 THz; 0.96 THz; 10% and 45% off | 1.289; 0.959; 8.4% and 45.7% | 43 × 0.029979; 32 × 0.029979; (1.397 − 1.289)/1.289; (1.397 − 0.959)/0.959 | yes ("about 10%" is 8%) |
| D-01 | 13% at 60 fs, 36% at 100 fs; 75% at 150 fs (F-06) | 13.5%; 36.1%; 74.7% | 1 − cos(2π t/716 fs) | numbers agree; wording corrected (correction 1) |
| D-01 | prompt response "a ninth to a sixth" of the 1-ns suppression | 8.5% to 15% (1/12 to 1/6.5) | 0.055/0.65; 0.10/0.65 | no; corrected to "8-15%" |
| D-05, M-5 | 7 times the linear extrapolation | 7.3 | 0.65 / (0.024 × 3.7) | yes |
| G-02, G-03 | temperature rise "about 30-100 K" | 33-123 K | 3.7e-3 J cm^-2 × (0.3 to 0.9) / (1.94e-7 mol cm^-2 × (140 to 175) J mol^-1 K^-1); mol cm^-2 = 6.75 g cm^-3 × 1e-5 cm / 348.7 g mol^-1; density from 3 formula units in 257.3 Å^3 | no; corrected to "30-120 K" (correction 2) |
| G-02 | 65% loss matches the static intensity at about 350 K; 11e3 at 300 K, 3e3 at 360 K | read from SI Fig. 2b at 300 dpi: 11.4e3 at 300 K, 3.4e3 at 360 K, 4.0e3 (35% of 11.4e3) at about 355 K | zero at y = 445, 10e3 per 137 px | yes |
| G-02 | diffusion length about 30 nm in 1 ns | 32 nm | sqrt(1e-6 m² s^-1 × 1e-9 s) | yes |
| G-02 | Δq and ΔI/I at 100 ns are about 20% and 40% of their extrema | 19%; 42% | 0.25/1.3; 0.27/0.65 | yes |
| A-03 | about 90-100 K below extinction; a third of the low-T intensity | 90 K; 38% | 390 − 300; 11.4/30 | yes |
| B-03 | expected superlattice shift about 2e-3 Å^-1 | 1.7e-3 to 1.9e-3 | |q| = sqrt(3.628² + 1.217²) = 3.83 Å^-1; 3.628 × 5e-4 | yes |
| F-03 | 3.6 and 2.3 rad per Å | 3.63; 2.25 | 2π × 14.5/25.11; 2π × 9/25.11 | yes |
| B-04, D-02 | 25% intensity is about 13% in amplitude | 13.4% | 1 − sqrt(0.75) | yes |

## 3. Quotations

All 44 claim texts in the registry were matched mechanically against `paper.txt` (`build_claims.py --paper`, then a second normalised match that ignores hyphenation and line breaks, and a page lookup per claim): 37 exact, 7 differ only by hyphen-breaks, a page-number or caption interruption in the extracted text (A-03, B-05, C-03, D-05, F-08, F-09, G-02; each checked by hand against the paper and verbatim), and every cited page matches the location given (main-text pages and SI pages as stated). Every other quoted string in files 00 to 06 was matched against the paper and against the sources opened in this phase. Five were not verbatim and were corrected: "exclude" for "excludes" (00, Q-6); "no resolvable shift" for "no resolvable peak-position shift" (C-01); "first positive half-cycle" for "positive first half-cycle" (E-01, M-3); "available upon reasonable request" for "available from the corresponding authors upon reasonable request" (00, Q-16); and the ref. 25 analogue passage, which dropped "Fe2+/Fe3+" (04, ref. 25). The first headline row of 00 (H-1) said "charge-order superlattice reflection" where the paper says "(1/3 1/3 14.5) superlattice reflection" and was corrected. Quotations from sources read only at abstract level (refs. 42, 46, 47 and Stevens et al.) were matched against the OpenAlex abstract text and are as given there; the published abstract of ref. 48 differs from the preprint in one verb ("supports" for "confirms") and the review quotes only the part they share. Figure readings were re-checked on renders of Fig. 2, Fig. 3, SI Fig. 2 and SI Fig. 6-7 and agree with `00_extraction.md` within the stated reading uncertainty.

## 4. Consistency

Verdict, severity and confidence were compared between the scrutiny blocks (through `claims.json`, built by `build_claims.py --write` from the registry and the blocks) and Appendix A of the synthesis for all 44 claims: no difference after the correction below. Before the correction the synthesis and the blocks agreed with each other. The headline rule check in `build_claims.py` reported no violation. The 15 headline claims in the registry are the 15 rows of the synthesis table in section 9.

One observation on the headline flags set in Phase 3: F-06, G-04 and H-02 were set to non-headline because the abstract does not state them. F-06 carries the step from which the title's word "electronically" follows, so it is load-bearing for H-01; this does not change any rating, because each of the three is at least Major either way (H-01 or H-02 depends on it), and a verdict of Unsupported on a headline claim with a narrower supported form would also be Major, not Critical. The flags were left as the registry has them.

## 5. Defence pass

Each finding rated Major (21 after this phase; none is Critical). The reply is the strongest one available from the paper itself. "Answered" means the review's block already deals with it.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | SI Note 1 and SI Fig. 2b say the intensity "saturates below ~140 K" and the film is "deep within" the ordered phase | yes, in A-03 | severity raised from Minor to Major (see below) | none; the SI sentence restates the position and does not estimate heating |
| B-04 | p. 14 and Methods p. 27 say the d11 configuration "specifically probes the in-plane component of the polarization", "rather than a loss of the polarization as a whole"; ref. 22 shows by polarimetry that the tensor components fall together | yes, in B-04 (the polarimetry was on the crystal, not the pumped film) | none | none |
| B-05 | both signals fall within the instrument response (Fig. 2b,c); SHG saturation is stated openly (p. 12); different amplitudes follow from different observables | yes, in B-05 | none | none |
| D-01 | p. 9 says "within our ~100-fs instrument response"; p. 14 says the value is obtained after separating the oscillation; SI Fig. 7 shows the step at three fluences | yes, in D-01 (upper bound; τbg and t0 not given) | none | none |
| D-02 | the response function is shown in Fig. 2c and "within ~100 fs" is a bound | yes, in D-02 | none | none |
| D-05 | SI p. 14: the synchrotron data were "all performed at this same fluence", so the conclusion "applies equally to both" | yes, in D-05 (does not follow) | none | none |
| E-01 | Fig. 3b: the spectrum is "dominated by a single, well-defined frequency"; SI Fig. 7b reproduces the dip and rebound at three fluences | yes, in E-01 (FFT resolution; one trace; background model) | none | none |
| E-03 | φ = 26.6° is stated as "close to" the cosine limit and as "independent support", not as proof | yes, in E-03 (5.8 σ from cosine; t0 and background not in the error) | none | none |
| F-01 | the text says "suggests"; (0 0 9) selects in-plane shear; ref. 46 shows a collective mode "at a similar frequency" | yes, in F-01 | none | none |
| F-03 | p. 17: (1/3 1/3 14.5) is "intrinsically more sensitive" to breathing than (0 0 9), and (0 0 9) is blind to in-plane displacements | yes, in F-03 (qualitative; no structure-factor calculation) | none | none |
| F-04 | p. 18: η "apart from a partial recovery within ~1 ps, remains essentially constant thereafter, as indicated by the SHG signal" | yes, in F-04 (the partial recovery is on the oscillation's own time scale; no fit of the SHG trace) | none | none |
| F-06 | ref. 25 says SHG correlates with charge-order coherence "rather than with the crystal symmetry itself"; p. 17 says uIS is "structurally slaved to η" | no, the first reply was not answered | answered with evidence: added to F-06 (the equilibrium correlation cannot separate valence order from the locked-in displacement, and slaving means no static correlation can) | none; no lowering |
| F-07 | the sentence reports ref. 46 as it is ("a collective charge-density excitation", 0.85-1.15 THz) and claims only consistency | yes, in F-07 | none (severity kept Major because F-01 and F-09 list ref. 46 as support) | none: the sentence describes the source accurately but offers it as support for a lattice mode while the source assigns an electronic one |
| F-09 | the abstract says "consistent with"; the phase and the Landau model fix the order of events | yes, in F-09 | none | none |
| G-02 | the comparison is of the rise times (Fig. 2d,e): the lattice extremum within ~200 ps, the superlattice at ~1 ns | yes, in G-02 (both recover together; heating) | none | none |
| G-03 | the abstract says "suggesting"; p. 22 says the data cannot tell the state from a homogeneous Fe2.5+ state; ref. 25 gives an equilibrium analogue | yes, in G-03 | none | none: both statements restate the limitation, and "must therefore" on p. 21 is not softened by them |
| G-04 | p. 21 says "we infer"; the inference is marked as such | yes, in G-04 | none | none: it restates that the claim is an inference; no probe of the c-axis component exists in the paper |
| G-06 | p. 23: "independently of the acoustic strain wave that propagates through the film" narrows "the lattice" to the strain wave | yes, in G-06 (heating and other lattice processes are not covered) | none | none: the narrowing is correct for the strain wave and does not exclude the thermal alternative |
| H-01 | the paper's own sentence, "These results establish ... driven by electronic processes", rests on Figs. 2-4 | yes, in H-01 | none | none |
| H-02 | the paper allows for "photoexcited carriers transiently reduc[ing] its magnitude" in conventional ferroelectrics and contrasts the ns evolution | yes, in H-02 | none | none |
| H-05 | the sentence itself concedes the carrier-induced reduction of the magnitude | yes, in H-05 | none | none |

Re-rating on the rubric's tests alone, as if the ratings had not been seen: all Major findings are ones that a headline claim or a substantial conclusion depends on (H-01, F-09, G-03, G-06, D-01, D-02, B-04, B-05, E-01, F-01, F-04, G-02 are headline claims; the others are cited as support by one of them). None qualifies as Critical, because a narrower form of each headline claim stands. No Major severity was lowered.

Minor findings re-examined for the same test (a headline claim or substantial conclusion depends on it):

- A-03: raised to Major. The paper's only statement of how far the sample is from the transition is this one sentence, the paper contains no estimate of heating (a text search finds one mention of "lattice heating", a Debye-Waller remark on (0 0 9), SI p. 9), and the headline claims G-03 and G-06 (the ns decay is charge hopping and not heat; the lattice cannot rate-limit the melting) depend on heating being small. The static curve (SI Fig. 2b) puts room temperature on its steep part, and an order-of-magnitude temperature rise of 30-120 K would reduce the intensity by a factor of several. If this finding is right, those two claims must be narrowed.
- C-04 stays Minor: the headline C-03 and the conclusion built on it use only the 15-ps time scale, which does not depend on the sound velocity; the strain-wave identification is worded "consistent with" and a thermal-expansion reading gives the same timing and the same conclusion.
- A-02, B-03, G-05, H-03 stay Minor: no headline claim or substantial conclusion changes if they are right (A-02: the SHG polarimetry of A-01 bears directly on the source of the SHG; B-03: the superlattice position is used nowhere; G-05 and H-03 are expressions of preference or use).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Wording "has completed 36% of its first swing" for 1 − cos(2πt/T), which is the displacement as a fraction of the shift of the new equilibrium (the first swing reaches 200%) | reworded to "has covered 36% of the shift of its new equilibrium at 100 fs" | 03_scrutiny/group_D.md, group_F.md, group_H.md; 06_synthesis.md | D-01, F-06, F-09, H-01 | no |
| 2 | Temperature rise stated as "about 30-100 K"; the stated inputs give 33-123 K | changed to "30-120 K", with the calculation | 03_scrutiny/group_G.md; 05_methods.md; 06_synthesis.md | G-02, G-03 | no |
| 3 | A-03 was rated Minor although G-03 and G-06 (headline) depend on the thermal state of the film | severity raised to Major; text of A-03 extended; synthesis row and Minor list updated | 03_scrutiny/group_A.md; 06_synthesis.md; claims.json | A-03 | no (verdict Partially Supported; severity Minor to Major) |
| 4 | B-02 said ref. 16 "established" a result for LuFe2O4 and ref. 16 was not opened | attributed to the paper, with the source marked record-only (C-011) | 03_scrutiny/group_B.md; citations.json | B-02 | no |
| 5 | H-05 characterized refs. 9-15, which were not opened | sentence replaced by a statement that they were not opened | 03_scrutiny/group_H.md | H-05 | no |
| 6 | A-01 attributed agreement with earlier film reports to refs. 35-37, not opened | attributed to what the paper cites; entries C-014, C-016, C-017 added | 03_scrutiny/group_A.md; citations.json | A-01 | no |
| 7 | Refs. 44, 45 and 48 were at metadata or abstract level; their arXiv preprints were readable | read in full; the values of 43 and 32 cm^-1 and 2.3 THz confirmed; C-009 changed from unverified to confirmed; deep-dive files, F-01 and F-08 text, checklist labels and synthesis sections 6 and Appendices B and C updated | 04_references/ref_44.md, ref_45.md, ref_48.md; 03_scrutiny/group_F.md; 01_checklist_and_references.md; 06_synthesis.md | F-01, F-08 | no |
| 8 | Sources used without a citation id (refs. 30, 43 in F-01, 51, 37, 35, 36) | entries C-011 to C-017 added with status unverified; ids added in the text | citations.json; 03_scrutiny/group_A.md, group_F.md, group_G.md; 06_synthesis.md | A-01, A-05, B-02, F-01, G-06 | no |
| 9 | D-01 "a ninth to a sixth" of the ns suppression | changed to "about 8-15%" | 03_scrutiny/group_D.md | D-01 | no |
| 10 | Quotations not verbatim (five, and the H-1 row of 00; see section 3) | corrected | 00_extraction.md; 03_scrutiny/group_C.md, group_E.md; 04_references/ref_25.md; 06_synthesis.md | C-01, E-01 | no |
| 11 | F-06 lacked an answer to the authors' reply from the full sentence of ref. 25 and from p. 17 ("structurally slaved") | answer added to the Literature paragraph of F-06 | 03_scrutiny/group_F.md | F-06 | no |
| 12 | A-02 did not mention that the main text (p. 9) describes the growth process as giving films "free of the 60°-rotated twin domains" | added | 03_scrutiny/group_A.md | A-02 | no |
| 13 | Synthesis header said the review was a draft with Phase 7 pending | updated; citation verification set to partial; limits section updated | 06_synthesis.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as an error), no remaining "30-100 K", "first swing", "abstract not retrievable" or "ninth to a sixth", and every outside source named in the phase files has an entry in `citations.json`.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-004 (ref. 42, abstract only): the sound velocity of 5.88 nm/ps behind C-04 (Partially Supported, Minor) and the velocity check in C-03; C-03 stays Supported on the timing alone.
- C-011 (ref. 16): the paper's attribution in B-02, which the review marks as the paper's own.
- C-012 (ref. 43), C-013 (ref. 30), C-014 (ref. 37), C-015 (ref. 51), C-016 (ref. 35), C-017 (ref. 36): record-level only; no verdict rests on them. Ref. 37 and ref. 51 carry an erratum and a correction whose content was not read.

No verdict of Contradicted exists, no severity of Critical exists, and no Major or other verdict rests on an unverified source alone. Verdict counts after this phase: 18 Supported, 21 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate. Severities: 21 Major, 5 Minor, 18 none.
