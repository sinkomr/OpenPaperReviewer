# Verification log

Done in a fresh context: yes
Web access: yes (some hosts, including the filter manufacturer's site, were not reachable)

## 1. Sources

Records of all ten entries match on first author, year and title (`verify_citations.py`). Quotations of C-001 and C-008 were matched in the full text, and those of C-002, C-003, C-005, C-006, C-007, C-009, C-010 and C-011 in the abstracts (Europe PMC or OpenAlex).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Tirado et al. 1984 | abstract | could not open | — | status unverified; D-05 and F-02 marked; no Major finding rests on it |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-010, C-011 (9 sources). Reference 4 of the paper is not used by the review and has no entry.

One misattribution inside a scrutiny block, not of the source record: B-05 said ref. 1's FCS analysis converts power by P/(πw²). The conversion is the paper's own (p. 6). Corrected (section 6).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05 peak / quoted | 0.69 (quoted is 1.45 times peak) | 0.693 (1.44) | 4 ln2·P/(πF²) over 4P/(πF²) = ln 2 | yes |
| B-05 field mean / quoted | 0.45 (2.2) | 0.455 (2.20) | ln 2 × [∫ exp(−4 ln2 u²) du over ±½]² = 0.693 × 0.656 | yes |
| B-05 at 200 mW | 5.09; peak 3.5; mean 2.3 | 5.09; 3.53; 2.32 | 0.1 W / π(25 µm)² | yes |
| I-2, E-05 table (nine cells) | 1.9 to 5.2 SE | same | (0.2k + p)/(0.5k) | yes |
| E-05 with tabulated waist | (added) | p = 2.31; 3.6 and 2.5 SE | 1.54 × 1.157 × 1.3; k = 1.45, 2.2 | — |
| E-01 waist | 0.313-0.317 µm | 0.314-0.317 µm | √(4Dτ), six rows of Table ST9 | yes |
| E-01 slope | 1.39-1.78 attributed to w = 0.313-0.317 | 1.39-1.78 belongs to w = 0.30-0.34; 1.54 at 0.315 | 0.49 / [10⁻⁶ W/(πw²)] | no, text corrected |
| E-02 absorbance ratio | about 1.3 (1.2-1.5) | 0.34-0.35 / 0.25 ≈ 1.4 | red (deoxycholate) curve of Extended Data Fig. 1a, pixel reading of an enlarged image; 0.31 at 556 nm | yes, within the stated range |
| E-04 corrected ranges | 5-9%, 2-5% | 4.6-8.7%, 2.4-4.5% | 2.1-2.6 × 4.85/k and × 2.5/k | yes |
| E-07 | 5.9; 28.7; 3.5-5.3 kW/cm² | 5.90; 28.7; 3.5-5.3 | 5.09 × 1.157; 90 µW/(πw²); × 1.3 / k | yes |
| F-04 lowest FCS intensity | 3.2 (1.4 at 0.48 µm) | 3.19; 1.38 | 10 µW/(πw²) | yes |
| C-03 per-track SE | 0.33-0.5% "matches" 0.5 | 0.33% from s.d. 0.85 | 0.85/√(600 × Σ(I−Ī)²)/2.45 | partly; wording corrected |
| D-02 unpaired resolution | about 6% | 6.0% | 0.25 × √(2/13) / 1.63 | yes |
| B-04 | 0.059 | 0.0588 | 0.12²/(2.45 × 0.1) | yes |
| B-06, F-05 simulation | 27/10/2% removed; rsd 34/23/16% (27/21/16% kept) | 27.0/10.4/2.1%; 33.4/22.8/16.3% (27.1/20.6/15.7%) | rerun, 20,000 tracks | yes |
| B-06 8% drop after the cut | 7-8% | 7.6-7.7% | rerun with D = 2.254 | yes |
| A-05, F-06 | 8%, 23%, 41% | 7.6%, 23%, 40.6% | Tables ST10, ST12, ST9 | yes |

Other checks behind Major and Contradicted findings:

- 605/70 filter (B-01): the nominal passband is 570-640 nm and Extended Data Fig. 1b shows emission near 985 nm. Out-of-band blocking near 985 nm could not be checked (manufacturer's site and a spectra database not reachable). The finding is worded on the stated passband, and leakage stays among the alternatives.
- Data DOI (B-08): on 2026-12-26 doi.org again returned responseCode 100 (handle not found) and the Zenodo API "The persistent identifier is not registered".
- Range of the longer tubes (D-08): 3.8/1.3 = 2.9; the two-fold figure matches only the Fig. 2a caption (2.5 to 5.1).

## 3. Quotations

All 42 claim texts were matched against the paper's text by `build_claims.py`: 41 exact. F-03 was not found because "single-particle" breaks across a line; checked by hand, it is verbatim (p. 7). Quotations from ref. 1 and Michalet were matched in their full texts.

## 4. Consistency

`claims.json` is built from the registry and the blocks. The synthesis table was updated for D-02; no other differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | Longer tubes of the same sample appear as rods through a 700 nm long pass; D of the shorter ones fits µm rods; "605/70" may be a slip | yes, I-1 | none: the main slope rests on the shorter tubes, and nothing in the paper identifies their signal | — |
| B-05 | The intensity is defined openly, the 50% is called an estimate, and ratios between settings are right | yes | wording: the overstatement is now stated as conditional on 50% transmission; severity kept, since the exclusion is compared with FCS intensities as if equivalent | — |
| C-03 | Independence of tracks is stated; the SE is no smaller than per-track scatter requires; the drop from 1.3 to 0.2 is explained by detection | partly | answered with evidence; "matches" and "at least 0.5%" corrected. Kept: the null survives a larger SE, but the exclusion uses the size of the SE and no replicate-level check is given. The stated assumption is relied on by the abstract | — |
| E-05 | Waist and absorbance inputs are cautious: with w = 0.315 µm and ratio 1.3 the margin is 3.6 SE even at k = 1.45 | no | answered with evidence in E-05 and I-2; kept Major, since the margin is 2.5 SE at k = 2.2 and depends on an unmeasured transmission, an unclustered SE and an unidentified signal | — |
| F-01 | The Discussion lists four limits on the comparison | yes | none: signal identity and intensity calibration are not among them | — |
| D-02 | The sentence reports only that no significant change is seen; every tube is plotted; translation changes by 1%; the Dr trend is split 7 to 6; the exclusion rests on the shorter tubes | no | verdict raised to Supported, severity removed; the missing uncertainty is kept as a note | p. 3 (1% increment; 7 against 6), Fig. 2c, Fig. 3; p. 4 ("The slope we measure for the shorter nanotubes excludes even this smallest prediction"). The sentence sets no upper limit, so it stands without one |

Severity changes: D-02, Major to none (with the verdict change above).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 rated Partially Supported, Major, for a missing uncertainty under a sentence that sets no bound | Supported, note kept; issue I-4 removed | group_D, 06 | D-02 | yes |
| 2 | P/(πw²) conversion attributed to ref. 1 | attributed to the paper, p. 6 | group_B | B-05 | no |
| 3 | E-01 slope range attached to the wrong waist range | restated | group_E | E-01 | no |
| 4 | SE said to "match" per-track least squares; the paper's explanation of the 1.3 to 0.2 change omitted | restated | group_C, 06 | C-03 | no |
| 5 | Authors' cautious-inputs reply not addressed | added | group_E, 06 | E-05 | no |
| 6 | Intensity overstatement stated without its 50% condition | condition added | group_B, 05, 06 | B-05 | no |
| 7 | Short-track noise said to account for the whole spread or cut fraction | narrowed | group_B, group_F, 06 | B-06, F-05 | no |
| 8 | Lowest local intensity 0.11-0.18 | 0.11-0.17 | group_F | F-03 | no |
| 9 | C-009 marked confirmed although the abstract does not state what it is cited for | unverified; verification partial | citations.json, run.json, group_D, group_F, ref_9, 06 | D-05, F-02 | no |

Final sweep: no source was found to be in error, so none had to be removed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Tirado et al.): the bulk anisotropy bound used in D-05 and the rod drag scaling used in F-02, both of which rest on recalled expressions.
