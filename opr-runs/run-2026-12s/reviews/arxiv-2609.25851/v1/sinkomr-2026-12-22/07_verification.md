# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review's outputs, without the reasoning that produced them)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-012 (12 sources). Records: arXiv pages or the OpenAlex record, and the lookup script (C-006 flagged only because no year was written, now added; C-009 title compared by hand). Full texts of C-001, C-002 and C-006 were read from the run's downloaded copies and C-005 was fetched again; the others at abstract level. Three entries were tidied without changing what they support: C-009 (quotation cut off before the value), C-010 (quotation replaced by one that shows the separation of terms), C-011 (authors and article number added).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 | η = 0.13 | 0.13 (Kint); 0.22-0.29 (KFe/STO) | 0.174 mJ/m² / 1.3; / 0.6-0.8 | arithmetic yes; wrong K for Eq. 4, corrected |
| D-01 (new) | η from simulation 0.2 | 0.20 | 0.040 T x 1.66e6 x 0.8e-9 / 0.26e-3 | yes |
| D-02 | 1.09e-13 J/Vm | 1.09e-13 | 0.012 x 1.7e6 x 0.8e-9 / 1.5e8 | yes |
| D-02 | -8e-13 J/Vm | -3.8 to -8.1e-13 | (12/128) x 0.6-1.3 mJ/m² / 1.5e8 | only for Kint; range now given |
| D-02 | 31, 13, 4, 2 % | 31.5, 13.3, 4.4, 1.7 % | (100/ε)/(100/ε + 8.5/3.9) | yes |
| D-05 | about -20 fJ/Vm | -19.8, -20.8 | Fig. 10b line ends, -0.0079 and -0.0083 mJ/m² over 0.40 V/nm | yes |
| D-09 | 3.4 V/nm; 1.4-fold | 3.44; 1.43 | 7.5 x 3.9/8.5; (2.18+1.00)/(2.18+0.037) | yes |
| E-01 | 17 to 90 times; -1700 fJ/Vm | 17, 87; -1730 | 0.13 mJ/m² / 7.5 and 1.5 µJ/m²; 0.13e-3/7.5e7 | yes |
| B-05 | 0.90 mJ/m², -0.04 | 0.899, -0.04 | µ0 Ms² t/2, t = 0.495 nm | yes; Fig. 2a DFT points equal Fig. 10a |
| B-02 | 0.76-0.77 nm | 0.773 (unweighted) | least squares on the five points | yes |
| F-03 (figure) | 3 to 7.5 at +10 V | about 3 to 7.5 | Fig. 5c re-rendered at 300 dpi | yes |
| E-02 (figure) | ±90 vs ±18 mT | about ±95 vs ±19 mT | Fig. 4b,c re-rendered | yes |
| C-05 (figure) | +100, -250 mT | +100, -250 mT | Fig. 3d re-rendered | yes |

## 3. Quotations

The claim check matched the 40 claim texts: 37 exactly, C-06 and F-02 as words only (a page number falls inside the sentence), and D-05 not at all because its text is a figure label; it was read in Fig. 10b and is correct. The quotations from Sec. 2.3 (p.8) and Sec. 2.4.1 (p.10) added here were checked against the text.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after the changes; the synthesis appendix was updated to match. No difference remained.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | Smaller SrTiO3 field and η < 1 both raise \|ξ\|, so -100 is a conservative floor; the caveat is stated | no | answered in the block and I-1; confidence High to Medium; Critical kept: a floor needs VCMA attribution and the pinning model, neither shown, and Sec. 3 drops the caveat | — |
| D-01 | η ≈ O(1) means order unity; the paper's own geometry gives 0.25-0.5 | no | verdict lowered to Partially Supported (Major kept: Eq. 10 uses 1) | S4.2, p.26 (Eq. 9 text, 25-50 % spread); η of 0.2-0.5 follows, the value 1 does not |
| F-05 | Grain appears at -10 V only and LMOKE also changes there; a linear electro-optic term would be odd; no rotation at normal incidence for an out-of-plane field | partly | answered in the block and I-2; Critical kept | — |
| D-03 | Stated as competitive, with [29] | yes (blocked by D-02) | none | — |
| D-04 | Factor 5 is still the same order; sign agrees | yes | none: the magnitude also rests on D-02 | — |
| D-05 | Axis or unit slip; sign unchanged | yes | none | — |
| D-07 | Purely capacitive, odd in polarity; substrate clamps piezoelectric strain | partly; the magnetoelastic estimate used d33 as if it strained the Fe in plane, which clamping prevents | estimate removed; Major kept on local strain, trapped charge and the untested attribution | p.7 (Hall bar 130 µm x 2.3 mm on Si) answers only uniform strain |
| D-08 | Ions are frozen; substrate clamps strain | partly | verdict lowered to Partially Supported; Major to Minor | Sec. 1, p.2 is an introductory assumption; Sec. 3 does not repeat it; attribution is judged at D-07 |
| D-09 | Higher permittivity does add charge | no | verdict lowered to Partially Supported; Major to Minor | Sec. 1, p.2 is motivation; Sec. 3 rests no conclusion on it; the effect on ξ is in D-02 |
| B-05 | DFT is a side check; experiment uses two methods | no | Major to Minor | Sec. 2.2, p.5-6 and Fig. 9f: anisotropy from SQUID-VSM and FMR; Sec. 3 uses no DFT anisotropy |
| C-02 | The gate result does not depend on the mechanism | partly | Major to Minor | Sec. 2.3, p.8, "Irrespective of the detailed spin-dependent scattering contributions" |
| C-05 | Offered as qualitative and approximate | no | Major to Minor; confidence High to Medium | Sec. 2.3, p.8; Sec. 3 uses MFM for inhomogeneity, which stands (C-06) |
| E-01 | Only polarity is claimed; peak heights are said to differ | partly | Major to Minor; confidence High to Medium | Sec. 2.4.1, p.10 |
| E-02 | Agreement is described as qualitative | no | Contradicted to Partially Supported; Major kept (Sec. 3 says it reproduced the magnetometry) | Sec. 2.4.1, p.10: qualitative agreement is what the maps and loops show |
| F-02 | Non-linearity is acknowledged; sign agrees | partly; the 5 % magnitude argument used room-temperature Keff and the unestablished ξ | argument removed; Major to Minor | p.12 and S5 p.27 state the non-linearity |
| F-03 | Magnetic zero unknown, so "reduced" could be relative to another level | yes | none: the text refers to the 0 V baseline and the trace rises | — |
| G-01 | Gate effect seen by two probes | yes | none | — |
| G-02 | "Candidate" is a perspective statement | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | η compared with Kint although Eq. 4 defines it against KFe/SrTiO3 ("eight times below") | 0.2-0.5 from three routes in the paper | group_D, synthesis | D-01, D-02 | D-01 yes |
| 2 | ξ floor reply not addressed | added | group_D, synthesis | D-02 | no |
| 3 | Magnetoelastic estimate ignored substrate clamping | removed | group_D, synthesis | D-07, D-08 | D-08 yes |
| 4 | Magnitude argument for F-02 unsound | removed | group_F, synthesis | F-02 | no (severity) |
| 5 | Severities above the rubric test | lowered as in section 5 | scrutiny files, synthesis | B-05, C-02, C-05, D-08, D-09, E-01, F-02 | D-08, D-09 yes |
| 6 | E-02 Contradicted although qualitative agreement holds | Partially Supported | group_E, synthesis | E-02 | yes |
| 7 | F-05 did not meet the replies from the paper | added | group_F, synthesis | F-05 | no |
| 8 | Citation entries C-006, C-009, C-010, C-011 and notes for [45], [54], [68] | tidied; claim links corrected | citations.json, 04_references | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several sources were read as abstracts only (C-003, C-004, C-007 to C-012). Recalled values used in estimates (SiO2 permittivity, normal Hall coefficient) are not sources and are listed in the synthesis limits.
