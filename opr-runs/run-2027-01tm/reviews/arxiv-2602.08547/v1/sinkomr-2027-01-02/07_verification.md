# Verification log

Done in a fresh context: yes
Web access: yes

Record lookups were run on all 14 entries; all match (three long titles with markup compared by hand). Source statements were checked in the preprint copies the review had read.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Chi et al. 2018, MoP ([13]) | metadata | could not open (not attempted beyond the record) | | added as unverified; no verdict rests on it |
| C-012 | Liu et al. 2017, HfTe5 ([23]) | metadata | could not open (not attempted beyond the record) | | added as unverified; no verdict rests on it |
| C-013 | Qi et al. 2016, HfTe5 ([28]) | metadata | could not open (not attempted beyond the record) | | added as unverified; no verdict rests on it |
| C-014 | Osakabe and Kakurai 2008 ([33]) | metadata | could not open | | added as unverified; F-04 rests on C-010 |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources). The review's wording about C-001 (A-08, B-05, F-06) and C-004 (D-10) was narrowed to what the sources say (section 6).

## 2. Numbers

Recomputed from the paper's figures, rendered at 300-600 dpi.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, methods Topic 3: Fig. 9 parameters | as in 00_extraction | same within reading error | marker centres on the log axes | yes |
| I-2: ρ0 ratio, 1-3 GPa | 10-15 | 10.6, 12.2, 14.2 | 1/(e Σnμ) over Fig. 2 as labelled | yes; restated 10-14 |
| I-2: ρ0 ratio, 4-6 GPa | 90-400 | 398, 160, 94 | as above | yes |
| I-2: after factor 10 | 40, 16, 9 | 40, 16, 9.4 | ratios / 10 | yes |
| D-01: conductivity carried at 4-6 GPa | a few per cent | 2.5, 6, 11% | inverse of the line above | partly; restated 2-11% |
| I-2, Topic 3: model MR | ≤5% (1-3), 18, 39, 1790% | 4.7, 3.2, 1.8, 17.5, 38.6, 1791% at 8 T | ρxx = σxx/(σxx²+σxy²) | yes |
| D-01: Fig. 12 curves | fail at 2 and 5 GPa | 2 GPa model/plot 2.0 (2 T), 1.46 (5 T); 5 GPa model +0.006 (0.8 T), −0.026 (5 T) ×10^5 against plotted +, +0.0013; 1, 3, 4, 6 GPa within about 20% | Eq. 2, paper's sign convention (σxy has the sign of ρxy) | yes |
| D-01: 5 and 2 GPa against Figs. 2-4 (new) | not stated | 5 GPa, 5 T: −0.025×10^5 (model −0.026); 2 GPa, 5 T: −2.2×10^5 (model −2.13, Fig. 12b −1.46) | σxy = ρxy/(ρxx²+ρxy²), Fig. 2 as Ω cm | added |
| D-06 | 8×10^22 → 1.5×10^24 rising | 8.2×10^22, 4.7×10^23, 1.55×10^24 | Fig. 9 | yes |
| D-07 | nh/ne about 1.3, MR 1800% | 1.29, 1791% | Fig. 9 | yes |
| A-07 | about 3% remains; MR at 8 GPa zero within about ±1% | 3.1%; noise band about −0.5 to +1.2% | 2.7×10^-6/8.7×10^-5; Fig. 3h | yes |
| B-02 | exponents 0.40, 0.67; 6 GPa omitted | 0.40, 0.63, 0.88 | log2 of MR(8 T)/MR(4 T): 107/81, 218/141, 1340/730 | partly; 6 GPa added |
| E-01 | b 2.6% large, c 0.2% small, a 1.3% large | 2.61, −0.22, 1.30% | 14.87163/14.493, 13.6695/13.700, 4.03476/3.9830 against C-002 | yes |
| E-07 | electrons exceed holes 40-50 times | 43, 51 | Fig. 9 | yes |
| D-08 | 5×10^26, 9×10^26 m^-3 | 5.3×10^26, 8.9×10^26 | n = B/(eρxy), Fig. 4f | yes |
| A-02, A-04, A-06 | 6.7, 9, 2.5 | 6.7, 9.1, 2.6 | Fig. 2 values | yes |

## 3. Quotations

All 44 claim texts were matched against the plain text extraction: 42 exactly. D-04 (a hyphenated "hole-like") and D-09 (page break) were checked by hand and are verbatim. Source quotations in `citations.json` were matched against the preprint texts; C-003 is split by a page number and was checked by hand. Lattice constants, the §IV pressure argument and the Fig. 4 caption were read in place.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after rebuilding `claims.json` from the blocks. The synthesis header said citation verification "all" while `run.json` said "partial"; both now say partial.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-07 | The drop reaches about 3% and superconductivity is known in this compound; the field runs may differ in temperature or current | yes, block and I-1 | none | — |
| D-01 | §IV says the model is a simplified, effective description | no | answered with evidence: §IV "quantitatively confirmed" and §I "perfect balance" do not carry the caveat through; ρ0 and MR still fail | — |
| D-05 | The high-field Hall sign change shows growing hole weight whatever the fit | yes | none (narrowed form is what the block states) | — |
| D-07 | Large MR with small Hall signal points to compensation, and the wording is "potentially" | yes | none; §I states "a perfect balance" without hedge | — |
| D-10 | Two-band models are common and C-004 itself uses two channels | partly | answered with evidence: C-004's scheme constrains the fit with Hall and MR data | — |
| D-06 | Only the electron fraction was meant; compensation does not need the density to fall | no | severity lowered Major → Minor | §IV, p.9 ("evolves from the electron dominated band at low temperature to the nearly perfect electron hole compensated band at 6 GPa") and Fig. 9: the compensation conclusion holds with rising electron density, so only this half-sentence of §V needs correcting. A judgement call |
| E-01 | A transcription slip; the calculation optimizes its own cell | no | severity lowered Major → Minor | §III.C, p.7 ("by optimizing the atomic positions and lattice parameters"): the experimental values are not inputs, so bands, DOS and what rests on them are unchanged |
| E-07 | "Substantiated" is only a qualitative statement | yes | none: the claim still has to be narrowed to pressures up to 6 GPa | — |
| E-08 | The structural part is hedged ("possibly") and cites Zhou et al. | yes | none: "we demonstrate" still depends on A-07 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 omitted Fig. 3f, which the sentence cites and where the exponent is about 0.9 | 6 GPa added; exponent at 5 GPa 0.63 | group_B, synthesis | B-02 | Contradicted → Partially Supported |
| 2 | D-08 said one carrier type cannot give the MR; several hole bands could | argument rewritten (one-band mobility from Fig. 6f too small; linearity does not show single-carrier transport) | group_D, synthesis | D-08 | Contradicted → Unsupported |
| 3 | D-06 rated Major | see section 5 | group_D, synthesis (main problem moved to minor points) | D-06 | severity Major → Minor |
| 4 | E-01 rated Major | see section 5 | group_E, synthesis | E-01 | severity Major → Minor |
| 5 | Fig. 12 mismatch presented without noting that the Fig. 9 values agree with Figs. 2-4 at 2 and 5 GPa; effective-parameter caveat not addressed; "a few per cent" | added; restated 2-11% | group_D, methods, synthesis | D-01, D-05 | no |
| 6 | Daphne 7373 was said not to be Zhou et al.'s medium; they used it for Raman spectra | restricted to transport runs | group_F, methods, ref_25, synthesis | F-06 | no |
| 7 | Zhou et al. "maximum near 6 K" is a partial second transition; bulk maximum is 4.0 K | corrected | group_A | A-08 | no |
| 8 | Zhou et al.'s monotonic MR trend does not reach 5 GPa | stated | group_B | B-05 | no |
| 9 | Use of C-004 described without its own two-channel scheme | stated | group_D, ref_41, synthesis | D-10 | no |
| 10 | Sources named in findings but missing from the citations table | C-011 to C-014 added as unverified | citations.json, synthesis | F-01, F-02, F-04 | no |
| 11 | Fig. 2 unit inference had no internal check | added σxy check at 1 GPa against Fig. 12a | methods | D-01 | no |
| 12 | C-010 quotation does not name the media | note added | citations.json | F-04 | no |
| 13 | H-6 (extraction) and D-06 headline status differed | note added | 00_extraction | D-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [13] (C-011), said by its title to report superconductivity in MoP (F-02); [23] and [28] (C-012, C-013), said to concern HfTe5 (F-01); [33] (C-014), not read, with F-04 resting on C-010 instead. No verdict of Contradicted and no Major finding rests on them.

Not verified: the published versions of the paper and of the sources (preprints only); the temperature-dependent values in Figs. 5 and 6 behind D-03 were not re-read.
