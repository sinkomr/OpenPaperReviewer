# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Collected by searching phases 1 to 6: 9 sources were in the Appendix B table (C-001 to C-009); four more were named in the text without an entry (paper refs. 33, 47, 48 and 30) and were added as C-010 to C-013. `verify_citations.py` was run on all 13: 11 records match, one reports a year mismatch (C-012, below), one has no identifier (C-013, a book).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Thanippuli Arachchi et al., ACS Nano 18, 20422 (2024) (ref. 23) | metadata | could not open (publisher blocked) | none | Stays unverified. The 2.7 nm sheet thickness and D = 0.7 nm rest on it; A-01, D-03, D-04, D-05 keep their marks |
| C-004 | Chuang, Knoester, Cao, J. Phys. Chem. B 118, 7827 (2014) (ref. 32) | metadata | could not open | none | Stays unverified; E-01 is judged on recomputed algebra, not on it |
| C-005 | Sumi, J. Phys. Chem. B 103, 252 (1999) (ref. 49) | metadata | could not open | none | Stays unverified |
| C-006 | Sapsford, Berti, Medintz (2006) | metadata | could not open | none | Checklist benchmark; stays unverified; no verdict rests on it |
| C-007 | Brouwer, Pure Appl. Chem. 83, 2213 (2011) | metadata | could not open | none | Same |
| C-008 | Stryer and Haugland (1967) (ref. 29) | metadata | could not open | none | Same |
| C-009 | Kuhn, J. Chem. Phys. 53, 101 (1970) | metadata | could not open | none | Pointer only; unverified |
| C-010 | Mathur et al., ACS Nano 15, 16452 (2021) (ref. 33) | metadata | could not open | none | Added; unverified |
| C-011 | Rurack and Spieles, Anal. Chem. 83, 1232 (2011) (ref. 47) | metadata | could not open | none | Added; DOI found by a Crossref title search; unverified. The reference QY 0.91 is taken from it |
| C-012 | Magde, Wong, Seybold, Photochem. Photobiol. 75, 327 (2002) (ref. 48) | metadata | could not open | none | Added; unverified. The script reports "year": Crossref carries 2007 (online reissue) and the paper gives the print year 2002; not an error in the paper or the review |
| C-013 | Lakowicz, Principles of Fluorescence Spectroscopy (2006) (ref. 30) | none | not checked | none | Added; unverified |

Valid (opened in this phase, full text): C-001, C-002 (2 sources).

- **C-001, arXiv:1301.4681v1 (Gaudreau et al.).** Re-opened (pdftotext of the arXiv PDF). The recorded quotation is verbatim: "It is well established that Förster-like energy transfer has a typical scaling law d−n, where n is determined by the dimensionality of the system", followed by "Analogously, for a two-dimensional array of dipoles, a d−4 scaling is obtained" (Discussion; the printed "Anal-ogously" is a line-break hyphen). It supports what the review attaches to it, with one wording correction: the "well established" phrase applies to the dimensionality scaling of Förster-like transfer in general, and the d^-4 for a 2D array is stated as the result of integrating that scaling, not as "established" in itself. The synthesis and E-02 were reworded to say so (correction 3); the Phase 1 and Gaudreau reference-file wording (the ladder described as a well established scaling) is accurate and was left. The source is about graphene; the review says so.
- **C-002, arXiv:2201.12117v1 (Cao).** Re-opened. The recorded quotation is verbatim: "for far-field transfer, the donor-acceptor coupling can be taken independent of the molecular index" (Sec. II, after Eq. 5). The source gives k = N_A,coh N_D,coh k_inc for partial coherence (case iii) and treats vibrational transfer in cavities; it has no near-field plane geometry. This supports the review's "supports in part" and its E-04 statement. Only the arXiv preprint was read; the published version may differ.

## 2. Numbers

Inputs from SI Eq. 14, 15 (pp. 45-46): ρ_A = 0.038 nm^-2, J = 3.57 × 10^15, n = 1.4, ΦD = 0.94, τD = 207 ps, z = 3.9 nm, constant 8.77 × 10^-11.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-06, I-3: k_ET | 4.77 × 10^10 s^-1 | 4.77 × 10^10 | 8.77e-11 × 0.038 × (0.94/207e-12) × 3.57e15 / 1.4^4 × π/(4 × 3.9^4) = 4.775e10 | yes |
| k_D | 4.83 × 10^9 s^-1 | 4.83 × 10^9 | 1/207 ps | yes |
| k_ET/k_D, E | 9.9; 0.908 | 9.88; 0.908 | 4.775e10 / 4.831e9; 9.88/10.88 | yes |
| ρ_A (D-05) | 0.0376 | 0.0376 | 1/(2.0 × 0.7) = 0.714; / 19 | yes |
| z (D-04) | 3.87 nm | 3.87 | (8.9 - 2.7)/2 = 3.1; + 0.767 | yes |
| z sensitivity (D-04, D-06, I-2) | z = 3.0, 3.9, 5.2, 5.7, 7.0, 10: E = 97, 91, 76, 68, 49, 19% | 96.6, 90.8, 75.8, 68.4, 48.8, 18.6% | k ∝ z^-4 from the 3.9 nm value; E = k/(k + k_D) | yes |
| ρ_A halved; ρ_A × 0.75; z = 5.2 with ρ_A halved | 83; 88; 61% | 83.2; 88.1; 61.0% | same | yes |
| J × 3; J / 3 | 97; 77% | 96.7; 76.7% | same | yes |
| n = 1.33; 1.45 | +23%; -13% in k_ET | +22.8%; -13.1% | (1.4/n)^4 | yes |
| z for the measured E | 5.0 nm (78%); 6.6 nm (55%) | 5.04; 6.58 | 3.9 × (k_ET / (E/(1-E) k_D))^(1/4) | yes |
| Far face contribution (D-05) | (3.9/12.8)^4 = 0.9% | 0.86% | 3.9 + 8.9 = 12.8 nm | yes |
| Implied rates (D-06, I-3) | 0.6 × 10^10 (lifetime); 1.5-1.8 × 10^10 (quenching); 2.1 × 10^10 (sensitization) | 0.588; 1.45-1.82; 2.06 × 10^10 | k = E/(1-E) × k_D for E = 54.9; 75-79; 81%. Lifetime: 1/93.3 ps - 1/206.9 ps = 5.88e9 | yes |
| Prediction/measured rates | 8, 3, 2.3 times | 8.1; 2.6-3.3; 2.3 | 4.775e10 / each | yes |
| C-06: lifetime efficiency | 54.9 ± 1.1% | 54.91 ± 1.10% | 1 - 93.3/206.9; error sqrt((2.2/206.9)^2 + (93.3 × 1.2/206.9^2)^2) = 0.0110 | yes (formal fit errors only) |
| D-01: ΦD, ΦA | 0.945; 0.695 | 0.9451; 0.6947 | (1.29/1.32)(1.333/1.329)^2(0.0307/0.0297) × 0.93; (4.93/6.94)(1.406/1.361)^2(0.0292/0.0290) × 0.91 | yes |
| C-03: QY-corrected sensitization | 80-81% from 75-76% | 80.3% (75%), 81.2% (76%) | (r/0.695)/(r/0.695 + 1/0.945), r = E/(1-E) | yes |
| Quenching read from Fig. 3e (B-04, section 4) | 43, 57, 67, 78% | 43.0, 56.8, 66.7, 78.4% | Re-read from the render (page 8): y = 0 at pixel 1260, 150 at 560 (4.67 px per 10^4 cps); peaks at pixel 440 (grey, 176), 792 (red, 100), 906 (blue, 76), 987 (green, 58.5), 1083 (purple, 38); 1 - I/I0 | yes (± about 1 point) |
| B-04: E/(1-E) per acceptor | constant within about 15% | 67.9, 83.5, 89.3, 67.4 (× 10^-3 normalised); mean 77, spread -13% / +16% | E/(1-E) × ratio (90, 63, 44, 19) from the read E | yes |
| A-03: mass error | 0.13 ppm | 0.126 ppm | (794.4207 - 794.4206)/794.42 | yes |
| A-08: mass balance | 1:84 to 1:24; recovery below about 80% | 1:84.6 to 1:24.2; 78% | TDBC 88 µL × 1.29 mM = 113.5 nmol in 720 µL, 700 µL used = 110.4 nmol; ATTO 590 200 µL × 0.274 mM = 54.8 nmol in 420 µL, 10-35 µL = 1.30-4.57 nmol; 19/24.2 = 0.78 | yes |
| A-08: intercept uncertainty | 25% and 63% | 24.6%; 62.8% | 0.00136/0.00552; 0.00162/0.00258 | yes |
| B-03: reabsorption | order of 1% | 0.8% (about 1.8% as absorptance) | A = 1e5 × 8e-6 M × 0.01 cm = 0.008 | yes (the extinction is the review's own speculative value, as stated) |
| E-01, E-02: algebra | zero; π/(4z^4) | 4π²/z² (1/3 - 2/3 + 1/3) = 0; π/12 + π/6 = π/4 | symbolic, by hand | yes |

Not recomputed: the extinction behind J (not available), and the pixel read of Fig. 4 and the S10 decay (no Major finding rests on them).

## 3. Quotations

- All 36 claim texts in `claims.json` match `paper.txt` exactly (`build_claims.py`: 36 exact, 0 as words only, 0 not found).
- Every quotation of 4 or more words in phases 1 to 6 was matched against `paper.txt` after normalising case, punctuation and line-break hyphens: 115 candidates, 20 not matched. All 20 were examined: most are artefacts of the quote-pairing (text between two quotations taken as one), and the genuine ones were checked by hand against the paper text and found verbatim, with the sentence broken across a line or page ("outer silica network ... Si-O-Si", p. 5; "does not explicitly account for ...", p. 12; "possible turnover in between near-field and far-field", p. 11; "was initially proposed as a numerical approach ...", pp. 10-11; "essentially the classical energy transfer rate law between two parallel planes", SI p. 43). The two outside-source quotations were checked against the opened texts (section 1). One phrase in group_A ("unchanged from the uncoated aggregate") is the review's own wording, not a quotation of the paper. No quotation was mislocated among those checked.
- Not matched mechanically and not checked further: none that belong to Major findings.

## 4. Consistency

Verdict, severity, confidence and tier of all 36 claims were compared between the scrutiny blocks (which `claims.json` is built from), the registry and the synthesis Appendix A by script: no differences. The only change is the one in the defence pass (E-04, in the block, in Appendix A, in the minor list and in `claims.json`). The headline claims in the synthesis (section 9) are the 10 that `claims.json` marks headline. `build_claims.py`: 0 problems, 0 warnings after the repair; verdicts 20 / 14 / 1 / 0 / 1; severities 20 none, 10 Minor, 6 Major.

## 5. Defence pass

Rule applied: headline claims judged Partially Supported are Major by the rubric's headline rule (a narrower form stands), so a headline claim leaves Major only if its verdict is raised; `build_claims.py` enforces this.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (headline) | The shell is grown first and the conjugate is grafted to its surface after (p. 5: condensation "with silanol groups present at the surface of the silica shell"), so the acceptor is at least a shell thickness from the donor plane; "enabling" describes the design, and the paper says "estimated" (p. 6, Fig. 2 caption, abstract). | Yes: A-02 gives the construction of 3.9 nm, the "outer silica network" at a range of depths, one separation only. The reply fixes a lower bound, not a narrow or tunable separation. | none (verdict stays Partially Supported, Major by the headline rule) | Not a lowering. The abstract's "defined" and the conclusion's "controlled ... separation" (p. 12) are not backed by more than one shell (pp. 5-6, Fig. 2e, f) |
| A-04 (headline) | LC-MS shows the amide-silane conjugate (SI Figs. S1-S4); unbound species were removed by 100 kDa filtration (pp. 14-15); loading rose with the volume of conjugate added. | Yes (A-04, I-1): sheets are retained by the filter whether the dye is bonded or adsorbed; the monotonic uptake is consistent with either; the acceptor-only control (p. 9, Fig. 4 caption) is a PL reference, not a binding control. | none | Methods p. 14-15 (filtration, "to remove unbound ATTO 590-APTES"): removes free dye, does not distinguish bonding from adsorption |
| D-04 | z is labelled "estimated" and "effective" (p. 6; abstract "estimated structural parameters"); the surface-grafted dye sits at least one shell away; a range of about 4-5 nm gives E = 91-76%, consistent with the measured 75-81%. | Yes: the sensitivity and the half-thickness and chromophore-offset omissions are in D-04 and D-06. | none (stays Major): if the review is right the headline 91% (D-06) must be narrowed to a range, which is what the Major test asks | p. 6 and Fig. 2 caption state the estimate; they do not give a range or carry it into the 91% (p. 12, abstract), so the caveat is not carried through |
| D-06 (headline) | The 91% is "an upper theoretical estimate" because the calculation ignores the coherence reduction (p. 12); the measured values (55-81%) are all below it, as expected; the arithmetic is correct. | Yes (D-06, D-07, I-3): the "upper estimate" statement covers the coherence factor only, not the other inputs; the abstract omits it; the sensitivity is 50-97%; the rates differ by 2-8 times. D-07 wording tightened in Phase 7: the z and ρ_A arguments point towards an overestimate, and the J argument rests on a speculative extinction. | none (Partially Supported, Major by the headline rule) | p. 12 states the upper-estimate caveat; the abstract's "theoretical energy-transfer efficiency of approximately 91%" does not |
| E-04 | The claim is hedged ("a possible turnover", p. 11; "can exhibit a turnover", p. 12); the regime scalings are argued from the reduced terminal charge (p. 11) with the infinite-coherence limit derived (SI 7.2, Eq. 5); the quantitative result is explicitly regime (2) and idealized (p. 12). | Partly: the review notes the SI derives two limits, but rated Major on the ground that the regimes decide whether the 91% applies. That applicability is carried by D-06. | severity lowered (Major to Minor); verdict stays Partially Supported | p. 11 ("possible turnover"), p. 12 ("can exhibit a turnover", "does not explicitly account for the coherence-dependent reduction"), SI 7.2 Eq. 5: no experimental conclusion or number uses regimes (3) and (4); the z^-4 law and the 91% rest on regime (2) (SI Eq. 7, 14), so every conclusion stands as written once the regimes are marked as argued, not derived |
| F-01 (headline) | The loading dependence of the quenching follows the model's ρ_A scaling (Fig. 3e), and the measured efficiencies are of the order of the calculation, so the system is a test the model could have failed. | Yes (F-01 (ii)-(iii)): ρ_A proportionality holds for any Förster-type transfer; one separation; the "upper estimate" status makes all lower values consistent. | none | None found: the paper gives one separation (p. 6) and one model comparison (p. 12) |
| F-02 (headline) | Efficient quenching at 1 acceptor per 19 donors shows that excitation delocalized over the sheet is captured; "modular" refers to the design with a surface that can take other species. | Not fully: the review noted no transport measurement but did not address the quenching-at-low-loading argument. Answered with evidence in Phase 7 (added to F-02 and to I-4): with ρ_A = 0.038 nm^-2, one acceptor per 26 nm² (spacing about 5 nm) and z = 3.9 nm, every donor is within a few nanometres of an acceptor, and the paper's own model (SI 7.4, Eq. 6-14) uses direct donor-to-plane coupling with no in-plane migration. | answered with evidence; verdict and severity unchanged | SI 7.3-7.4 (rate from direct coupling, no migration term); p. 12 conclusion has no transport data |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Four outside sources named in the text (refs. 33, 47, 48, 30) had no entry in the sources table | Added as C-010 to C-013 (unverified) to `citations.json`, to synthesis Appendix B and to section 6 | citations.json, 06_synthesis.md | none | no |
| 2 | E-04 rated Major although it is hedged in the paper and no conclusion or number rests on regimes (3) and (4) | Severity lowered to Minor (see section 5). I-4 removed from Major section 3.2, I-5 renumbered I-4, minor list, Appendix A and section 8 references updated; "seven" Major changed to "six" | 03_scrutiny/group_E.md, 06_synthesis.md, claims.json | E-04 | no (severity only) |
| 3 | Gaudreau et al. described as calling the d^-4 point-plane law "well established"; the source says this of the general dimensionality scaling and gives d^-4 for a 2D array as its result | Reworded in E-02, the synthesis section 2 and the references list | 03_scrutiny/group_E.md, 06_synthesis.md | E-02 (no change of verdict) | no |
| 4 | D-07 said J "may be too low, which lowers it", which reads as the wrong direction, and the synthesis called the input uncertainties "opposing" although the J side rests on a speculative extinction value | Rewrote D-07's sentence and I-3 (iv): the z and ρ_A arguments point towards an overestimate; the J argument is speculative; an upper bound is still not shown | 03_scrutiny/group_D.md, 06_synthesis.md | D-07, D-06 (no change) | no |
| 5 | F-02 did not address the argument that quenching at low loading implies transport | Added the donor-to-acceptor distance calculation | 03_scrutiny/group_F.md, 06_synthesis.md | F-02 (no change) | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source has status corrected or removed; the C-012 year difference is a print-year against online-year difference and no source was misattributed). The text "seven" Major, "I-5" and E-04 as Major were searched for and no longer appear.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-003 (ref. 23): bare-sheet thickness 2.7 nm and D = 0.7 nm, the bare-versus-encapsulated comparison behind A-01; A-01, D-03, D-04 and D-05 carry the mark.
- C-004 (ref. 32) and C-005 (ref. 49): the 1D vanishing-coupling statement and the distributed-dipole basis (E-01, E-03, E-04); verdicts rest on the recomputed algebra.
- C-006 to C-008: checklist benchmarks for FRET controls, quantum-yield practice and the distance ruler; no verdict rests on them.
- C-009 (Kuhn), C-010 to C-013: named only as pointers or as the sources of reference values (QY 0.91 and 0.93, D-01); not opened.
- No Critical severity and no Contradicted verdict exists, so none rests on an unverified source.
