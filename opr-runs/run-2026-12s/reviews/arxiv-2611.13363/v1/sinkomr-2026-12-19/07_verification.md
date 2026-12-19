# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the review folder but not the reasoning that produced them)
Web access: yes (arXiv, Crossref and arXiv API reachable; AIP, Wiley, OSTI and Europe PMC hosts refused the connection, so no full text of [40], [6], [18] could be opened)

## 1. Sources

Every outside source cited in files 00 to 06 was collected by searching the files (paper reference numbers and C-ids). Four were missing from `citations.json` and were added: C-014 ([33] Klein), C-015 ([32] Vinson), C-016 ([19] Xing, correction notice on its record), C-017 ([41] Mozafari, listed but never cited by the paper). `verify_citations.py` was run on all 17 entries (see section 7). Every source on which a Major finding or the Contradicted verdict rests was opened or re-opened by me: C-001, C-002, C-003, C-004 (full text, re-fetched from arXiv and the recorded quotations located in the text), C-013 (full text, new), and C-006, C-007, C-008 at abstract level only (full text refused). No source was found to be misattributed, unsupported or nonexistent.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Li et al., J. Chem. Phys. 152, 171101 (2020) [40] | abstract (Crossref record; repository and publisher full text refused) | valid at abstract level; full text could not be opened | none | kept; E-06 stays Unsupported (not Contradicted); the review already states that the measurement temperature is not given, so the 300 K value applies only if the paper's sample was at room temperature |
| C-007 | Kim et al., Appl. Phys. Lett. 116, 201109 (2020) [6] | abstract (Crossref record; publisher refused) | valid at abstract level; full text could not be opened | none | kept as an alternative explanation only; note added that the abstract gives ≈20 ps effective lifetimes at the densities studied there, so applying the cubic law at ≈1 pair per cell is the review's extrapolation |
| C-008 | Lee et al., Adv. Mater. 31, 1903209 (2019) [18] | abstract (Crossref record) | valid at abstract level; mode frequencies not checked | none | kept; F-01 does not rest on it; F-03 stays Low confidence |
| C-009 | Zhong et al. (2018) [5] | metadata | could not open | none | stays unverified; B-01 rests on [17] and now also [24], not on [5] |
| C-010 | Stevens, Kuhl, Merlin (2002) [38] | metadata | could not open | none | stays unverified; the DECP/ISRS phase criterion is recalled, as F-04 says |
| C-011 | Zong et al. (2023) [27] | metadata | could not open | none | stays unverified; A-04 is Supported on the paper's own description of the technique |
| C-012 | Zeiger et al. (1992) [37] | metadata | could not open | none | stays unverified; as C-010 |
| C-016 | Xing et al. (2022) [19] | metadata | could not open | none | stays unverified; no claim rests on it |
| C-017 | Mozafari, Stafström (2013) [41] | metadata | could not open | none | stays unverified; no claim rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-013, C-014, C-015 (8 sources, opened and confirmed); C-006, C-007, C-008 valid at abstract level (3 sources). Quotations recorded for C-001 to C-008, C-013 to C-015 were each located in the text of the source as opened by me (C-005, C-006, C-007, C-008 in the abstract or Crossref record; C-005 only that it concerns Ir and Re L-edges: the statement that [36] says nothing about Se 3d rests on the abstract). Points checked against the opened sources: [17] gap 1.6 eV, 1.5 ps redshift, saturation at 0.45–1.8 × 10^18 cm^-3, "quasi-flat electronic bands"; [39] "not through a pure displacive excitation, but has a weak dependence upon carrier relaxation", phase variation 0.05π rad, 6.4(5) fs response; [35] blue shift "almost uniquely due to the reduction of the exciton binding energy", ≈4 meV renormalisation, no statement of gap shrinkage by screening in the ZnO text; [34] "known as state filling" and the same sentence's "band gap renormalization"; [24] VBM at Γ and CBM at T2, PBE gap ≈1.1 eV against ≈1.6 eV; [33] state filling by changing band occupations.

## 2. Numbers

Recomputed with the calculation shown. Values read from images were measured on the extracted images with axis ticks located by pixel (Fig. 4a: 0 ps at x = 196.5 px, 0.5 ps at 307.5, 1 ps at 419, 1.5 ps at 530, i.e. 222.4 px/ps).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-01, I-3: period of the dashed fit in Fig. 4a | 0.55 ± 0.03 ps (≈1.8 THz) | 0.56 ps (1.79 THz) | red-pixel centre line, parabola fits near each extremum: maxima 0.041, 0.602, 1.166, 1.725 ps, spacing 0.561, 0.564, 0.559 ps; minima 0.327, 0.885, 1.446 ps, spacing 0.558, 0.561 ps; 1/0.56 ps = 1.79 THz | yes |
| F-01: stated period, rounding | 1/0.27 ps ≈ 3.7 THz; 1/3.6 THz = 0.278 ps | same | 1/0.27 = 3.70; 1/3.6 = 0.2778 | yes |
| F-01: cycles expected | ≈7 for 270 fs, four maxima shown | 7.0 expected; 3.4 cycles (four maxima) in the fitted range 0 to 1.9 ps | 1.9/0.27 = 7.0; 1.9/0.56 = 3.4 | yes |
| F-01 (added in Phase 7): does the data carry 3.6 THz? | not stated before | amplitude ≈1.1 × 10^-4 at 1.8 THz, ≈0.3 × 10^-4 at 3.6 THz | 26 data points (0.07 to 1.83 ps) read from the figure, quadratic background removed, least-squares sinusoid at each frequency; residual scatter 0.65 and 0.98 × 10^-4; the raw spectrum of the residual peaks at 1.75–2.0 THz (≈1.0 × 10^-4) and is ≈0.3 × 10^-4 at 3.5 THz | adds to the review; verdict unchanged |
| F-04, I-3: phase error from half a step | 45° at 3.6 THz (23° at 0.55 ps) | 45.4° (22.5°) | 360 × 0.035/0.2778 = 45.4; 360 × 0.035/0.56 = 22.5 | yes |
| F-04: fit phase at t0 (not in the review) | – | the fit's first maximum is at 0.041 ps, i.e. 26° from a cosine for the 0.56 ps period | 360 × 0.041/0.56 = 26° | informational; supports "starts near a maximum" and does not remove the t0 and response-function problem |
| F-08: oscillation significance | ≈8σ | ≈6σ for the least-squares amplitude, ≈8σ for the half peak-to-peak; changed to "6–8σ" | σ_A = 0.7 × 10^-4 × √(2/27) = 0.19 × 10^-4; 1.1/0.19 = 5.8; 1.5/0.19 = 7.9 | partly (text corrected) |
| F-02, I-3: FFT point heights in Fig. 4b | 6.1 THz ≈0.85, 5.1 THz ≈0.77, 1.5 THz ≈0.62 of the 3.5 THz point | 0.85, 0.77, 0.62 | blue-fill pixel heights above baseline y = 875: 3.48 THz 199 px; 6.04 THz 170; 5.02 THz 154; 1.53 THz 124; ratios 170/199 = 0.854, 154/199 = 0.774, 124/199 = 0.623 | yes |
| F-02: FFT resolution | ≈0.43 THz | 0.43 THz | 1/2.35 ps (trace −0.45 to 1.9 ps) | yes |
| C-07, I-4: SVD component 1 shape (Fig. S2a) | ratio of heights at ≈45.2 and ≈46.3 eV ≈0.86 at all four delays | 0.859, 0.859, 0.858, 0.859 | peaks at 45.19 and 46.30 eV (1.5 ps curve 45.17 and 46.14 eV); values 9.44/10.99, 8.40/9.77, 7.67/8.94, 5.84/6.80 (× 10^-4) | yes (shape is identical, as a rank-one component must be) |
| C-05, C-08, E-05, G-01, I-1, I-4: electron/BGR components relative to component 1 | ≈5% | ≈5–8% | +5.6 × 10^-5 at 44.7 eV and −8.4 × 10^-5 at 46.5 eV (Fig. S2b) against 1.10 × 10^-3: 0.051 and 0.076 | partly: "≈5%" understated the negative feature; changed to "≈5–8%" everywhere |
| C-05, I-1 (added): 48 eV dip in component 1 | not stated before | −2.37, −2.09, −1.91, −1.46 × 10^-4 at 0.07, 0.35, 0.90, 1.5 ps, all at 47.97 eV; ratio to the 46.3 eV peak −0.216, −0.214, −0.214, −0.215; fall by 38% | (2.37 − 1.46)/2.37 = 0.38 | adds to the review; contradicts the paper's p. 5 "does not … experience a decrease in amplitude" |
| A-02, I-1: carriers per cell | ≈1.2 | 1.22 | 4.1 × 10^21 cm^-3 × (6.67 × 10^-8 cm)^3 = 4.1 × 10^21 × 2.967 × 10^-22 | yes |
| A-02, I-1: ratio to polaron saturation | ≈2,000–9,000 | 2.3 × 10^3 to 9.1 × 10^3 | 4.1 × 10^21/1.8 × 10^18 = 2,278; 4.1 × 10^21/0.45 × 10^18 = 9,111 | yes |
| E-01, E-03, I-2: cutoff difference | 3.1 − 2.5 = 0.6 eV | 0.6 eV | as written; paper says 0.6 eV (p. 9) | yes |
| C-06: peak separation | 46.3 − 44.9 = 1.4 eV against the quoted 0.4 eV | 1.4 eV | read from Fig. 2b | yes |
| C-02: lower peak mismatch | ≈0.9 eV | 0.9 eV | 44.9 − 44.0; theory curve in Fig. 2b has its minimum at 44.9 | yes |
| D-04, E-05, I-1: Se electron trace decay | ≈48% (about half) | 46% | trace minimum ≈ −2.55 × 10^-4, fitted plateau ≈ −1.37 × 10^-4 (Fig. 3d): (2.55 − 1.37)/2.55 = 0.46; reading ±0.3 × 10^-4 | yes within reading error |
| G-02: plateau fraction in Fig. 2d | ≈30% | 30% | 2.7/9.1 | yes |
| B-01: gap difference | 0.4 eV (33%) | 0.4 eV (33%) | 1.6 − 1.2 = 0.4; 0.4/1.2 = 0.333 | yes |
| E-05: widths of the top valence band and the lowest conduction group, Fig. 1c | ≈0.3–0.4 eV each | ≈0.4 eV each | VB top −0.75 to ≈ −1.15 eV; lowest CB group ≈0.45 to ≈0.85 eV; [40]'s abstract independently quotes "finite electronic bandwidths (300–400 meV)" | yes |
| (extra) fluence to density | not in the review | 44 nm effective absorption depth if all photons are absorbed | 9 × 10^-3 J/cm² ÷ (3.1 × 1.602 × 10^-19 J) = 1.81 × 10^16 cm^-2; ÷ 4.1 × 10^21 cm^-3 = 4.4 × 10^-6 cm | plausible; not used |

Fig. 4a, what I measure: the dashed red fit has four maxima in 0 to 1.9 ps and a period of 0.56 ps (1.8 THz), not 0.27 ps; the data points show the same slow modulation (maxima at ≈0.21, 0.64, 1.19, 1.69 ps), with a faster excursion only between 0.21 and 0.35 ps. SVD component 1 (Fig. S2a): the four curves are scaled copies of one spectrum (identical to ±0.001 in the 45.2/46.3 eV ratio), so a line-shape change cannot be carried by this component, and it also contains the negative feature at 47.97 eV.

## 3. Quotations

All 40 claim texts match the paper text exactly (`build_claims.py`: 40 exact, 0 words only, 0 not found). I also located each claim text page by page in the PDF text. Two locations were wrong: C-07 and C-08 are on p. 7, not p. 6 (registry, blocks and `claims.json` corrected); C-05 starts at the foot of p. 6 and its sentence sits on p. 7 ("pp. 6–7" kept). Quotations inside the Major blocks and the synthesis were matched mechanically. One was not verbatim and was corrected: "hot hole migration towards Γ" (E-03) is now the paper's "hot holes migrate from the initial photoexcited states towards the Γ point" (p. 9). Quotations not matched by the plain search but checked by hand: those containing an ellipsis ("the Γ point at the top of the VB … has increasing contributions from Se atoms", "the net effect … is equivalent to hot hole transfer"), correct elisions of the paper's wording; quotations from outside sources (checked against the sources, section 1); headings and short labels in quotation marks that are the review's own words (for example "No resolved electron relaxation"). The Phase 7 additions quote the paper verbatim ("does not shift spectrally or experience a decrease in amplitude", p. 5; "The positive signal at ~45 eV shifts to higher energies (blueshift) with concomitant decreases in amplitude", p. 5; "well described by BSE theory modeling hole thermalization", p. 7).

## 4. Consistency

Verdict, severity and confidence were compared for all 40 claims between the scrutiny blocks, `claims.json` and Appendix A of the synthesis, and the six headline claims between the registry and section 9: no claim differed before my changes. The changes I made (C-07 severity, B-02 confidence) were made in the block, in Appendix A and in `claims.json` (rebuilt with `build_claims.py --write`). The synthesis summary count ("14 claims are Major") was updated to 13. Group summary lines (verdict counts) are unaffected, since no verdict changed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 | "Minimal electron thermalization is observed spectrally": the 47.8 eV dip "does not shift spectrally or experience a decrease in amplitude" (p. 5) and SI p. 19 "very minimal electron thermalization is observed spectrally, as supported by BSE theory"; the cutoffs are phenomenological and so stated (p. 6) | partly (the review argued sensitivity but not this sentence) | answered with evidence; severity kept Major because the finding narrows the premise of headline E-05 | the dip sits in SVD component 1 at a fixed 47.97 eV and falls by 38% between 0.07 and 1.5 ps (Fig. S2a), so neither part of the p. 5 sentence is borne out; a rank-one component cannot shift |
| C-07 | The thermalization conclusion does not need the SVD: Fig. 2b and the BSE of Fig. 2c show a line-shape change; component 1 is the hole state-filling spectrum and its decay | partly | severity lowered Major → Minor | p. 5 "The positive signal at ~45 eV shifts to higher energies (blueshift) with concomitant decreases in amplitude" and p. 7 "well described by BSE theory modeling hole thermalization", Figs. 2a–2c: the hole-thermalization conclusion stands without the SVD sentence, which needs rewording only; the SVD as a decomposition is carried by G-01 and C-08 |
| C-08 | SI Note 3 (p. 17): "the band gap renormalization shift is not observed with less than three components"; the mechanism cites [35] (p. 7) | yes (C-08 block, [35] opened) | none | SI p. 17 shows that a third component is needed, not that it is gap renormalisation; its sign (negative at 46.5 eV in Fig. S2b, a positive band in Fig. 2a) and the state-filling peak at ≈46 eV in Fig. 2c remain unreconciled, and [35] reports a blue shift |
| E-03 | The paper words it as an effective description: "The net effect of hot hole thermalization is equivalent to hot hole transfer from Re to Se atoms" (p. 9), supported by a 0.6 eV cutoff difference and the Se character rising toward Γ (Fig. 1c) | yes (E-03 block quotes it) | none | – |
| E-05 | The abstract says "infer"; p. 9 says the lack of Se thermalization "may arise from" flat CBs; both edges are best matched by a fixed electron cutoff (SI p. 19) | yes (strongest reading) | none (the hedge is not kept: p. 3 "confirm the existence of flat conduction bands", p. 11 "Our consensus") | – |
| E-06 | "suggesting", and the DFT bands of Fig. 1c | yes | none | – |
| E-07 | The title's "transport" and "localization" describe hot-hole redistribution and unresolved electron relaxation, as p. 9 and p. 11 say | yes (strongest reading) | none | – |
| F-01 | Fig. 4b: the FFT of the same trace peaks at 3.5 THz, so 3.6 THz is the measured frequency | no (F-02 notes the peak, F-01 did not use it as a reply) | answered with evidence; verdict kept | the data points read from Fig. 4a carry ≈1.1 × 10^-4 at 1.8 THz and ≈0.3 × 10^-4 at 3.6 THz, and the plotted fit has a 0.56 ps period; Fig. 4b is not reproduced by the trace and fit it accompanies, and the paper does not say what was transformed. A plotting error in the dashed fit alone is not supported either (the data share the slow modulation). Confidence stays Medium: the data were read from an image |
| F-04 | The fit starts at a maximum at t0: "cosine character at t0" (p. 10), the standard DECP criterion [37,38] | yes (F-04 block) | none | the fit's first maximum is at 0.041 ps (26° from a cosine at 0.56 ps), but the rise time (≈0.14 ps), t0 uncertainty and step (0.07 ps) are not given, and [39] finds the phase weakly carrier-dependent; "suggests" (p. 10) is not kept in the abstract |
| F-05 | The positive absorption signal is the hole state-filling band, and [39] supports hole coupling | yes | none | – |
| F-06 | "Mechanistically, this can be understood as" (p. 10) is a proposal, not a finding | yes | none (the proposal is stated as a finding on p. 11: "We further find that hole transport from Re to Se atoms displacively excites coherent cluster twisting phonons") | – |
| F-08 (headline) | The modulation is visible, has a cosine phase and sits in the hole window | yes | none | – |
| G-01 (headline) | The SVD yields hole, electron and BGR components; the phonon is in a separate trace; SI p. 17 states that components 2 and 3 are an order of magnitude weaker | yes | none; evidence added that component 1 also holds the electron dip | SI p. 17 states the weakness; the abstract's "decomposition" is not narrowed accordingly |
| G-02 (headline) | The signal at both edges evolves on ≈1 ps, so charge dynamics dominate; the phonon is a ≈15% modulation | yes | none | – |

Severity re-rating on the rubric's tests alone (as if the given ratings had not been seen): no Critical finding; all other Major findings were kept except C-07. The 13 Major findings each narrow a headline claim (E-03, E-05, E-07, F-08, G-01, G-02) or the premise or evidence of one, and the headline claims survive in the narrower forms stated in the blocks.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-07 and C-08 located on p. 6; they are on p. 7 | locations and basis lines corrected | 02_claims_registry.md, 03_scrutiny/group_C.md, claims.json | C-07, C-08 | no |
| 2 | "≈5%" for components 2+3 relative to component 1 understated the negative feature (−8.4 × 10^-5 against 1.1 × 10^-3 = 0.076) | "≈5–8%" | group_C.md, group_E.md, group_G.md, 05_methods.md, 06_synthesis.md | C-05, C-08, E-05, G-01 | no |
| 3 | C-07 rated Major although the hole-thermalization conclusion stands on Figs. 2a–2c | severity Minor; defence passages named; evidence added that component 1 holds the 48 eV dip | group_C.md, claims.json, 06_synthesis.md (Appendix A, I-4 heading and text, section 4, summary count 14 → 13 Major) | C-07 | severity only (Major → Minor), verdict unchanged |
| 4 | C-05 did not engage with the paper's statement on the 47.8 eV dip | statement quoted and tested against Fig. S2a; paragraph added to I-1 | group_C.md, 06_synthesis.md | C-05, E-05 | no |
| 5 | F-01 did not answer the Fig. 4b reply | re-measurement and data check added | group_F.md, 06_synthesis.md (I-3) | F-01 | no (stays Contradicted) |
| 6 | F-05 and I-3 said the 45.9–46.3 eV window "is the one assigned" to band-gap renormalisation; the assigned feature is at ≈46.5 eV | "lies next to the ≈46.5 eV feature" | group_F.md, 06_synthesis.md | F-05 | no |
| 7 | F-04 and I-3 left out that [39] finds the phase dependence small (0.05π rad) and "weak" | qualifier added | group_F.md, 06_synthesis.md | F-04 | no |
| 8 | F-08 "≈8σ" used the peak-to-peak half amplitude | "6–8σ" with both calculations | group_F.md | F-08 | no |
| 9 | E-03 attributed "strong polaronic narrowing of the valence band at room temperature" to [17] and [40] together, and quoted "hot hole migration towards Γ" which is not the paper's wording | sentence split by source; verbatim quotation | group_E.md | E-03 | no |
| 10 | [24] and [33] were recorded as not opened | opened in Phase 7; B-02 now cites C-013 and its confidence is High (the paper's Fig. 1c and the full text of [24] agree); B-01 and C-02 cite C-013 and C-014 | group_B.md, group_C.md, 06_synthesis.md, citations.json, claims.json | B-01, B-02, C-02 | confidence only (B-02 Medium → High) |
| 11 | Four cited sources had no entry in `citations.json` | C-014 to C-017 added | citations.json, 06_synthesis.md (Appendix B, section 6, Appendix C) | – | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked), no remaining "p. 6" for C-07 or C-08, no "14 claims are Major", and no "hot hole migration towards Γ".

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 [5] (B-01, only the paper's "measured and reported values"), C-010 [38] and C-012 [37] (F-04, the DECP/ISRS phase criterion, stated as recalled), C-011 [27] (A-04), C-016 [19] and C-017 [41] (no claim). Opened only at abstract level, with the statements that rest on them: C-006 [40] (E-06 and the temperature caveat in I-1), C-007 [6] (the Auger alternative in I-1 and I-2), C-008 [18] (F-03, Low confidence), C-005 [36] (D-02), C-015 [32] (C-02). Neither the Contradicted verdict (F-01, which rests on Fig. 4a) nor any Critical finding (none) rests on an unverified source.

`verify_citations.py` on `citations.json`: 17 records match (first author and year agree for all; title agrees for all except C-005, whose record title contains markup, compared by hand and agreeing; C-016's record carries a correction notice, recorded). `validate_review.py` on the folder: see the final report; `run.json` and `prompt.md` were not edited.
