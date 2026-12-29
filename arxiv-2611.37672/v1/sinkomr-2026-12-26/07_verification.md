# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records of all 13 entries were looked up with the record-lookup script: 13 matches. Quotations for C-001, C-004 to C-007 and C-010 were found in the preprint texts read in Phase 4. Quotations for C-002, C-003, C-008, C-009 and C-011 to C-013 were found in the abstracts, fetched again from OpenAlex. No publisher page refused in Phase 4 was fetched again.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Zhu and Huang 2018 | abstract | could not open | | kept as unverified; C-05 stays at Low confidence |
| C-012 | Zhu et al. 2016 | abstract | could not open | | kept as unverified; C-05 |
| C-013 | Biaggio 2026 review | abstract | could not open | | kept as unverified; C-06 stays Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources). The step from C-003 (triplet-triplet decay dynamics) to fusion PL going as density squared is the reviewer's derivation, as the citation note says.

## 2. Numbers

Figure values were read again from the extracted images with new pixel scripts, calibrated on the axis ticks. No script from earlier phases was used.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, I-3: drawn 3.5 ns curve | 2.56 ns | 2.4 ns | 7 ns / ln(0.696/0.0376); 0.0376 to 1.1e-4 over 14 ns gives the same | yes in substance: not 3.5 ns |
| B-02: fits to a-axis points | 2.3-2.9 ns; "no window reaches 3.5 ns" | 2.1-3.1 ns for windows up to 8 ns, 3.7 ns for 2-10 ns without plateau removal | log-linear fits | no: the second statement was wrong, corrected |
| B-05: a-axis T0 gamma | 1.4-1.8 per us | 1.6-2.0 | free-amplitude fits of (1+T0 gamma t)^-2, t > 0.03 to 0.5 us | yes |
| B-05: c-axis T0 gamma | 3.5, "roughly consistent" | 4.4 or more (window dependent) | same | no: corrected |
| B-05: predicted over plotted at the last point | 4 times at 3.9 us | 5 times at 3.5 us | 0.0203/(1+0.9 × 3.5)^2 = 1.18e-3, against 2.3e-4 | no: time and factor corrected |
| B-04: a over c at the last point | 3.7 at 3.9 us | 3.9 at 3.5 us | 2.3e-4 / 5.9e-5 | no: corrected |
| C-03: bright a, offset form | 3.1-3.5e-3 | 3.4-3.9e-3 | L0 + sqrt(2Dt), t > 0.05 to 0.3 us | yes |
| C-03: bright a, variance form | 5.2-5.8e-3 | 5.7-6.4e-3 | sigma^2 = L0^2 + 2Dt | yes, within digitizing error |
| C-04: bright c, variance form | 4.6e-4 | 4.3-5.7e-4 | same | yes |
| C-04: anisotropy | 29, 5.6; about 12 and 25 | 29.2, 5.6; 11-13 and 25 | 3.5/0.12; 3.78/0.67; variance fits | yes |
| D-04: dark c | about 0.7e-4 | 0.8-0.9e-4 (offset form), 1.8-1.9e-4 (variance) | same | yes |
| C-02: early D | a 0.38-0.52, c 0.26-0.33 (variance) | a 0.32-0.57, c 0.29-0.34 | fits below 4-6 ns | yes; very few a-axis points |
| D-02: dark slope after 3 ns | -1.0 to -1.3 | -1.15 to -1.35 raw; -1.4 to -1.9 after background removal | log-log fits | range widened |
| C-07 | 302 nm | 302 nm | sqrt(0.26 × 3.5e-9) = 3.0e-5 cm | yes |
| C-06 | 8.6e-4, 4.1e-5, 1.4e-8 | same | a^2/(2 tau) | yes |
| C-01 | 0.70, 0.61 um | 0.70, 0.62 um | median at 6-12 ns | yes |

## 3. Quotations

All 32 claim texts were matched against the paper's raw text: 29 exact. C-03, E-04 and F-02 cross page breaks and were checked by hand against the layout text: verbatim. Claim page numbers were checked against per-page extraction: no error found.

## 4. Consistency

After the changes below, verdict, severity, confidence and tier in the synthesis table match `claims.json`, which was built from the registry and the blocks: no mismatch. Counts: 5 Supported, 12 Partially Supported, 9 Unsupported, 4 Contradicted, 2 Cannot Evaluate; 4 Critical, 6 Major, 17 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | The earlier paper [10] shows spectrally filtered light above 600 nm decaying with 3.6-3.8 ns | yes, in E-01 Literature and I-1: a ns decay does not identify the emitter | none | — |
| E-05 | It is proposed as a marker, not proven | yes: neither specificity nor necessity is shown | none | — |
| F-01 | Periodic ripples are visible, and are reported only as occasional | yes: one trace, no noise level or control | none | — |
| F-04 | Worded "suggesting" | yes: it depends on F-01 and no on-spot comparison is shown | none | — |
| B-02 | Points at later times, and Fig. 4a, are compatible with 3.5 ns | partly | answered with evidence; confidence High to Medium; wording corrected. Severity stays Major: the headline value needs a stated window or correction | — |
| B-05 | The drawn curves pass through the points | now answered: they do, but are not Eq. (3) with the legend's constants | severity Major to Minor | Sec. III, p. 5 (dark-zone T0 gamma "substantially smaller") and Sec. IV, which uses no T0 gamma value: both orderings survive the refit, so every conclusion stands once the values are corrected |
| C-03 | The offset stands for the width left after the early phase | yes: variance form gives a different value; order of magnitude kept | none | — |
| C-04 | Anisotropy is evident in the images | yes: B-01 is Supported; only the magnitude is narrowed | none | — |
| D-02 | The interpretation is worded with "points to" and "possibly" | yes: the paper goes on to say ordinary Fickian diffusion "cannot evolve", a substantial conclusion | none (Major) | — |
| D-05 | a-axis values are nearly equal and the paper calls them comparable | no | severity Major to Minor | Sec. III, p. 5, "comparable to those obtained for the 650 nm dominated zones"; Sec. IV claims a-axis long-range diffusion of about 3e-3 and no identity, so "identical" is a wording correction to "comparable" |
| E-02 | Dark sectors measured with the same optics broaden much less | partly | answered with evidence in E-02; stays Major | — |
| E-03 | The mechanism is offered as a possible explanation | no | severity Major to Minor | p. 6, "This may partially explain why hardly an anisotropy is observed"; Sec. IV states isotropy and D without any mechanism, so a caveat suffices |
| F-03 | [42] says zero-field beats can occur, depending on hopping rate | no | verdict Contradicted to Partially Supported; stays Major | p. 6, "Simulations revealed that quantum beating depends on hopping rates, and can in principle be observed also without external magnetic fields [42]": that narrower statement is what C-006 supports |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Figure caption called digitized curve values "the points" | Caption says they are values from the drawn curve | 06 | B-02 | no |
| 2 | "No window reaches 3.5 ns" | Window dependence stated; confidence Medium | 03 B, 06 | B-02 | no |
| 3 | c-axis T0 gamma called roughly consistent; time of last point taken as 3.9 us | Both bright-zone constants reported as not reproducing the points; 3.5 us | 03 B, 05, 06 | B-04, B-05 | no; severity Major to Minor |
| 4 | Severity of D-05 and E-03 above what the rubric's test gives | Lowered to Minor; issues moved to section 4 and Major issues renumbered | 03 D, 03 E, 06 | D-05, E-03 | no; severity |
| 5 | F-03 judged Contradicted although the source supports a narrower statement | Partially Supported; issue reworded | 03 F, 06, ref_42 | F-03 | yes |
| 6 | C-06 did not mention the 300 ps estimate in C-007 | Added | 03 C, ref_32, citations.json | C-06 | no |
| 7 | D-02 slope range slightly narrow; E-02 did not address the dark-zone comparison | Updated | 03 D, 03 E, 06 | D-02, E-02 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-011 and C-012: the literature value 3.5e-3 cm^2/s in C-05.
- C-013: the 250 ps hopping time in C-06.

No Critical finding and no Contradicted verdict rests on an unverified source.
