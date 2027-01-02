# Verification log

Done in a fresh context: yes (a separate agent given the phase files, the paper and the downloaded sources, not the reasoning)
Web access: yes (sources were checked against the copies downloaded during the review, in this run; records were looked up live)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-012 (12 sources). Record lookup: first pass 7 matches, 5 mismatches, all from the form of the reference string (four arXiv entries without a year; C-003 first author recorded as "Roberto de Toledo"). After fixing the strings, 12 match. These were form fixes, not citation errors. Quotations: C-005 was replaced by a sentence contiguous in the source text; C-009 was replaced by the g-factor table entry, which is what B-02 relies on; C-003 is split across two columns of the PDF text and was checked by eye. C-001, C-002, C-003 and C-004 were read for the alignment and mechanism statements A-10, B-07 and A-09 rest on. Versions read are recorded in `citations.json`.

## 2. Numbers

Fig. 2d was digitized again from the embedded image (marker centroids; x 74.33 px/T, y 128.9 px/meV).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| 3.1, C-03: HS/1L splitting at +3, -3 T | 1.52, 1.71 | 1.52, 1.73 | 1.296/0.854; 1.400/0.811 | yes |
| 3.1, C-03: monolayer P scaled by ratio | +12.6 %, -10.3 % | +12.6 %, -10.4 % | 8.3 x 1.52; -6.0 x 1.73 | yes |
| C-03: share of subtracted signal explained | about 40 % | 49 % (+3 T), 32 % (-3 T), mean 41 % | (12.6-8.3)/(17-8.3); (10.4-6)/(19.5-6) | yes, as an average |
| B-06, I-2: extra splitting at 2, 3 T | 0.43, 0.51 meV | 0.43, 0.52 meV | mean HS minus mean 1L over field signs | yes |
| B-06, I-2: effective field | 1.55, 1.85 T | 1.55, 1.85 T | dE/(4.8 x 0.05788 meV/T) | yes |
| B-06, I-2: g needed for 2.4 T | 3.3-3.7 | 3.1-3.7 | dE/(2.4 x 0.05788) | no, corrected |
| B-03: HS slope, \|B\| <= 2 T | g 8.8 +/- 0.3 | 8.86 +/- 0.27 | least squares | yes |
| B-03: above 2 T, positive/negative | 5.1, 4.5 | 5.2, 4.4 | least squares, four points each | yes |
| B-02: 1L slope, all / below 2 T | 4.9, 4.8 | 4.94, 4.8 | least squares (4.8 excludes the 2 T points) | yes |
| D-06: WS2 K; 2 pi/b | 1.329, 1.323 per Å | same | 4 pi/(3 x 3.153); 2 pi/4.75 | yes |
| D-06: nearest folded image at 30, 0 deg | 0.006, 0.47 per Å | 0.0057, 0.467 | all six corners, reciprocal vectors of a = 3.50, b = 4.75 Å | yes |
| D-06: mismatch over lattice-constant range | below about 0.04 per Å | at most 0.031 | a 3.10-3.19, b 4.70-4.76 Å | yes |
| C-04: kT at 4 K; excess excitation energy | 0.34 meV; 0.26 eV | 0.345 meV; 0.26 eV | k_B T; 2.296 - 2.037 eV | yes |
| A-08: dielectric thickness for illustration | 23 nm | 23 nm | eps0 x 3 x 1.4 V/(e x 1e16 m^-2) | yes |
| A-06, D-06: conduction offset | about 1.2 eV | 1.2 eV | Fig. 1d: -3.9 and -5.1 eV | yes |

Geometry check for D-06. In the paper's definition (p. 6-7, Fig. 4b), theta = 0 puts the WS2 armchair along b, hence zigzag along a; theta = 30 deg puts zigzag along b. The K corners of a hexagonal lattice lie along its real-space lattice vectors, which are the zigzag directions. So one K, K' pair lies along k_a at 0 deg and along k_b at 30 deg, as Fig. 4d also draws. The corner along b folds by 2 pi/b to 0.006 per Å from Gamma. Fig. 4c values (six WS2, five CrSBr points; two WS2 error bars) were checked against the image.

## 3. Quotations

All 35 claim texts were matched mechanically: 32 exact. A-10, B-03 and B-07 were not found because page breaks, captions and superscripts interrupt the text; each was checked by hand and is verbatim. Locations: the Discussion is on p. 7, not p. 8 (C-07, E-02, E-03); corrected.

## 4. Consistency

`claims.json` did not exist before this phase; it was built from the registry and blocks. After the changes below, blocks, synthesis table and `claims.json` agree (build_claims.py and validate_review.py report no problem).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (Critical) | CrSBr conduction states are spin polarized (Fig. 3c), so transfer must be spin selective; the HS excess exceeds what splitting scaling gives; a related MoSe2 study agrees | partly (precedent, excess); not the band argument | answered with evidence: no spin-resolved bands, rate or selectivity value is shown (Fig. 1d gives edges only). No narrower charge-transfer claim is established, so Critical stands; confidence stays Medium | — |
| C-07 (Critical) | the polarization following CrSBr magnetization implies spin is conserved in transfer | yes, I-1 and C-07: nothing measures spin or population after transfer | none | — |
| A-09 (Major) | gate shift and 1.2 eV offsets make transfer the expected channel | yes: direction is permitted, speed and channel are not measured; the Discussion relies on the transfer | none | — |
| A-10 (was Major) | the summary is background; no result of the paper rests on it | no | severity lowered to Minor; verdict unchanged | Abstract and Discussion (p. 7) state results for WS2/CrSBr and make no priority claim resting on refs 21-24, so every conclusion stands once the summary is corrected |
| B-06 (Major) | the value is "~" and another definition or g may have been used | yes: none is stated, and the paper's g gives 1.5-1.9 T; the number must change | none | — |
| C-03 (Major) | the monolayer is the standard control and scaling explains only part | yes: the part explained is about 40 % under stated assumptions | none | — |
| C-06 (Major) | the data are in the supplement | yes: supplement not available; p. 7 names only PL and reflectivity characterizations | none | — |
| D-02 (Major) | the paper says values are fabrication-sensitive and "most" devices follow | partly; the Discussion goes on to "deterministic control", ignoring the caveat | none | — |
| D-05 (Major) | the Abstract says "as inferred" | yes: the Discussion states the anisotropy as the cause without that hedge | none | — |
| D-06 (Major) | the folded process needs a CrSBr reciprocal vector and may have a small matrix element; "can lead to" is hedged | yes: the block says the rate is not predicted; the stated large mismatch still does not follow | none | — |
| E-01 (Major) | "integrates" means the system hosts both, with several coupling channels | yes: the title names coupling between the two excitons, which is not probed | none | — |
| E-03 (was Major) | the sentence speaks of "possibilities"; the Abstract of "opportunities" | no | severity lowered to Minor; verdict unchanged | Abstract, last sentence ("opening up new opportunities in all-optical manipulation"), frames it as outlook, so rewording leaves every conclusion standing |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | g needed for 2.4 T given as 3.3-3.7 | 3.1-3.7 | group_B, 06 | B-06 | no |
| 2 | D-03 judged Contradicted although the text points to other devices in an unavailable supplement | Partially Supported, confidence Medium | group_D, 06, ref. counts | D-03 | yes |
| 3 | A-10 severity Major | Minor; I-5 moved to the minor points, later items renumbered | group_A, 06, ref_24 | A-10 | no |
| 4 | E-03 severity Major | Minor; removed from the title-level item, listed as minor | group_E, 06 | E-03 | no |
| 5 | C-04 block did not answer the spin-polarized band argument | sentence added | group_C | C-04 | no |
| 6 | Discussion located on p. 8 | p. 7 | registry, group_C, group_E | C-07, E-02, E-03 | no |
| 7 | Reference strings and two quotations in the citations table | see section 1 | citations.json, 06, ref_23 | — | no |

Final sweep: no source was marked as an error, so none needed removal.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several were read as preprints (recorded in `citations.json`).
