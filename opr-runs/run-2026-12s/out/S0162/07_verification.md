# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Pollert 1983 | metadata | could not open | none | kept as unverified; no finding rests on it |
| C-008 | Khademi 2012 | metadata | could not open | none | kept as unverified; no finding rests on it |

Valid: C-001 to C-006 (6 sources). Records: 8 of 8 match the lookup (C-005 and C-006 timed out once; C-006 then lacked authors, which were added). Quotations compared with the saved source text or abstract: C-001, C-002, C-003, C-004, C-006; C-005's quotation (a title) was replaced by a sentence from its body.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | hematite 8.7, 17.7, 27.0, 36.5 % | same | 6(1-x)*159.69 / (x*1111.46 + 6(1-x)*159.69) | yes; "same size" overstated at x = 0.6 (26.39 found), reworded |
| A-03 | Eu on Fe in B10E02 (added) | 1.4 % | 0.1*159.69 / (1130.7 + 0.1*159.69) | new |
| A-05 | charge-balanced O about 19.2 | 19.17 | (2 + 3*12.11)/2 | yes |
| D-06 | K 1.34, 1.15 (cubic); 0.71, 0.61 (uniaxial); 3.8, 3.2 Merg/cm3 | same | Ms*sqrt(b/c), b = 19.1 and 22.4 kOe^2, c = 8/105 or 4/15; times 5.28 | yes; b re-derived from Fig. 7a pixels: 19.0-19.2, 22.2-22.6 |
| E-01 | 14 pA, 3 pA | 13.9, 3.1 pA | sigma * 2e4 V/m * 3.85e-5 m^2 | yes |
| E-03 | rise 0.78 against ln(90/37) = 0.89 | 0.89 | read from Fig. 9a | yes |
| E-03 | R/xi 0.35-0.54, 0.66-0.80, 0.9-1.8 | same | 0.25*sqrt(T0/T) over each fit window | yes |
| F-01 | eps_r 0.0049; slope 6.6e-4 at eps_r = 5 | 0.00489; 6.56e-4 | q/(4 pi eps0)/(s kT)^2; all six Table 5 values reproduce from Fig. 12 slopes | yes |
| F-01 | power-law slopes within about 15 % | 3-12 % | 2m/sqrt(E) at mid fit window | yes |
| F-02 | Table 5 permittivity (r not stated) | r = 1 | q/(pi eps0)/(kT s)^2 with BM slope about 0.0047 read from Fig. S3 gives 0.39 (table 0.41) | yes |
| G-04 | stray loop 0.2-7 cm2 | 0.2-6.9 cm2 | V/(2 pi 973 * 4e-4 T), V = 0.05-1.7 mV | yes, at 973 Hz only; now stated |
| G-05 | Fig. 14 maxima | within 0.005-0.01 | read from Fig. 14 | yes |
| B-05 | 34, 21, 31, 9, 28, 35 % | same | Table 3 area ratio | yes |
| B-02 | "eight-fold" | 6.25 from Table 2; 7.8 in Fig. 3b | 1.00/0.16 | partly; reworded |
| G-03 | five entries with 0 < gamma < 1 | four | Table 6 | no; corrected |
| Methods, I-2 | low-T currents up to about 150 pA; "picoamperes" | up to under 1 nA | about 1e-9 S/m (Fig. 8d) * 2e4 * 3.85e-5 | no; corrected |

## 3. Quotations

All 45 claim texts were matched by script: 41 exact, A-09 and E-01 match as words (symbols and line breaks; checked by eye), B-07 and G-06 are not found because a hyphenated word is split across a blank line. Both had lost the first half of that word ("sub-component", "non-stoichiometric"); for G-06 this reversed the meaning. Corrected and checked by hand. Block quotations used by F-02 ("is affected by Poole–Frenkel emission") and G-04 ("effectively minimizing inductance effects") were taken from the text of Secs. 3.6.2 and 2.2.

## 4. Consistency

claims.json is built from the registry and blocks. The synthesis Appendix A was updated by hand for the two confidence changes (D-06, E-03) and the D-02 title; no other difference found in verdicts or severities for the edited claims. Block files and registry matched their generator before editing.

## 5. Defence pass

No verdict or severity was lowered.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (Critical) | Refinement and micro-Raman both place Eu on Fe (Conclusions) | refinement yes, Raman no | answered with evidence | — |
| A-03 (Critical) | B10E02 has hematite without Ba shortfall; Sec. 3.1 already credits non-stoichiometry | partly | answered with evidence; wording narrowed | — |
| E-03 (Critical) | Four samples do rise with T and have R/xi near or above 1 | partly | answered; confidence High to Medium | — |
| F-01 (Critical) | Plots are linear; the permittivity is "dynamic" (p.22) | yes: below 0.01 is unphysical for any definition | none | — |
| F-02 (Critical) | Text calls it unsuitable only at high field and p.22 keeps it for bulk conduction; factor r in eq. 3 | no | answered with evidence | — |
| G-04 (Critical) | Geometry minimizes induction (Sec. 2.2) | no | answered with evidence | — |
| A-05 | Excess oxygen is a refinement artefact of little consequence | yes: it tests the model behind A-02 | none | — |
| B-01 | Hematite bands clearly grow | yes | none | — |
| B-02 | Mixed E1g/Eg* label allows overlap | no | answered with evidence | — |
| B-03 | Fig. 3 uses a different normalisation from Table 2 | no | wording corrected; verdict stands (no control separates Eu from Ba loss) | — |
| B-04, B-05 | Standard three-component O 1s practice | yes [C-002] | none | — |
| C-01, C-02 | Tauc and XPS edge analysis are routine | yes | none | — |
| D-02 | Sec. 3.5 attributes coercivity to Eu, not hematite; endpoints are correct | no | answered; title reworded | — |
| D-06 | Fit ran to 90 kOe, not the 40 kOe shown | partly | caveat added; confidence High to Medium | — |
| D-10 | Both soft and hard samples are shown | yes | none | — |
| E-01, E-02 | Activation is clear over orders of magnitude | yes | none | — |
| E-04 | Sec. 3.6.1 already excludes B10E02; R > xi elsewhere | yes; competing laws still untested | none | — |
| F-04 | Hysteresis is visible and temperature dependent | yes | none | — |
| G-01, G-02 | Two geometries give consistent MR | yes: neither has a zero-field trace | none | — |
| G-05 | Several Eu samples exceed BM | yes: no monotonic trend | none | — |
| G-06 | Properties clearly change with recipe | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Two claim quotations truncated mid-word | restored "sub-", "non-" | registry, blocks, claims.json | B-07, G-06 | no |
| 2 | A-03 said the shortfall gives hematite of the same size and needs no Eu | narrowed; B10E02 and Sec. 3.1 addressed | group_A, synthesis | A-03 | no |
| 3 | A-02 ignored the Raman support claimed in the Conclusions | added | group_A | A-02 | no |
| 4 | Fig. 3 intensities called inconsistent with Table 2 without noting a per-sample factor | restated as unstated normalisation | group_B | B-03 | no |
| 5 | "Eight-fold" given without Table 2 value; "all 20 bands" identical | qualified | group_B, synthesis | B-01, B-02 | no |
| 6 | F-02 omitted that p.22 again invokes Poole-Frenkel; r not considered | added | group_F, synthesis | F-02 | no |
| 7 | F-01 slope-ratio range omitted B10E02; abstract lower barrier not flagged; m range narrow | fixed | group_F | F-01 | no |
| 8 | G-03 count of sub-linear entries | five to four | group_G | G-03 | no |
| 9 | G-02 coefficient span ignored units; G-04 omitted Sec. 2.2 statement and frequency of the voltage range | qualified | group_G | G-02, G-04 | no |
| 10 | D-02 titled as a hematite trend the quoted sentence does not state | retitled; Sec. 3.5 noted | group_D, synthesis | D-02 | no |
| 11 | D-06 and E-03 confidence | High to Medium | blocks, synthesis | D-06, E-03 | no |
| 12 | A-08 smallest BM esd | 0.010 to 0.009 | group_A | A-08 | no |
| 13 | Fig. 1 caption error described as a swap of h and i | panels g to i mislabelled | synthesis, methods | none | no |
| 14 | Low-T current size | corrected | methods, synthesis | E-01, E-03 | no |
| 15 | Copy errors in reference deep-dives | [47] sentence removed from ref_15; "see Phase 1" rows filled | ref_15, ref_47 | none | no |
| 16 | C-005 quote was a title; C-006 lacked authors | fixed | citations.json | none | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Pollert: the paper's electron affinity; the review only notes it belongs to another compound, which the paper itself says) and C-008 (Khademi: introduction comparison; no finding). C-004 is abstract only; the permittivity criterion beside it is the reviewer's judgement.
