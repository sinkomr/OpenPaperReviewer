# Verification log

Done in a fresh context: yes
Web access: yes (record lookups this run; source texts were the copies downloaded for Phase 4)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-013 (13 sources). The record lookup matched all 13. Each recorded quotation was found in the text of the copy read. C-001 (Balatsky) gives the phase shifts, the state energy and separate phase shifts for the particle and hole wave functions (Eqs. 6.9, 6.10, 6.16), not an on-site weight ratio; the ratio is the review's own calculation, and the wording now says so. C-012 and C-013 remain at abstract level. No Critical or Major finding rests on them.

The record check of the paper's 92 references (Phase 1) was not rerun.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, E-07: s++ T-matrix | ±0.451 meV, 5.2 : 1 | same | script rerun; residues (1+(u−j)²)/(1+(u+j)²) with u = 1.23, j = 0.93 give 5.20; 0.68·cos(65.2° − 16.7°) = 0.451 | yes |
| I-1, E-07: ratios for states at 0.39 meV | 2.4 to about 100 | 1 to unbounded | E fixes δ+ − δ− = 55°; ratio cos²δ−/cos²δ+ is 1.0 at πρU = 0, 3.0 at 0.7, 5.4 at 1.2, 13 at 2, about 30 at 3 | no, corrected |
| C-06: Fig. 5f peak | 0.40 ± 0.02 mV | 0.38–0.39 mV | 600 dpi, scale from dashed lines at ±0.18, ±0.68 mV, checked against tick labels | slightly, corrected |
| C-06: Fig. 5g measured peak | 0.38 ± 0.02 mV | 0.36–0.37 mV | same | slightly, corrected |
| C-06, E-06: Fig. 5g calculated peak | 0.45 mV | 0.42 mV | same | no, corrected; E-06 re-judged |
| E-05, I-2: Fig. 2g low/high excess | about 3 (2.6–4) | 2.1 to 3.0 | 2.15/0.72 from off-resonance baseline; 1.66/0.79 from shaded bases | range corrected |
| E-05, I-2: Fig. 4c low/high excess | about 1.4 | 1.41–1.44 | 1.64/1.14; 1.56/1.10 | yes |
| Methods Topic 5: ξ ratio and kF | 7.55; 4.0; about 31; 1.79 | 7.55; 4.04; 30.6; 1.79 | 10.1/1.337; 7.24/1.79; product; 3.58/2 | yes |
| A-01: Friedel difference | 0.44 ± 0.27, 1.6σ | 0.44 ± 0.27, 1.64σ | 4.02 − 3.58; 0.19·√2 | yes |
| B-02: thermal resolution | 0.12 meV | 0.124 meV | 3.5 × 0.0862 meV/K × 0.41 K | yes |

## 3. Quotations

The 43 claim texts were matched mechanically: 40 exact, 1 as words only (D-02), 2 not found (C-01, F-07). All three were checked by hand against the layout text; they differ only through superscripts, hyphenation and page breaks. Other quotations inside blocks were not checked one by one.

## 4. Consistency

`claims.json` is built from the blocks. The synthesis table was compared with it by script after the corrections: no differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | Flat normal state, no host moments, Kondo common in kagome, no states at lower doping | yes | none (Major) | — |
| E-07 | p. 10: strong asymmetry from mixed scattering needs specific tuning; five defects all show it | no | answered in part; verdict Contradicted → Unsupported, confidence High → Medium; severity Major kept | p. 10, Discussion: the paper's sense is strong asymmetry; very large ratios do need a strong potential, so the statement is not shown false, only not shown |
| E-08 | Asymmetry survives very different defect potentials | partly | confidence High → Medium (Major kept) | — |
| E-10 | "Standard" states refers to the interband case | yes: SI Fig. 11(e) shows intraband magnetic states between the gaps | none | — |
| F-01 | Nonmagnetic s and s± calculations exclude both | yes | none (Major) | — |
| F-02 to F-04 | The model reproduces energies and one-sided weight | yes | none (Major) | — |
| F-05 | The method claim is about kagome materials in general | yes | none (Major) | — |
| E-05 | A minimal model; energies and ordering of weights reproduced | partly | Major kept; twofold pattern moved to F-02, as E-05 concerns the centre spectrum | — |
| B-04 | The ring seen at 570 µeV weakens at 190 µeV while arcs stand out; those two windows barely overlap; the gaps rest on point spectra anyway | no: the old text overstated the overlap | verdict Unsupported → Partially Supported; severity Major → Minor | pp. 3–4, Fig. 1f and SI Fig. 7: 30 µV spectra establish both scales (B-03), so no conclusion changes without the QPI |
| D-03 | SI Sec. 4: no states at E_F or other in-gap energies at lower doping | no | verdict Unsupported → Partially Supported; severity Major → Minor; blocked-by removed | SI Sec. 4 (p. 29): the search covered in-gap energies, so a contaminant common to the crystals is made less likely; the moment question itself stays in D-01 (Major) |
| F-06 | The sentence claims only Knight-shift suppression in CsV3Sb5, consistent with a singlet | no | verdict Partially Supported → Supported; severity Major → none | p. 2 (claim limited to the Knight shift and names the compound) and p. 10 (singlet stated as an assumption): the statement is accurate; the unreported s-wave conclusion is now a minor point under F-03 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Calculated type-II peak read as 0.45 mV; measured readings slightly high | 0.42; 0.38–0.39 and 0.36–0.37 mV | 00, group_C, group_E, 06 | C-06, E-06 | E-06 Partially Supported (Minor) → Supported |
| 2 | Weight-ratio range "2.4 to about 100" was an arbitrary selection | continuous range from 1, with values | group_E, 06 | E-07 | with row 5 |
| 3 | Unequal weights attributed to C-001 as a stated result | attributed to different phase shifts (C-001) plus the review's calculation | group_E, 06 | E-07 | no |
| 4 | Fig. 2g ratio given as about 3 only | about 2 to 3, by baseline | group_E, 06 | E-05 | no |
| 5 | The paper's p. 10 treatment of mixed scattering was not answered | added | group_E, 06, ref_45 | E-07, E-08 | E-07 Contradicted → Unsupported |
| 6 | QPI windows described as making the two scales unresolved | corrected description | group_B, 05, 06 | B-04 | Unsupported/Major → Partially Supported/Minor |
| 7 | SI statement on in-gap searches left out of the severity judgement | added | group_D, 06 | D-03 | Unsupported/Major → Partially Supported/Minor |
| 8 | Accurate citation judged by an omission that bears on another claim | moved to F-03 and minor points | group_F, ref_37, 06 | F-06 | Partially Supported/Major → Supported |
| 9 | F-07 marked Contradicted, although the cited Ti study [27] finds a nodeless gap at high Ti and no source says the opposite of the µSR statement | narrowed | group_F, ref_33, ref_36, 06 | F-07 | Contradicted → Partially Supported (Minor) |
| 10 | Summary said the Kondo test was the only argument for nonmagnetic defects | other arguments named | 06 | D-01 | no |
| 11 | Wrong SI figure number for the Friedel vector | SI Fig. 4 | 05 | none | no |

No source was marked as an error.

## 7. Outcome

Citation verification: all (every source in the citations table is confirmed; changed from the draft's "partial").

Sources still unverified and the statements that rest on them: none that the review relies on. Not opened among the paper's references: [68], [69] (NQR support for the Sn site, A-01, which rests on the paper's own figures); [56] (Eq. (4), checked through C-002); [3], [34], [35] (multigap part of F-07); [46] and most background references. No Critical or Major finding rests on any of them. All opened sources were preprint versions.
