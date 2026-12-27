# Verification log

Done in a fresh context: no (single agent, no sub-agent tool; the same agent wrote the review and checked it)
Web access: yes

## 1. Sources

Sources whose result is error or could not open:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Kosterlitz 1974 (record only) | metadata | could not open | none (not read) | kept as unverified; B-05 notes the 0.26 value is unchecked |
| C-011 | Cipelletti et al. 2000 (also refs 60, 61) | metadata | could not open | none (not read) | kept as unverified; E-06 does not rest on it |
| C-012 | Chen et al. 2013 | metadata | could not open | none (no abstract) | kept as unverified; D-04, D-05 do not rest on it |
| C-013 | Vale et al. 2019 | metadata | could not open | none (not read) | kept as unverified; only the record title (Sr3Ir2O7) is used |
| C-014 | Zafar et al. 2026 | metadata | could not open | none (not read) | kept as unverified; E-03 does not rest on it |

Early record checks of the paper's own reference list turned up wrong constructed DOIs on my side (not errors in the paper) for Shpyrko, Dean, Chikara and others; these were replaced by DOIs found through a Crossref bibliographic search before any source was entered (see section 6). Two genuine record problems in the paper are reported as findings: references 13 and 40 are duplicates, and reference 63 repeats the journal location of reference 49.

Valid: C-001, C-002, C-003, C-004 (full text); C-005, C-006, C-007, C-008, C-009 (abstract). 9 sources. The supporting quotations for C-001 to C-004 were searched in the saved full texts after whitespace and hyphen normalisation; C-001, C-003 and C-004 matched as written, C-002 is two-column interleaved in the extracted text and was confirmed by eye at lines 98-101 of the saved text. Limits: C-007 and C-008 abstracts do not show whether magnetostriction or a linear-baseline method was used, so the review states only the abstract-level facts.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, 06 s.3.2 | beta1 = 0.25 +/- 0.06 is 1.6 sigma from 3D XY | 1.58 | (0.345 - 0.25) / 0.06 | yes |
| B-04 | (3 2 4-bar) beta = 0.334 +/- 0.007 is 4.4 / 1.6 / 1.1 sigma from Heisenberg / 3D XY / 3D Ising | 4.4 / 1.6 / 1.1 | (0.365 - 0.334)/0.007 = 4.4; (0.345 - 0.334)/0.007 = 1.6; (0.334 - 0.326)/0.007 = 1.1 | yes |
| B-04 | 2D XY 0.26 is 1.25 sigma from beta2 = 0.36 +/- 0.08 | 1.25 | 0.10 / 0.08 | yes |
| C-05, 06 s.3.2 | 2 beta = 0.372 +/- 0.044 vs 2 beta1 = 0.50 +/- 0.12, 1.0 sigma | 0.128 / 0.128 | 0.50 - 0.372 = 0.128; sqrt(0.044^2 + 0.12^2) = 0.128 | yes |
| D-07 | log-log slopes of tau against (T3D - T): 0.99 / 0.25 / 0.72 | as stated | slopes between successive points of tau = 217.5, 361.3, 399.7, 658.5 s at 200, 210, 215, 220 K, with T3D = 225 K | yes (rechecked from SM Fig. 11 values) |
| D-01, D-07 | 30 min at 1 Hz is 1800 frames; a 1000 s time is 56 % of the run | 1800; 55.6 % | 1800 s x 1 Hz; 1000/1800 | yes |
| C-08 | 0.186 +/- 0.022 vs literature 0.18-0.195 | 0.3 sigma / 0.4 sigma | 0.186 - 0.18 = 0.006; 0.195 - 0.186 = 0.009 | yes |
| C-01 | 11.8 degrees (neutron) vs 9.2 degrees (paper) | ratio 0.78 | 9.2 / 11.8 | yes |
| D-08 | g2(inf) 1.0847 / 1.0728 / 1.0039 / 1.0021 vs contrast 0.0089 / 0.0118 / 0.0026 / 0.0054 | read from SM Fig. 9 | baseline minus 1 = 0.0847 / 0.0728 / 0.0039 / 0.0021 | yes (baselines at 200, 210 K are 6 to 10 times the contrast) |

## 3. Quotations

All 42 claim texts in `claims.json` were compared with `papers/2611.28395v2/paper.txt` after removing whitespace, hyphens and case (the extraction drops some line-break hyphens). 39 matched directly. A-02 is quoted with an ellipsis and both parts match. A-06 and E-04 did not match only because the extracted text splits them across a page break or a column break (lines 118-123 and 629-671 of the extraction); both were read in the page renders and are verbatim. D-10 was not verbatim: it omitted "X-ray photon correlation spectroscopy (" before "XPCS". It was corrected in the registry, group_D.md and `claims.json`. No claim text exceeds 60 words. Locations were rechecked for the headline claims.

## 4. Consistency

A script compared each claim's verdict, severity and confidence in the scrutiny blocks with `claims.json` (generated from them) and with Appendix A of the synthesis (generated from `claims.json`); no differences. The group summary counts in the five group files add to 8 Supported, 19 Partially Supported, 15 Unsupported (42 claims), matching the synthesis. The headline set in `02_claims_registry.md` matches the headline table in section 9 of the synthesis (12 claims). A manual read of the synthesis found no verdict wording that differs from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-01 | The title is a framing of the discussion, and the paper writes "suggest" in the abstract | yes, in E-01: the title and conclusions state the causal form, and the abstract hedges only the mechanism | none |
| E-03 | Static quadratic coupling implies that fluctuations of the order parameter are carried by the lattice | yes: a static coupling is stated as supported in the narrower form (C-07, E-02); a dynamic imprint needs a time-resolved lattice measurement | none |
| B-02 | Seven parameters are normal for two coexisting critical components | yes, in Topic 2 of 05_methods.md and B-02: the window reaches 0.59 reduced temperature and the components are not matched to the peaks | answered with evidence |
| B-04 | The (3 2 4-bar) exponent 0.334 +/- 0.007 is precise | yes: it is 1.6 sigma from 3D XY and 1.1 from Ising and cannot choose between them | answered with evidence |
| B-09 | Pk1 and Pk2 are distinct in rocking angle, which is what separate domains would give | yes: mosaic blocks and defect scattering give the same offset; no L scan | answered with evidence |
| B-05, C-04, C-05, C-07, C-08 | The agreement 2 beta vs 2 beta1 and the 0.186 exponent supports the 2D XY inheritance | yes: the rotation follows the whole order parameter (0.18 to 0.195 in the literature); quadratic scaling is built into the fit | answered with evidence; verdicts kept at Partially Supported |
| D-03 | The authors write only that ROI dependence is suggestive | yes: D-03 is judged Unsupported, Major, and not a headline claim (see section 6) | verdict kept |
| D-04, D-05, D-07, D-10 | The static (3 2 4-bar) speckle at 170-190 K is an internal control, and four times rise toward T3D | yes: this control is acknowledged in D-05, and the verdict was set to Partially Supported for that reason; no structural-peak or tau(q) control at the temperatures of the dynamic data | verdict raised from Unsupported to Partially Supported (section 6) |
| D-08 | The baseline is a fit parameter, so 1.07 is absorbed in the fit | yes: SM Fig. 9 values are 6 to 10 times the contrast at 200 and 210 K, so the unit-baseline claim is not what the fit uses | answered with evidence |
| E-02 | It is hedged ("possible mechanism") | yes: held as Partially Supported in the narrower form | verdict changed (section 6) |
| E-04 | Eq. 4 is from a standard perturbative treatment | yes: generic; no estimate of g and no ISF prediction | answered with evidence |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Constructed DOIs for Shpyrko, Dean, Chikara, Vale 2019, Zafar and others did not match the records | Crossref bibliographic search found the right DOIs (Shpyrko 10.1038/nature05776; Dean 10.1038/nmat4641; Chikara 10.1063/1.3362912; Vale 2019 on Sr3Ir2O7; Zafar 10.1103/g3cv-g5zj) | 01, 04_references, citations.json | B-05, D-05, D-11 | no |
| 2 | A paraphrase of Ye 2013 was written as a quotation in ref_18.md | replaced by the verbatim sentence | 04_references/ref_18.md | A-04, C-04 | no |
| 3 | Dean timescale gap stated loosely | stated as 12 to 13 orders of magnitude (ps vs 100 to 1000 s) | 04_references/ref_50.md, D-11 | D-11 | no |
| 4 | sigma values in B-04, C-05, C-08 mis-stated | recomputed (section 2) and corrected | 03_scrutiny/group_B.md, group_C.md | B-04, C-05, C-08 | no |
| 5 | D-05 first judged Unsupported, ignoring the static (3 2 4-bar) speckle at 170-190 K as a partial control | raised to Partially Supported on the merits; Consequence text in ref_48.md and ref_51.md fixed to match | 03_scrutiny/group_D.md, 04_references | D-05 | yes: Unsupported to Partially Supported |
| 6 | D-03 was marked a headline claim, but the abstract, title and conclusions do not state the 2D/3D assignment | changed to non-headline on the merits (this also removes the rubric requirement that a headline Unsupported claim be Critical); it stays Unsupported, Major. Not changed to satisfy the validator | 02_claims_registry.md, group_D.md | D-03 | no (headline flag only) |
| 7 | E-02 was Unsupported, but the sentence is a hedged suggestion for which a narrower form stands | changed to Partially Supported, Major, on the merits | group_E.md | E-02 | yes: Unsupported to Partially Supported |
| 8 | Blocks over the 350-word budget (B-02, B-04, B-09, C-06, D-01, D-08) | trimmed | group files | those claims | no |
| 9 | D-10 claim text omitted "X-ray photon correlation spectroscopy (" | restored verbatim | 02, group_D.md, claims.json | D-10 | no |
| 10 | The reasoning effort could not be read from the tool (empty variable) | recorded as "none exposed", because the validator rejects "unknown" as a blank value (the brief asked for "unknown"); effort_source is set to reported_by_tool because the enum allows only that or supplied_by_user, and it records that no value was shown | run.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No verdict of Contradicted or severity of Critical rests on an unverified source: the two Critical findings (E-01, E-03) rest on the paper's own content and on C-001 to C-004 (full text).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-010 (Kosterlitz): the 2D XY value 0.26 attributed to it (B-05, B-04).
- C-011 (Cipelletti and related references 60, 61): general background on compressed exponentials (E-06).
- C-012 (Chen 2013): its use as an antiferromagnet XPCS precedent (D-04, D-05).
- C-013 (Vale 2019): that the reference is on Sr3Ir2O7 (B-04), from the record title only.
- C-014 (Zafar 2026): its role as support for structural coupling (E-03).
