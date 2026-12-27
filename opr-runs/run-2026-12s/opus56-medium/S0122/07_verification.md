# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Antonelli et al., arXiv:2203.15560 | full_text | error | unsupported | patched in place: the Se cap protects the Te layer over the TiTe2, not TiTe2 films "because they oxidize in air" |

Valid: C-001 to C-009 and C-011 to C-019 (18 sources).

Record lookups: every record with an identifier matched in at least one of two runs, except C-010, whose lookup timed out or was refused (HTTP 429). Its title and first author were confirmed on the arXiv abstract page. C-003 is a software package without a DOI; its values were printed again from the package. Quotations were compared with the full texts, or with the abstracts in OpenAlex (C-005, C-008, C-009, C-013, C-014, C-016 to C-019).

## 2. Numbers

Figure values were read again with a new script. Lattices were measured from the power spectrum of the spots, not by indexing.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, D-06 | kT 25.7 meV; 3.5 kT 90 meV; 0.32 kT | 25.68; 89.9; 0.320 | 0.0861733 × 298; 8.22/25.68 | yes |
| D-05 | limit 3.2 (8 to 20 mV), 3.8 (7 to 20 mV) | 3.23; 3.76 | (e^(20/kT) - 1)/(e^(8/kT) - 1); the ratio of thermal windows is largest far above the Fermi level, so it holds for any density of states | yes |
| D-05 | Fig. 9(b) ratio 20 and 37 | 19.7; 36.7 | 0.512/0.0259; 0.512/0.0140 nA | yes; the second is sensitive to one pixel (0.004 nA) |
| I-1 | conductance 29 times the set point | 28 | (0.512 nA/20 mV)/(1 nA/1.1 V) = 25.6/0.909 | no, corrected |
| D-06 | plateau 14 ± 2 mV | about 14 at 0.01 nA, about 11 at 0.004 nA | threshold crossing in Fig. 9(b) | only at the stated threshold; argument replaced |
| D-05 (added) | exposed current 7 times the fresh one at 20 mV | about 7 | 0.51 nA/0.07 nA, Fig. 9(a, b) | yes |
| C-01 | Auger group shift 232.8 ± 1 eV; Te 3d 0 | 232.9 (correlation 0.96); Te 3d 0.0 (0.95) | cross-correlation of the derivatives in Fig. 6 | yes |
| C-01 | Al-Mg difference 233.2 eV | 233.2 | 1486.6 - 1253.4 | yes |
| A-04 | Te:Ti 1.47; 26% of Ti left over | 1.471; 26.4% | 1.623/1.103 mmol; (1.103 - 0.812)/1.103 | yes |
| A-02 | 2.0-21.6 Torr | 1.99-21.58 | 0.5 × 1173/295; 5 × 1273/295 | yes |
| A-07 | net 47.1-47.3 px; d = 11.3 Å; factor 3.43 | 47.2 px; 11.3 Å; 3.45 | row spacing 40.9/sin 60°; 106/0.2/47.2; 11.3/3.27 | yes |
| B-04 | net vectors 41.9, 42.5, 37.4 px; about 11% | 43.1, 43.3, 38.1 px; 12% | row spacings 34.3, 34.1, 38.8 px | yes, within 1.3 px |
| B-06, B-08 | Te to 21%, Ti to 15%; C 31 to 179; Si 13 to 92; 1.25 keV 9 to 31 | 0.21; 0.15; 25 to 179; 13 to 92; 9 to 31 | peak heights in Fig. 5 | yes |
| B-08 | O rises 2.0-fold | 2.0 to 2.6-fold | 81/40 or 81/31; the earlier peak overlaps Ti L near 0.45 keV | range now given |
| B-02 | fringes 0.316-0.322 nm | 0.317-0.320 nm in three areas | Fourier transform of Fig. 4(c), 205 px = 10 nm | yes |
| D-02 | 14.7 nm | 14.71 | 27.23 - 12.52 | yes, but the inference drawn from it was too strong; see section 6 |
| Other: A-05 | c = 6.28, 6.40, 6.42, 6.45 Å | 6.281, 6.396, 6.424, 6.452 | l × 1.5418/(2 sin θ) | yes |
| Other: C-04 | oxide share 0.30 to 0.73 | 0.298; 0.730 | 68/228; 135/185 | yes |
| Other: C-05 | oxide share 0.13 to 0.20 | 0.131; 0.204 | 40/305; 55/270 | yes |

The 0.33-0.34 nm reading in the area of Fig. 4(d) labelled 0.47 nm supports only a Minor finding and was not repeated.

## 3. Quotations

All 49 claim texts were compared with the paper: 47 match exactly. D-05 and D-08 differ only by a hyphen lost at a line break and were checked by hand. All quotations from the paper in the scrutiny blocks, the extraction, the methods file and the synthesis were matched in the same way; none is altered.

Locations: section and figure references were right, but the page numbers of the text (not of the figures) were one to three pages too high from Sec. II onward. They were corrected against the PDF pages.

## 4. Consistency

Verdicts, severities and confidences agree between the scrutiny blocks, the synthesis table and `claims.json`, which was built from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 (Critical) | Metallic behaviour returned after re-exfoliation, and the cycle was repeated | no | answered with evidence: no such curve is shown, and it would prove a changed surface, not a semiconductor | — |
| B-13 (Critical) | "Exposed" may mean the beam, and the flake had also met air and ethanol; the wording is hedged ("possible", "suggests") | in part | answered with evidence: on either reading there is no Ti:Te ratio and no indexed satellite, so no narrower form about TixTey stands | — |
| A-02 | Tellurium vapour supplies the pressure | yes, in the block | none | — |
| A-04 | The paper notes that the charge was not 1:2, and "completely" may refer to tellurium | in part | answered with evidence: titanium is then left over, and Sec. IV.v draws a composition without a measured one | — |
| A-07 | The spots are sharp and hexagonal | yes; that part is granted | none | — |
| B-04, B-06 | "Monoclinic-like" is cautious | yes; the distortion is granted, the phase is not | none | — |
| B-08, B-11 | "Potentially" and "hypothesis" mark a proposal | yes; no control and no product is identified | none | — |
| B-12, D-10 | Aberration was excluded, and oxides explain the spots | yes; neither is shown | none | — |
| C-01 | The oxidation result does not need the Auger lines | yes, granted | none: Major kept, because a result of Sec. IV.iv must be withdrawn and the stated source is wrong for one survey; no passage discloses this | — |
| D-01 | Measurements were repeated | in part | none: no image, area count or spread is given | — |
| D-02 | Oxide fills the hollows and smooths the surface | no | answered with evidence; the statement that it is excluded by XPS was withdrawn | — |
| D-06 | The gap was read from the plot | yes; the plotted rise exceeds what any gap allows at 298 K | none | — |
| D-11, D-12 | XPS shows oxide and telluride together | yes; granted as a mixture, not as TixTey | none | — |
| E-01, E-02 | Stability of conventional TiTe2 is common knowledge | yes; no source or control | none | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-010 was cited as evidence that TiTe2 is capped because it oxidizes | Reworded to what the source says; neither C-010 nor C-011 measures oxidation of TiTe2 | group_C, group_D, group_E, 01, 06, citations.json | C-04, D-02, E-01, E-03 | no |
| 2 | D-02 said that a layer able to change the roughness would hide the telluride | Patches of 37 nm over a fifth of the area would do it (37 × √0.16 = 14.8 nm); the finding now rests on the missing images and the untested alternative | group_D, 06 | D-02 | no |
| 3 | D-06 used the plateau width as a mismatch with 8.22 meV, although it depends on the threshold | Argument now rests on the thermal limit | group_D, 06 | D-06 | no |
| 4 | B-13 said that the flake was not air-exposed | Now "not after a controlled air exposure"; the reading "exposed to the beam" is covered | group_B, 06 | B-13 | no |
| 5 | Page numbers of the text were too high | Corrected throughout | 00, 02, 03, 04, 05 | all with a page in Secs. II to V | no |
| 6 | Conductance ratio 29 | 28 | 06 (also stated in group_D) | D-05 | no |
| 7 | Reference [16] was reported as a failed lookup | Crossref returns the matching record; 47 of 48 match | 01, 06 | none | no |
| 8 | Oxygen increase given as 2.0-fold | 2.0 to 2.6-fold | group_B | B-08 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error; C-010 is cited only for the corrected statement.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
