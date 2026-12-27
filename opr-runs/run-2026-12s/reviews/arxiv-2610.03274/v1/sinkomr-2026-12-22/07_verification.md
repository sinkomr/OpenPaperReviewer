# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Zelezny et al. 2023 | abstract | error | other (quotation not verbatim) | patched; the statement it supports is unchanged |
| C-009 | JCGM 100:2008 | metadata | could not open (record only) | none | stays unverified; used only as a methods standard |
| C-010 | Wilkinson et al. 2016 | metadata | could not open (record only) | none | stays unverified; used only as a methods standard |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008 (7 sources). Quotations for these were matched against the downloaded texts. For C-001 to C-004, which Critical and Major findings rest on, the relevant passages were read again (C-001: Table 1, MAPbBr3 lines at 39 and 47 cm^-1, both octahedra twist).

Record lookup: DOI records match for C-001 to C-005, C-008 to C-010. C-006 and C-007 failed only because the reference text gave no year; 2025 and 2022 were added from the arXiv records. The publisher correction on C-008 was not read; an addendum is recorded for C-010 and was not read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, I-3 | 0.64 THz | 0.636 THz | 2 x 3.685e-19 J / (1.327e-25 kg x 3.481e-19 m^2) = 1.596e25 s^-2; root 3.99e12 rad/s; /2 pi | yes |
| D-05 | 5 THz needs about 4 eV/A^2, gap about 140 eV | 4.1 eV/A^2, 142 eV | M (3.14e13)^2 / 2 = 65 J/m^2; x (5.9 A)^2 | yes |
| D-05 | 1.3 THz at a = 3 A | 1.25 THz | 0.636 x 5.9 / 3 | yes |
| D-06, I-3 | 3.13 THz; 7.7 THz | 3.13; 7.68 | sqrt(9 + 2 x 0.636^2); sqrt(9 + 50) | yes |
| D-06 | 1.13 THz, ratio 1.7 | 1.13, 1.66 | sqrt(0.462 + 0.809) / 0.68 | yes |
| Plain-language summary | about eight times | 7.9 | 5 / 0.636 | yes |
| 05 Topic 3 table | all rows | identical | appendix code rerun | yes |
| 05 Topic 3 conclusion | B weak but present for IRRS with two modes; IRS B depends on damping | holds | code rerun with carrier 0.3 to 0.6 THz, width 0.4 to 0.8 ps, delay range 6 or 12 ps: IRRS with 0.35 coupling B = 0.26 to 0.48; IRS at 0.006, 0.57 to 1.09; at 0.04, 0.26 to 0.42 | yes |
| C-03, I-5 (now a minor point) | eps2 width 0.055 THz, gamma 0.04 | 0.052 THz, 0.038 | read at 900 dpi; width / (2 x 0.68) | yes |
| C-11 | free terms of Eq. B7 twice too large; A_IR needs a sum | confirmed | solving with Q(0) = Q'(0) = 0 gives -(w_IR/w_R^2) cos(w_R t +/- phi)/(2 w_IR -/+ w_R); printed B7 has 2 w_IR in place of w_IR (page image). Gaussian transform of a cosine pulse is a sum | yes |
| B-04 | B "about twice the background" | B 0.15, background median 0.03, 99th percentile 0.11 | colours of Fig. 3c mapped to its colour bar | no; reworded |
| C-05, I-1 | B about half of A1 or less; strongest peak in the IRS panel | B/A1 = 0.36; yes | same mapping; visual check of the IRS panel | yes |
| C-02 | 28 ps; 0.012 THz | 27.7 ps; 0.0115 THz | 1/(0.005 x 7.23); 2 x 0.005 x 1.15 | yes |
| A-05 | slopes 1.84, 1.96 | 1.85, 1.95 | log ratios of the stated end points (points not re-read) | yes |

## 3. Quotations

All 31 claim texts were matched mechanically against the paper text: 23 exact, 5 as words only (A-04, B-01, C-10, C-12, D-06), 3 not found (A-01, C-09, D-05). The three were checked by hand and differ only in symbols and line breaks. The quotations in the synthesis and in the Critical and Major blocks were checked by hand against the text. One source quotation (C-005) was not verbatim and was corrected.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks after the changes below; `build_claims.py` reports no problem. Before the changes the same script also reported no difference between blocks and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06 (Critical) | Both routes in Fig. 3c involve the 0.68 THz IR mode, and Sec. IV says A1 and A2 have the same origin in both; "phonon-mediated" survives | partly | verdict lowered to Partially Supported, severity to Major | Sec. IV, "peaks A1 and A2 obtained within the IRS framework share the same physical origin as those in the IRRS mechanism", with Fig. 3c (TPA line) and Sec. III (frequency match): a narrower form, involvement of the 0.68 THz mode, stands. The wording "not excited directly" and "anharmonic" does not |
| C-07 (Critical) | B sits at omega_tau = 0.68 THz and at twice that frequency; a one-mode IRRS model does not give it | yes: a second Raman mode puts IRRS intensity at the same point | none | — |
| C-08 (Critical) | A nonzero coupling is implied by the IRS account of B | yes: rests on C-07, no magnitude | none | — |
| D-02 (Critical) | The abstract says only "suggests"; Secs. I and V.B leave relevance to future work; Eq. 6 is a correct derivation | yes: the suggestion is drawn from an observation that is not established; the derivation shows a possibility, not what these data suggest | none | — |
| A-04 (Major) | The sentence itself says B was observed before; only the novelty wording is wrong; 1.41 THz at 100 K need not be the same line | partly | severity lowered to Minor; confidence to Medium | Sec. III, "although it has been observed in previous TKE measurements16 and also in a static low-temperature Raman scattering experiment17": no conclusion rests on the word "discussed"; the effect of the known mode is carried by C-07 |
| B-04 (Major) | The patch is visible above background where the single-pulse line also is | partly | severity lowered to Minor | Fig. 3c data panel and Fig. 2c: a weak feature stands; what is missing is its uncertainty. The weight placed on it is judged under C-05 and C-07 |
| C-03 (Major) | App. A states how the heights change with damping, and Fig. 5 shows all three peaks over an order of magnitude | partly | severity lowered to Minor | App. A and Fig. 5: the peaks persist over the stated range, and larger damping lowers B toward the measured height, so no conclusion changes; a fit of the damping is still needed |
| C-04 (Major) | TPA gives a line, the data give points | yes: internal field not modelled; an outside thin-film result for the single-pulse line added to the block | none (headline and Partially Supported is Major) | — |
| C-05 (Major) | As a statement about the one-mode model it is correct | yes: the model omits a known mode | none; block notes that heights depend on damping | — |
| D-01 (Major) | The 2D map does separate TPA from the other two | yes: it does not separate IRS from IRRS | none | — |
| D-05 (Major) | Sec. V.B calls it an upper bound "based on general considerations" | yes: the expression evaluates to about 0.6 THz, and the text draws "readily detectable" from 8 THz | none | — |
| D-06 (Major) | Worded "could account", and lambda is left to future work | yes: the sentence relies on the large ratio, which goes with D-05 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-06 rated Unsupported, Critical although the review stated a supported narrower form | Partially Supported, Major; issue I-2 moved to Major; summary and headline table updated | group_C, 06, claims.json | C-06 | yes |
| 2 | A-04 severity above what its own correction requires | Minor, confidence Medium | group_A, 06, claims.json | A-04 | no |
| 3 | B-04 severity; background level misdescribed | Minor; measured levels given | group_B, 06, claims.json | B-04 | no |
| 4 | C-03 severity; paper's App. A not weighed | Minor; issue I-5 moved to the minor points | group_C, 06, claims.json | C-03 | no |
| 5 | IRS height mismatch stated without saying that damping removes it | qualifier added | group_C, 06 | C-05 | no |
| 6 | Outside thin-film evidence against propagation for the single-pulse line omitted | added | group_C | C-04 | no |
| 7 | Quotation from C-005 not verbatim; years missing in C-006, C-007 | corrected | citations.json, ref_18, 06 | B-05, C-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (the misquoted wording no longer appears; C-005 is kept with status corrected).

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-009 and C-010 (what standard practice requires in methods Topics 4, 5 and 7); no verdict rests on them. Ref. [18] (C-005) was read only as an abstract, so the 0.68 THz frequency and damping and the eps2 curve are unchecked against it (B-05, C-03). The publisher correction on ref. [35] was not read. The published ref. [13] was not opened. The 2.3 eV gap and 5.9 A lattice constant are assumed values. The re-simulation uses an assumed pump and neglects propagation and back-action.
