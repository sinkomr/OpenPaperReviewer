# Verification log

Done in a fresh context: yes
Web access: yes

Scope: the synthesis, the citations table, the registry and the scrutiny blocks of the Critical, Major and Contradicted claims (C-05, C-07, C-11, D-08, E-09, F-01) were read in full; everything else was reached by search. The mechanical checks were run first (`verify_citations.py`, then `build_claims.py --write`).

## 1. Sources

Thirteen sources are cited in phases 1 to 6 (C-001 to C-013); a search of every phase file for citation ids, arXiv identifiers, DOIs and URLs found no outside source without an entry in `citations.json`.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Sasaki, Jönsson, Takayama, Nordblad, Comment, arXiv:cond-mat/0311264 | full_text | error | misattributed | patched in place: the year was 2004 and is 2003 for the arXiv record (the record lookup reported the mismatch); the review said the record pointed to no journal article, but it carries doi:10.1103/PhysRevLett.93.139701, whose Crossref record is the published Comment, Phys. Rev. Lett. 93, 139701 (2004). The quotation and the argument are unchanged; no verdict leaned on the year. |
| C-012 | Mydosh, Spin glasses: an experimental introduction (1993) | none | could not open | — | stays unverified; used only for the recollection, marked as such in C-04, that two comparison values agree with the book's table |

Valid: C-001, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-013 (11 sources).

How each was checked in this run:

- C-001 to C-006, C-008 and C-013 (the sources behind E-09, D-08, C-07, C-11 and F-01): the arXiv abstract page at the recorded URL was fetched and gives the title and authors recorded; the PDF served there was downloaded again and is byte-for-byte the file read in Phase 4 (same SHA-256), so the quotations were located in that text. Every recorded quotation and every further passage the review uses was found: 22 passages, 17 by exact match and 5 by hand where a page number or a spacing artefact of the text extraction broke the match.
- For each of these the passage was read in context against the statement the review attaches to it. C-001: the positive-cycle passage ("They are frozen as depolarized … MTRM remains constant at a much smaller value") and the summary sentence on the droplet theory say what E-09 takes from them. C-002, C-003, C-004: each states that the curves of the protocol of Ref. [63], C-004 naming the asymmetry between negative and positive cycles, are reproduced without interactions. C-006: the sentence groups a true spin glass with fixed-size interacting particles, gives n = 1.01, 1.24, 1.50 at 0.20, 0.69, 0.72 T*, and reports the n ≥ 1 reading of Ref. [55]. C-013: the windows for τ* and zν, δTf for AuMn, CuMn and the superparamagnet, the Tholence values 0.06 and 0.076, and the asymmetric cycling result read through the hierarchical model. C-008: the occupancy sequence, TC ≈ 50 K at x = 0.28, a = 3.9860 Å, and c = 1.5930 nm at x = 0.50.
- C-006 is read as a preprint whose title differs from the journal title and whose arXiv record lists no DOI. The OpenAlex record of Phys. Rev. Lett. 93, 167206 lists arXiv:cond-mat/0403686 among its locations, so the preprint is that work.
- C-007, C-009, C-010, C-011: the abstract was fetched again from the OpenAlex record; each recorded quotation is in it and supports the statement attached to it. None is retracted according to the record.
- Record lookup after the repair: 12 match, 1 has no identifier (C-012).

Three wordings in the review said more than their sources and were narrowed (corrections 2 to 4 in section 6). None of them is a citation error in the rubric's sense: the sources are cited correctly and support the narrowed statements.

## 2. Numbers

Values read off Fig. 3(b) and 3(c) were read again from a fresh 800 dpi rendering of page 4, locating tick marks, the centres of the square markers and the red lines by pixel position.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, I-2: abscissae of Fig. 3(b) | log t = −1.685, −1.588, −1.550, −1.492, −1.461, −1.409, −1.334 | −1.6853, −1.5880, −1.5507, −1.4923, −1.4610, −1.4087, −1.3340 | x ticks −1.68, −1.54, −1.40 at 349.0, 655.0, 957.5 px; marker centres at 337.5, 549.0, 630.0, 757.0, 825.0, 938.5, 1101.0 px; ordinates fall at −log10 f to 0.02 | yes (largest difference 0.0007) |
| C-05, C-06: drawn line of Fig. 3(b) | slope −8.6, intercept −14.4, τ0 ≈ 4 × 10⁻¹⁵ s | slope −8.56, intercept −14.35, τ0 = 4.5 × 10⁻¹⁵ s | straight-line fit to the red pixels (rms 1 px), converted with the tick scales | yes |
| C-05, I-2: τ0 from the 1 Hz point at the stated zν | 2.2 × 10⁻¹⁴ s | 2.25 × 10⁻¹⁴ s | log τ0 = 8.1 × (−1.685) = −13.65 | yes |
| C-05: where the stated line would cross log τ = 0, and the drawn line there | −1.568; ≈ −0.9 | −1.568; −0.93 | log10(2 × 10⁻¹³)/8.1 = −12.699/8.1; −14.35 + 8.56 × 1.568 | yes |
| C-05: factor between stated and plotted τ0 | 9 to 50 | 8.9 to 45 | 2 × 10⁻¹³ / 2.25 × 10⁻¹⁴; 2 × 10⁻¹³ / 4.5 × 10⁻¹⁵ | yes |
| C-06: least-squares slope through the plotted points | −9.1 | −9.15 ± 0.57; intercept −15.24 ± 0.86 | linear regression of −log10 f on log t, 7 points | yes |
| added in this phase (I-2) | — | stated line lies 0.96 decade above the points on average (rms 0.98); scatter about the best line 0.14; zν = 7.47 with τ0 held at 2 × 10⁻¹³ s | residuals of log τ against −12.699 − 8.1 log t; regression through a fixed intercept | new |
| C-01, C-03, C-08: Tf values of Fig. 3(c) | 46.42, 46.60, 46.65, 46.70, 46.80, 47.00, 47.40 K | 46.420, 46.600, 46.648, 46.699, 46.801, 47.000, 47.399 K | y ticks 47.0 and 46.5 at 454.0 and 824.0 px; marker centres at 883, 750, 714.5, 677, 601, 454, 159 px | yes |
| C-08: abscissa of Fig. 3(c) is 1/log10(f0/f) with f0 = 5 × 10¹² Hz | all seven points | read 0.0786, 0.0818, 0.0855, 0.0891, 0.0934, 0.0978, 0.1032; computed 0.0787, 0.0818, 0.0855, 0.0891, 0.0935, 0.0978, 0.1031 | x ticks 0.08, 0.09, 0.10 at 554.5, 827.0, 1103.0 px | yes |
| C-08: drawn line of Fig. 3(c) | intercept 43.9 K, slope equivalent to 72 K | intercept 43.92 K, slope equivalent to 73.1 K | red-pixel fit; slope 31.75 K per unit abscissa × ln 10 | yes within the reading uncertainty (1.5 %); text changed to "72 to 73 K" |
| C-05, I-2, methods Topic 3: τ0 and zν against TSG | 45.2 K: 12.5, 2 × 10⁻²⁰ s; 45.5: 10.2, 4 × 10⁻¹⁸; 45.8: 7.9, 2 × 10⁻¹⁵; 46.0: 6.3, 2 × 10⁻¹³; 46.2: 4.5, 6 × 10⁻¹¹ | the same to the digits given; residual sums 0.56 to 0.39 | least squares of log10 τ on log10[(Tf − TSG)/TSG] with the Tf values above | yes |
| C-07, C-11: τ0 crosses both windows between 45.8 and 46.3 K | — | 46.1 K: 2.8 × 10⁻¹² s; 46.3 K: 3.2 × 10⁻⁹ s | same fit | yes |
| methods Topic 3: TSG implied by the two panels | 45.2 to 45.5 K | 45.24 to 45.48 K | Tf/(1 + 10^(log t)) point by point | yes |
| methods Topic 3: Monte Carlo spread | ±1 in log τ0, ±0.7 in zν | 0.99, 0.65 | 4000 draws, σ = 0.05 K, TSG = 45.5 K | yes |
| C-08: Vogel-Fulcher fit with f0 = 5 × 10¹² Hz | 81 ± 11 K, 43.6 ± 0.4 K | 80.7 ± 11.0 K, 43.65 ± 0.43 K | least squares of Tf on 1/ln(f0/f) | yes |
| C-08: Tf(1 Hz) from the stated pair | 45.77 K | 45.77 K | 43 + 81/ln(5 × 10¹²) | yes |
| C-08, C-10: fit with f0 = 5 × 10¹³ Hz | 96 K, 43.4 K, ratio 2.2 | 95.8 K, 43.36 K, 2.21 | same fit | yes |
| C-10: ratios | 81/43 = 1.88; 81/43.6 = 1.85; 72/43.9 = 1.65 | 1.884; 1.858; 1.640 (1.66 with the slope read here) | division | first yes; the other two were off in the last digit and were corrected in the block (1.86; "about 1.65"); the range quoted elsewhere, 1.65 to 1.88, stands |
| F-01, I-3: χ(Tf) against C/Tf | 5.5 emu mol⁻¹ Oe⁻¹; 0.075; ratio 74 | 5.51; 0.0748; 73.7 | 0.555/50 × 496.3; 3.402/45.5; molar mass 3(0.55 × 55.845 + 0.45 × 58.693) + 69.723 + 2 × 127.60 = 496.3 | yes |
| F-01, I-3: θCW/Tf; fall of the FC magnetization | 1.7; about 30 % | 1.73; 32 % | 78.6/45.5; (0.555 − 0.38)/0.555, with 0.555 and 0.38 read again from Fig. 2 | yes |
| E-09, I-1: cycle amplitude; Fig. 11 values | 0.22 Tf; ZFC 0.345 at 20 K, 0.55 to 0.57 at 30 K; remanence ≈ 0.01 at 30 K | 0.220; Fig. 11 read again by eye: 0.345, 0.55 to 0.57, about 0.01, flat curves after the return | 10/45.5 | yes |
| Random: C-03 | 0.0070; 0.0072; 0.0050 | 0.00704; 0.00718; 0.00504 | 0.98/(46.42 × log10 999); 0.98/(45.5 × 3); 0.58/(46.42 × log10 300) | yes |
| Random: C-09 | 0.055; 0.06 | 0.0549; 0.0607 | (45.5 − 43)/45.5; (46.42 − 43.6)/46.42 | yes |
| Random: A-01 | Ni/(Fe+Ni) = 0.47 | 0.472 | 23.2/49.2 | yes |
| Random: methods Topic 2 | ρ ≈ 7.5 g/cm³; 4πχ ≈ 1.05; 0.56 emu/g | 7.53; 1.05; 0.556 | 2 × 496.3/(N_A × (√3/2) a² c); 4π × 0.0111 × 7.53; 50/(4π × 0.95 × 7.53) | yes |
| Random: D-07 | 0.11 to 0.33 Tf | 0.110 to 0.330 | 5/45.5; 15/45.5 | yes |

## 3. Quotations

All 40 claim texts were matched against `paper.txt` by `build_claims.py`: 40 exact, none by words only, none not found.

Every other quoted string of 12 characters or more in the phase files (147 strings) was matched mechanically against the paper's text and the downloaded source texts. All quotations from the paper in the blocks of C-05, C-07, C-11, D-08, E-09 and F-01 and in the synthesis were found. Not matched mechanically, and their outcome:

- Checked by hand and found verbatim: five source quotations broken by page numbers or spacing in the extracted text (one in C-001, three in C-005, one in C-013); the abstracts of C-007, C-009 and C-010, which are not among the downloaded texts and were fetched again.
- One quotation from the paper in `04_references/ref_19.md` dropped two brackets inside an elision; corrected (correction 8).
- The remaining unmatched strings are the review's own phrases in quotation marks or text between two quotations, not quotations from the paper.

## 4. Consistency

None. Verdict, severity, confidence, tier, headline flag and summary agree for all 40 claims between the scrutiny blocks, Appendix A of the synthesis and `claims.json` (compared by script before and after the repair). The headline table in section 9 of the synthesis agrees with the verdicts. `used_for` in `citations.json` was compared with actual use: C-007 lacked the label `synthesis`; added.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-09 (Unsupported, Critical) | Fig. 8 (p. 7) shows by ZFC memory that this is a cooperative glass, so the Comments on Ref. [63], which concern non-interacting particles, do not apply; given a spin glass, p. 7 states that the droplet model restores the earlier state after heating and the hierarchical model does not, and Fig. 11 shows no restoration. | In part: the block and I-1 say that an effect needing no spin-glass physics cannot discriminate, and that the premise is stated without derivation. The reply about Fig. 8 was not addressed directly. | answered with evidence: a paragraph added to I-1. The asymmetry favours one picture only if the other predicts something else; the paper gives no derivation or readable source for the droplet prediction at a step of 0.22 Tf, and C-005 (opened) relates rejuvenation and memory in the droplet theory to temperature chaos, while C-001 (opened) reads the glass-specific effects within the droplet theory. Verdict kept. | — |
| C-05 (Contradicted, Major) | τ0 and zν are strongly correlated and the panel is small; an order of magnitude in τ0 is within the fit uncertainty, and any of these values is microscopic. | In part: the block gives the reading uncertainty (±0.03 in the intercept) and the dependence on TSG. | answered with evidence: the stated pair is not on the correlated ridge of the plotted data. Its line lies 0.96 decade above the points on average, against a scatter of 0.14; with τ0 fixed the points need zν = 7.5, with zν fixed they need 2.2 × 10⁻¹⁴ s. Added to I-2. Verdict kept. | — |
| C-07 (Partially Supported, Major) | The stated values are inside the windows of Ref. [19], and a τ0 shorter than the window is, if anything, further from a cluster glass. | In part: the block says τ0 is not known to within a window width. | answered with evidence: at the TSG implied by Fig. 3(b), the Tf values of Fig. 3(c) give 10⁻¹⁸ to 10⁻²⁰ s, far below the single-spin times the paper quotes, and 3 × 10⁻⁹ s at 46.3 K; the data do not fix τ0. Added to I-2. Verdict kept. | — |
| C-11 (Partially Supported, Major) | The abstract speaks of the set of parameters; the text on p. 4 already says the ratio Ea/kBT0 lies "around" its range. | yes, in the block: one parameter sits in a canonical window, one in a generic window, one outside its window on the paper's own figure, one below its window, so "well within" does not describe the set. | none | — |
| D-08 (Unsupported, Major) | Ref. [56] does say that a varying n is "in opposition to a true spin-glass", and its cluster system showed n changing with temperature and field; a constant n is therefore the spin-glass case. | yes, in the block, points (i) and (ii): the same sentence of the source puts fixed-size interacting particles with the true spin glass, and its cluster system had n "always of the order of 1" at low temperature and low field, the range the paper measured. | none to the verdict; the description of the source's temperature dependence was made exact (correction 2) and the answer was made explicit in I-3. | — |
| F-01 (Partially Supported, Major) | A susceptibility far above C/Tf only reflects the ferromagnetic θCW; the classification follows the customary windows of Ref. [19]. | yes: the block names "closeness to ferromagnetic order" beside correlated regions and lists a reentrant state as an untested alternative; the windows are answered under C-11. | none | — |

Severity re-rated on the rubric's tests alone:

- E-09: headline claim, Unsupported. The observations stand as E-05 and E-07, which are separate claims. A form such as "compatible with the hierarchical picture" was considered as a narrower form; it drops the comparison with the droplet model, which is what the claim asserts, and the same data are equally compatible with plain thermal activation. No narrower form of the claim stands, so Critical, as the headline rule requires. Its basis can be checked: Fig. 11 and four sources opened in this run.
- C-11 and F-01: headline claims that stand in a narrower form (small frequency shift of canonical size; spin-glass-like collective freezing). Major, as the headline rule requires.
- C-05: not a headline claim, but one of the numbers the abstract quotes; if the finding is right, C-11 and F-01 must be narrowed. Major. The Contradicted verdict rests on locations in the paper (Fig. 3(b), Fig. 3(c), Eq. 2), read again here.
- C-07: the statement in the body that C-11 repeats in the abstract; same test, Major.
- D-08: considered for Minor, because the abstract and Sec. IV base "canonical" on the scaling parameters and do not mention n. Kept at Major: F-01 as worded on p. 2 establishes the classification "from comprehensive dc magnetization and ac susceptibility measurements", and the constancy of n is the only dc-magnetization argument in the paper that bears on canonical against cluster; if the finding is right, that support is gone and F-01 must be narrowed to what the ac parameters carry.

No verdict, severity or confidence was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-002: year given as 2004; the review said the arXiv record pointed to no journal article | reference now reads arXiv:cond-mat/0311264 (2003), published as Phys. Rev. Lett. 93, 139701 (2004); status corrected, error misattributed; note says what changed | `citations.json`, `04_references/ref_C-002.md`, `06_synthesis.md` (Appendix B and a note under it) | E-03, E-04, E-06, E-09 (source only) | no |
| 2 | Ref. [56] was said to show n varying "only" near the freezing temperature; the source gives values at 0.20, 0.69 and 0.72 T* and nothing in between | wording now states the measured values and drops "only" | `03_scrutiny/group_D.md` (D-07 literature line, D-08 point (ii) and summary), `04_references/ref_56.md`, `06_synthesis.md` (I-3), `claims.json` (rebuilt) | D-07, D-08 | no |
| 3 | I-3 said Ref. [37] describes "neighbouring compositions" as ferromagnets with TC near 50 K; the source gives TC ≈ 50 K at x = 0.28 | wording now matches the source and the F-01 block | `06_synthesis.md` (I-3) | F-01 | no |
| 4 | I-1 said "tests between the two pictures" use small temperature steps [C-005]; the source describes cycling experiments read within those pictures, not tests between them | reworded | `06_synthesis.md` (I-1) | E-09 | no |
| 5 | C-10: 81/43.6 written as 1.85 (it is 1.86); 72/43.9 written as 1.65 (it is 1.64; 1.66 with the slope read in this phase) | block now gives 1.86 and "about 1.65 (72 to 73 K over 43.9 K)"; C-08 gives the drawn slope as 72 to 73 K | `03_scrutiny/group_C.md` | C-08, C-10 | no |
| 6 | Replies the authors could make to I-1 and I-2 were not answered in the synthesis | answers added with the evidence listed in section 5 | `06_synthesis.md` (I-1, I-2, I-3) | E-09, C-05, C-07, D-08 | no |
| 7 | C-003 and C-004: the notes said the journal records were not looked up, or that the arXiv record gave no journal article | records looked up at Crossref: Phys. Rev. Lett. 93, 139702 (2004), three authors in the journal version; Phys. Rev. B 74, 214410 (2006). Notes and record lines updated; Appendix C now says the journal versions were not opened | `citations.json`, `04_references/ref_C-003.md`, `04_references/ref_C-004.md`, `06_synthesis.md` (Appendix C) | none | no |
| 8 | an elided quotation from the paper in the file on Ref. [19] dropped two brackets | made verbatim | `04_references/ref_19.md` | none | no |
| 9 | C-007 is cited in the synthesis but `used_for` did not list it; notes did not record the Phase 7 fetches | label added; notes extended | `citations.json` | none | no |

`claims.json` was rebuilt with `build_claims.py --write` after the block changes: 40 claim texts exact, 0 problems, 0 warnings. `run.json` was checked against the clock (`date -u +%F` gave 2026-12-21): `finished`, `citation_verification` (partial) and `verification_context` (separate) already held the values this phase sets, so the file is unchanged.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-002 is the only source with an error; it is still used, as corrected, and no file gives its year as 2004 except as the year of the published Comment.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (Mydosh's book, the paper's Ref. [41]). The only statement resting on it is in C-04: that the values the paper quotes for AgMn (0.006) and AuFe (0.01) agree with the book's table, which the block marks as recollection. C-04 is Supported with Medium confidence on the two values confirmed through C-013; no Contradicted verdict and no Critical or Major finding rests on C-012.

Not checked in this phase: the journal versions of the sources read as preprints (C-001 to C-004, C-006, C-008, C-013), because the publisher's site could not be opened; the full texts of C-007, C-009, C-010 and C-011, read as abstracts; values read off figures other than Fig. 2, Fig. 3(b), Fig. 3(c) and Fig. 11; and the numbers in Minor findings beyond the random sample in section 2.
