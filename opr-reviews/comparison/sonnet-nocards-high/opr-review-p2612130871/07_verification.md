# Verification log

Done in a fresh context: no (a single agent ran every phase in one context; this environment gave it no sub-agent tool, so the checker remembers the reasoning that produced the text and may see what it expects)
Web access: yes

## 1. Sources

Sources whose result is error or could not open. `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-024 | Erratum record for Guo and Wang, PRB 100, 169907 (2019) | metadata | could not open | none (record seen in a Crossref search only) | stays unverified; background only, no claim rests on it |
| C-025 | Ikhlas et al., Nat. Phys. 13, 1085 (2017), ref. [9] | metadata | could not open | none | unverified; cited in D-03, E-03, E-05 as the paper's own citation, no verdict leans on it |
| C-026 | Kren and Kadar, Solid State Commun. 8, 1653 (1970), ref. [26] | metadata | could not open | none | unverified; A-02 rests on [42] and [43] and the paper's own text |
| C-027 | Newberg et al., Surf. Sci. 605, 89 (2011), ref. [31] | metadata | could not open | none | unverified; B-03 stays Cannot Evaluate |
| C-028 | Kampfrath et al., Nat. Nanotechnol. 8, 256 (2013), ref. [17] | metadata | could not open | none | unverified; C-04 does not depend on it |
| C-029 | Seifert et al., Nat. Photonics 10, 483 (2016), ref. [34] | metadata | could not open | none | unverified; C-04 does not depend on it |
| C-030 | Pettine et al., Light Sci. Appl. 12, 133 (2023), ref. [33] | abstract | could not confirm the use | abstract is a general survey and does not settle the statement | unverified; C-02 rests on the paper's own data (flat polarization dependence) |

Valid (status confirmed): C-001 to C-023 (23 sources). Of these, C-001, C-002, C-003, C-004, C-006 and C-007 were read in full text; the other 17 at abstract level. The verify_citations.py record check matched all 30 records (one title not found in the reference text for some entries whose titles carry MathML, compared by hand: agree).

No Contradicted verdict and no Critical severity exists, so no verdict rests on an unverified source.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 / 05_methods, d(02-20) peak | 38.8 degrees | 38.8 degrees | d = 2.317 A, Cu K-alpha lambda = 1.5406 A: 2 theta = 2 arcsin(1.5406 / (2 x 2.317)) | yes |
| B-02, d(04-40) peak | 83.4 degrees | 83.4 degrees | d = 1.1585 A, same method | yes |
| F-01, Fig. 4b easy-plane fraction | 23.6% (paper: about 24%) | 23.6% | 2.1 / 8.9 | yes |
| F-01, Fig. 4b hard-axis fraction | 16.4% (paper: about 16%) | 16.4% | 0.95 / 5.8 | yes |
| D-02, remanence | 33% (paper: 34%) | 33% | 1.5 / 4.5 | yes, within reading error |
| C-05 / Section 4, depth ratio | 1.4 | 1.36 | 30 / 22 | yes |
| C-05, back-of-film intensity | 0.26 | 0.26 | exp(-30/22) = exp(-1.364) | yes |
| D-02, Fig. 2c coercive field | about 0.4 T | read from figure | reading, no calculation | not recomputable; marked as read by eye |
| F-03, drops of 4.2 and 6.1 | as stated | not rederived | read from Fig. 4b and quoted from [32] as about 10-fold | read by eye |
| E-01, phase difference | about 100 degrees (claim text says about 90) | read from Fig. 3a | peak positions read by eye | the claim text is quoted verbatim; the review notes the discrepancy |
| Section 4, Fig. 1e inset | amplitude near 5 versus peak about 3.8 | peak-to-peak about 8.6 | read by eye from the rendered waveform | not an agreement: recorded as an unresolved reading question, not as an error |

## 3. Quotations

All 45 claim texts were compared with `paper.txt` after normalizing hyphenation, whitespace, the degree sign and combining marks. 35 matched directly. The other 10 (A-04, B-01, C-07, C-08, D-03, E-01, E-02, E-03, E-04, F-04) differed only in encoding (the degree sign as a ring operator in the text layer, subscripts spaced as "Mn3 Ga") or because the text layer interleaves a figure caption, an equation, a footnote or a page break into the sentence. For A-04, B-01, C-08 and F-04 the pieces were each located by hand in the text layer (lines 46-53, 78-80 with 238-245, 279-282, 551-553) and the sentence is verbatim across the break. After normalizing the degree sign, C-07, D-03, E-01, E-02, E-03 and E-04 matched exactly. No claim text was found non-verbatim. Locations were checked for the ten claims above only. Claim texts use plain "Mn3Ga" where the paper's text layer has "Mn3 Ga" (a typesetting artefact).

## 4. Consistency

The verdict, severity and confidence of all 45 claims were compared between the scrutiny blocks in `03_scrutiny/`, the Appendix A table of `06_synthesis.md` and `claims.json` (the latter two are generated from the same data). No differences. Totals: 23 Supported, 14 Partially Supported, 7 Unsupported, 0 Contradicted, 1 Cannot Evaluate. The headline-claim table in section 9 of the synthesis agrees with the verdicts (D-01 and F-02 Supported; the other six Partially Supported, Major).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-09 / M1 | The paper has a zero-field emission and a hysteresis loop with remanence (Fig. 2c), which an ordinary Nernst effect cannot produce, and the signal is larger and more strongly temperature-robust than in heavy metals | yes, in C-06 and C-09: the review grants the zero-field part and says the field-odd, high-field part is the one not isolated, and the remanent part has dipole emission as an alternative | none |
| C-07 / M2 | The net moment is tiny (0.002 to 0.05 mu_B per f.u. [28]) and the emission is far from the magnetization-driven form | partly: the review answers that a small nonzero moment with the same symmetry is not excluded and that [22] found a dipole part in Mn3Sn; it does not claim dipole emission dominates, so the verdict is Unsupported (not shown negligible), not Contradicted | none |
| E-05 / M3 | The azimuth data follow the crystal, not the field (Fig. 3), so a free magnetization is not the source | yes: the review grants that a field-aligned free magnetization is excluded (E-06) and states that a magnetization locked to the octupole is not | none |
| A-03 / M4 | Ref. [28] shows octupolar order at cryogenic temperature in a related Mn-Ga crystal, and the sample is epitaxial and capped | yes: the review states that [28] is Mn2.4Ga and that [43] reports a low-temperature transition in Mn-rich compositions, and that the film's composition (74.1 at% Mn) lies outside both; dc characterization of the film is the missing step | none |
| E-08 / E-07 / M5 | The authors do not claim the whole signal at 0 T is octupole readout, only that it follows the crystal | partly: the paper's abstract says the emitted field follows the octupole and enables contact-free readout at zero field; the review quotes this and compares the field-even part (about 1.8) with the 0 T amplitude (1.1 to 1.7) | none |
| F-08 / M6, A-06 | The claims are of demonstration, not generality | yes: the verdict is Partially Supported (Major), the narrower demonstration being granted | none |
| D-03 / D-07 | Zeeman coupling to the weak moment and canting are standard in this class | yes: the review accepts the mechanism as plausible and records that the six-axis geometry and the ordinary photo-Nernst alternative are not used | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The composition 71.4 at% Mn from [42] had been taken as the film's | The film (x = 0.14) is about 74.1 at% Mn; [42] is Mn2.5Ga. Statements now give the film as outside the bulk hexagonal range of [43] | 00_extraction.md (Q-5, Q-10) and later files | A-03, B-01, F-07 | no |
| 2 | [43] described as a "Mn-poor limit" | The AFM-suppressed stage is reached by Mn-richer samples; the wording was fixed | 03_scrutiny/group_A.md (A-03) | A-03 | no |
| 3 | C-04 gave "about 5 versus 5 peak values" | Replaced with extrema of magnitude about 4 to 5 in both | 03_scrutiny/group_C.md | C-04 | no |
| 4 | E-05 said [10] argues from dc magnitude, which was not read in that form | Replaced by a statement on [9] (C-025), not opened | 03_scrutiny/group_E.md | E-05 | no |
| 5 | E-01 combined the 360-degree patterns with the 0 T field-even confound | Split into E-01 (observation) and E-08 (confound); E-07 now depends on E-08 | 02_claims_registry.md, 03_scrutiny/group_E.md | E-01, E-07, E-08 | yes: E-07 is blocked by E-08 and cannot be Supported; it was already Partially Supported |
| 6 | Synthesis draft listed ref. "[12]" among abstract-only references, and said the first-of-kind wording was less secure because of [32] | Removed both; the novelty finding rests on [22] (C-008) only | 06_synthesis.md | A-06 | no |
| 7 | Quote for C-002 was a column-interleaved line from the text layer | Replaced with the Fig. 1 caption sentence, matched verbatim in the text | citations.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. Sources that could not be opened (C-024 to C-030) stay marked unverified wherever they appear.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-024 to C-029 (record checked, not opened; no verdict rests on any of them, they support background statements such as the Mn3Ga ordering temperature in A-02, the capping statement in B-03 and the spin-current emitter background in C-04) and C-030 (abstract opened, does not settle the photogalvanic exclusion cited in C-02, which rests on the paper's own polarization data). No verdict was changed to satisfy the validator.
