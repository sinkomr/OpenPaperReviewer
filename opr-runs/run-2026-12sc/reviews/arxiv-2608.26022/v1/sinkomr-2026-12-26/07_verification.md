# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Wu et al., PRB 112, 144512 (2025), ref. [55] | metadata | could not open (as logged in Phase 4) | none | kept unverified; no finding rests on it |
| C-013 | Guguchia et al., ref. [49] | metadata | not opened | none | entry added; named in A-03, nothing rests on it |
| C-014 | Graham et al., ref. [50] | metadata | not opened | none | entry added; named in A-03, nothing rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009, C-010, C-011, C-012 (11 sources). The statements resting on C-001, C-002, C-003, C-005, C-007 and C-010 were compared with the downloaded preprint texts. Record lookup: 14 entries. C-002 first showed a year mismatch (arXiv 2025, cited 2026); a title search found the published record (doi:10.1038/s41467-026-72799-6, Nat. Commun. 17, 6056, 2026), which agrees with the citation. The DOI was added.

Two wording corrections on source statements: C-005 reports a diode effect from about 0.1 mT (1 Oe), not "1 mT and above"; C-007 gives Tc up to 3.7 K at x = 0.27, not "3.5 to 3.7 K".

## 2. Numbers

Figure values were re-read by pixel tracing: S6-S9 at 300 dpi (half-height crossing of each colour), Fig. 2c from the embedded 2043 x 1613 image, Fig. 3e and Fig. 4 from their embedded images.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, S6 | +0.3 +/- 1.5 uA | +0.33 +/- 1.51 | differences -6.64, 0.69, 2.52, 1.14, 4.08, 0.20; sd/sqrt(6) | yes |
| I-1, S7 | -0.5 +/- 1.2 uA | -0.50 +/- 1.19 | 1.86, 1.50, -5.15, -2.30, -1.14, 2.21 (inset pixels excluded in sweep 1) | yes |
| I-1, S8 | +0.5 +/- 2.6 uA | +0.61 +/- 2.61 | 2.56, -3.55, -3.02, -2.43, 12.83, -2.71 | yes, within reading error |
| I-1, S9 | +1.5 +/- 2.3 uA | +1.57 +/- 2.34 | -4.35, 11.19, -1.62, 3.96, 2.93, -2.70 | yes |
| C-04, S6 spread | Ic+ 35.6-46.2 uA | 36.0-46.5 at half height | onset reads about 0.4 uA lower | yes |
| new, C-04 | 4.5 and 4.6 uA rms | 4.55, 4.62 | mean squared pair difference over 24 pairs; 2 x mean variance of the eight single-polarity sets | added |
| new, Fig. 3e | 1.25 K -0.8 +/- 0.2%; 36 sweeps +0.8 +/- 0.5% | same | bars read to about 0.1-0.3% | added |
| D-02, Fig. 3e | mean abs eta 3.1, 2.0, 4.4, 1.5, 0.8, 0.6% | 3.1, 2.0, 4.4, 1.5, 0.8, 0.6 | sum of absolute values / 6 | yes |
| D-07, Fig. 4 | +0.1 T 0.3 to 4.3; -0.1 T -1.5 to -6.5; +0.2 T 0.9; -0.2 T -1.0 | 0.3 to 4.35; -1.45 to -6.45; 0.89; -1.06 | nine bars each | -0.2 T corrected to -1.05 |
| D-07, Fig. 4 at 0 T | mean +0.5%, sd about 4% | not determinable | ninth bar is clipped at +10% | no; reworded |
| C-03, I-5, Fig. 2c at 0.05 ohm | 52/40 uA, 13% | 52.6/42.7, 10.4% | (52.6-42.7)/95.3 (backward point interpolated under the dashed marker) | no; corrected |
| same, 0.1 ohm | 55/50, 5% | 55.6/49.7, 5.6% | | 6% |
| same, 0.25 ohm | 60/56, 3% | 60.5/57.2, 2.8% | | yes |
| same, 0.5 ohm | 65/63, under 2% | 66.0/63.4, 2.0% | | "2%" |
| C-03, Eq. 1 | 0.84 | 0.84 | (45-4)/(45+4) | yes |
| D-03, S4 | 17.07, -30.86, -14.07% | 17.07, -30.86, -14.07 | 10.5/61.5; -15/48.6; -5.7/40.5 | yes |
| D-09 | 48 flux quanta per um2 | 48.3 | 0.1 x 1e-12 / 2.07e-15 | yes |
| D-10 | xi 19.7 nm, 0.58 T | 19.7, 0.58 | as stated in the block | yes |
| B-03, Table S1 | five bounds of exactly 0 | four (Devices 3, 5, 7, 8) | count | no; corrected |

## 3. Quotations

All 30 claim texts were compared mechanically with the paper's text: 27 exact. C-07, D-03 and D-04 were not matched because of line-end hyphens or a page break; each was checked by hand and is verbatim. Source quotations for C-001, C-002, C-003, C-005, C-007, C-009, C-010, C-011, C-012 and C-004 were found in the downloaded texts. The S3 statement in C-02 and I-5 matches supplementary text p.18.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. After the changes below the script reports no problem. The synthesis table was updated for C-06, C-07 and D-05.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (Critical) | The diode is stochastic, so a zero mean is expected; pristine sweeps coincide and activated ones do not | only partly | answered with evidence (same-polarity comparison, 1.25 K, what activation does change); verdict and severity kept | — |
| D-06 (Critical) | Sweep-to-sweep reversal cannot come from a fixed axis (p.6, p.8) | yes | kept; random switching needs no axis | — |
| D-09 (Critical) | The claim says "selects and stabilizes", and stabilization is shown (Fig. 4) | yes: stabilization is judged separately as D-07; D-09 is the preexisting-state reading, of which no narrower form is shown | kept | — |
| E-03 (Critical) | Device 16 is etched, sharp-switching and reproducible | not fully | answered in block and I-3; kept | — |
| F-01 (Critical) | Inversion breaking is necessary and the baseline shows it | yes (A-01 textbook; C-04, E-03 block the rest) | kept | — |
| B-04 (Major) | Earlier signals came from extrinsic asymmetry; ten devices | yes | kept | — |
| C-02 (Major) | The supplement says openly that the effect is intermittent | yes: the main text calls it clear and the abstract calls it large, so the conclusions ignore the caveat | kept | — |
| C-03 (Major) | Ic is defined as the onset (Eq. 1, p.5) | yes: no criterion is given | kept | — |
| C-05 (Major) | Unequal switching is plainly visible (Fig. 3a-c) | yes; that is the narrower form | kept | — |
| C-07 (was Major) | Edges and disorder break inversion and give local axes P_j | no | severity lowered to Minor | Discussion p.7, "surface degradation, edges, and disorder naturally break inversion symmetry", with Eq. 2 over local P_j: an in-plane axis is available in oxidized or etched flakes, so "can make ... symmetry-allowed" survives once the direction is stated |
| D-03 (Major) | The values are annotated with their onsets in S4 | yes | kept | — |
| D-05 (Major) | The sentence is about time-dependent fluctuation, which S12 tests | no | verdict raised from Unsupported to Partially Supported; severity kept | Fig. S12 and caption: no telegraph switching at four bias points; ramp-to-ramp scatter remains untested |
| D-10 (Major) | The statement is about in-plane training, where 0.3 T is below the estimate | yes; 1 degree of misalignment is about 5 mT | kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 2c threshold values (13%, 40 uA) misread | 10%, 6%, 3%, 2% | group_C, 05, 06 | C-03 | no |
| 2 | Zero-field mean in Fig. 4 used a clipped bar | reworded | group_D | D-07 | no |
| 3 | -0.2 T mean | -1.05 | group_D | D-07 | no |
| 4 | Five zero bounds in Table S1 | four | group_B | B-03 | no |
| 5 | I-1 rested on a zero mean, which a stochastic diode also predicts; 1.25 K exception omitted | same-polarity comparison and exception added; resolution test restated | group_C, 05, 06 | C-04, D-06 | no |
| 6 | C-06 Contradicted rested on a supplementary sentence, not on the quoted claim | Partially Supported, Minor | group_C, 06, claims.json | C-06 | Contradicted to Partially Supported |
| 7 | C-07 severity | Minor; moved to section 4; I-7 renumbered I-6 | group_C, 06, claims.json | C-07 | severity Major to Minor |
| 8 | D-05 verdict | Partially Supported | group_D, 06, claims.json | D-05 | Unsupported to Partially Supported |
| 9 | Ti control description applied Device 15 values to both devices; Device 16 argument not answered | corrected and answered | group_E, 06 | E-03 | no |
| 10 | Field onset in C-005; Tc range in C-007; description of polarity stability in C-001, C-002 | reworded | group_D, group_E | D-06, D-09, E-03 | no |
| 11 | Refs. [49], [50] without table entries; C-002 without DOI; ref_39 citation verdict not in rubric words | added and fixed | citations.json, group_A, ref_39, 06 | A-03 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (ref. [55]), named for E-01, which rests on Fig. S13b and C-007; C-013 and C-014 (refs. [49], [50]), named in A-03, which rests on C-009 and C-011.
