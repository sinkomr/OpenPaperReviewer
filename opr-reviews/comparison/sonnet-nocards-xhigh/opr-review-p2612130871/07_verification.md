# Verification log

Done in a fresh context: no (single agent; no sub-agent tool). The checks below were made by the same agent that wrote the phase files, after the files were complete, by re-reading sources and recomputing numbers with scripts; they are therefore less independent than a fresh-context check.
Web access: yes

## 1. Sources

No source was found to be erroneous (no entry has status `corrected` or `removed`). The sources below could not be opened in full or were not opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-016 | Song et al., Adv. Opt. Mater. 13, 2500210 (2025) [23] | abstract | could not open full text (publisher and OSTI pages returned 403) | none | statements limited to what the abstract says; B-11, D-02, F-02 kept at their verdicts |
| C-021 | Raju et al., Phys. Rev. Mater. 8, 014204 (2024) [29] | abstract | could not open full text (APS page returned 403, OSTI blocked) | none | citation verdict "Could not access"; A-05 and A-09 kept at Medium confidence; P-30 marked an unverified judgement |
| C-022 | Kren and Kadar, Solid State Commun. 8, 1653 (1970) [26] | metadata | not opened (no abstract in the records searched) | none | T_N checked against C-006 and C-007 instead (A-02) |
| C-024 | Erratum to [11], Phys. Rev. B 100, 169907 (2019) | metadata | content not read | none | no claim leans on a number from [11]; A-01 stays at Medium confidence |
| C-023, C-025 to C-032 | [11], [4], [5], [7], [8], [31], [17], [34], [33] | metadata | not opened (record only) | none | cited only as background by the paper; A-01, A-07, B-05, B-08 note that they were not opened |

Valid: C-001 to C-015, C-017 to C-020 (19 sources opened and found to support, or to support in part, the statements attached to them; the abstract-level ones are C-015, C-017, C-018, C-019, C-020). The record check with `verify_citations.py` on the final `citations.json` returned 32 matches, 0 mismatches (first author and year; titles agree where the reference text gives one).

## 2. Numbers

Digitisation of Fig. 4b: axis calibration from the tick labels (x: 0 K at pixel 190, 300 K at pixel 779; y: 0 at pixel 507, 10 at pixel 68); one pixel is 0.51 K and 0.023 amplitude units, so the tolerance of about 2 pixels is about 1 K and 0.05. Other figures were read in the same way at similar resolution.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, 06 | easy-plane retention 24.1% | 24.2% (first pass 24.1%) | 2.15/8.89 and 2.14/8.89 | yes, within tolerance (0.6 percentage points); paper: about 24% |
| E-01, 06 | hard-axis retention 16.5% | 16.7% (first pass 16.5%) | 0.97/5.80 and 0.96/5.81 | yes, within tolerance (0.9 percentage points); paper: about 16% |
| E-04, 05, 06 | factors 4.2 and 6.1 against about 10 | 4.1-4.2 and 6.0-6.1 | 8.89/2.15 = 4.13, 8.89/2.14 = 4.15; 5.80/0.97 = 5.98, 5.81/0.96 = 6.05 | yes, within tolerance; both below 10 |
| E-07 | easy-plane break at 190 K; slopes -0.014 and -0.038 per K; sum of squares 0.052 against 3.75 | break 190 K; -0.014 and -0.039 per K; 0.046 against 3.8 | continuous piecewise-linear least squares over all breakpoints, 15 points | yes (the first pass used two independent lines) |
| E-07 | hard-axis slopes -0.015 and -0.019 per K; sum of squares 0.134 against 0.340 | -0.0145 and -0.0199 per K; 0.14 against 0.36; best break near 150 K | same method | yes for the numbers; the text "at a similar place" was wrong and was corrected (item 3 in Section 6) |
| A-06 | x = 0.14 is 74.1 at.% Mn | 74.1% | 2.86/3.86 = 0.7409 | yes |
| A-08 | labelled reflections (01-10), (02-20), (04-40), (02-23) at 18.9, 38.4, 82.2 and 77.2 degrees | 18.91, 38.37, 82.18, 77.16 degrees | d = [4(h2 + hk + k2)/(3a2) + l2/c2]^(-1/2) with a = 5.4135 A, c = 4.3605 A (from [28]) and Cu K-alpha 1.5406 A; 2 theta = 2 arcsin(lambda/2d). The paper does not state the wavelength: Cu K-alpha is an assumption | yes, on that assumption |
| A-06, C-10 | tilt of the (02-23) grains about 58 degrees | 58.2 degrees | angle between reciprocal-lattice vectors (0 2 -2 0) and (0 2 -2 3) | yes |
| C-02, 06 | zero-field to 7 T ratio 33-40% | 33% to 40% (0.33 from Fig. 1c) | 1.5/4.5 = 0.33; 1.8/4.5 = 0.40; Fig. 1c 2.7/8.3 = 0.325 | yes |
| C-04 | rise of about 28% between 2 and 7 T | 29% | 4.5/3.5 = 1.29 | yes (reading tolerance 0.1 of 3.5) |
| C-03, 06 | coercive field at least eight times that of the crystals | 8 | 0.4/0.05 = 8; [28] gives coercive fields "less than 0.05 T" | yes (a lower bound) |
| D-01, 05, 06 | amplitudes 1.65 and 1.31 | 1.643 and 1.306 | sqrt(1.40^2 + 0.86^2); sqrt(0.41^2 + 1.24^2) | yes |
| D-01, 05, 06 | maxima at 211.6 and 108.3 degrees; phase difference 103 degrees (was 104) | 211.6, 108.3, 103.3 degrees | atan2(-0.86, -1.40) mod 360; atan2(1.24, -0.41) | yes after correction (item 2 in Section 6) |
| D-01 | amplitude ratio 0.79 | 0.795 | 1.306/1.643 | yes |
| D-02, 05, 06 | extra terms 33-61% of the main terms (was 25-60%) | 61% and 33% | 0.86/1.40 = 0.61; 0.41/1.24 = 0.33 | yes after correction (item 2 in Section 6) |
| D-06, 06 | minima expected -0.6 and -4.2 (difference 3.6) against -0.8 and -0.4 observed | -0.6 and -4.2; difference 3.6 | -2.4 + 1.8 and -2.4 - 1.8 with the paper's Eodd(hard) of -2.4 and Eeven of 1.8 | yes |
| B-03 | bare-MgO peak-to-peak about 1.7 is about a fifth of 8.3 and about 0.6 of 2.7 | 0.20 and 0.63 | 1.7/8.3; 1.7/2.7 | yes (read from Fig. 1c) |
| B-10 | 30 nm is 1.4 times the 22 nm of [37]; critical thickness in [35] between 1.1 and 2.6 penetration depths | 1.36; 1.10 and 2.60 | 30/22; 19/17.3; 45/17.3 | yes |
| B-13, 01, 05 | fluence 0.25 mJ/cm2 is about five times the 52.5 microJ/cm2 saturation of [32] | 4.8 | 250/52.5 | yes |
| 05 (P-items) | 25 depart, 2 comply, 3 not enough detail (30 items) | 25 + 2 + 3 = 30 | count of the close-out table | yes |
| 06 | 33 Supported, 17 Partially Supported, 6 Unsupported (56 claims) | 33, 17, 6 | counts from `claims.json` | yes |

Estimates made while reading from recalled constants (for example an index-delay time for the MgO substrate and a moment per volume for Fe) were soft, depended on values not taken from a source, and were not used for any verdict or statement in the review.

## 3. Quotations

- **Claim texts.** All 56 claim texts in `claims.json` and the scrutiny files were compared with the extracted text of the paper (letters and digits only, ignoring case, spaces and hyphenation). 51 matched exactly. The other five (A-05, A-06, B-12, D-08, E-06) did not match in the automatic comparison, or matched only by chunks, because the paper's text is interleaved at those points with footnotes, an equation, page text or figure text; each was read against the paper's lines by eye and is verbatim. The extraction file `00_extraction.md` had three headline-table quotations that were not exact (a degree sign spelled out, "approx" for the approximately-equal sign, and a paraphrased phrase in open question Q-10); they were corrected to the paper's wording.
- **Quotations from outside sources.** Every double-quoted string of four or more words in the scrutiny, reference, methods, synthesis and checklist files (108 strings) was compared with the texts of the opened sources and of the paper. All matched except: the claim texts above, one string that is a quotation-mark pairing artefact in the group A file, and the Crossref title of the erratum record (which contains markup). The 21 supporting quotations in `04_references/` and the 21 in `citations.json` (abstract and full-text sources) were each matched against the text of the source they come from and are at most 40 words.
- **Locations.** Page and paragraph locations of claims were checked while writing the registry; no mislocated claim was found.

## 4. Consistency

The verdict, severity and confidence of all 56 claims were extracted from the scrutiny blocks, from Appendix A of the synthesis, from `claims.json` and from the working table used to generate them. No claim differed between them, and the tiers in Appendix A agree with `claims.json`. The headline claims are B-13, C-02, C-06, D-08, D-11, E-02 and F-03; the five Partially Supported ones are Major, as the rubric requires. Four claims carry a blocked_by list (D-08, D-10, D-11, F-03); all four are Partially Supported (none is Supported) and every id listed exists in the registry.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| A-04 | The paper states retention of octupolar order from [28, 29]; Fig. 2 and 3 show hysteresis and angular patterns at 10 K consistent with it | yes: [28] is Mn2.4Ga; the Mn-rich samples of [43], [27] and [42] distort; the paper itself invokes a distortion near 190 K; the strongest reading (order persists in a distorted form) is granted | none |
| A-11 | [27] and [28] give a tiny moment in Mn3Ga | yes: the moment was measured for other compositions and forms; the cited sources report an enhanced moment in Mn-rich samples; the film's moment is unmeasured | none |
| B-11 | The moment is tiny, demagnetization emission follows d2M/dt2, and the signal at zero field is one third of that at 7 T | yes (B-11, Topic 3): the paper offers no estimate, and its own cited works [22] and [23] report magnetic-dipole contributions in Mn3X; verdict is Unsupported, not Contradicted, since "small" may be right | none |
| B-13 | Field reversal, polarization independence and flip invariance together with Eq. (1) identify the anomalous Nernst effect; this is the field's standard argument [35] | yes: [35] says that flipping is insufficient to distinguish the anomalous Nernst effect from demagnetization and the anomalous Hall effect and that the pump-direction reversal is the fingerprint; the narrower form that stands is credited (Major, not Critical) | none |
| C-03 | [9] and [28] show that a small field reverses the structure through the weak moment, and Fig. 2c is that reversal | yes: the observation is accepted; the film's coercivity is at least eight times that of the crystals, no same-film magnetization or Hall loop exists | none |
| C-06 | Canting and scalar chirality give a field-linear Berry curvature in the Mn3Sn work of [40]; Fig. 2d is linear without remanence | yes: [40] is a different compound and a DC measurement; an ordinary Nernst current is linear too and is not excluded; the sign change and delay are not explained | none |
| D-02 | At phi = 0 the field-even part is only 0.1 against 1.5, so the zero-field emission there is the octupole; the rotation with the crystal and the sign set by the field history confirm it | partly, and the answer was added in this phase: the single angle phi = 0 supports the authors; the other angles are not decomposed, the field-even part is 1.8 at the orientation of Fig. 2d, the fit has extra terms of 33-61%, and the sign of Ey at phi = 0 differs between Fig. 1c and Fig. 3a | text added to D-02; verdict unchanged (Partially Supported, Major) |
| D-08 | A ferromagnetic moment would give an angle-independent emission; the observed large angular modulation and large Ex rule out net magnetization | yes: this holds for a free moment; a net moment locked to the octupole and robust up to 16 T [28] would also follow the crystal; the distinction the paper draws is the one that is not tested | none |
| D-09 | The contrast with free ferromagnets in [17, 34, 35] is established | yes: accepted for free ferromagnets; it does not exclude a locked moment | none |
| D-10 | The vector follows the crystal and its sign follows the field history (Fig. 2c and 3a): that is readout | yes: shown only at one orientation, with the crystal-locked part of D-02 unresolved and no write-and-read test at an arbitrary angle | none |
| D-11 | A free moment cannot fold the pattern to 180 degrees; the folding is the signature of octupole flipping | yes: any crystal-locked vector whose sign the field selects folds the pattern the same way | none |
| F-03 | Generation of THz emission from a standalone film is shown; the title and abstract claim only thermomagnetic generation and readout | yes: the generation is credited; the thermomagnetic octupole readout inherits B-13, D-10 and D-02; the abstract states more than the results show | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | In `04_references/ref_35.md`, the regime for the thick film was written as "3 penetration depths or more" and not as the source gives it (thick-like at 45-90 nm, thin-like at 19 nm and below, penetration depth 17.3 nm) | rewritten from the source | `04_references/ref_35.md` | B-10 | no |
| 2 | The phase difference of Fig. 3a was given as 104 degrees (from rounded maxima, 212 and 108) and the extra terms as 25-60%; recomputed from the stated fit coefficients they are 103.3 degrees and 33-61% | corrected to 103 degrees (maxima 211.6 and 108.3 degrees) and 33-61% | `03_scrutiny/group_D.md`, `05_methods.md`, `06_synthesis.md`, `claims.json` | D-01, D-02 | no |
| 3 | In E-07 the hard-axis kink was said to be "at a similar place"; the free fit puts its best break near 150 K | text corrected | `03_scrutiny/group_E.md` | E-07 | no |
| 4 | Open question Q-10 in the extraction misquoted the paper ("via heat capacity ..."), and headline table rows H-6, H-9 and H-10 were not exact quotations | replaced by the paper's wording | `00_extraction.md` | E-05, H-6, H-9, H-10 (none changed) | no |
| 5 | The second reading of the Fig. 4b marker positions gave 24.2% and 16.7% and factors 4.1 and 6.0 against 24.1%, 16.5%, 4.2 and 6.1 in the first reading | difference stated against the tolerance; values left as they were | `03_scrutiny/group_E.md` (E-01) | E-01, E-04 | no |
| 6 | The defence pass found that the review did not say that at phi = 0 the field-even part is small | sentence added to D-02 | `03_scrutiny/group_D.md` | D-02 | no |
| 7 | Source locations in the reference files: the supporting-quotation location of [41], [37] and [32] was named loosely | relocated to "Supplementary Text", "sample description" and "Results and Discussion, fluence dependence" | `04_references/ref_41.md`, `ref_37.md`, `ref_32.md` | none | no |

Edits made earlier, while the scrutiny files were drafted and before Phase 7: two sentences without a source were removed from group A (one on a substrate used by a related group, one on a transition temperature for [43]); a non-template "Blocked by: none" line was removed from B-13; the wording of D-02, D-06, D-09 and D-10 was softened where it went beyond what the evidence shows; the factor in E-04 was changed from 4.1 to 4.2 to match the digitised values; summaries over 40 words were shortened. No verdict, severity, confidence or tier was changed to satisfy the validator at any point.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked), no remaining "104 degrees", "25-60%" or "similar place", and no remaining quotation that fails the comparison in Section 3.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-022 [26] (record only): the ordering temperature of about 470 K is checked against C-006 and C-007 (A-02), not against [26].
- C-023 [11] and its erratum C-024, and C-025 to C-028 [4], [5], [7], [8]: the background statement of A-01 rests on the opened sources C-001, C-011 and C-014; these five were not opened.
- C-029 [31]: the moisture-protection statement of A-07 is Unsupported; the cited work was not opened and no negative conclusion is drawn from it.
- C-030 [17], C-031 [34] (B-08) and C-032 [33] (B-05): the bilayer flipping logic and the photogalvanic exclusion; the verdicts rest on the paper's own data and on C-003 and C-010.
- C-015 to C-021 were confirmed at abstract level only. B-11, F-02 and D-02 lean on the abstracts of C-015 and C-016; A-05 and A-09 lean on the abstract of C-021. Those verdicts are Medium confidence or lower and no Contradicted or Critical finding rests on any of these sources.
