# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source was found in error or could not be opened.

Valid: C-001 to C-020 (20 sources). Records: the lookup matched all 20 after the year was added to C-004 (C-006 had been rate-limited on the first run and matched on the second). Quotations: found in the fetched texts (C-001 to C-004, C-007, C-015, C-016) or in the OpenAlex abstract (the others; C-006 and C-011 differ only by math markup). C-004 (lines on the 7 T field, its reference 23 being Milano and Grimsditch 2010, heating behaviour, bulk positions, laser power) and the abstracts of C-005, C-006 and C-010 were also read for the statements attached to them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, D-07 | 399 nm | 398.6 nm | 1/1326 - 1/1400 cm | yes |
| C-04, summary | 574.8, 572.4, 2.4 nm | 574.81, 572.38, 2.43 nm | 1e7/(18797 - shift) | yes |
| C-04 | under about 6 nm at 785 nm | 5.7 nm | same, 785 nm | yes |
| C-02, D-07 | 7.14, 7.54 µm | 7.143, 7.541 µm | 1e4/1400, 1e4/1326 | yes |
| E-01 | 3.0e-7 eV | 2.96e-7 eV | 2π·2.8e6·4.3e-15·5.2·400/532 | yes |
| E-01 | larger by about 5e13 | 5.4e13 | 1.6e7 / 2.96e-7 | yes |
| B-04 | 3.85e-3 eV | 3.85e-3 eV | 4.136e-15·9.3e11 | yes |
| D-05 | 0.47 cm^-1; about 160 times | 0.467 cm^-1; 158 | 2·5.79e-5·0.5 eV; 74 cm^-1 / that | yes |
| D-05 | 9.2 meV | 9.17 meV | 74·0.123984 | yes |
| E-02 | 2.8 GHz/kOe | 28.0 GHz/T | g·µB/h | yes |
| B-03 | 3.9e-13, 1.3e-8 | 3.9e-13, 1.27e-8 | exp(-200/7), exp(-200/11) | yes |

The figure images of Figs. 3 and 4 were looked at again; the positions and heights used by the Critical findings agree with them.

## 3. Quotations

All 39 claim texts were matched against the paper text: 36 exact. B-05, C-01 and D-03 were not matched only because a word is hyphenated across a line break (nano-/oscillators, laser-/induced, two-/magnon); checked by hand, verbatim. C-07 was extended to include the words "The analogous behavior observed here suggests that"; it matches.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. No difference of verdict, severity or confidence with the synthesis appendix was reported by the validator.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02, C-03 | Fig. 3 reports mid-infrared reflection spectra measured with a mid-infrared photodiode | yes: the only source described is the 532 nm laser (C-02) | none | — |
| C-04, D-07 | The 400 nm is read directly from Fig. 3, not only converted | yes, C-02 and C-04 | none | — |
| D-05 | Unchanged phonon bands rule out an instrumental offset, and the shift saturates | yes: offset argument granted; no repeat or control; no Raman data above 5 kOe (D-10) | none | — |
| E-01, E-03 | The exponents lost a minus sign | yes: the mantissas still disagree | none | — |
| E-04 | exp(-200/7) excludes Py spin current | yes: granted under B-03, but the effect whose origin is claimed is not established and no sample without Py was measured | none | — |
| E-05, E-06, E-07 | Figs. 3 and 4 agree with each other | yes: D-07 shows they are not independent | none | — |
| E-08 | "Magnon current" is interpretive language | yes: no current is measured (E-08, B-06) | none | — |
| B-04 | A printing error; the zero-field splitting itself is right | partly | severity lowered Major to Minor | Fig. 2(b) (p. 5) gives the two frequencies and the summary (p. 11) claims only a finite zero-field energy, which holds at 3.8 meV. The 10^7 eV comparison fails separately under E-01 and E-03. |
| C-05 | Power was chosen to limit heating (p. 4); phonons are unchanged | yes, C-01, C-05 | none | — |
| C-07 | The paper only says the analogy "suggests" a related mechanism | no | severity lowered Major to Minor; claim text now includes the hedge | p. 6, "The analogous behavior observed here suggests that"; no other conclusion rests on the plasmonic analogy, which can be labelled speculation or removed |
| B-06, D-09, E-09, E-10 | These are interpretive readings of an established NiO magnon band | yes, in each block | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-04 rated Major although correcting the number leaves the conclusion it serves standing | Minor; moved to the minor points | group_B, synthesis, claims.json | B-04 | no (severity only) |
| 2 | C-07 quoted without the paper's "suggests" and rated Major | Hedge quoted; Minor; moved to the minor points | registry, group_C, synthesis, claims.json | C-07 | no (severity only) |
| 3 | "NiO magnon frequencies move very little" and "GHz shifts" attributed to the abstract of C-005, which does not say so | Attributed to C-004's summary of C-005 | group_C, group_E, citations.json | C-03, E-05 | no |
| 4 | E-01 said no readable source of [41-50] contains the expression, though most were not read in full or at all | Narrowed to what was read | group_E | E-01 | no |
| 5 | Synthesis said Raman positions sit 100 cm^-1 below bulk, which was shown only for the two-phonon and two-magnon bands | Restricted to those bands | synthesis | D-01 | no |
| 6 | "Leaving the 2LO phonon" overstated C-004 | "affects the 2LO phonon much less" | synthesis | D-05 | no |
| 7 | Limits list named Hutchings and Samuelsen twice | Duplicate removed | synthesis | — | no |
| 8 | E-02 block had no claim quotation and an empty "Would settle it" | Filled | group_E | E-02 | no |
| 9 | C-004 reference lacked a year and did not note the differing arXiv title | Year and note added | citations.json | — | no |
| 10 | Registry said "about 150 times" the Zeeman energy | 160 | registry | D-05 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. Not outside citations, and marked as such where used: the NiO powder-pattern intensity order (A-02, from recollection) and checklist items P-10 and P-12 (unverified judgement). Several sources were read only as abstracts, and many of the paper's references were not checked for content (synthesis, Appendix C).
