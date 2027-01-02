# Verification log

Done in a fresh context: yes
Web access: yes

Quotation matching, record lookup and the claim check were run with the method's scripts. Sources were checked against the copies opened during the review; no new source was added.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Wakeham et al., arXiv:1502.04103 | abstract | error | other (one-sided description) | patched B-11 and synthesis 3.2: the damaged layer is poorly conducting and the authors conclude the surface state survives |
| C-012 | Amara, arXiv:1812.08722 | abstract | error | misattributed (year 2019 for 2018) | patched in the citations table and Appendix B |
| C-013 | Alekseev et al., EPL 10, 457 (1989) | metadata | could not open | — | kept unverified; no verdict rests on it |
| C-014 | Eick, Inorg. Chem. 4, 1237 (1965) | metadata | could not open | — | kept unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources).

Access levels: C-001 and C-002 were read through (main text). C-004, C-005, C-006 and C-012 were recorded as full text although only passages had been read; they are now recorded as abstract, with a note.

Record lookup: 13 records match; the one mismatch was the C-012 year.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-08, summary | sheet conductance 7.0 and 6.8 mS, equal within 4 % | 7.0 and 6.8 from fitted sigma_s; 7.0 and 5.8 from the 2 K data | 62.1/8870 per cm; 405.4/60000; (1/0.0029)/60000 | no for the data: the 4 % was a property of the fit, whose S2 plateau misses the points by 15 % |
| B-03, I-2 | activation energy 4-8 meV low T, 15-20 meV at 50-60 K | 4-8 meV; 12-20 meV | -kB d ln(sigma - sigma_s)/d(1/T), sigma_s = fitted or 2 K value | partly; corrected |
| B-04, I-2 | residuals +10-12 %, -15-19 % (S1), -15 % (S2, 2 K) | +9.5 to +11.5 %, -14.9 to -19.2 %, -14.9 % | paper's equation with sigma_b of order 1e4 per ohm cm | yes |
| C-02, I-3 | bulk/surface at 2 K about 1e-48 and 1e-44 | 9e-49, 1.3e-44 | (sigma_b/sigma_s) exp(-Delta/kB T), kB T = 0.172 meV | yes |
| D-08, I-4 | gap about 97 meV; DMFT about 15 meV | 97 meV (U = 4.5), 60.8 meV (U = 0); about 15 meV | vector paths of Fig. 3 against axis ticks (40.94 px per eV); Fig. 3b of C-001 | yes |
| A-03 | 2.9 %, 2.2 %, volume 8 % | same | 7.313/7.109; 4.098/4.009; product | yes |
| B-02 | S2 rises about 23 % from 30 K | 21 % | 0.0029/0.0024 | no; corrected |
| B-07 | bulk prefactors differ about 15 % | 14-17 % | 13.9 against 11.9 | yes |
| B-09 | S/V 0.887 and 6.0 um^-1 | same | 2(t + w)/(t w) | yes |
| B-12 | ratio about 2.5-2.7 for gap 2 Delta_rho | 2.5-3.3 | 100-120 over 40 and 36 | no; corrected |
| C-01 | exponents about 1.3 and 1.4 | 1.31, 1.42 | ln of the MR ratio at 9 and 4.5 T over ln 2 | yes |

## 3. Quotations

All 45 claim texts were matched against the paper's text. Most match exactly or as words; B-05, B-09, C-06 and D-05, among the word-only matches, had their numbers checked by eye. B-12 and D-03 are not found by the plain match (subscript spacing; a column break) and were checked by hand: both are verbatim. The D-08 quotation omitted the words "great agreement" that the verdict turns on; it now includes them.

## 4. Consistency

The claim check found no difference between blocks and claims.json before the corrections. claims.json was rebuilt afterwards and the synthesis table compared with it.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | about 20 meV is an approximate scale, similar in both samples and matched by S1 at 50-60 K | partly | answered in the block; confidence High to Medium; severity stays Major (borderline) | — |
| B-04 | the model is meant only to separate two contributions, as used for PuB4 | yes (strongest reading) | none; Major stays because the quoted gap comes from this fit | — |
| B-11 | "further supported" is cautious, and conductance does scale with area | partly | literature and alternative reworded; severity stays Major | — |
| C-02 | in-gap states or an impurity band may conduct at 2 K (p. 4 mentions them) | yes | none; that channel is outside the model offered, and the summary section states the mechanism without the caveat | — |
| C-03 | the paper says further experiments are needed | yes | none; the summary section ignores that caveat | — |
| C-05 | the sentence only denies a single pristine channel | yes | none; it still asserts two carrier types from one exponent | — |
| D-08 | agreement is meant qualitatively (insulator, inversion, index) | partly | answered in the block; confidence High to Medium | — |
| D-11 | non-magnetic order is the physical choice and the index agrees with DMFT | partly | answered in the block; Major stays | — |
| D-12 | lattice effects of U are in the Supplemental Material | no | claim of "no lattice benchmark" withdrawn; verdict and severity stay (low-energy spectrum differs; phonons not benchmarked) | p. 4 points to the supplement for the lattice only |
| E-01 | "exhibits characteristics" is already hedged | no | answered in the block; Major stays, a judgement experts may weigh differently | — |

No severity was lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Sheet conductances "equal within 4 %" used a fitted sigma_s that misses the S2 data | 7.0 and 5.8 mS, about 20 % | group_B, 05, 06 | B-08, B-09 | no |
| 2 | Damage literature presented as showing a conducting damaged layer without its authors' conclusion | reworded; the skin is marked as the reviewer's hypothesis | group_B, 06, citations | B-11 | no |
| 3 | "No lattice property is benchmarked" ignored the supplement the paper points to | limited to the main text and to phonons | group_D, 06 | D-12 | no |
| 4 | D-08 quotation lacked the assessed words; LDA-DMFT closeness stated by C-001 not used; reply not addressed | added; confidence Medium | 02, group_D, 06 | D-08 | no (confidence) |
| 5 | D-07 said "narrow 5f bands" for the U = 0 panel | reworded | group_D | D-07 | no |
| 6 | Activation range; B-03 confidence High on a judgement | 12-20 meV; Medium | group_B, 06 | B-03 | no (confidence) |
| 7 | S2 rise 23 %; DFT ratio 2.5-2.7; top of valence band -0.04 eV | 21 %; 2.5-3.3; about -0.03 eV | group_B, 00 | B-02, B-12 | no |
| 8 | Four sources recorded as read in full; C-012 year | access lowered; year fixed | citations, 04, 06 | D-16, C-06 | no |
| 9 | Replies to E-01 and D-11 not stated | added | group_D, group_E | E-01, D-11 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the wrong year or the one-sided description.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (the comparison of phonon softening with SmB6, noted as unchecked in D-16) and C-014 (the paper's literature lattice values; A-03 rests on C-002 instead).
