# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review folder, not the reasoning that produced them; model claude-sonnet-5-6)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Mesaros et al. 2024 | full_text | error | other | The review said the source needs no magnetism and omitted that it names Fe clusters as the likely debris. Reworded A-03, C-04, D-07 and the synthesis; status corrected |

Valid: C-001 to C-004, C-006 to C-012 (11 sources). All 12 records match on lookup. Quotations for C-001 to C-007 and C-009 to C-011 were found in the opened copies; C-008 against the Europe PMC abstract. C-008 was opened as an abstract only, so the review's statements about what it does not report are now limited to the abstract. C-012 (ref. [49], used in B-10) had no entry; it was opened (arXiv abstract) and added.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-2 | 3.5 k_B T = 0.33 meV at 1.1 K; separation 0.28 meV | 0.332 meV | 3.5 x 0.08617 meV/K x 1.1 K | yes; not a strict resolution limit: two sharp levels at ±0.14 mV convolved with the Fermi derivative dip by 1.7 % at zero (dip appears above a half-separation of 0.125 meV). Caveat added to B-03 |
| B-05 | ±0.14 mV, 1.1 K: one maximum, FWHM 0.60-0.64 mV | same | two Lorentzians (HWHM 0.08 or 0.05 mV), heights read from Fig. S2b, convolved with -df/dE | yes |
| B-05 | ±0.16 mV, 1.0 K: double maxima at points 1, 3, 4 | points 1, 3, 4 and barely 6; dips at most 3 % | same | yes; point 6 added. Fig. 2f as plotted shows shallow double humps |
| E-05 | asymmetry 0.11; repeats differ by 0.18 and 0.26 | 0.108; 0.18, 0.26 | Fig. 5k read as 1.58, 1.98, 1.40, 1.72 | yes |
| D-03, E-09 | vortex spacing 49 nm at 1 T, 45 nm at 1.2 T | 48.9, 44.6 nm | 1.075 sqrt(flux quantum / B) | yes |
| A-05 | Table S2 values | S1g 2.26 nm, 1.94 Å; S5c 2.14 nm, 2.312 Å | Table S2 read from the page | values yes; verdict no (see section 5) |
| E-07 | points 1 and 2 about 4 nm apart | 4.4-5 nm | Fig. 5b against its 4 nm scale bar | reworded to 4-5 nm |

## 3. Quotations

All 45 claim texts were matched against the paper's text: 42 exact, E-03 and E-09 as words only (page number inside the sentence) and E-07 not matched (hyphenation of "zero-energy" at a line break). These three were read by hand and are correct. Quoted strings in the scrutiny, methods and synthesis files were matched against the paper and source texts with no real mismatch.

The claim text of A-06 was a sentence fragment that stated nothing about switching the tip. It was replaced, in the registry and the block, with the verbatim sentence of Supplementary Note 2 that does.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after rebuilding it from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 (Contradicted) | Note 1 discusses the Fig. S1 profiles, among which 2.26 nm and 0.19 nm are the extremes; Fig. S5c is a later profile of the same bend at another bias and only strengthens the comparison | no | verdict changed to Supported, severity removed | Supplementary Note 1 (Fig. S1c-h, Table S2): the sentence follows the description of those profiles |
| B-03 | The text hedges ("as if splits") and Note 3 models the broadening | in part | none: the Discussion states that a splitting was observed | — |
| B-04 | A single Majorana state cannot split | yes | none | — |
| B-06 | The sentence claims the intensity distribution, which Fig. S3b reproduces qualitatively; Note 3 says the shift is small; the splitting is modelled by the toy model | no | severity lowered, Major to Minor | Results p. 6 (wording limited to intensity distribution); Supplementary Note 3 ("The effect in this case is small"); Discussion p. 10 (splitting attributed to the mixed-peak model). B-04 keeps its own rating, so no conclusion rests on this model alone |
| B-08 | Hedged "most probably" | yes | none: the abstract states the origin as demonstrated | — |
| B-09 | Discrete peaks and patchy weight exclude a uniform edge mode; ref. [55] illustrates that edge states fill a gap | in part | severity lowered, Major to Minor (as for the parallel claim C-01) | Fig. 2b-d; Fig. 1l and Results p. 5 ("very inhomogeneous spatial distribution"). The localized character of the observed states survives with the scope stated |
| C-04 | Patchiness and a symmetric pair point to impurities | yes | none | — |
| D-07 | Ref. [41] finds such defects trivial and names Fe clusters | in part | answered: wording corrected; the magnetic coupling is still not shown | — |
| E-04 | Any energy shift excludes a Majorana state | yes | none | — |
| E-09 | Field and spatial data together exclude it | yes | none | — |
| F-02 | The Introduction and Results say "suggest" and "most likely" | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-05 judged outside the scope of the sentence | Supported, no severity; removed from minor list and checklist P-3 | group_A, 05, 06 | A-05 | yes: Contradicted to Supported |
| 2 | Ref. [41] described as not needing magnetism, Fe clusters omitted | reworded; C-005 marked corrected | group_A, C, D, 06, citations | A-03, C-04, D-07 | no |
| 3 | "nor state the field during acquisition for Fig. 4f": the caption gives the fields | time-reversal argument made conditional on in-field acquisition; p. 8 wording noted | group_D, 05, 06 | D-03, D-07 | no |
| 4 | Ref. [55] said not to support its use, on an abstract only | "supports in part, by analogy"; I-3 removed from Major findings | ref_55, group_B, 06 | B-09 | severity only |
| 5 | Two-impurity model rated Major | Minor; removed from I-2 heading | group_B, 06 | B-06 | severity only |
| 6 | Thermal width presented as a strict limit | caveat added | group_B | B-03 | no |
| 7 | Ref. [49] cited without a table entry | opened and added as C-012 | group_B, 01, 06, citations | B-10 | no |
| 8 | A-06 claim text a fragment | replaced | 02, group_A | A-06 | no |
| 9 | A-03 pointed to a claim D-09 that does not exist | D-07 | group_A | A-03 | no |
| 10 | Point separation in E-07; B-05 point 6 | reworded | group_E, group_B | E-07, B-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. C-008 and C-012 were read as abstracts only. Textbook points on Andreev bound states and Majorana hybridization (B-04, B-10) carry no cited source and remain recollection.
