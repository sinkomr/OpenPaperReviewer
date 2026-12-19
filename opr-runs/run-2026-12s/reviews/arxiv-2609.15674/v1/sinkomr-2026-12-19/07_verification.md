# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the paper text and the fetched sources, without the reasoning behind the review)
Web access: yes

## 1. Sources

Only sources whose result is error or could not open are listed; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Lo et al., arXiv:1411.1324 / Nat. Mater. 14, 490 (2015) | full text of the main article (supplement not obtained) | valid, with a record fix | other (the record lookup flagged year 2014 for the arXiv record against the 2015 journal year in the reference text) | reference text now gives both (arXiv 2014; Nat. Mater. 14, 490 (2015), doi:10.1038/nmat4250, Crossref record only for the journal version); the deformation-potential question still rests on C-003, not on this source |
| C-006 | Sumikura et al., Opt. Express 19, 25255 (2011) | metadata | could not open | — | stays unverified; used only in E-03 (Minor), where it carries no verdict |
| C-007 | Safonov, Davies, Lightowlers, Phys. Rev. B 54, 4409 (1996) | metadata | could not open | — | stays unverified; H-03 rests on C-002 |
| C-008 | JCGM 100:2008 | metadata | could not open | — | stays unverified; general benchmark in P-24 and Methods only |

Valid: C-002, C-003, C-004, C-005 (4 sources), and C-001 after the record fix. Records: `verify_citations.py` on `citations.json`: 8 matches, 0 mismatches (after the C-001 fix). Crossref also gives Physical Review B 113, 075203 (issued 2026-02-17) for C-003 and Nature Materials 14, 490–494 (2015) for Lo.

Sources I re-opened and read for the Major findings (not trusting the review's quotations):

- C-003 Vogl et al. (arXiv:2510.09252, full text): Table II reads Ξu = 17.41 ± 0.05 eV and Ξd + Ξu/3 − a = 1.39 ± 0.03 eV (P) against 2.0 eV with Ξu = 15.5 eV for Lo et al. (column "P0 → P0X, a"); Eq. (1) ΔE(D0→D0X) ≈ ΔEe + ΔEh; Eq. (6) electron shift (Ξd + Ξu/3)ε_a; Eq. (9) hole shift −aε_a, with ε_a = (s11 + 2s12)σ = Tr ε. The review's numbers are right.
- C-002 Loippo et al. (arXiv:2207.03290, full text): CZ FWHM "roughly 25 µeV", FZ 8 and 5 µeV; "for good signal-to-noise ratio it seems to be crucial to provide above bandgap light"; the simulation for a suspended Si film gives "completely flat profiles" of the strain components in the suspended parts, with a 10 µm gap. As the review says.
- C-004 Conti et al. (arXiv:2408.17382, full text): "D0 X photoconductive readout has been limited to bulk crystals or relatively large bulk doped devices (700 × 100 µm2 in area)". It supports the priority statement for electrical detection only; it also mentions SOI in the context of optical implantation-damage studies. As the review says.
- C-001 Lo et al. (lo.txt, main text): strain sensitivity quotation and "+2.4×10−6 (tensile)" biaxial strain are there; the supplement with the potentials is not, so the review's Medium confidence on the sign is right.
- C-005 Mansir et al.: abstract re-read through the arXiv API; hyperfine tuning under hydrostatic strain, as the review says.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 (1): shift per unit isotropic strain | −27.0 eV × ε | −27.01 eV × ε | 3 × (−3.2) − 17.41 = −27.01 eV | yes |
| D-02 (1): shifts for A, B, C | +165, +1688, +2701 µeV | +164.8, +1688.1, +2701.0 µeV | −27.01 eV × (−6.1×10^-6, −6.25×10^-5, −1.0×10^-4) | yes; they match the read peaks (A ≈162 in Fig. 2a, B ≈1650–1700, C ≈2630–2700) |
| D-02 (2): coefficient Ξd + Ξu/3 − a | 9.0 eV | 9.003 eV | 3.2 + 17.41/3 = 3.2 + 5.803 | yes |
| D-02 (2): ratio to Ref 17 | 6.5 | 6.48 | 9.003 / 1.39 | yes |
| D-02 (2): Ξd − a implied by Lo's re-analysis | −3.2 eV | −3.17 eV | 2.0 − 15.5/3 | yes (a − Ξd = +3.2 eV, opposite to the printed −3.2 eV) |
| D-02 (2): Ξd − a implied by Ref 17's own values | not stated before | −4.41 eV | 1.39 − 17.41/3 | added |
| D-02 (2): coefficient with Ref 17's sign | 2.6 eV; 1.39 eV | 2.60 eV; 1.39 eV | −3.2 + 5.803 | yes; ratio 9.0/2.6 = 3.5 |
| D-02 (2): strain needed for 1.7 meV in B | 2×10^-4 to 4×10^-4 | 2.18×10^-4 (K = 2.6 eV); 4.08×10^-4 (K = 1.39 eV) | 1700 µeV / (3K) per axis; reported 6.25×10^-5 | yes (3.5 and 6.5 times) |
| D-02: sign of the strain | "opposite sign; tensile needed" (derived from the sign of a − Ξd) | tensile needed, but for a different reason | Vogl Eqs. (1), (6), (9): ΔE = +(Ξd + Ξu/3 − a) Tr ε, positive coefficient for either sign of a − Ξd (|3.2| < 5.8 eV). With the paper's own 9.0 eV, ε = −6.25×10^-5 gives −1.69 meV (red), not the reported +1.7 meV | the conclusion stands, the derivation did not: **rewritten** in D-02, I-2 and Ref 17's file |
| D-02 (3): A overstated | factor 2.5 | 2.5 | 165 / (165 − 100) | yes (depends on the ≈100 µeV natural-Si line in Fig. 2a; Fig. 2a re-read: CZ ≈ 94–100, FZ ≈ 104 and ≈128 µeV) |
| C-01 / Fig. 2a (400 dpi, colour-masked trace) | A peak 165 ± 10; bulk peaks ≈100, 130; A width ≈120 | A peak 162 µeV, half-maximum width ≈113 µeV; CZ peak ≈94–100 µeV | pixel calibration on the axis ticks (0 and 200 µeV) | yes; shift of A relative to the bulk peaks ≈35–65 µeV, not ∼100. Fig. 3a/3c put the A model lines at ≈147 and ≈190 µeV (centre 168), consistent |
| C-02 / Fig. 2b, Fig. 4 | peaks 1700 and 2650–2700; envelopes ≈300–430 ± 60 for both | B peak 1644 (Fig. 2b), ≈1690 (Fig. 4a); C 2632 (Fig. 2b), ≈2700 (Fig. 4c). Envelope FWHM: B ≈367 (Fig. 2b), ≈390 (Fig. 4a); C ≈253 (Fig. 2b), ≈240 (Fig. 4c) | half-maximum above the baseline, masks on the traces and on the fitted curves | positions yes; **envelopes not as stated**: B ≈1.5 times C. Corrected in C-02, E-01, I-3 and 00_extraction.md; C-02 confidence lowered to Medium |
| C-02: ratios to bulk | 5, 5 (CZ), 17–28 (FZ), ≈12 envelope | 140/25 = 5.6, 120/25 = 4.8; 140/5 = 28, 120/8 = 15 (FZ range 15–28); envelope/plotted CZ ≈ 4–7 | arithmetic | partly: FZ range corrected to 15–28; "order of magnitude" is generous against CZ |
| C-03 areal densities | B ≈2×, C ≈20× of A | 2.0 and 20 | 1×10^12 / (5×10^15 cm^-3 × 10^-4 cm) = 2; 1×10^13 / 5×10^11 = 20 | yes |
| D-04: Eq. S5 as printed | doublet splitting 88 µeV | 88.3 µeV (eigenvalues ±44.2) | J = 3/2 matrices, d = −5.1 eV, ε12 = ε13 = ε23 = 2.5×10^-6, b-term zero (isotropic diagonal strain), sum over ordered pairs i≠j of (JiJj + JjJi) with d/√3 | yes |
| D-04: i<j sum | 44 µeV | 44.2 µeV | same, pairs i<j | yes; equals Fig. 3c: lines at ≈147 and ≈190 µeV = 43 µeV (re-read, not ≈42) |
| D-05: electron Zeeman at 257 mT | ≈30 µeV | 29.7 µeV | 1.9985 × 57.88 µeV/T × 0.257 T | yes |
| D-05: hole levels, B ∥ [100] | "about 30 µeV at most"; "spread ≲ 60 µeV" | ±29.9, ±6.4 µeV at 257 mT (±19.9, ±4.3 at 171 mT); extreme combinations span ≈ 2 × (29.9 + 14.9) ≈ 90 µeV at 257 mT, ≈60 µeV at 171 mT | μB (g1 Jz + g2 Jz³) B with g1 = 0.8, g2 = 0.24; initial electron level ±g μB B/2 | hole value yes, spread **not** (90, not ≤ 60 at 257 mT). Corrected in D-05. The conclusion holds (90 µeV below the 240–390 µeV envelope and similar to the 120 µeV component), verdict unchanged |
| F-01: Fourier content removed | 27 % at 0.003 and 7 % at 0.006 µeV^-1 | 0.267 and 0.071 | exp(−π Γ f), Γ = 140 µeV | yes |
| F-01: notch test on a 140 µeV Lorentzian | peak lowered by ≈20 %; width changed by tens of per cent | peak 0.74–0.76 of the original (windows of 3000–12000 µeV); apparent FWHM ≈244–254 µeV | numerical band-stop at 0.003–0.006 and 0.007–0.010 µeV^-1, hard edges | peak reduction is nearer 25 % (matches Fig. S1c); width change is larger than "tens of per cent" in this test; indicative only. Corrected in F-01 |
| F-01 / Fig. S1c (400 dpi, PDF p. 8) | peak ≈0.96 → ≈0.74, "about a quarter" | original peak 1.00 at ≈1648 µeV, filtered 0.75 at ≈1639 µeV (−25 %); crude half-width (baseline 0.2) 306 → 352 µeV | pixel read on the gray line and black points | yes; the filter lowers the peak by about a quarter and (crudely) widens it |
| F-02 | 222 µeV period → 734 µm; FSR 225 µeV for 725 µm | 734.1 µm; 225.0 µeV | L = 1.23984×10^6 µeV·µm / (2 × 3.8 × 222.2 µeV); FSR = 1.23984×10^6 / (2 × 3.8 × 725) | yes |
| A-01: layer averages | 1.25×10^17, 1.25×10^18 | 1.25×10^17, 1.25×10^18 cm^-3 | 10^12 / 80 nm, 10^13 / 80 nm | yes |

## 3. Quotations

- All 25 claim texts are verbatim in the paper's plain-text extraction (`build_claims.py --paper`: 25 exact, 0 not found).
- A script matched every quoted string of 25 characters or more in phases 0–6 against the paper text and the four fetched source texts (ignoring case, spaces and punctuation). Two-column sources can defeat the match, so the unmatched ones were checked by hand against the source text. Not verbatim, now fixed: Ref 13 "decays mostly via Auger recombination" (source: "The decay of the exciton happens mostly via Auger recombination"; group_H.md); Ref 13 "crucial for good signal-to-noise" (source: "for good signal-to-noise ratio it seems to be crucial to provide above bandgap light"; ref_13.md); Ref 14 "in bulk and SOI silicon samples" (source: "in bulk [24, 25] and SOI [26] silicon samples"; ref_14.md); a quoted paraphrase in A-01 (now unquoted). Matched by hand after the script missed them (column interleaving or table layout): Conti's priority sentence, Loippo's "completely flat profiles", Vogl's Table II row, Lo's strain-sensitivity sentence, the paper's "the extracted hydrostatic component depends on the assumed deformation potentials", Mansir's abstract sentence (arXiv API).
- Locations of the quotations in the Major findings (pp. 3, 4, 5, SI pp. 7 and 8) were checked against the PDF pages.
- Quotations in `citations.json` are within 40 words and were matched against the sources.
- Not matched mechanically and not checked further: none that belong to a Major finding.

## 4. Consistency

Verdict, severity and confidence agree between the scrutiny blocks, Appendix A of the synthesis and `claims.json` (rebuilt with `build_claims.py --write`: 15 Partially Supported, 10 Supported; 5 Major, 10 Minor, 10 none; 0 problems). One change made in this phase: C-02 confidence High → Medium (block, Appendix A, claims.json). Each Critical/Major claim id appears under one issue heading of the synthesis (B-03 and G-01 in I-1; D-02 and D-03 in I-2; E-01 in I-3).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| I-1 (B-03, G-01): shifted B and C lines not shown to be P D0X; "Auger readout remains functional" | The only resonance in this wavelength window in P-doped silicon is the P D0X line; the line sits 1.7–2.7 meV from it, within the meV-scale shifts known from strain (Ref 12: ~meV for stresses to 200 MPa); the same fabrication gives a clean D0X with the established model in A; the field data are consistent with the model (no change expected for widths of 240–390 µeV); the paper lists damage and impurities as contributors to the shift (p. 3), so it does not hide the issue; Auger decay is the accepted mechanism for any D0X, so detection "confirms" it. | Yes: B-03 lists the alternatives, treats the field data (D-05: not discriminating), estimates electric-field and heating alternatives, and states the narrower form that stands (A identified; resonances in B and C). G-01 separates identity, mechanism and signal quality. The review also says "plausibly P D0X". | none (Major kept: the 28Si-layer half of the headline claim B-03 rests on proximity and doping alone, the narrower form stands) | p. 3 lists possible causes of the shift but gives no test of the identity; Fig. 4 and p. 3 (field insensitivity) are predicted equally by the alternatives; no passage answers the objection |
| I-2 (D-02, D-03): strain values and sign | The paper says the absolute hydrostatic strain depends on the assumed potentials and that the sample comparison is unaffected (p. 4); the parameters are those of Ref 12, the model that Ref 17 confirms; the conclusions do not rest on the absolute strain; the zero-field offset assumption is stated in the sentence itself. | Yes in substance: the review accepts the ordering C > B > A and the stated caveat and says so; the point is the 3.5–6.5× magnitude gap, the sign and the isotope zero for A, which the caveat does not cover. The sign argument was derived through the wrong step (sign of a − Ξd) and is now derived from Ref 17's Eqs. (1), (6), (9). | none | p. 4 "We note that the extracted hydrostatic component depends on the assumed deformation potentials, whereas the comparison between the samples is unaffected" answers only the absolute magnitude, not the sign, the factor 3.5–6.5 against the cited work, or the "compressive … partially relaxed" labels; Major kept for D-02 (quantitative result of the strain model) and D-03 (blocked by D-02, with the dose confound). Headline claims are untouched, which is why neither is Critical |
| I-3 (E-01): broadening attributed to strain gradients | B is broader than C (envelope ≈1.5×, component limits 140 vs 120 µeV); B has a tenth of C's dose, so a doping or damage mechanism would give the opposite ordering; isotope broadening is excluded (E-02); bulk 28Si lines are narrow (Ref 17); the authors write "we attribute", not "we show", and the conclusion defers understanding to future work (p. 5). | Not fully before: the review said the envelopes "look alike" (wrong, B ≈ 1.5× C) and did not use the dose ordering. Now answered with evidence: the ordering counts against dose-driven mechanisms, but not against filtering, geometry-dependent heating or power broadening, and no power series or strain calculation is given. | answered with evidence (I-3, E-01 block and Appendix text rewritten); verdict Partially Supported unchanged; severity kept at Major | p. 5 "Future work should focus on understanding and mitigating the linewidth broadening" concedes the origin is open, and the abstract and summary do not state the attribution, but the results text (p. 3) offers the B/C difference as support; the method's headline rule (a Partially Supported headline claim is Major) applies, so the severity is not lowered |

Severity changes: none. Verdict changes: none. Confidence change: C-02 High → Medium (see Numbers).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Envelope widths of B and C read as ≈300–430 µeV and "alike" | Re-measured: B ≈370–390, C ≈240–250 µeV; E-01 argument rewritten (ordering counts against dose-driven broadening; heating, filtering and power not excluded) | 03_scrutiny/group_C.md, group_E.md, 00_extraction.md, 06_synthesis.md | C-02, E-01 | no (C-02 confidence → Medium) |
| 2 | Sign inference for the strain derived from the sign of a − Ξd, which does not change the sign of the coefficient | Sign now derived from Ref 17's Eqs. (1), (6), (9); magnitude paragraph kept (3.5–6.5×); Ref 17's own Ξd − a = −4.4 eV added | group_D.md (D-02), 06_synthesis.md (I-2, §6), 04_references/ref_17.md, 05_methods.md | D-02, D-03 | no |
| 3 | D-05 spread of the six lines "≲ 60 µeV" at 257 mT | ≈90 µeV at 257 mT, ≈60 µeV at 171 mT; conclusion unchanged | group_D.md | D-05 | no |
| 4 | F-01 numerical test: "about 20 %", "tens of per cent" | ≈25 % and ≈140 → 250 µeV (indicative), plus a crude Fig. S1c width read | group_F.md | F-01 | no |
| 5 | D-04: Fig. 3c splitting ≈42 µeV | ≈43 µeV; support from Ref 17's Eq. (10) normalisation added (C-003 in basis) | group_D.md, 06_synthesis.md | D-04 | no |
| 6 | Non-verbatim quotations of Refs 13 and 14 (H-01, ref_13, ref_14); quoted paraphrase in A-01 | Replaced by the exact source wording | group_H.md, 04_references/ref_13.md, ref_14.md, group_A.md | H-01 | no |
| 7 | C-02 FZ ratio "17–28" (120/8 = 15) and "order of magnitude" generous against CZ | 15–28; note added; confidence Medium | group_C.md, 06_synthesis.md (§4, Appendix A) | C-02 | no |
| 8 | Synthesis §4 attached the Ref 16 remark to G-02; Lo's record year (arXiv 2014 vs journal 2015) | Reworded to H-02; reference text gives both years | 06_synthesis.md, citations.json | H-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source ended with status removed; C-001's record fix and the quotation fixes are logged above).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 Sumikura (E-03, optical work on implanted thin silicon layers; E-03 is Minor and rests on C-002 and C-004), C-007 Safonov (H-03, which rests on C-002), C-008 JCGM 100 (checklist item P-24 and the uncertainty remark in Methods; no verdict). The Lo et al. supplement was not available (C-001 is confirmed for the main text only), so the sign of a − Ξd in the paper's source is inferred from Ref 17's Table II; D-02 and D-03 carry Medium confidence for that reason and no verdict is Contradicted or Critical.
