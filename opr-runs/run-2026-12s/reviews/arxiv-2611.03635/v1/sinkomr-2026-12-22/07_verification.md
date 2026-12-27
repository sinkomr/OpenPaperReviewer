# Verification log

Done in a fresh context: yes
Web access: yes (several hosts blocked by the network policy)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Lipp et al. | full_text | error | other | wording and fluence ratio corrected in D-01, E-02, I-1, ref. 44 card |
| C-010 | Inoue et al. preprint | full_text | error | unsupported | A-02 now says about 25 fs after the pump pulse; verdict stands |
| C-011 to C-017 | paper's refs. 2, 3, 19, 20, 23, 21, 41 | metadata | could not open | | kept, marked unverified |
| C-018, C-019 | refs. 49, 24 | none | could not open | | kept, marked unverified |
| C-020 to C-022 | refs. 37, 39, 55 | metadata | could not open | | record observations only |

Valid: C-001 to C-008 (8 sources). Record lookup (verify_citations.py): 17 match; year differences for C-007 and C-010 (preprint against journal year) and C-020 (the paper's own list); C-018 has no Crossref record; C-019 has no identifier. C-005's abstract was read through the OpenAlex record.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1 | 2.5×10^-4 pairs per atom; 6×10^-5 of valence electrons | 2.51×10^-4; 6.3×10^-5 | 0.92e-3 eV / 3.66 eV; /4 | yes |
| D-01, I-1 | loss at 50 fs about 19 % (10 % amplitude); 13 % at 30 fs | 18.4 % (18.6 % with t0), 9.6 %; 13.4 % | 2.13 G(t, 18.6)/5.96, Eq. S4 checked numerically; 1-√(1-loss) | yes |
| D-01, I-1 | about 1000 times; tens of times at highest fluence | 1500 to 3000; about 60 to 100 | amplitude or intensity loss over excited fraction; highest = 25.1 × lowest | yes (order of magnitude) |
| D-02 | excited fraction about 10^-4 or less "at these settings" | 6×10^-5 (lowest, 50 fs); about 1 % (highest, 125 fs) | 6.3e-5 × 25.1 × (125/50)^2 | no: corrected |
| D-03 | 0.92 meV/atom from 0.22 nJ/µm²; factor about 700 below threshold | 0.95 meV; 707 | 29 µm absorption length (recalled); 0.65/0.92e-3 | yes |
| B-04, I-2 | time projection 0.03, 0.09, 0.2, 0.45, 0.98 at 25-125 fs | same on the 300 dpi render | read; ratio about 30 (uncertain at the low end; 50 to 125 fs: about 11 against 2.5) | yes |
| B-01, I-2 | ridge width 24-30 fs | 20-33 fs at 6.11-6.19 keV | half-maximum of colour darkness per energy column | partly: corrected |
| B-04 | chirp "several eV/fs near 6.09 keV" | about 2.5 eV/fs | ridge: 6.11 keV at 114 fs, 6.09 keV at 122 fs | no: corrected |
| C-03 | half of final suppression near 47 fs | G(47 fs) = 0.497 | Eq. S4 | yes |
| D-08 | preference 2-3 standard deviations | 2.3 and 2.7 | √(12/2.27), √(17/2.27) | yes |

Fig. 4B was looked at again: the six fluences overlap within error bars to about 30 fs, with no ordering by fluence.

D-07 symmetry argument: checked. A relative sublattice displacement transforms as the Raman-active triplet, so a cubically symmetric excitation gives no linear force. The paper states a linearly polarised beam (p. 22), which can break that symmetry briefly; this was added to D-07 and I-3. The verdict stands because the identification still lacks an orientation test.

## 3. Quotations

All 32 claim texts were matched mechanically: 29 exact, B-03 and B-04 as words only (symbols, page break), E-06 not found because of a hyphenated line break; E-06 was read by hand and is verbatim. Supplementary-page locators one page off were corrected (B-02, B-05, B-06 and several p. numbers in group B and the methods file).

## 4. Consistency

claims.json was built from the blocks. No mismatch with the synthesis table after the two changes below (B-02, D-05).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The response is saturated in this fluence range; the model claims nothing about zero fluence | partly | answered: a 10 % loss that does not deepen with 25 times more excitation is unexplained; Critical and Contradicted kept, confidence Medium (experts may prefer Unsupported) | — |
| D-01 | Beam position, background, multiple scattering and scan direction were checked (pp. 23-25, Figs. S4, S5) | no; review said no alternative was excluded by any measurement | wording corrected; checks acknowledged; none is a no-dose scan | — |
| D-02 | The dose estimate is itself far below thresholds | yes (D-03) | number corrected | — |
| E-01 | Ref. 44 simulations also favour short pulses | yes, in E-01 | none: they concern fluences 30 to several thousand times higher | — |
| B-01 | The narrow Bragg window selects a narrow time slice | yes | none; width reading corrected | — |
| B-02 | The sentence claims only that the two energy scales correspond; Fig. 3 shows it | no; the review judged an energy-time claim the sentence does not make | verdict raised to Supported (was Partially Supported, Major) | p. 4, "confirming the correlation between the two quantities" (electron and photon energy); caption of Fig. 3 explains the shape mismatch. The time map stays under B-01 and B-04 |
| B-04 | Current is not photon rate; (220) grows linearly | yes | none | — |
| C-03 | A measured fluence profile gives the same τ (p. 27) | yes (C-05) | none | — |
| C-05 | The authors state the test was done | yes | none: no result shown | — |
| D-04 | Valence electrons are expected to be more fragile | yes | none | — |
| D-05 | The paper concedes the studies differ and uses them only qualitatively | no | severity lowered from Major to Minor; moved to section 4 | p. 6, "Despite assuming different photoexcitation mechanisms and spanning a large range of absorbed energy densities"; the fit and the abstract's conclusions do not rest on the comparison |
| D-07 | Polarised X-rays break cubic symmetry; ref. 31 saw the mode | partly | answered in D-07 and I-3; verdict kept | — |
| E-02, E-03 | Offered as implications and concerns, not measurements | yes | none: both extend the unshown effect | — |
| E-05 | Only "a path" is claimed | yes | none: Major follows the headline rule | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 judged as a time-map claim | judged as written | group_B, 06, 05 | B-02 | yes: Supported |
| 2 | D-05 rated Major | Minor | group_D, 06 | D-05 | severity only |
| 3 | C-010 misdescribed | about 25 fs after the pump pulse | group_A, citations | A-02 | no |
| 4 | C-009 "fall with fluence"; "about a thousand times" | rise; 30 to several thousand times | group_D, group_E, 06, ref_44 | D-01, E-02 | no |
| 5 | Excited fraction overgeneralised in D-02 | lowest and highest stated | group_D | D-02 | no |
| 6 | Ridge width and chirp readings | 20-33 fs; 1-3 eV/fs | group_B, 05, 06, 00 | B-01, B-04 | no |
| 7 | Paper's instrumental checks, saturation reply and polarisation not addressed | added | group_D, 06 | D-01, D-07 | no |
| 8 | Page locators | corrected | 02, group_B, 05 | B-02, B-05, B-06 | no |
| 9 | Unopened sources missing from the sources table | added C-011 to C-022 | 06, citations | several | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its uncorrected form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011, C-012 (wording of the premise in A-01); C-013, C-014 (A-04, confidence Low); C-015 (bandwidth method, named as not opened in B-01, B-02); C-016, C-017 (E-03, named as not opened); C-018 (B-07, Cannot Evaluate); C-019 (limits only); C-020 to C-022 (record notes in the reference section). No Critical or Major finding and no Contradicted verdict rests on an unverified source.
