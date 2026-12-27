# Verification log

Done in a fresh context: yes (a separate agent that had the skill files and the review's output files but not the reasoning behind them)
Web access: yes (the MDPI host was not reachable; no other host was refused)

## 1. Sources

All 17 citations (C-001 to C-017) were collected from phases 1 to 6 and each has an entry in `citations.json`. Records were re-checked with `scripts/verify_citations.py`: 17 of 17 match on first author and year. No source was found to be misattributed, nonexistent or cited for something it contradicts, so no source is marked as an error. Sources whose result is "could not open" or "could not judge":

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Logvenov et al., Condens. Matter 8, 78 (2023) | abstract | could not open full text (MDPI host refused) | none | stays unverified; the E_L curve of Fig. 3b and the optimal-range statement are marked as unchecked; the Critical verdict on C-06 does not rest on it (basis: paper Fig. 3b and caption, C-001, C-009) |
| C-008 | Vasquez et al., Phys. Rev. B 55, 14623 (1997) | abstract (truncated) | could not judge | none | stays unverified; E-04 also rests on the opened C-001 and on C-007 |
| C-011 | Tadano et al., Phys. Rev. B 99, 155148 (2019) | abstract | could not judge | none | stays unverified; D-02 rests on the paper's own Fig. 4b, 4d |
| C-013 | Li et al., PNAS 116, 12156 (2019) | abstract | could not judge for the UHB label | none | stays unverified; B-05 rests on Fig. 2b |
| C-014 | Pompa et al., Physica C 184, 51 (1991) | metadata | could not open | none | stays unverified; F-05 rests on C-010 |
| C-015 | Okada and Kotani, JPSJ 58, 2578 (1989) | abstract (opened in Phase 7; the review had record only) | could not judge the 3d10L assignment | none | stays unverified |
| C-016 | Bianconi et al., Physica C 153-155, 1760 (1988) | metadata | could not open | none | stays unverified; a Cu L3 absorption paper, a loose fit for an XPS assignment, as the review says |

Valid (confirmed for what the review attaches to them): C-001 (full text, re-read and re-searched in Phase 7), C-003, C-004, C-005, C-006, C-007, C-009 (full text), C-010, C-012, C-017 (10 sources; abstract level except C-001 and C-009). For C-003, C-004 and C-005 the abstracts confirm the stated benchmark and not the use of La 3d as a proxy or the L'3 satellite, which the review does not claim they support. Phase 4 had left C-004 as "could not access"; the abstract does contain the pattern the review compares with, so it is confirmed for that use only.

Checks of what the review says about the full texts: (a) Valletta et al. (arXiv:2407.19069v1) contains neither "screening" (of core levels) nor "orbital" (apart from spin-orbit), nor Cu 2p, dichroism or photoemission: confirmed by text search. It gives omega_0 = 60 meV, V = 500 meV, 0.3 < L/d < 0.9 for d = 3 nm and Tc near 40 K at the maximum: confirmed. (b) Gozar et al. (arXiv:0810.1890): "confined within 2-3 nm from the interface" and "Delta-mu ~ 0.5 eV (ref. 24)": confirmed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | x = 0.252, 0.1485, 0.099, 0.0495 | same | 0.45 x (1 - L/d) | yes |
| A-04 | period 24.7 A (about 2.5 nm); SL-1 would be at 23.76 deg for 2.97 nm | 24.7 A; 23.76 deg | sin(13.4 deg) - sin(11.575 deg) = 0.2318 - 0.2007 = 0.0312; 1.5406 / (2 x 0.0312) = 24.7 A. For 29.7 A: sin(theta_-1) = 0.2318 - 1.5406 / 59.4 = 0.2059, 2 theta = 23.76 deg | yes |
| A-04 | fringe spacing 0.35 deg, stack about 26 nm | 25.9 nm | 1.5406 / (0.35 x pi/180 x cos 12.8 deg) = 259 A; the seven listed spacings average 0.35 deg | yes |
| C-02 | 0.5 eV x 0.45 = 0.22 eV | 0.225 eV | change of LCO fraction 0.89 - 0.44 = 0.45 | yes (but see correction 1: an upper-bound-style estimate) |
| C-04, C-02, I-2 | Delta-mu per unit x about 1.5, 1.9, 0.4 eV | 1.52, 1.92, 0.39 | 0.075 / 0.0495; 0.095 / 0.0495; 0.04 / 0.1035 | yes |
| C-06 | Delta-mu minus E_L = -0.045, +0.075, +0.045; 1.5, 2.5, 1.3 sigma | same | 0.21 - 0.255; 0.17 - 0.095; 0.075 - 0.03; divided by 0.03, 0.03, 0.035 | yes |
| E-04 | Feature H ratios 1 : 0.68 : 0.28 and LSCO-fraction ratios 1 : 0.49 : 0.24 | same | 0.095 : 0.065 : 0.027; (0.56, 0.33, 0.22 minus 0.11) = 0.45 : 0.22 : 0.11 | yes |
| F-01 | net L3 heights 13.8, 12.3, 9.3, 8.5 (E perp c less 3.9); 30 to 60% taller | 13.7, 12.3, 9.3, 8.5; 32 to 61% | 17.6 - 3.9 etc.; 13.7 / 8.5 = 1.61, 12.3 / 9.3 = 1.32 | yes (13.8 vs 13.7 is inside the reading uncertainty) |
| F-02, F-03 | I parallel / I perp = 0.113, 0.12, 0.15, 0.16 | 0.117, 0.122, 0.151, 0.165 | 1.6 / 13.7, 1.5 / 12.3, 1.4 / 9.3, 1.4 / 8.5 | yes within the +-0.3 a.u. reading uncertainty |
| F-02 | in-plane hole fraction 92, 91, 90, 89% | 92, 91, 90, 89% | I_c = 4 h_z, I_ab = 3 h_xy + h_z, h_xy + h_z = 1: h_z = 3r / (4 + 2r) for r = I_c / I_ab; r = 0.117 gives h_z = 0.083, r = 0.165 gives h_z = 0.114 | yes; the formula is recalled, equivalent to the sum rule X = 3 I_c / (4 I_ab - I_c) that a search summary of arXiv:2009.02917 quotes (that paper was not opened), so it stays marked as recalled |
| F-03 | XLD amplitude 35 to 60% larger | 34 to 60% | 0.77 / 0.575 = 1.34; 0.87 / 0.545 = 1.60 | yes |
| E-02 | derivative-shape lobe of about 0.03 a.u. for a 0.03 to 0.04 eV shift | 0.03 | main line of unit height and width about 1.5 eV: maximum slope about 0.95 per eV x 0.035 eV | yes, an order-of-magnitude estimate as labelled |
| Summary tables | 15 / 25 / 6 / 0 / 1 verdicts; 1 / 16 / 15 / 0 severities | same | counted from `claims.json` | yes |

Figure readings that carry the Critical and Major verdicts were re-read from fresh 300 dpi crops of Figs. 3, 4 and 5: Delta-mu 0.21, 0.17, 0.075, 0 with bars of about 0.03; E_L 0.255, 0.095, 0.03, 0; Tc in the Fig. 3b inset about 21, 40.5, 43.5, 16 K; Delta-S in Fig. 4f; Feature H and the ZRS lobe in Fig. 5b (about 0.035 for 0.67, about 0.01 for 0.78); XLD minima -0.87, -0.77, -0.575, -0.545. All agree with the review within the stated reading uncertainty.

## 3. Quotations

All 47 claim texts were compared with `paper.txt` mechanically by `scripts/build_claims.py`: 43 exact, 2 matched only when numbers and symbols are ignored (A-07, A-08), 2 not found (A-06, E-02). The four were checked by hand against the PDF text: A-07 and A-08 differ only in symbols (Tc, the approximately sign); A-06 ("long-range") and E-02 ("lower-binding-energy") are split by a line-break hyphen in the extraction and are verbatim in the PDF. Locations of A-06 (p. 5) and E-02 (pp. 13 to 14) are correct. The abstract quoted in `00_extraction.md` matches the paper. The Fig. 3 caption phrases quoted in C-06 ("referenced to the EL of L/d = 0.89", "reproduced with permission from Bianconi et al. [16]") and the Sec. III B sentences quoted in C-02 and C-06 were found verbatim. The values in `00_extraction.md` that are given in quotation marks with "approx", "Delta-mu" or ellipses are ASCII paraphrases and are not claim texts.

## 4. Consistency

The 47 verdict, tier, severity and confidence entries of the Appendix A table in `06_synthesis.md` were compared by program with the scrutiny blocks as built into `claims.json`: no difference. `claims.json` was built from the registry and the blocks with `build_claims.py --write` (and rebuilt after the correction in section 6). Counts in the synthesis (15 Supported, 25 Partially Supported, 6 Unsupported, 0 Contradicted, 1 Cannot Evaluate; 1 Critical, 16 Major, 15 Minor, 0 Cosmetic) agree. Every Critical and Major claim is in exactly one issue heading of section 3. The synthesis header still said "Phase 7 pending" and "not yet set"; fixed (correction 3). Section 6 listed [27] and [32] as record-level only and the source range "C-002 to C-011" as abstracts although C-009 was opened in full; fixed (correction 3).

## 5. Defence pass

Rule applied: a verdict or severity is lowered only if a passage of the paper answers the objection; none was found for any finding below, so no verdict or severity changed.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06 (Critical, headline) | Fig. 3b is explicitly referenced to L/d = 0.89 for both Delta-mu and E_L (Fig. 3 caption), so the comparison is of how far each moves from the underdoped end; 0.67 and 0.78 lie above E_L and 0.44 below, and the sign and size are shown with error bars. | yes, in C-06 (the result needs mu minus E_L at 0.89, which the paper does not give; a 0.075 eV offset removes the 0.67 result) | none; the caption passage was added to the C-06 block and I-1 so the review quotes the reply's strongest point | none found: the paper nowhere states or justifies mu = E_L at 0.89. The Critical severity stands because no narrower form of "mu has crossed into the second subband" is established; the established narrower statements (relative shifts) are recorded in the strongest reading |
| C-03 (Major, headline) | La 3d is a standard core-level proxy for mu, the assumptions are stated, and [28], [29] use it. | yes (C-02) | none | none (the stated assumptions do not cover layer weighting) |
| C-02 (Major) | The two stated assumptions (La valence, Madelung terms) are the usual ones. | yes, but the review's 0.5 eV x 0.45 estimate treated the full 0.5 eV as the La 3d offset between layers | wording softened: an upper-bound-style estimate, the equilibrated offset not given by C-009 or C-001; verdict and severity kept because a layer-weighting term up to the size of the shift cannot be excluded and none is modelled | none |
| C-07 (Major) | A higher DOS naturally strengthens screening and polarization; the paper says "expected", not "predicted in [15]". | yes | none | none; the sentence says "Within the BPV framework", and no source for it was found in the full text of C-001 (the other source, C-002, could not be read) |
| D-04 (Major, headline) | Delta-S is the leading edge nearest EF and the paper calls it "enhanced spectral weight near the Fermi level". | yes | none | none |
| D-05 (Major) | "Consistent with" is a hedged statement. | yes (G-05 treats the same hedge) | none | none; no expected leading-edge shift is stated anywhere (Sec. III C, p. 12) |
| E-03 (Major) | Fig. 5b shows the red lobe above the smoothed noise, and 0.89 is described as the "very low hole doping" baseline (Sec. III D, p. 13). | yes | none | the p. 13 sentence confirms that 0.89 is the baseline of every difference; it supports the review's point that suppression at 0.89 cannot be shown by it |
| E-04, E-05 (Major) | [15], [34], [35] are cited for the screening-VHS link. | yes | none | none; [15] full text has no such statement (confirmed again in Phase 7), [35] abstract has none |
| F-02, F-03, F-06 (Major) | XLD gives orbital weight by a standard sum rule. | yes | none | none; no formula, angle or correction is given (Sec. II p. 6; Sec. III E p. 15) |
| G-02, G-03 (Major) | The observables peak near the dome top; 0.67 and 0.78 are both "near the maximum" (Fig. 3 caption). | yes (I-6) | none | the Fig. 3 caption's "lie near the maximum" is the nearest passage; it does not show that 0.78 has the strongest signatures, which G-03 states |
| G-04, G-05, G-06 (Major, headline) | The conclusions are hedged ("support", "consistent with", "provide insight"). | yes (I-7) | none | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The layer-weighting estimate for La 3d (0.5 eV x 0.45 = 0.22 eV) was presented as "the size of the shift measured". The 0.5 eV is the unscreened chemical-potential difference of isolated layers (C-009) or the model barrier (C-001); the offset in the charge-transferred stack is not given and may be smaller. | Wording changed to "up to about the size of the shift" in the C-02 and C-03 blocks and summary, the C-06 alternatives, the synthesis (I-2 and section 7) and `05_methods.md` Topic 3 | `03_scrutiny/group_C.md`, `06_synthesis.md`, `05_methods.md` | C-02, C-03, C-06 | no |
| 2 | The C-06 block and I-1 did not quote the Fig. 3 caption that states the common zero at L/d = 0.89 and the paper's silence on mu = E_L at 0.89. | Added | `03_scrutiny/group_C.md`, `06_synthesis.md` | C-06 | no |
| 3 | Synthesis header still read "Phase 7 pending" and "not yet set"; section 6 and Appendices B and C gave access levels that were out of date (C-009 grouped with abstract-only sources; [27] and [31] and [1] listed as record level although abstracts were read; Appendix B statuses "provisional"). | Header, section 6, Appendix B (statuses and access from `citations.json`) and Appendix C rewritten; the statements that rest on unverified sources are now listed in section 6 | `06_synthesis.md` | none | no |
| 4 | E-01 said both [31] and [32] were checked at record level only; the abstract of [31] (C-015) was read in Phase 7 and does not state the 3d10L assignment. | E-01 text and summary updated; C-015 access set to abstract, status unverified | `03_scrutiny/group_E.md`, `claims.json` (rebuilt) | E-01 | no |
| 5 | C-017 (Manna) was marked metadata and unverified; its abstract was opened and confirms what the review says (a quantum-dot perspective). | Set to abstract, confirmed | `citations.json`, `06_synthesis.md` | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was found to be in error). The Fig. 3 caption's credit to "Bianconi et al. [16]" while [16] is by Logvenov et al. (the author list of [16] includes Bianconi) remains a minor point in the synthesis, unchanged.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (the E_L curve and its zero in C-06, the optimal-range statement in F-06); C-008 (the screening-VHS link in E-04, which also rests on the opened C-001 and on C-007); C-011 (the antibonding-state citation in D-02); C-013 (the UHB label in B-05); C-014 (the dx2-y2 citation in F-05); C-015 and C-016 (the final-state assignment in E-01). No Contradicted verdict exists, and the single Critical severity (C-06) rests on a location in the paper (Fig. 3b and its caption) and on opened sources (C-001, C-009), not on an unverified one.
