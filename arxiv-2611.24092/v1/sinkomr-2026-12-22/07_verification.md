# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Only sources with an error or that could not be opened; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Ding et al., APL 125, 151902 (2024) | abstract | error | other (authors missing from the entry) | patched in place; statement unchanged |
| C-014 | Publisher correction to ref 37 | metadata | could not open | none | kept as unverified; no finding relies on it |

Valid: C-001 to C-009, C-011, C-012, C-013 (12 sources). C-012 to C-014 were cited in Phase 1 without entries and have been added.

Record lookup: C-001 to C-009 and C-011 matched; C-010 mismatched on first author (fixed). Re-opened for Critical and Major findings: C-001, C-003, C-005 (full text copies saved in this run); C-002, C-004, C-008, C-010 (abstracts). Their quotations are present as recorded.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02 strain | 0.26 percent | 0.264 percent | pi^2 x 89 x 92 = 80,812; 0.9424 x 5700^2 = 3.062e7 | yes |
| E-02, I-2 range | 0.16-0.42, factor 2.6 | 0.161-0.423, 2.63 | 0.264 x 56/92; 0.264 x (5.7/4.5)^2 | yes |
| D-07 SHG rise, two-phase | 1.34 | 1.34 | f = 4.6/5.6 = 0.821, 19.1/20.1 = 0.950; (0.950/0.821)^2 | yes |
| D-07 observed rise | 5.2 | 5.2 | 20.9/4.0 | yes |
| D-07 cross-section ratio | about 13 | 13.1 | f = R/(R+k), f2/f1 = sqrt(5.22); f = 0.26, 0.59 | yes |
| F-03 field | 20 (18) kV/cm | 20 (18.2) | 10 V / 5.0 (5.5) um | yes |
| F-03 ratio to simulation | 30-50 times | 30-50 | 0.006-0.01 V/A = 600-1000 kV/cm; / 20 | yes |
| F-03 energy | 0.1-0.3 meV per f.u. | 0.11-0.32 | (0.1-0.3) x 85e-30 x 2e6 J / 1.6e-19 | yes |
| B-02 spacings | 1.1-2.1, mean 1.5 um | same | (19.3-4.3)/10 | yes |
| C-02 internal angle | 9.4 deg, cos^4 = 0.95 | 9.36 deg, 0.948 | asin(sin 24 / 2.5) | yes |
| F-06, I-3 SHG at 0 V, return sweep (figure re-read) | near maximum, 13-19 V loops | near maximum only at 15 V | pixel read of Fig. 5e at 600 dpi: about 30-35 (15 V), about 7-25 (others), floor about 4 | no, corrected |
| F-01 bright fraction of Fig. 5c | about 40 percent | about 42 percent | 240 of 575 pixel rows | yes |

## 3. Quotations

All 39 claim texts were matched mechanically against the paper's text. Six were not exact (B-03, D-01, D-04, E-04, F-02, F-03); all six were found once line breaks, hyphens and symbol forms were normalised. Source quotations used by Critical and Major findings were matched as in section 1. No mislocated claim was found among those checked by hand.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the blocks after them and the validator was run.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-09 | Antiparallel FE domains would keep the 161 cm-1 mode; dark regions show 155.5 | only in C-04 | answered with evidence in D-09 and I-1 | — (argues against one alternative only) |
| D-10 | A metastable AFE state is close in energy; bulk diffraction can miss a minority phase in flakes | yes, D-10 and I-1 | none | — |
| E-05 | Bare wire and substrate are dark, pattern is along b, near-field caveat is stated (p. 10) | yes, E-03 to E-05; abstract and conclusion drop the caveat | none | — |
| F-06 | Wording is "consistent with"; departure from double loop and ions are acknowledged (p. 12) | partly | answered in F-06: the conclusion states a transition without the hedge | — |
| B-03 | The series is in Fig. S3 (p. 6) | yes: not supplied | none | — |
| C-04 | The 155.5 cm-1 band shows dark regions differ structurally (p. 7) | yes, C-04 | none | — |
| D-02 | Refs 39 and 41 assign the band (p. 7) | yes, D-02 | none | — |
| D-05 | The percentages are labelled band fractions (p. 8) | yes, D-05; the text still calls S7 antiferroelectric | none | — |
| D-07 | Only a rising correlation "consistent with" the transition is needed (p. 9) | no | severity lowered Major to Minor | p. 9, Fig. 3a, 3d-f, and the conclusion (p. 12), rest on Raman-SHG correspondence, not linearity; all conclusions stand with a caveat |
| E-02 | Stated to be an upper estimate, average smaller (p. 10) | yes: the caveat does not cover the input geometry | none | — |
| E-04 | Two-fold pattern along b (p. 11) | yes, E-04 | none | — |
| F-01 | "Dominated" allows active bands; most of the channel width is dark | yes: darkness does not confirm AFE | none | — |
| F-03 | The value is approximate and contact concentration is acknowledged (p. 12) | yes: abstract and conclusion ignore it | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | SHG at 0 V said to be near maximum in the 13-19 V loops | True only of the 15 V loop; wording and values corrected | group_F, 06_synthesis, 00_extraction | F-06, F-02 | no |
| 2 | D-07 rated Major | Minor; moved from main problems to minor points; I-6 renumbered I-5 | group_D, 06_synthesis, claims.json | D-07 | no (severity only) |
| 3 | D-01 confidence High on an abstract-only source | Medium | group_D, 06_synthesis, claims.json | D-01 | no |
| 4 | Best reply on antiparallel domains not addressed in D-09 | Added and answered | group_D, 06_synthesis | D-09 | no |
| 5 | C-010 lacked authors | Added; status corrected | citations.json, 06_synthesis | E-04 | no |
| 6 | Three record lookups cited without table entries | C-012 to C-014 added | citations.json, 01, 06_synthesis | none | no |
| 7 | List of abstract-only sources incomplete | Refs 17 and 28 added | 06_synthesis | none | no |

Final sweep: no source is marked removed; the only corrected source (C-010) is used with its corrected entry.

## 7. Outcome

Citation verification: partial. Every source a finding relies on was opened; one record-only notice keeps the line from being all. The publisher site is not reachable under this session's network settings.
Sources still unverified and the statements that rest on them: C-014, the publisher correction to ref 37, supports only the note that such a correction exists.
